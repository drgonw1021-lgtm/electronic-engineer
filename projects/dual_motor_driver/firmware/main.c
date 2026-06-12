/**
 * 双130电机驱动板 - STM32F030F4P6 固件
 * 版本: V1.0
 * 日期: 2026-06-11
 * 
 * 功能: 4档PWM调速 + 正反转 + 共用按钮控制
 */

#include "main.h"

// ============ 类型定义 ============
typedef enum {
    SPEED_OFF = 0,
    SPEED_1   = 25,   // 25% 占空比
    SPEED_2   = 50,   // 50% 占空比
    SPEED_3   = 75,   // 75% 占空比
    SPEED_4   = 100,  // 100% 占空比
} MotorSpeed;

typedef enum {
    STATE_OFF = 0,
    STATE_1   = 1,
    STATE_2   = 2,
    STATE_3   = 3,
    STATE_4   = 4,
} MotorState;

// ============ 全局变量 ============
volatile MotorState currentState = STATE_OFF;
volatile MotorSpeed currentSpeed = SPEED_OFF;
volatile uint8_t direction = 0;  // 0=正转, 1=反转

// 按钮去抖计时
volatile uint16_t button_press_time = 0;
volatile uint8_t button_short_pressed = 0;
volatile uint8_t button_long_pressed = 0;

// LED状态
uint8_t led_state = 0;

// ============ 硬件初始化 ============
void SystemClock_Config(void) {
    // 使用内部8MHz RC振荡器，直接倍频到48MHz
    FLASH->ACR |= FLASH_ACR_LATENCY;
    RCC->CFGR |= RCC_CFGR_PPRE_DIV16;  // APB prescaler
    RCC->CR |= RCC_CR_HSION;
    while(!(RCC->CR & RCC_CR_HSIRDY));
    
    // PLL配置: 8MHz / 2 * 12 = 48MHz
    RCC->CFGR |= RCC_CFGR_PLLSRC_HSI_DIV2;
    RCC->CFGR |= RCC_CFGR_PLLMUL12;
    RCC->CR |= RCC_CR_PLLON;
    while(!(RCC->CR & RCC_CR_PLLRDY));
    
    RCC->CFGR |= RCC_CFGR_SW_PLL;
    while((RCC->CFGR & RCC_CFGR_SWS) != RCC_CFGR_SWS_PLL);
}

void GPIO_Init(void) {
    // 使能GPIO时钟
    RCC->AHBENR |= RCC_AHBENR_GPIOAEN;
    RCC->AHBENR |= RCC_AHBENR_GPIOBEN;
    RCC->AHBENR |= RCC_AHBENR_GPIOCEN;
    
    // PA0: 按钮输入 (上拉)
    GPIOA->MODER &= ~GPIO_MODER_MODER0;
    GPIOA->PUPDR |= GPIO_PUPDR_PUPDR0_0;  // 上拉
    
    // PA1-PA4: LED输出
    GPIOA->MODER &= ~(GPIO_MODER_MODER1 | GPIO_MODER_MODER2 | 
                      GPIO_MODER_MODER3 | GPIO_MODER_MODER4);
    GPIOA->MODER |= (GPIO_MODER_MODER1_0 | GPIO_MODER_MODER2_0 | 
                     GPIO_MODER_MODER3_0 | GPIO_MODER_MODER4_0);
    
    // PA6, PA7: PWM输出 (TIM3 CH3, CH4)
    GPIOA->MODER |= (GPIO_MODER_MODER6_1 | GPIO_MODER_MODER7_1);
    GPIOA->AFR[0] |= (1 << 24) | (1 << 28);  // AF1 for TIM3
    
    // PB0-PB3: 方向控制输出
    GPIOB->MODER &= ~(GPIO_MODER_MODER0 | GPIO_MODER_MODER1 | 
                       GPIO_MODER_MODER2 | GPIO_MODER_MODER3);
    GPIOB->MODER |= (GPIO_MODER_MODER0_0 | GPIO_MODER_MODER1_0 | 
                     GPIO_MODER_MODER2_0 | GPIO_MODER_MODER3_0);
    
    // PC14: 电源控制输出 (P-MOS栅极)
    GPIOC->MODER &= ~GPIO_MODER_MODER14;
    GPIOC->MODER |= GPIO_MODER_MODER14_0;
    
    // PC15: 方向切换输入
    GPIOC->MODER &= ~GPIO_MODER_MODER15;
    GPIOC->PUPDR |= GPIO_PUPDR_PUPD15_0;  // 上拉
}

void PWM_Init(void) {
    // 使能TIM3时钟
    RCC->APB1ENR |= RCC_APB1ENR_TIM3EN;
    
    // 配置TIM3: 10kHz PWM频率
    // 48MHz / 48 / 100 = 10kHz
    TIM3->PSC = 48 - 1;     // 预分频
    TIM3->ARR = 100;        // 自动重装载值
    
    // CH3 (PA6): PWM模式1, 输出
    TIM3->CCMR2 |= (TIM_CCMR2_OC3M_1 | TIM_CCMR2_OC3M_2);  // PWM模式1
    TIM3->CCMR2 |= TIM_CCMR2_OC3PE;  // 预装载使能
    TIM3->CCER |= TIM_CCER_CC3E;      // 输出使能
    
    // CH4 (PA7): PWM模式1, 输出
    TIM3->CCMR2 |= (TIM_CCMR2_OC4M_1 | TIM_CCMR2_OC4M_2);  // PWM模式1
    TIM3->CCMR2 |= TIM_CCMR2_OC4PE;  // 预装载使能
    TIM3->CCER |= TIM_CCER_CC4E;      // 输出使能
    
    // 默认关闭
    TIM3->CCR3 = 0;
    TIM3->CCR4 = 0;
    
    // 使能定时器
    TIM3->CR1 |= TIM_CR1_CEN;
}

void Motor_Init(void) {
    // 方向控制默认正转
    GPIOB->BSRR = (1 << 0) | (0 << 1) | (1 << 2) | (0 << 3);  // 正转
    
    // 电机停止
    Motor_SetSpeed(SPEED_OFF);
}

void Power_Init(void) {
    // 默认关闭电源
    GPIOC->BSRR = (1 << 14);  // P-MOS关闭
}

void LED_Init(void) {
    // 全部关闭
    LED_Update();
}

// ============ 电机控制 ============
void Motor_SetSpeed(MotorSpeed speed) {
    currentSpeed = speed;
    
    // 设置PWM占空比
    TIM3->CCR3 = (uint16_t)speed;  // 电机1
    TIM3->CCR4 = (uint16_t)speed;  // 电机2
    
    // 设置方向
    if (direction == 0) {
        // 正转
        GPIOB->BSRR = (1 << 0) | (0 << 1) | (1 << 2) | (0 << 3);
    } else {
        // 反转
        GPIOB->BSRR = (0 << 0) | (1 << 1) | (0 << 2) | (1 << 3);
    }
}

void Motor_Stop(void) {
    // 制动模式
    GPIOB->BSRR = (0 << 0) | (0 << 1) | (0 << 2) | (0 << 3);
    TIM3->CCR3 = 0;
    TIM3->CCR4 = 0;
}

// ============ LED控制 ============
void LED_Update(void) {
    // 清除所有LED
    GPIOA->BSRR = (1 << 1) | (1 << 2) | (1 << 3) | (1 << 4);
    
    // 根据状态点亮对应LED
    switch(currentState) {
        case STATE_OFF:
            // 全部熄灭
            break;
        case STATE_1:
            GPIOA->BSRR = (1 << 1);  // LED1亮
            break;
        case STATE_2:
            GPIOA->BSRR = (1 << 2);  // LED2亮
            break;
        case STATE_3:
            GPIOA->BSRR = (1 << 3);  // LED3亮
            break;
        case STATE_4:
            GPIOA->BSRR = (1 << 4);  // LED4亮
            break;
    }
}

// ============ 电源控制 ============
void Power_On(void) {
    // P-MOS导通
    GPIOC->BSRR = (1 << 30);  // PC14清零，打开P-MOS
}

void Power_Off(void) {
    // P-MOS关断
    Motor_Stop();
    GPIOC->BSRR = (1 << 14);  // PC14置位，关闭P-MOS
}

// ============ 按键处理 ============
void Button_Process(void) {
    static uint8_t last_state = 1;
    uint8_t current_state;
    
    // 读取按钮状态 (按下为低电平)
    current_state = (GPIOA->IDR & (1 << 0)) ? 1 : 0;
    
    if (current_state == 0 && last_state == 1) {
        // 按钮按下
        button_press_time = 0;
    } else if (current_state == 0 && last_state == 0) {
        // 按钮持续按下
        button_press_time++;
        
        if (button_press_time >= 200) {  // 约2秒
            if (!button_long_pressed) {
                button_long_pressed = 1;
                // 长按: 开关机
                if (currentState == STATE_OFF) {
                    Power_On();
                    currentState = STATE_1;
                    Motor_SetSpeed(SPEED_1);
                } else {
                    currentState = STATE_OFF;
                    Motor_SetSpeed(SPEED_OFF);
                    Power_Off();
                }
                LED_Update();
            }
        }
    } else if (current_state == 1 && last_state == 0) {
        // 按钮释放
        if (button_press_time > 2 && button_press_time < 200) {
            // 短按: 切换档位
            if (currentState != STATE_OFF) {
                currentState++;
                if (currentState > STATE_4) {
                    currentState = STATE_OFF;
                    Motor_SetSpeed(SPEED_OFF);
                }
                
                // 根据档位设置速度
                switch(currentState) {
                    case STATE_1: Motor_SetSpeed(SPEED_1); break;
                    case STATE_2: Motor_SetSpeed(SPEED_2); break;
                    case STATE_3: Motor_SetSpeed(SPEED_3); break;
                    case STATE_4: Motor_SetSpeed(SPEED_4); break;
                    default: Motor_SetSpeed(SPEED_OFF); break;
                }
                LED_Update();
            }
        }
        button_long_pressed = 0;
    }
    
    last_state = current_state;
}

// ============ 主循环 ============
int main(void) {
    // 初始化
    SystemClock_Config();
    GPIO_Init();
    PWM_Init();
    Motor_Init();
    Power_Init();
    LED_Init();
    
    // 初始化完成，所有LED闪烁一下
    for (int i = 0; i < 4; i++) {
        GPIOA->BSRR = (1 << 1) | (1 << 2) | (1 << 3) | (1 << 4);
        Delay(100);
        GPIOA->BSRR = (1 << 1) | (1 << 2) | (1 << 3) | (1 << 4);
        GPIOA->BSRR = (1 << 17) | (1 << 18) | (1 << 19) | (1 << 20);
        Delay(100);
    }
    
    // 主循环
    while(1) {
        // 处理按钮
        Button_Process();
        
        // 简单延时
        for(volatile int i = 0; i < 1000; i++);
    }
}

// ============ 辅助函数 ============
void Delay(volatile uint32_t ms) {
    volatile uint32_t i;
    for(i = 0; i < ms * 1000; i++);
}
