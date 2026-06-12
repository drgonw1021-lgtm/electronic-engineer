/**
 * 双130电机驱动板 - STM32F030F4P6 固件
 * 主头文件
 */

#ifndef __MAIN_H
#define __MAIN_H

#include <stdint.h>

// ============ 寄存器定义 (简化版) ============
// 这些定义应该在CMSIS头文件中，但这里提供简化版

// RCC寄存器
#define RCC_BASE         0x40021000
#define RCC             ((RCC_TypeDef *) RCC_BASE)
typedef struct {
    volatile uint32_t CR;
    volatile uint32_t CFGR;
    volatile uint32_t CIR;
    volatile uint32_t APB2RSTR;
    volatile uint32_t APB1RSTR;
    volatile uint32_t AHBENR;
    volatile uint32_t APB2ENR;
    volatile uint32_t APB1ENR;
    volatile uint32_t BDCR;
    volatile uint32_t CSR;
} RCC_TypeDef;

// GPIO寄存器
#define GPIOA_BASE       0x48000000
#define GPIOB_BASE       0x48000400
#define GPIOC_BASE       0x48000800
#define GPIOA            ((GPIO_TypeDef *) GPIOA_BASE)
#define GPIOB            ((GPIO_TypeDef *) GPIOB_BASE)
#define GPIOC            ((GPIO_TypeDef *) GPIOC_BASE)

typedef struct {
    volatile uint32_t MODER;
    volatile uint32_t OTYPER;
    volatile uint32_t OSPEEDR;
    volatile uint32_t PUPDR;
    volatile uint32_t IDR;
    volatile uint32_t ODR;
    volatile uint32_t BSRR;
    volatile uint32_t LCKR;
    volatile uint32_t AFR[2];
    volatile uint32_t BRR;
} GPIO_TypeDef;

// TIM寄存器
#define TIM3_BASE        0x40000400
#define TIM3             ((TIM_TypeDef *) TIM3_BASE)
typedef struct {
    volatile uint32_t CR1;
    volatile uint32_t CR2;
    volatile uint32_t SMCR;
    volatile uint32_t DIER;
    volatile uint32_t SR;
    volatile uint32_t EGR;
    volatile uint32_t CCMR1;
    volatile uint32_t CCMR2;
    volatile uint32_t CCER;
    volatile uint32_t CNT;
    volatile uint32_t PSC;
    volatile uint32_t ARR;
    volatile uint32_t RCR;
    volatile uint32_t CCR1;
    volatile uint32_t CCR2;
    volatile uint32_t CCR3;
    volatile uint32_t CCR4;
    volatile uint32_t BDTR;
    volatile uint32_t DCR;
    volatile uint32_t DMAR;
} TIM_TypeDef;

// FLASH寄存器
#define FLASH_BASE       0x40022000
#define FLASH            ((FLASH_TypeDef *) FLASH_BASE)
typedef struct {
    volatile uint32_t ACR;
    volatile uint32_t KEYR;
    volatile uint32_t OPTKEYR;
    volatile uint32_t SR;
    volatile uint32_t CR;
    volatile uint32_t AR;
    volatile uint32_t RESERVED;
    volatile uint32_t OBR;
    volatile uint32_t WRPR;
} FLASH_TypeDef;

// RCC位定义
#define RCC_CR_HSION     (1 << 0)
#define RCC_CR_HSIRDY    (1 << 1)
#define RCC_CR_PLLON     (1 << 24)
#define RCC_CR_PLLRDY    (1 << 25)

#define RCC_CFGR_SW      (3 << 0)
#define RCC_CFGR_SWS     (3 << 2)
#define RCC_CFGR_SW_HSI  (0 << 0)
#define RCC_CFGR_SW_HSE  (1 << 0)
#define RCC_CFGR_SW_PLL  (2 << 0)
#define RCC_CFGR_SWS_HSI (0 << 2)
#define RCC_CFGR_SWS_HSE (1 << 2)
#define RCC_CFGR_SWS_PLL (2 << 2)
#define RCC_CFGR_PLLSRC  (1 << 16)
#define RCC_CFGR_PLLMUL  (15 << 18)
#define RCC_CFGR_PPRE    (7 << 8)
#define RCC_CFGR_HPRE    (15 << 4)

#define RCC_CFGR_PLLSRC_HSI_DIV2 (0 << 16)
#define RCC_CFGR_PLLMUL12        (11 << 18)
#define RCC_CFGR_PPRE_DIV16      (4 << 8)

#define RCC_AHBENR_GPIOAEN (1 << 17)
#define RCC_AHBENR_GPIOBEN (1 << 18)
#define RCC_AHBENR_GPIOCEN (1 << 19)

#define RCC_APB1ENR_TIM3EN (1 << 1)

// GPIO位定义
#define GPIO_MODER_MODER0  (3 << 0)
#define GPIO_MODER_MODER1  (3 << 2)
#define GPIO_MODER_MODER2  (3 << 4)
#define GPIO_MODER_MODER3  (3 << 6)
#define GPIO_MODER_MODER4  (3 << 8)
#define GPIO_MODER_MODER5  (3 << 10)
#define GPIO_MODER_MODER6  (3 << 12)
#define GPIO_MODER_MODER7  (3 << 14)
#define GPIO_MODER_MODER14 (3 << 28)
#define GPIO_MODER_MODER15 (3 << 30)

#define GPIO_MODER_INPUT   (0 << 0)
#define GPIO_MODER_OUTPUT  (1 << 0)
#define GPIO_MODER_AF      (2 << 0)

#define GPIO_PUPDR_PUPD0   (1 << 0)
#define GPIO_PUPDR_PUPD15  (1 << 30)

#define GPIO_OTYPER_OT0   (1 << 0)

#define GPIO_BSRR_BS0     (1 << 0)
#define GPIO_BSRR_BR0     (1 << 16)

// TIM位定义
#define TIM_CR1_CEN       (1 << 0)
#define TIM_CR1_DIR       (1 << 4)
#define TIM_CR1_ARPE     (1 << 7)

#define TIM_CCMR1_OC1M    (7 << 4)
#define TIM_CCMR1_OC1PE   (1 << 3)
#define TIM_CCMR1_OC2M    (7 << 12)
#define TIM_CCMR1_OC2PE   (1 << 11)

#define TIM_CCMR2_OC3M    (7 << 4)
#define TIM_CCMR2_OC3PE   (1 << 3)
#define TIM_CCMR2_OC4M    (7 << 12)
#define TIM_CCMR2_OC4PE   (1 << 11)

#define TIM_CCER_CC1E     (1 << 0)
#define TIM_CCER_CC2E     (1 << 4)
#define TIM_CCER_CC3E     (1 << 8)
#define TIM_CCER_CC4E     (1 << 12)

// FLASH位定义
#define FLASH_ACR_LATENCY (1 << 0)

// ============ 函数声明 ============
void SystemClock_Config(void);
void GPIO_Init(void);
void PWM_Init(void);
void Motor_Init(void);
void Power_Init(void);
void LED_Init(void);
void LED_Update(void);
void Motor_SetSpeed(uint8_t speed);
void Motor_Stop(void);
void Power_On(void);
void Power_Off(void);
void Button_Process(void);
void Delay(volatile uint32_t ms);

#endif /* __MAIN_H */
