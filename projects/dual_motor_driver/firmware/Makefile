# STM32F030F4P6 固件 Makefile
# 双130电机驱动板

# 目标处理器
TARGET = dual_motor_driver

# 工具链 (根据实际安装调整)
PREFIX = arm-none-eabi-
CC = $(PREFIX)gcc
OBJCOPY = $(PREFIX)objcopy
OBJDUMP = $(PREFIX)objdump
SIZE = $(PREFIX)size

# 调试器 (ST-Link)
DEBUGGER = openocd
DEBUGGER_FLAGS = -f interface/stlink.cfg -f target/stm32f0x.cfg

# 源码目录
SRC_DIR = .
BUILD_DIR = build
CMSIS_DIR = /path/to/CMSIS

# 源文件
SOURCES = $(SRC_DIR)/main.c

# 头文件路径
INCLUDE_PATHS = -I$(SRC_DIR) -I$(CMSIS_DIR)/Include -I$(CMSIS_DIR)/Device/ST/STM32F0xx/Include

# 编译选项
CFLAGS = -mcpu=cortex-m0 -mthumb -Wall -fno-strict-aliasing -fdata-sections -ffunction-sections
CFLAGS += -O2 -fno-builtin -specs=nosys.specs
CFLAGS += $(INCLUDE_PATHS)

# 链接选项
LDFLAGS = -mcpu=cortex-m0 -mthumb -specs=nosys.specs
LDFLAGS += -T$(CMSIS_DIR)/Device/ST/STM32F0xx/Source/Templates/gcc/linker/STM32F030F4Px_FLASH.ld
LDFLAGS += -Wl,--gc-sections -Wl,-Map=$(BUILD_DIR)/$(TARGET).map

# 目标文件
OBJECTS = $(SOURCES:$(SRC_DIR)/%.c=$(BUILD_DIR)/%.o)

# ============ 编译目标 ============
.PHONY: all clean flash debug

all: $(BUILD_DIR)/$(TARGET).elf $(BUILD_DIR)/$(TARGET).hex $(BUILD_DIR)/$(TARGET).bin

$(BUILD_DIR):
	mkdir -p $(BUILD_DIR)

$(BUILD_DIR)/%.o: $(SRC_DIR)/%.c | $(BUILD_DIR)
	$(CC) $(CFLAGS) -c $< -o $@

$(BUILD_DIR)/$(TARGET).elf: $(OBJECTS)
	$(CC) $(OBJECTS) $(LDFLAGS) -o $@
	$(SIZE) $@

$(BUILD_DIR)/$(TARGET).hex: $(BUILD_DIR)/$(TARGET).elf
	$(OBJCOPY) -O ihex $< $@

$(BUILD_DIR)/$(TARGET).bin: $(BUILD_DIR)/$(TARGET).elf
	$(OBJCOPY) -O binary $< $@

# ============ 烧录 ============
flash: all
	$(DEBUGGER) $(DEBUGGER_FLAGS) -c "program $(BUILD_DIR)/$(TARGET).elf verify reset exit"

debug:
	$(DEBUGGER) $(DEBUGGER_FLAGS)

# ============ 清理 ============
clean:
	rm -rf $(BUILD_DIR)

# ============ 依赖生成 ============
-include $(OBJECTS:.o=.d)
