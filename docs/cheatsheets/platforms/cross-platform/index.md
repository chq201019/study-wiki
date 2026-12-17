---
title: "跨平台/移植/工具链/错误码 硬件速查表（R01）"
sidebar_label: "跨平台/移植/工具链/错误码"
---

# 跨平台/移植/工具链/错误码 硬件速查表（R01）

> 本组共 380 张速查表，覆盖 7 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| cross-api（跨平台 API 对照） | 70 | 引脚映射 9、外设/寄存器 10、模块接线 8、工具链命令 9、错误码 10、API 对照 13、移植/验证 11 |
| cross-peripheral（跨平台外设/寄存器对照） | 55 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 8、API 对照 10、移植/验证 9 |
| cross-pin（跨平台引脚复用与电气） | 50 | 引脚映射 7、外设/寄存器 7、模块接线 6、工具链命令 6、错误码 7、API 对照 9、移植/验证 8 |
| cross-toolchain（跨平台工具链命令） | 47 | 引脚映射 6、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 7、API 对照 9、移植/验证 7 |
| cross-error（跨平台错误码对照） | 56 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 9、API 对照 10、移植/验证 9 |
| cross-wiring（跨平台模块接线） | 42 | 引脚映射 6、外设/寄存器 6、模块接线 5、工具链命令 5、错误码 6、API 对照 8、移植/验证 6 |
| cross-porting（跨平台移植指南+验证清单） | 60 | 引脚映射 8、外设/寄存器 9、模块接线 6、工具链命令 7、错误码 9、API 对照 11、移植/验证 10 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-cross-api-api-001.md](./r01-cross-api-api-001.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：固件升级/回滚接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-001） |
| [r01-cross-api-api-002.md](./r01-cross-api-api-002.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-002） |
| [r01-cross-api-api-003.md](./r01-cross-api-api-003.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：CRC/校验计算（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-003） |
| [r01-cross-api-api-004.md](./r01-cross-api-api-004.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：Flash/NVS 存储（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-004） |
| [r01-cross-api-api-005.md](./r01-cross-api-api-005.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：固件升级/回滚接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-005） |
| [r01-cross-api-api-006.md](./r01-cross-api-api-006.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：NVS/键值存储（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-006） |
| [r01-cross-api-api-007.md](./r01-cross-api-api-007.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：看门狗配置/喂狗（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-007） |
| [r01-cross-api-api-008.md](./r01-cross-api-api-008.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：定时/日历 RTC（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-008） |
| [r01-cross-api-api-009.md](./r01-cross-api-api-009.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：随机数/加密哈希（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-009） |
| [r01-cross-api-api-010.md](./r01-cross-api-api-010.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：看门狗配置/喂狗（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-010） |
| [r01-cross-api-api-011.md](./r01-cross-api-api-011.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：USB 设备初始化/收发（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-011） |
| [r01-cross-api-api-012.md](./r01-cross-api-api-012.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：看门狗配置/喂狗（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-012） |
| [r01-cross-api-api-013.md](./r01-cross-api-api-013.md) | API 对照 | 跨平台 API 对照 | 跨平台 API 对照 API 对照速查表：RTC 时间设置/读取（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-013） |
| [r01-cross-api-error-001.md](./r01-cross-api-error-001.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：外设驱动探测失败（Linux/RTOS 跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-001） |
| [r01-cross-api-error-002.md](./r01-cross-api-error-002.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：时钟配置错误导致频率不对（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-002） |
| [r01-cross-api-error-003.md](./r01-cross-api-error-003.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：启动/复位循环（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-003） |
| [r01-cross-api-error-004.md](./r01-cross-api-error-004.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：I2C 地址冲突/设备不响应（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-004） |
| [r01-cross-api-error-005.md](./r01-cross-api-error-005.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：栈溢出/RTOS 任务栈不足（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-005） |
| [r01-cross-api-error-006.md](./r01-cross-api-error-006.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：程序不运行/反复复位（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-006） |
| [r01-cross-api-error-007.md](./r01-cross-api-error-007.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：中断风暴/CPU 占用 100%（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-007） |
| [r01-cross-api-error-008.md](./r01-cross-api-error-008.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：外设 DMA/中断/DMA 传输失败（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-008） |
| [r01-cross-api-error-009.md](./r01-cross-api-error-009.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：传感器读数异常/噪声大（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-009） |
| [r01-cross-api-error-010.md](./r01-cross-api-error-010.md) | 错误码 | 跨平台 API 对照 | 跨平台 API 对照 错误码速查表：OTA/DFU 升级失败/变砖（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-010） |
| [r01-cross-api-periph-001.md](./r01-cross-api-periph-001.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：时钟源 / 晶振 / RC（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-001） |
| [r01-cross-api-periph-002.md](./r01-cross-api-periph-002.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：DAC / 模拟输出（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-002） |
| [r01-cross-api-periph-003.md](./r01-cross-api-periph-003.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：显示 / 摄像头接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-003） |
| [r01-cross-api-periph-004.md](./r01-cross-api-periph-004.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：内存架构 / DMA 可达性（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-004） |
| [r01-cross-api-periph-005.md](./r01-cross-api-periph-005.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：电源域 / 上电时序（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-005） |
| [r01-cross-api-periph-006.md](./r01-cross-api-periph-006.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：引脚电气 / 上下拉 / 开漏（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-006） |
| [r01-cross-api-periph-007.md](./r01-cross-api-periph-007.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：跨平台 GPIO 寄存器/API 对照（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-007） |
| [r01-cross-api-periph-008.md](./r01-cross-api-periph-008.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：看门狗 / 复位源（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-008） |
| [r01-cross-api-periph-009.md](./r01-cross-api-periph-009.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：时钟树 / PLL / 分频（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-009） |
| [r01-cross-api-periph-010.md](./r01-cross-api-periph-010.md) | 外设/寄存器 | 跨平台 API 对照 | 跨平台 API 对照 外设/寄存器速查表：低功耗定时 / RTC 唤醒（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-010） |
| [r01-cross-api-pinout-001.md](./r01-cross-api-pinout-001.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-001） |
| [r01-cross-api-pinout-002.md](./r01-cross-api-pinout-002.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：电平转换方案选择（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-002） |
| [r01-cross-api-pinout-003.md](./r01-cross-api-pinout-003.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-003） |
| [r01-cross-api-pinout-004.md](./r01-cross-api-pinout-004.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：串口/总线默认引脚（跨平台 API 对照）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-004） |
| [r01-cross-api-pinout-005.md](./r01-cross-api-pinout-005.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：AVR RESET 复用 / RSTDISBL（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-005） |
| [r01-cross-api-pinout-006.md](./r01-cross-api-pinout-006.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：RP2040/RP2350 BOOTSEL（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-006） |
| [r01-cross-api-pinout-007.md](./r01-cross-api-pinout-007.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：STM32 BOOT0（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-007） |
| [r01-cross-api-pinout-008.md](./r01-cross-api-pinout-008.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：I2C 上拉电压选择（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-008） |
| [r01-cross-api-pinout-009.md](./r01-cross-api-pinout-009.md) | 引脚映射 | 跨平台 API 对照 | 跨平台 API 对照 引脚映射速查表：RS485/CAN 终端与共地（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-009） |
| [r01-cross-api-porting-001.md](./r01-cross-api-porting-001.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-001） |
| [r01-cross-api-porting-002.md](./r01-cross-api-porting-002.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-002） |
| [r01-cross-api-porting-003.md](./r01-cross-api-porting-003.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-003） |
| [r01-cross-api-porting-004.md](./r01-cross-api-porting-004.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-004） |
| [r01-cross-api-porting-005.md](./r01-cross-api-porting-005.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 nRF52 迁到 STM32F4：ADC/PWM 模拟外设（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-005） |
| [r01-cross-api-porting-006.md](./r01-cross-api-porting-006.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 STM32F4 迁到 nRF52：DMA 与缓冲（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-006） |
| [r01-cross-api-porting-007.md](./r01-cross-api-porting-007.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 ATmega328P 迁到 STC8：低功耗与唤醒（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-007） |
| [r01-cross-api-porting-008.md](./r01-cross-api-porting-008.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-008） |
| [r01-cross-api-porting-009.md](./r01-cross-api-porting-009.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 ATmega328P 迁到 RP2040：工具链与烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-009） |
| [r01-cross-api-porting-010.md](./r01-cross-api-porting-010.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：调试/日志与错误码（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-010） |
| [r01-cross-api-porting-011.md](./r01-cross-api-porting-011.md) | 移植/验证 | 跨平台 API 对照 | 跨平台 API 对照 移植/验证速查表：从 STM32L0 迁到 MSP430G2 LaunchPad：回归验证清单（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-011） |
| [r01-cross-api-toolchain-001.md](./r01-cross-api-toolchain-001.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：RP2040/RP2350 UF2（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-001） |
| [r01-cross-api-toolchain-002.md](./r01-cross-api-toolchain-002.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：8051 编译下载（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-002） |
| [r01-cross-api-toolchain-003.md](./r01-cross-api-toolchain-003.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：CI 构建产物（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-003） |
| [r01-cross-api-toolchain-004.md](./r01-cross-api-toolchain-004.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：Linux 部署（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-004） |
| [r01-cross-api-toolchain-005.md](./r01-cross-api-toolchain-005.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-005） |
| [r01-cross-api-toolchain-006.md](./r01-cross-api-toolchain-006.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：RP2040/RP2350 构建/烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-006） |
| [r01-cross-api-toolchain-007.md](./r01-cross-api-toolchain-007.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-007） |
| [r01-cross-api-toolchain-008.md](./r01-cross-api-toolchain-008.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：日志系统（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-008） |
| [r01-cross-api-toolchain-009.md](./r01-cross-api-toolchain-009.md) | 工具链命令 | 跨平台 API 对照 | 跨平台 API 对照 工具链命令速查表：8051 编译下载（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-009） |
| [r01-cross-api-wiring-001.md](./r01-cross-api-wiring-001.md) | 模块接线 | 跨平台 API 对照 | 跨平台 API 对照 模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-001） |
| [r01-cross-api-wiring-002.md](./r01-cross-api-wiring-002.md) | 模块接线 | 跨平台 API 对照 | 跨平台 API 对照 模块接线速查表：GPS/GNSS（跨平台 UART）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-002） |
| [r01-cross-api-wiring-003.md](./r01-cross-api-wiring-003.md) | 模块接线 | 跨平台 API 对照 | 跨平台 API 对照 模块接线速查表：H桥电机/电磁阀驱动（MOSFET 模块）（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-003） |
| [r01-cross-api-wiring-004.md](./r01-cross-api-wiring-004.md) | 模块接线 | 跨平台 API 对照 | 跨平台 API 对照 模块接线速查表：NFC RC522 模块（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-004） |
| [r01-cross-api-wiring-005.md](./r01-cross-api-wiring-005.md) | 模块接线 | 跨平台 API 对照 | 跨平台 API 对照 模块接线速查表：SX1262/LLCC68 LoRa SPI（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-005） |
| [r01-cross-api-wiring-006.md](./r01-cross-api-wiring-006.md) | 模块接线 | 跨平台 API 对照 | 跨平台 API 对照 模块接线速查表：VL53L0X 激光测距（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-006） |
| [r01-cross-api-wiring-007.md](./r01-cross-api-wiring-007.md) | 模块接线 | 跨平台 API 对照 | 跨平台 API 对照 模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-007） |
| [r01-cross-api-wiring-008.md](./r01-cross-api-wiring-008.md) | 模块接线 | 跨平台 API 对照 | 跨平台 API 对照 模块接线速查表：RS485/CAN 总线（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 · R01-008） |
| [r01-cross-error-api-001.md](./r01-cross-error-api-001.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：PWM 电机/舵机控制（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-001） |
| [r01-cross-error-api-002.md](./r01-cross-error-api-002.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：中断安全队列/缓冲区（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-002） |
| [r01-cross-error-api-003.md](./r01-cross-error-api-003.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：GPIO 延时/微秒级时序（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-003） |
| [r01-cross-error-api-004.md](./r01-cross-error-api-004.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：定时/日历 RTC（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-004） |
| [r01-cross-error-api-005.md](./r01-cross-error-api-005.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：PWM 电机/舵机控制（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-005） |
| [r01-cross-error-api-006.md](./r01-cross-error-api-006.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：ADC 采样（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-006） |
| [r01-cross-error-api-007.md](./r01-cross-error-api-007.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：RTC 时间设置/读取（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-007） |
| [r01-cross-error-api-008.md](./r01-cross-error-api-008.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：固件升级 OTA/DFU（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-008） |
| [r01-cross-error-api-009.md](./r01-cross-error-api-009.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：CAN 帧发送/接收（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-009） |
| [r01-cross-error-api-010.md](./r01-cross-error-api-010.md) | API 对照 | 跨平台错误码对照 | 跨平台错误码对照 API 对照速查表：时钟/系统频率查询（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-010） |
| [r01-cross-error-error-001.md](./r01-cross-error-error-001.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：栈溢出/RTOS 任务栈不足（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-001） |
| [r01-cross-error-error-002.md](./r01-cross-error-error-002.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：中断风暴/CPU 占用 100%（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-002） |
| [r01-cross-error-error-003.md](./r01-cross-error-error-003.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：ADC 读数异常（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-003） |
| [r01-cross-error-error-004.md](./r01-cross-error-error-004.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：跨平台移植后外设不工作（高频根因）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-004） |
| [r01-cross-error-error-005.md](./r01-cross-error-error-005.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：外设 DMA/中断/DMA 传输失败（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-005） |
| [r01-cross-error-error-006.md](./r01-cross-error-error-006.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：HardFault/崩溃/跑飞（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-006） |
| [r01-cross-error-error-007.md](./r01-cross-error-error-007.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：PWM 无输出/频率错误（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-007） |
| [r01-cross-error-error-008.md](./r01-cross-error-error-008.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：无线认证/射频/天线问题（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-008） |
| [r01-cross-error-error-009.md](./r01-cross-error-error-009.md) | 错误码 | 跨平台错误码对照 | 跨平台错误码对照 错误码速查表：编译/链接错误（跨平台共性）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-009） |
| [r01-cross-error-periph-001.md](./r01-cross-error-periph-001.md) | 外设/寄存器 | 跨平台错误码对照 | 跨平台错误码对照 外设/寄存器速查表：调试 / Trace 接口（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-001） |
| [r01-cross-error-periph-002.md](./r01-cross-error-periph-002.md) | 外设/寄存器 | 跨平台错误码对照 | 跨平台错误码对照 外设/寄存器速查表：跨平台 I2C 配置（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-002） |
| [r01-cross-error-periph-003.md](./r01-cross-error-periph-003.md) | 外设/寄存器 | 跨平台错误码对照 | 跨平台错误码对照 外设/寄存器速查表：Boot 配置 / Strapping 引脚（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-003） |
| [r01-cross-error-periph-004.md](./r01-cross-error-periph-004.md) | 外设/寄存器 | 跨平台错误码对照 | 跨平台错误码对照 外设/寄存器速查表：跨平台工具链命令（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-004） |
| [r01-cross-error-periph-005.md](./r01-cross-error-periph-005.md) | 外设/寄存器 | 跨平台错误码对照 | 跨平台错误码对照 外设/寄存器速查表：硬件加密 / 随机数（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-005） |
| [r01-cross-error-periph-006.md](./r01-cross-error-periph-006.md) | 外设/寄存器 | 跨平台错误码对照 | 跨平台错误码对照 外设/寄存器速查表：电源域 / 上电时序（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-006） |
| [r01-cross-error-periph-007.md](./r01-cross-error-periph-007.md) | 外设/寄存器 | 跨平台错误码对照 | 跨平台错误码对照 外设/寄存器速查表：调试 / Trace 接口（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-007） |
| [r01-cross-error-periph-008.md](./r01-cross-error-periph-008.md) | 外设/寄存器 | 跨平台错误码对照 | 跨平台错误码对照 外设/寄存器速查表：调试 / Trace 接口（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-008） |
| [r01-cross-error-pinout-001.md](./r01-cross-error-pinout-001.md) | 引脚映射 | 跨平台错误码对照 | 跨平台错误码对照 引脚映射速查表：电平转换方案选择（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-001） |
| [r01-cross-error-pinout-002.md](./r01-cross-error-pinout-002.md) | 引脚映射 | 跨平台错误码对照 | 跨平台错误码对照 引脚映射速查表：BeagleBone ADC 1.8V 上限（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-002） |
| [r01-cross-error-pinout-003.md](./r01-cross-error-pinout-003.md) | 引脚映射 | 跨平台错误码对照 | 跨平台错误码对照 引脚映射速查表：Linux SBC 3.3V 与 5V 容忍（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-003） |
| [r01-cross-error-pinout-004.md](./r01-cross-error-pinout-004.md) | 引脚映射 | 跨平台错误码对照 | 跨平台错误码对照 引脚映射速查表：PWM/定时器资源（跨平台错误码对照）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-004） |
| [r01-cross-error-pinout-005.md](./r01-cross-error-pinout-005.md) | 引脚映射 | 跨平台错误码对照 | 跨平台错误码对照 引脚映射速查表：USB 5V 供电与 D+/D-（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-005） |
| [r01-cross-error-pinout-006.md](./r01-cross-error-pinout-006.md) | 引脚映射 | 跨平台错误码对照 | 跨平台错误码对照 引脚映射速查表：串口/总线默认引脚（跨平台错误码对照）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-006） |
| [r01-cross-error-pinout-007.md](./r01-cross-error-pinout-007.md) | 引脚映射 | 跨平台错误码对照 | 跨平台错误码对照 引脚映射速查表：STM32 FT 引脚（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-007） |
| [r01-cross-error-porting-001.md](./r01-cross-error-porting-001.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-001） |
| [r01-cross-error-porting-002.md](./r01-cross-error-porting-002.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-002） |
| [r01-cross-error-porting-003.md](./r01-cross-error-porting-003.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-003） |
| [r01-cross-error-porting-004.md](./r01-cross-error-porting-004.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-004） |
| [r01-cross-error-porting-005.md](./r01-cross-error-porting-005.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 nRF52 迁到 STM32F4：ADC/PWM 模拟外设（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-005） |
| [r01-cross-error-porting-006.md](./r01-cross-error-porting-006.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 STM32F4 迁到 nRF52：DMA 与缓冲（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-006） |
| [r01-cross-error-porting-007.md](./r01-cross-error-porting-007.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 ATmega328P 迁到 STC8：低功耗与唤醒（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-007） |
| [r01-cross-error-porting-008.md](./r01-cross-error-porting-008.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-008） |
| [r01-cross-error-porting-009.md](./r01-cross-error-porting-009.md) | 移植/验证 | 跨平台错误码对照 | 跨平台错误码对照 移植/验证速查表：从 ATmega328P 迁到 RP2040：工具链与烧录（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-009） |
| [r01-cross-error-toolchain-001.md](./r01-cross-error-toolchain-001.md) | 工具链命令 | 跨平台错误码对照 | 跨平台错误码对照 工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-001） |
| [r01-cross-error-toolchain-002.md](./r01-cross-error-toolchain-002.md) | 工具链命令 | 跨平台错误码对照 | 跨平台错误码对照 工具链命令速查表：调试接口（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-002） |
| [r01-cross-error-toolchain-003.md](./r01-cross-error-toolchain-003.md) | 工具链命令 | 跨平台错误码对照 | 跨平台错误码对照 工具链命令速查表：功耗测量（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-003） |
| [r01-cross-error-toolchain-004.md](./r01-cross-error-toolchain-004.md) | 工具链命令 | 跨平台错误码对照 | 跨平台错误码对照 工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-004） |
| [r01-cross-error-toolchain-005.md](./r01-cross-error-toolchain-005.md) | 工具链命令 | 跨平台错误码对照 | 跨平台错误码对照 工具链命令速查表：反汇编/尺寸（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-005） |
| [r01-cross-error-toolchain-006.md](./r01-cross-error-toolchain-006.md) | 工具链命令 | 跨平台错误码对照 | 跨平台错误码对照 工具链命令速查表：烧录前检查（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-006） |
| [r01-cross-error-toolchain-007.md](./r01-cross-error-toolchain-007.md) | 工具链命令 | 跨平台错误码对照 | 跨平台错误码对照 工具链命令速查表：云台/OTA 发布（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-007） |
| [r01-cross-error-wiring-001.md](./r01-cross-error-wiring-001.md) | 模块接线 | 跨平台错误码对照 | 跨平台错误码对照 模块接线速查表：舵机/电机驱动（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-001） |
| [r01-cross-error-wiring-002.md](./r01-cross-error-wiring-002.md) | 模块接线 | 跨平台错误码对照 | 跨平台错误码对照 模块接线速查表：GPS/GNSS（跨平台 UART）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-002） |
| [r01-cross-error-wiring-003.md](./r01-cross-error-wiring-003.md) | 模块接线 | 跨平台错误码对照 | 跨平台错误码对照 模块接线速查表：DHT22/SHT30/BME680 环境传感器（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-003） |
| [r01-cross-error-wiring-004.md](./r01-cross-error-wiring-004.md) | 模块接线 | 跨平台错误码对照 | 跨平台错误码对照 模块接线速查表：Wi-Fi/蓝牙模块（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-004） |
| [r01-cross-error-wiring-005.md](./r01-cross-error-wiring-005.md) | 模块接线 | 跨平台错误码对照 | 跨平台错误码对照 模块接线速查表：FRAM/EEPROM/Flash 存储（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-005） |
| [r01-cross-error-wiring-006.md](./r01-cross-error-wiring-006.md) | 模块接线 | 跨平台错误码对照 | 跨平台错误码对照 模块接线速查表：电流/电压/ADC 模块（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC · R01-006） |
| [r01-cross-peripheral-api-001.md](./r01-cross-peripheral-api-001.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-001） |
| [r01-cross-peripheral-api-002.md](./r01-cross-peripheral-api-002.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：看门狗/复位原因查询（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-002） |
| [r01-cross-peripheral-api-003.md](./r01-cross-peripheral-api-003.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：固件升级/回滚接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-003） |
| [r01-cross-peripheral-api-004.md](./r01-cross-peripheral-api-004.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：USB 设备初始化/收发（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-004） |
| [r01-cross-peripheral-api-005.md](./r01-cross-peripheral-api-005.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：SPI 收发（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-005） |
| [r01-cross-peripheral-api-006.md](./r01-cross-peripheral-api-006.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：固件升级/回滚接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-006） |
| [r01-cross-peripheral-api-007.md](./r01-cross-peripheral-api-007.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：OLED/TFT 显示驱动（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-007） |
| [r01-cross-peripheral-api-008.md](./r01-cross-peripheral-api-008.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：低功耗/睡眠（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-008） |
| [r01-cross-peripheral-api-009.md](./r01-cross-peripheral-api-009.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：文件系统/存储卡（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-009） |
| [r01-cross-peripheral-api-010.md](./r01-cross-peripheral-api-010.md) | API 对照 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 API 对照速查表：随机数/加密哈希（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-010） |
| [r01-cross-peripheral-error-001.md](./r01-cross-peripheral-error-001.md) | 错误码 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 错误码速查表：PWM 无输出/频率错误（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-001） |
| [r01-cross-peripheral-error-002.md](./r01-cross-peripheral-error-002.md) | 错误码 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 错误码速查表：堆/内存分配失败（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-002） |
| [r01-cross-peripheral-error-003.md](./r01-cross-peripheral-error-003.md) | 错误码 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 错误码速查表：引脚复用/功能选择错误（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-003） |
| [r01-cross-peripheral-error-004.md](./r01-cross-peripheral-error-004.md) | 错误码 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 错误码速查表：I2C 地址冲突/设备不响应（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-004） |
| [r01-cross-peripheral-error-005.md](./r01-cross-peripheral-error-005.md) | 错误码 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 错误码速查表：代码优化/时序问题导致外设异常（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-005） |
| [r01-cross-peripheral-error-006.md](./r01-cross-peripheral-error-006.md) | 错误码 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 错误码速查表：引脚复用/功能选择错误（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-006） |
| [r01-cross-peripheral-error-007.md](./r01-cross-peripheral-error-007.md) | 错误码 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 错误码速查表：编译/链接错误（跨平台共性）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-007） |
| [r01-cross-peripheral-error-008.md](./r01-cross-peripheral-error-008.md) | 错误码 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 错误码速查表：HardFault/崩溃/跑飞（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-008） |
| [r01-cross-peripheral-periph-001.md](./r01-cross-peripheral-periph-001.md) | 外设/寄存器 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 外设/寄存器速查表：硬件加密 / 随机数（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-001） |
| [r01-cross-peripheral-periph-002.md](./r01-cross-peripheral-periph-002.md) | 外设/寄存器 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 外设/寄存器速查表：电源域 / 上电时序（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-002） |
| [r01-cross-peripheral-periph-003.md](./r01-cross-peripheral-periph-003.md) | 外设/寄存器 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 外设/寄存器速查表：跨平台 I2C 配置（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-003） |
| [r01-cross-peripheral-periph-004.md](./r01-cross-peripheral-periph-004.md) | 外设/寄存器 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 外设/寄存器速查表：显示 / 摄像头接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-004） |
| [r01-cross-peripheral-periph-005.md](./r01-cross-peripheral-periph-005.md) | 外设/寄存器 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 外设/寄存器速查表：内存架构 / DMA 可达性（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-005） |
| [r01-cross-peripheral-periph-006.md](./r01-cross-peripheral-periph-006.md) | 外设/寄存器 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 外设/寄存器速查表：跨平台电气/模块接线（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-006） |
| [r01-cross-peripheral-periph-007.md](./r01-cross-peripheral-periph-007.md) | 外设/寄存器 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 外设/寄存器速查表：USB 控制器（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-007） |
| [r01-cross-peripheral-periph-008.md](./r01-cross-peripheral-periph-008.md) | 外设/寄存器 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 外设/寄存器速查表：中断控制器 / 优先级（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-008） |
| [r01-cross-peripheral-pinout-001.md](./r01-cross-peripheral-pinout-001.md) | 引脚映射 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 引脚映射速查表：RP2040/RP2350 BOOTSEL（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-001） |
| [r01-cross-peripheral-pinout-002.md](./r01-cross-peripheral-pinout-002.md) | 引脚映射 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 引脚映射速查表：GPIO 驱动能力与感性负载（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-002） |
| [r01-cross-peripheral-pinout-003.md](./r01-cross-peripheral-pinout-003.md) | 引脚映射 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 引脚映射速查表：模拟输入范围汇总（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-003） |
| [r01-cross-peripheral-pinout-004.md](./r01-cross-peripheral-pinout-004.md) | 引脚映射 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-004） |
| [r01-cross-peripheral-pinout-005.md](./r01-cross-peripheral-pinout-005.md) | 引脚映射 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 引脚映射速查表：AVR RESET 复用 / RSTDISBL（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-005） |
| [r01-cross-peripheral-pinout-006.md](./r01-cross-peripheral-pinout-006.md) | 引脚映射 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-006） |
| [r01-cross-peripheral-pinout-007.md](./r01-cross-peripheral-pinout-007.md) | 引脚映射 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 引脚映射速查表：AVR RESET / SPIEN（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-007） |
| [r01-cross-peripheral-porting-001.md](./r01-cross-peripheral-porting-001.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-001） |
| [r01-cross-peripheral-porting-002.md](./r01-cross-peripheral-porting-002.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-002） |
| [r01-cross-peripheral-porting-003.md](./r01-cross-peripheral-porting-003.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-003） |
| [r01-cross-peripheral-porting-004.md](./r01-cross-peripheral-porting-004.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-004） |
| [r01-cross-peripheral-porting-005.md](./r01-cross-peripheral-porting-005.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 nRF52 迁到 STM32F4：ADC/PWM 模拟外设（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-005） |
| [r01-cross-peripheral-porting-006.md](./r01-cross-peripheral-porting-006.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 STM32F4 迁到 nRF52：DMA 与缓冲（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-006） |
| [r01-cross-peripheral-porting-007.md](./r01-cross-peripheral-porting-007.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 ATmega328P 迁到 STC8：低功耗与唤醒（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-007） |
| [r01-cross-peripheral-porting-008.md](./r01-cross-peripheral-porting-008.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-008） |
| [r01-cross-peripheral-porting-009.md](./r01-cross-peripheral-porting-009.md) | 移植/验证 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 移植/验证速查表：从 ATmega328P 迁到 RP2040：工具链与烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-009） |
| [r01-cross-peripheral-toolchain-001.md](./r01-cross-peripheral-toolchain-001.md) | 工具链命令 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 工具链命令速查表：擦除恢复（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-001） |
| [r01-cross-peripheral-toolchain-002.md](./r01-cross-peripheral-toolchain-002.md) | 工具链命令 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 工具链命令速查表：通用 GDB/调试（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-002） |
| [r01-cross-peripheral-toolchain-003.md](./r01-cross-peripheral-toolchain-003.md) | 工具链命令 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 工具链命令速查表：固件格式（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-003） |
| [r01-cross-peripheral-toolchain-004.md](./r01-cross-peripheral-toolchain-004.md) | 工具链命令 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 工具链命令速查表：STM32 构建/烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-004） |
| [r01-cross-peripheral-toolchain-005.md](./r01-cross-peripheral-toolchain-005.md) | 工具链命令 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 工具链命令速查表：CAN/RS485 调试（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-005） |
| [r01-cross-peripheral-toolchain-006.md](./r01-cross-peripheral-toolchain-006.md) | 工具链命令 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 工具链命令速查表：串口监控（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-006） |
| [r01-cross-peripheral-toolchain-007.md](./r01-cross-peripheral-toolchain-007.md) | 工具链命令 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 工具链命令速查表：版本固定/CI（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-007） |
| [r01-cross-peripheral-wiring-001.md](./r01-cross-peripheral-wiring-001.md) | 模块接线 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 模块接线速查表：DHT22/DS18B20/模拟传感器（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-001） |
| [r01-cross-peripheral-wiring-002.md](./r01-cross-peripheral-wiring-002.md) | 模块接线 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 模块接线速查表：隔离模块（光耦/数字隔离器/隔离 DC-DC）（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-002） |
| [r01-cross-peripheral-wiring-003.md](./r01-cross-peripheral-wiring-003.md) | 模块接线 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 模块接线速查表：蜂鸣器/喇叭/功放（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-003） |
| [r01-cross-peripheral-wiring-004.md](./r01-cross-peripheral-wiring-004.md) | 模块接线 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 模块接线速查表：触摸屏/矩阵键盘（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-004） |
| [r01-cross-peripheral-wiring-005.md](./r01-cross-peripheral-wiring-005.md) | 模块接线 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 模块接线速查表：SPI TFT（ST7789/ILI9341）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-005） |
| [r01-cross-peripheral-wiring-006.md](./r01-cross-peripheral-wiring-006.md) | 模块接线 | 跨平台外设/寄存器对照 | 跨平台外设/寄存器对照 模块接线速查表：HC-05/HC-06 蓝牙串口模块（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 · R01-006） |
| [r01-cross-pin-api-001.md](./r01-cross-pin-api-001.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：ADC 采样（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-001） |
| [r01-cross-pin-api-002.md](./r01-cross-pin-api-002.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：CAN 帧发送/接收（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-002） |
| [r01-cross-pin-api-003.md](./r01-cross-pin-api-003.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：USB 设备初始化/收发（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-003） |
| [r01-cross-pin-api-004.md](./r01-cross-pin-api-004.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：I2C 读写（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-004） |
| [r01-cross-pin-api-005.md](./r01-cross-pin-api-005.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：GPIO 中断（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-005） |
| [r01-cross-pin-api-006.md](./r01-cross-pin-api-006.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：ADC 采样（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-006） |
| [r01-cross-pin-api-007.md](./r01-cross-pin-api-007.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：GPIO 延时/微秒级时序（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-007） |
| [r01-cross-pin-api-008.md](./r01-cross-pin-api-008.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：看门狗（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-008） |
| [r01-cross-pin-api-009.md](./r01-cross-pin-api-009.md) | API 对照 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 API 对照速查表：Flash/NVS 存储（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-009） |
| [r01-cross-pin-error-001.md](./r01-cross-pin-error-001.md) | 错误码 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 错误码速查表：编译/链接错误（跨平台共性）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-001） |
| [r01-cross-pin-error-002.md](./r01-cross-pin-error-002.md) | 错误码 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 错误码速查表：ADC 读数异常（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-002） |
| [r01-cross-pin-error-003.md](./r01-cross-pin-error-003.md) | 错误码 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 错误码速查表：传感器读数异常/噪声大（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-003） |
| [r01-cross-pin-error-004.md](./r01-cross-pin-error-004.md) | 错误码 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 错误码速查表：PWM 无输出/频率错误（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-004） |
| [r01-cross-pin-error-005.md](./r01-cross-pin-error-005.md) | 错误码 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 错误码速查表：引脚复用/功能选择错误（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-005） |
| [r01-cross-pin-error-006.md](./r01-cross-pin-error-006.md) | 错误码 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 错误码速查表：烧录后程序校验失败/无法启动（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-006） |
| [r01-cross-pin-error-007.md](./r01-cross-pin-error-007.md) | 错误码 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 错误码速查表：I2C 地址冲突/设备不响应（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-007） |
| [r01-cross-pin-periph-001.md](./r01-cross-pin-periph-001.md) | 外设/寄存器 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 外设/寄存器速查表：跨平台 GPIO 寄存器/API 对照（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-001） |
| [r01-cross-pin-periph-002.md](./r01-cross-pin-periph-002.md) | 外设/寄存器 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 外设/寄存器速查表：CAN / CAN-FD 控制器（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-002） |
| [r01-cross-pin-periph-003.md](./r01-cross-pin-periph-003.md) | 外设/寄存器 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 外设/寄存器速查表：CAN / CAN-FD 控制器（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-003） |
| [r01-cross-pin-periph-004.md](./r01-cross-pin-periph-004.md) | 外设/寄存器 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 外设/寄存器速查表：音频 / I2S / PDM（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-004） |
| [r01-cross-pin-periph-005.md](./r01-cross-pin-periph-005.md) | 外设/寄存器 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 外设/寄存器速查表：Boot 配置 / Strapping 引脚（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-005） |
| [r01-cross-pin-periph-006.md](./r01-cross-pin-periph-006.md) | 外设/寄存器 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 外设/寄存器速查表：音频 / I2S / PDM（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-006） |
| [r01-cross-pin-periph-007.md](./r01-cross-pin-periph-007.md) | 外设/寄存器 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 外设/寄存器速查表：跨平台 DMA（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-007） |
| [r01-cross-pin-pinout-001.md](./r01-cross-pin-pinout-001.md) | 引脚映射 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 引脚映射速查表：串口/总线默认引脚（跨平台引脚复用与电气）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-001） |
| [r01-cross-pin-pinout-002.md](./r01-cross-pin-pinout-002.md) | 引脚映射 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 引脚映射速查表：USB D+/D-（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-002） |
| [r01-cross-pin-pinout-003.md](./r01-cross-pin-pinout-003.md) | 引脚映射 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 引脚映射速查表：电气与驱动能力（跨平台引脚复用与电气）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-003） |
| [r01-cross-pin-pinout-004.md](./r01-cross-pin-pinout-004.md) | 引脚映射 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 引脚映射速查表：全志 H3/H6/D1 引脚复用（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-004） |
| [r01-cross-pin-pinout-005.md](./r01-cross-pin-pinout-005.md) | 引脚映射 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 引脚映射速查表：引脚占用与扩展 IO 方案（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-005） |
| [r01-cross-pin-pinout-006.md](./r01-cross-pin-pinout-006.md) | 引脚映射 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 引脚映射速查表：模拟输入范围汇总（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-006） |
| [r01-cross-pin-pinout-007.md](./r01-cross-pin-pinout-007.md) | 引脚映射 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 引脚映射速查表：Linux SBC GPIO 编号（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-007） |
| [r01-cross-pin-porting-001.md](./r01-cross-pin-porting-001.md) | 移植/验证 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-001） |
| [r01-cross-pin-porting-002.md](./r01-cross-pin-porting-002.md) | 移植/验证 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-002） |
| [r01-cross-pin-porting-003.md](./r01-cross-pin-porting-003.md) | 移植/验证 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-003） |
| [r01-cross-pin-porting-004.md](./r01-cross-pin-porting-004.md) | 移植/验证 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-004） |
| [r01-cross-pin-porting-005.md](./r01-cross-pin-porting-005.md) | 移植/验证 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 移植/验证速查表：从 nRF52 迁到 STM32F4：ADC/PWM 模拟外设（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-005） |
| [r01-cross-pin-porting-006.md](./r01-cross-pin-porting-006.md) | 移植/验证 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 移植/验证速查表：从 STM32F4 迁到 nRF52：DMA 与缓冲（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-006） |
| [r01-cross-pin-porting-007.md](./r01-cross-pin-porting-007.md) | 移植/验证 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 移植/验证速查表：从 ATmega328P 迁到 STC8：低功耗与唤醒（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-007） |
| [r01-cross-pin-porting-008.md](./r01-cross-pin-porting-008.md) | 移植/验证 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-008） |
| [r01-cross-pin-toolchain-001.md](./r01-cross-pin-toolchain-001.md) | 工具链命令 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 工具链命令速查表：RP2040/RP2350 UF2（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-001） |
| [r01-cross-pin-toolchain-002.md](./r01-cross-pin-toolchain-002.md) | 工具链命令 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 工具链命令速查表：STM32 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-002） |
| [r01-cross-pin-toolchain-003.md](./r01-cross-pin-toolchain-003.md) | 工具链命令 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 工具链命令速查表：通用反汇编/尺寸（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-003） |
| [r01-cross-pin-toolchain-004.md](./r01-cross-pin-toolchain-004.md) | 工具链命令 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 工具链命令速查表：MSP430 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-004） |
| [r01-cross-pin-toolchain-005.md](./r01-cross-pin-toolchain-005.md) | 工具链命令 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-005） |
| [r01-cross-pin-toolchain-006.md](./r01-cross-pin-toolchain-006.md) | 工具链命令 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 工具链命令速查表：ESP32 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-006） |
| [r01-cross-pin-wiring-001.md](./r01-cross-pin-wiring-001.md) | 模块接线 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 模块接线速查表：电流/电压/ADC 模块（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-001） |
| [r01-cross-pin-wiring-002.md](./r01-cross-pin-wiring-002.md) | 模块接线 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 模块接线速查表：DHT22/SHT30/BME680 环境传感器（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-002） |
| [r01-cross-pin-wiring-003.md](./r01-cross-pin-wiring-003.md) | 模块接线 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 模块接线速查表：HX711 称重（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-003） |
| [r01-cross-pin-wiring-004.md](./r01-cross-pin-wiring-004.md) | 模块接线 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 模块接线速查表：HC-SR04（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-004） |
| [r01-cross-pin-wiring-005.md](./r01-cross-pin-wiring-005.md) | 模块接线 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 模块接线速查表：隔离模块（光耦/数字隔离器/隔离 DC-DC）（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-005） |
| [r01-cross-pin-wiring-006.md](./r01-cross-pin-wiring-006.md) | 模块接线 | 跨平台引脚复用与电气 | 跨平台引脚复用与电气 模块接线速查表：HC-SR04（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 · R01-006） |
| [r01-cross-porting-api-001.md](./r01-cross-porting-api-001.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：定时器/延时（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-001） |
| [r01-cross-porting-api-002.md](./r01-cross-porting-api-002.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：调试/回溯信息（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-002） |
| [r01-cross-porting-api-003.md](./r01-cross-porting-api-003.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：CRC/校验计算（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-003） |
| [r01-cross-porting-api-004.md](./r01-cross-porting-api-004.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：中断安全队列/缓冲区（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-004） |
| [r01-cross-porting-api-005.md](./r01-cross-porting-api-005.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：调试/回溯信息（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-005） |
| [r01-cross-porting-api-006.md](./r01-cross-porting-api-006.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：PWM 电机/舵机控制（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-006） |
| [r01-cross-porting-api-007.md](./r01-cross-porting-api-007.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：固件升级 OTA/DFU（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-007） |
| [r01-cross-porting-api-008.md](./r01-cross-porting-api-008.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：随机数/加密哈希（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-008） |
| [r01-cross-porting-api-009.md](./r01-cross-porting-api-009.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：UART 收发（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-009） |
| [r01-cross-porting-api-010.md](./r01-cross-porting-api-010.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：中断安全队列/缓冲区（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-010） |
| [r01-cross-porting-api-011.md](./r01-cross-porting-api-011.md) | API 对照 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 API 对照速查表：CAN 帧发送/接收（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-011） |
| [r01-cross-porting-error-001.md](./r01-cross-porting-error-001.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：时钟配置错误导致频率不对（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-001） |
| [r01-cross-porting-error-002.md](./r01-cross-porting-error-002.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：引脚复用/功能选择错误（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-002） |
| [r01-cross-porting-error-003.md](./r01-cross-porting-error-003.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：HardFault/崩溃/跑飞（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-003） |
| [r01-cross-porting-error-004.md](./r01-cross-porting-error-004.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：引脚复用/功能选择错误（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-004） |
| [r01-cross-porting-error-005.md](./r01-cross-porting-error-005.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：驱动/权限问题（Linux/调试器）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-005） |
| [r01-cross-porting-error-006.md](./r01-cross-porting-error-006.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：烧录后程序校验失败/无法启动（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-006） |
| [r01-cross-porting-error-007.md](./r01-cross-porting-error-007.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：外设 DMA/中断/DMA 传输失败（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-007） |
| [r01-cross-porting-error-008.md](./r01-cross-porting-error-008.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：代码优化/时序问题导致外设异常（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-008） |
| [r01-cross-porting-error-009.md](./r01-cross-porting-error-009.md) | 错误码 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 错误码速查表：跨平台移植后外设不工作（高频根因）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-009） |
| [r01-cross-porting-periph-001.md](./r01-cross-porting-periph-001.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：以太网 MAC / PHY（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-001） |
| [r01-cross-porting-periph-002.md](./r01-cross-porting-periph-002.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：DAC / 模拟输出（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-002） |
| [r01-cross-porting-periph-003.md](./r01-cross-porting-periph-003.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：触摸 / 电容传感（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-003） |
| [r01-cross-porting-periph-004.md](./r01-cross-porting-periph-004.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：调试 / Trace 接口（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-004） |
| [r01-cross-porting-periph-005.md](./r01-cross-porting-periph-005.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：跨平台低功耗（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-005） |
| [r01-cross-porting-periph-006.md](./r01-cross-porting-periph-006.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：跨平台 Timer/中断（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-006） |
| [r01-cross-porting-periph-007.md](./r01-cross-porting-periph-007.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：音频 / I2S / PDM（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-007） |
| [r01-cross-porting-periph-008.md](./r01-cross-porting-periph-008.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：GPIO 矩阵 / 复用功能（AF）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-008） |
| [r01-cross-porting-periph-009.md](./r01-cross-porting-periph-009.md) | 外设/寄存器 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 外设/寄存器速查表：Boot 配置 / Strapping 引脚（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-009） |
| [r01-cross-porting-pinout-001.md](./r01-cross-porting-pinout-001.md) | 引脚映射 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 引脚映射速查表：模拟输入范围（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-001） |
| [r01-cross-porting-pinout-002.md](./r01-cross-porting-pinout-002.md) | 引脚映射 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 引脚映射速查表：5V 逻辑平台（AVR/ATmega、8051/STC）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-002） |
| [r01-cross-porting-pinout-003.md](./r01-cross-porting-pinout-003.md) | 引脚映射 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 引脚映射速查表：AVR RESET / SPIEN（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-003） |
| [r01-cross-porting-pinout-004.md](./r01-cross-porting-pinout-004.md) | 引脚映射 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 引脚映射速查表：电气与驱动能力（跨平台移植指南+验证清单）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-004） |
| [r01-cross-porting-pinout-005.md](./r01-cross-porting-pinout-005.md) | 引脚映射 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 引脚映射速查表：全志 H3/H6/D1 引脚复用（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-005） |
| [r01-cross-porting-pinout-006.md](./r01-cross-porting-pinout-006.md) | 引脚映射 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 引脚映射速查表：模拟输入范围汇总（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-006） |
| [r01-cross-porting-pinout-007.md](./r01-cross-porting-pinout-007.md) | 引脚映射 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 引脚映射速查表：ADC/模拟输入（跨平台移植指南+验证清单）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-007） |
| [r01-cross-porting-pinout-008.md](./r01-cross-porting-pinout-008.md) | 引脚映射 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 引脚映射速查表：串口电平（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-008） |
| [r01-cross-porting-porting-001.md](./r01-cross-porting-porting-001.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-001） |
| [r01-cross-porting-porting-002.md](./r01-cross-porting-porting-002.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-002） |
| [r01-cross-porting-porting-003.md](./r01-cross-porting-porting-003.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-003） |
| [r01-cross-porting-porting-004.md](./r01-cross-porting-porting-004.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-004） |
| [r01-cross-porting-porting-005.md](./r01-cross-porting-porting-005.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 nRF52 迁到 STM32F4：ADC/PWM 模拟外设（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-005） |
| [r01-cross-porting-porting-006.md](./r01-cross-porting-porting-006.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 STM32F4 迁到 nRF52：DMA 与缓冲（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-006） |
| [r01-cross-porting-porting-007.md](./r01-cross-porting-porting-007.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 ATmega328P 迁到 STC8：低功耗与唤醒（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-007） |
| [r01-cross-porting-porting-008.md](./r01-cross-porting-porting-008.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-008） |
| [r01-cross-porting-porting-009.md](./r01-cross-porting-porting-009.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 ATmega328P 迁到 RP2040：工具链与烧录（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-009） |
| [r01-cross-porting-porting-010.md](./r01-cross-porting-porting-010.md) | 移植/验证 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：调试/日志与错误码（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-010） |
| [r01-cross-porting-toolchain-001.md](./r01-cross-porting-toolchain-001.md) | 工具链命令 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 工具链命令速查表：云台/OTA 发布（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-001） |
| [r01-cross-porting-toolchain-002.md](./r01-cross-porting-toolchain-002.md) | 工具链命令 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 工具链命令速查表：版本固定/CI（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-002） |
| [r01-cross-porting-toolchain-003.md](./r01-cross-porting-toolchain-003.md) | 工具链命令 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 工具链命令速查表：通用 GDB/调试（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-003） |
| [r01-cross-porting-toolchain-004.md](./r01-cross-porting-toolchain-004.md) | 工具链命令 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 工具链命令速查表：功耗测量（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-004） |
| [r01-cross-porting-toolchain-005.md](./r01-cross-porting-toolchain-005.md) | 工具链命令 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 工具链命令速查表：串口监控（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-005） |
| [r01-cross-porting-toolchain-006.md](./r01-cross-porting-toolchain-006.md) | 工具链命令 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 工具链命令速查表：云台/OTA 发布（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-006） |
| [r01-cross-porting-toolchain-007.md](./r01-cross-porting-toolchain-007.md) | 工具链命令 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 工具链命令速查表：nRF Connect SDK 构建/烧录（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-007） |
| [r01-cross-porting-wiring-001.md](./r01-cross-porting-wiring-001.md) | 模块接线 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 模块接线速查表：WS2812B（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-001） |
| [r01-cross-porting-wiring-002.md](./r01-cross-porting-wiring-002.md) | 模块接线 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-002） |
| [r01-cross-porting-wiring-003.md](./r01-cross-porting-wiring-003.md) | 模块接线 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 模块接线速查表：RTC DS3231/PCF8563（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-003） |
| [r01-cross-porting-wiring-004.md](./r01-cross-porting-wiring-004.md) | 模块接线 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 模块接线速查表：SPI TFT（ST7789/ILI9341）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-004） |
| [r01-cross-porting-wiring-005.md](./r01-cross-porting-wiring-005.md) | 模块接线 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-005） |
| [r01-cross-porting-wiring-006.md](./r01-cross-porting-wiring-006.md) | 模块接线 | 跨平台移植指南+验证清单 | 跨平台移植指南+验证清单 模块接线速查表：USB-TTL 模块（CP2102/CH340/FT232）（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 · R01-006） |
| [r01-cross-toolchain-api-001.md](./r01-cross-toolchain-api-001.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：文件系统/存储卡（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-001） |
| [r01-cross-toolchain-api-002.md](./r01-cross-toolchain-api-002.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：定时器/延时（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-002） |
| [r01-cross-toolchain-api-003.md](./r01-cross-toolchain-api-003.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：USB 设备初始化/收发（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-003） |
| [r01-cross-toolchain-api-004.md](./r01-cross-toolchain-api-004.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：调试/断点/GDB（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-004） |
| [r01-cross-toolchain-api-005.md](./r01-cross-toolchain-api-005.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：调试/断点/GDB（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-005） |
| [r01-cross-toolchain-api-006.md](./r01-cross-toolchain-api-006.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：日志/调试输出（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-006） |
| [r01-cross-toolchain-api-007.md](./r01-cross-toolchain-api-007.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：定时/日历 RTC（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-007） |
| [r01-cross-toolchain-api-008.md](./r01-cross-toolchain-api-008.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：I2C 读写（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-008） |
| [r01-cross-toolchain-api-009.md](./r01-cross-toolchain-api-009.md) | API 对照 | 跨平台工具链命令 | 跨平台工具链命令 API 对照速查表：RTC 时间设置/读取（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-009） |
| [r01-cross-toolchain-error-001.md](./r01-cross-toolchain-error-001.md) | 错误码 | 跨平台工具链命令 | 跨平台工具链命令 错误码速查表：外设通信失败（I2C/SPI/UART/CAN）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-001） |
| [r01-cross-toolchain-error-002.md](./r01-cross-toolchain-error-002.md) | 错误码 | 跨平台工具链命令 | 跨平台工具链命令 错误码速查表：堆/内存分配失败（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-002） |
| [r01-cross-toolchain-error-003.md](./r01-cross-toolchain-error-003.md) | 错误码 | 跨平台工具链命令 | 跨平台工具链命令 错误码速查表：工具链/环境配置错误（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-003） |
| [r01-cross-toolchain-error-004.md](./r01-cross-toolchain-error-004.md) | 错误码 | 跨平台工具链命令 | 跨平台工具链命令 错误码速查表：驱动/权限问题（Linux/调试器）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-004） |
| [r01-cross-toolchain-error-005.md](./r01-cross-toolchain-error-005.md) | 错误码 | 跨平台工具链命令 | 跨平台工具链命令 错误码速查表：程序不运行/反复复位（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-005） |
| [r01-cross-toolchain-error-006.md](./r01-cross-toolchain-error-006.md) | 错误码 | 跨平台工具链命令 | 跨平台工具链命令 错误码速查表：烧录器/调试器不支持芯片（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-006） |
| [r01-cross-toolchain-error-007.md](./r01-cross-toolchain-error-007.md) | 错误码 | 跨平台工具链命令 | 跨平台工具链命令 错误码速查表：程序不运行/反复复位（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-007） |
| [r01-cross-toolchain-periph-001.md](./r01-cross-toolchain-periph-001.md) | 外设/寄存器 | 跨平台工具链命令 | 跨平台工具链命令 外设/寄存器速查表：跨平台 DMA（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-001） |
| [r01-cross-toolchain-periph-002.md](./r01-cross-toolchain-periph-002.md) | 外设/寄存器 | 跨平台工具链命令 | 跨平台工具链命令 外设/寄存器速查表：DAC / 模拟输出（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-002） |
| [r01-cross-toolchain-periph-003.md](./r01-cross-toolchain-periph-003.md) | 外设/寄存器 | 跨平台工具链命令 | 跨平台工具链命令 外设/寄存器速查表：跨平台 Flash/NVS（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-003） |
| [r01-cross-toolchain-periph-004.md](./r01-cross-toolchain-periph-004.md) | 外设/寄存器 | 跨平台工具链命令 | 跨平台工具链命令 外设/寄存器速查表：硬件加密 / 随机数（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-004） |
| [r01-cross-toolchain-periph-005.md](./r01-cross-toolchain-periph-005.md) | 外设/寄存器 | 跨平台工具链命令 | 跨平台工具链命令 外设/寄存器速查表：CAN / CAN-FD 控制器（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-005） |
| [r01-cross-toolchain-periph-006.md](./r01-cross-toolchain-periph-006.md) | 外设/寄存器 | 跨平台工具链命令 | 跨平台工具链命令 外设/寄存器速查表：内存架构 / DMA 可达性（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-006） |
| [r01-cross-toolchain-periph-007.md](./r01-cross-toolchain-periph-007.md) | 外设/寄存器 | 跨平台工具链命令 | 跨平台工具链命令 外设/寄存器速查表：跨平台调试/烧录（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-007） |
| [r01-cross-toolchain-pinout-001.md](./r01-cross-toolchain-pinout-001.md) | 引脚映射 | 跨平台工具链命令 | 跨平台工具链命令 引脚映射速查表：nRF APPROTECT / reset（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-001） |
| [r01-cross-toolchain-pinout-002.md](./r01-cross-toolchain-pinout-002.md) | 引脚映射 | 跨平台工具链命令 | 跨平台工具链命令 引脚映射速查表：调试接口与引脚保留（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-002） |
| [r01-cross-toolchain-pinout-003.md](./r01-cross-toolchain-pinout-003.md) | 引脚映射 | 跨平台工具链命令 | 跨平台工具链命令 引脚映射速查表：ESP32-S3 GPIO45/46 strapping（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-003） |
| [r01-cross-toolchain-pinout-004.md](./r01-cross-toolchain-pinout-004.md) | 引脚映射 | 跨平台工具链命令 | 跨平台工具链命令 引脚映射速查表：串口电平（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-004） |
| [r01-cross-toolchain-pinout-005.md](./r01-cross-toolchain-pinout-005.md) | 引脚映射 | 跨平台工具链命令 | 跨平台工具链命令 引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-005） |
| [r01-cross-toolchain-pinout-006.md](./r01-cross-toolchain-pinout-006.md) | 引脚映射 | 跨平台工具链命令 | 跨平台工具链命令 引脚映射速查表：电平转换选型（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-006） |
| [r01-cross-toolchain-porting-001.md](./r01-cross-toolchain-porting-001.md) | 移植/验证 | 跨平台工具链命令 | 跨平台工具链命令 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-001） |
| [r01-cross-toolchain-porting-002.md](./r01-cross-toolchain-porting-002.md) | 移植/验证 | 跨平台工具链命令 | 跨平台工具链命令 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-002） |
| [r01-cross-toolchain-porting-003.md](./r01-cross-toolchain-porting-003.md) | 移植/验证 | 跨平台工具链命令 | 跨平台工具链命令 移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-003） |
| [r01-cross-toolchain-porting-004.md](./r01-cross-toolchain-porting-004.md) | 移植/验证 | 跨平台工具链命令 | 跨平台工具链命令 移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-004） |
| [r01-cross-toolchain-porting-005.md](./r01-cross-toolchain-porting-005.md) | 移植/验证 | 跨平台工具链命令 | 跨平台工具链命令 移植/验证速查表：从 nRF52 迁到 STM32F4：ADC/PWM 模拟外设（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-005） |
| [r01-cross-toolchain-porting-006.md](./r01-cross-toolchain-porting-006.md) | 移植/验证 | 跨平台工具链命令 | 跨平台工具链命令 移植/验证速查表：从 STM32F4 迁到 nRF52：DMA 与缓冲（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-006） |
| [r01-cross-toolchain-porting-007.md](./r01-cross-toolchain-porting-007.md) | 移植/验证 | 跨平台工具链命令 | 跨平台工具链命令 移植/验证速查表：从 ATmega328P 迁到 STC8：低功耗与唤醒（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-007） |
| [r01-cross-toolchain-toolchain-001.md](./r01-cross-toolchain-toolchain-001.md) | 工具链命令 | 跨平台工具链命令 | 跨平台工具链命令 工具链命令速查表：日志系统（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-001） |
| [r01-cross-toolchain-toolchain-002.md](./r01-cross-toolchain-toolchain-002.md) | 工具链命令 | 跨平台工具链命令 | 跨平台工具链命令 工具链命令速查表：通用 GDB/调试（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-002） |
| [r01-cross-toolchain-toolchain-003.md](./r01-cross-toolchain-toolchain-003.md) | 工具链命令 | 跨平台工具链命令 | 跨平台工具链命令 工具链命令速查表：通用反汇编/尺寸（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-003） |
| [r01-cross-toolchain-toolchain-004.md](./r01-cross-toolchain-toolchain-004.md) | 工具链命令 | 跨平台工具链命令 | 跨平台工具链命令 工具链命令速查表：RP2040/RP2350 UF2（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-004） |
| [r01-cross-toolchain-toolchain-005.md](./r01-cross-toolchain-toolchain-005.md) | 工具链命令 | 跨平台工具链命令 | 跨平台工具链命令 工具链命令速查表：8051 编译下载（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-005） |
| [r01-cross-toolchain-toolchain-006.md](./r01-cross-toolchain-toolchain-006.md) | 工具链命令 | 跨平台工具链命令 | 跨平台工具链命令 工具链命令速查表：调试接口对比（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-006） |
| [r01-cross-toolchain-wiring-001.md](./r01-cross-toolchain-wiring-001.md) | 模块接线 | 跨平台工具链命令 | 跨平台工具链命令 模块接线速查表：BTS7960/DRV8871 直流电机驱动（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-001） |
| [r01-cross-toolchain-wiring-002.md](./r01-cross-toolchain-wiring-002.md) | 模块接线 | 跨平台工具链命令 | 跨平台工具链命令 模块接线速查表：调试器/串口转换（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-002） |
| [r01-cross-toolchain-wiring-003.md](./r01-cross-toolchain-wiring-003.md) | 模块接线 | 跨平台工具链命令 | 跨平台工具链命令 模块接线速查表：SD 卡模块（跨平台 SPI/SDIO）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-003） |
| [r01-cross-toolchain-wiring-004.md](./r01-cross-toolchain-wiring-004.md) | 模块接线 | 跨平台工具链命令 | 跨平台工具链命令 模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-004） |
| [r01-cross-toolchain-wiring-005.md](./r01-cross-toolchain-wiring-005.md) | 模块接线 | 跨平台工具链命令 | 跨平台工具链命令 模块接线速查表：W5500/ENC28J60 SPI 以太网（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux · R01-005） |
| [r01-cross-wiring-api-001.md](./r01-cross-wiring-api-001.md) | API 对照 | 跨平台模块接线 | 跨平台模块接线 API 对照速查表：PWM 电机/舵机控制（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-001） |
| [r01-cross-wiring-api-002.md](./r01-cross-wiring-api-002.md) | API 对照 | 跨平台模块接线 | 跨平台模块接线 API 对照速查表：看门狗（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-002） |
| [r01-cross-wiring-api-003.md](./r01-cross-wiring-api-003.md) | API 对照 | 跨平台模块接线 | 跨平台模块接线 API 对照速查表：看门狗/复位原因查询（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-003） |
| [r01-cross-wiring-api-004.md](./r01-cross-wiring-api-004.md) | API 对照 | 跨平台模块接线 | 跨平台模块接线 API 对照速查表：UART 收发（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-004） |
| [r01-cross-wiring-api-005.md](./r01-cross-wiring-api-005.md) | API 对照 | 跨平台模块接线 | 跨平台模块接线 API 对照速查表：随机数/加密哈希（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-005） |
| [r01-cross-wiring-api-006.md](./r01-cross-wiring-api-006.md) | API 对照 | 跨平台模块接线 | 跨平台模块接线 API 对照速查表：看门狗/复位原因查询（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-006） |
| [r01-cross-wiring-api-007.md](./r01-cross-wiring-api-007.md) | API 对照 | 跨平台模块接线 | 跨平台模块接线 API 对照速查表：CAN 帧发送/接收（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-007） |
| [r01-cross-wiring-api-008.md](./r01-cross-wiring-api-008.md) | API 对照 | 跨平台模块接线 | 跨平台模块接线 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-008） |
| [r01-cross-wiring-error-001.md](./r01-cross-wiring-error-001.md) | 错误码 | 跨平台模块接线 | 跨平台模块接线 错误码速查表：文件系统/存储卡损坏（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-001） |
| [r01-cross-wiring-error-002.md](./r01-cross-wiring-error-002.md) | 错误码 | 跨平台模块接线 | 跨平台模块接线 错误码速查表：外设通信失败（I2C/SPI/UART/CAN）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-002） |
| [r01-cross-wiring-error-003.md](./r01-cross-wiring-error-003.md) | 错误码 | 跨平台模块接线 | 跨平台模块接线 错误码速查表：程序不运行/反复复位（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-003） |
| [r01-cross-wiring-error-004.md](./r01-cross-wiring-error-004.md) | 错误码 | 跨平台模块接线 | 跨平台模块接线 错误码速查表：烧录/连接失败（跨平台排查顺序）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-004） |
| [r01-cross-wiring-error-005.md](./r01-cross-wiring-error-005.md) | 错误码 | 跨平台模块接线 | 跨平台模块接线 错误码速查表：工具链/环境配置错误（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-005） |
| [r01-cross-wiring-error-006.md](./r01-cross-wiring-error-006.md) | 错误码 | 跨平台模块接线 | 跨平台模块接线 错误码速查表：无线认证/射频/天线问题（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-006） |
| [r01-cross-wiring-periph-001.md](./r01-cross-wiring-periph-001.md) | 外设/寄存器 | 跨平台模块接线 | 跨平台模块接线 外设/寄存器速查表：跨平台 I2C 配置（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-001） |
| [r01-cross-wiring-periph-002.md](./r01-cross-wiring-periph-002.md) | 外设/寄存器 | 跨平台模块接线 | 跨平台模块接线 外设/寄存器速查表：调试 / Trace 接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-002） |
| [r01-cross-wiring-periph-003.md](./r01-cross-wiring-periph-003.md) | 外设/寄存器 | 跨平台模块接线 | 跨平台模块接线 外设/寄存器速查表：跨平台 UART 配置（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-003） |
| [r01-cross-wiring-periph-004.md](./r01-cross-wiring-periph-004.md) | 外设/寄存器 | 跨平台模块接线 | 跨平台模块接线 外设/寄存器速查表：显示 / 摄像头接口（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-004） |
| [r01-cross-wiring-periph-005.md](./r01-cross-wiring-periph-005.md) | 外设/寄存器 | 跨平台模块接线 | 跨平台模块接线 外设/寄存器速查表：CAN / CAN-FD 控制器（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-005） |
| [r01-cross-wiring-periph-006.md](./r01-cross-wiring-periph-006.md) | 外设/寄存器 | 跨平台模块接线 | 跨平台模块接线 外设/寄存器速查表：看门狗 / 复位源（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-006） |
| [r01-cross-wiring-pinout-001.md](./r01-cross-wiring-pinout-001.md) | 引脚映射 | 跨平台模块接线 | 跨平台模块接线 引脚映射速查表：STM32 BOOT0（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-001） |
| [r01-cross-wiring-pinout-002.md](./r01-cross-wiring-pinout-002.md) | 引脚映射 | 跨平台模块接线 | 跨平台模块接线 引脚映射速查表：8051 复位极性（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-002） |
| [r01-cross-wiring-pinout-003.md](./r01-cross-wiring-pinout-003.md) | 引脚映射 | 跨平台模块接线 | 跨平台模块接线 引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-003） |
| [r01-cross-wiring-pinout-004.md](./r01-cross-wiring-pinout-004.md) | 引脚映射 | 跨平台模块接线 | 跨平台模块接线 引脚映射速查表：电平转换选型（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-004） |
| [r01-cross-wiring-pinout-005.md](./r01-cross-wiring-pinout-005.md) | 引脚映射 | 跨平台模块接线 | 跨平台模块接线 引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-005） |
| [r01-cross-wiring-pinout-006.md](./r01-cross-wiring-pinout-006.md) | 引脚映射 | 跨平台模块接线 | 跨平台模块接线 引脚映射速查表：电气与驱动能力（跨平台模块接线）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-006） |
| [r01-cross-wiring-porting-001.md](./r01-cross-wiring-porting-001.md) | 移植/验证 | 跨平台模块接线 | 跨平台模块接线 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-001） |
| [r01-cross-wiring-porting-002.md](./r01-cross-wiring-porting-002.md) | 移植/验证 | 跨平台模块接线 | 跨平台模块接线 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-002） |
| [r01-cross-wiring-porting-003.md](./r01-cross-wiring-porting-003.md) | 移植/验证 | 跨平台模块接线 | 跨平台模块接线 移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-003） |
| [r01-cross-wiring-porting-004.md](./r01-cross-wiring-porting-004.md) | 移植/验证 | 跨平台模块接线 | 跨平台模块接线 移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-004） |
| [r01-cross-wiring-porting-005.md](./r01-cross-wiring-porting-005.md) | 移植/验证 | 跨平台模块接线 | 跨平台模块接线 移植/验证速查表：从 nRF52 迁到 STM32F4：ADC/PWM 模拟外设（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-005） |
| [r01-cross-wiring-porting-006.md](./r01-cross-wiring-porting-006.md) | 移植/验证 | 跨平台模块接线 | 跨平台模块接线 移植/验证速查表：从 STM32F4 迁到 nRF52：DMA 与缓冲（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-006） |
| [r01-cross-wiring-toolchain-001.md](./r01-cross-wiring-toolchain-001.md) | 工具链命令 | 跨平台模块接线 | 跨平台模块接线 工具链命令速查表：AVR 编译烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-001） |
| [r01-cross-wiring-toolchain-002.md](./r01-cross-wiring-toolchain-002.md) | 工具链命令 | 跨平台模块接线 | 跨平台模块接线 工具链命令速查表：性能测量（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-002） |
| [r01-cross-wiring-toolchain-003.md](./r01-cross-wiring-toolchain-003.md) | 工具链命令 | 跨平台模块接线 | 跨平台模块接线 工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-003） |
| [r01-cross-wiring-toolchain-004.md](./r01-cross-wiring-toolchain-004.md) | 工具链命令 | 跨平台模块接线 | 跨平台模块接线 工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-004） |
| [r01-cross-wiring-toolchain-005.md](./r01-cross-wiring-toolchain-005.md) | 工具链命令 | 跨平台模块接线 | 跨平台模块接线 工具链命令速查表：nRF Connect SDK 构建/烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-005） |
| [r01-cross-wiring-wiring-001.md](./r01-cross-wiring-wiring-001.md) | 模块接线 | 跨平台模块接线 | 跨平台模块接线 模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-001） |
| [r01-cross-wiring-wiring-002.md](./r01-cross-wiring-wiring-002.md) | 模块接线 | 跨平台模块接线 | 跨平台模块接线 模块接线速查表：电流/电压/ADC 模块（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-002） |
| [r01-cross-wiring-wiring-003.md](./r01-cross-wiring-wiring-003.md) | 模块接线 | 跨平台模块接线 | 跨平台模块接线 模块接线速查表：MPU6050（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-003） |
| [r01-cross-wiring-wiring-004.md](./r01-cross-wiring-wiring-004.md) | 模块接线 | 跨平台模块接线 | 跨平台模块接线 模块接线速查表：HX711 称重（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-004） |
| [r01-cross-wiring-wiring-005.md](./r01-cross-wiring-wiring-005.md) | 模块接线 | 跨平台模块接线 | 跨平台模块接线 模块接线速查表：RS485/CAN 总线（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 · R01-005） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 380 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 7 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| cross-api | 70 | 引脚映射 9、外设/寄存器 10、模块接线 8、工具链命令 9、错误码 10、API 对照 13、移植/验证 11 |
| cross-peripheral | 55 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 8、API 对照 10、移植/验证 9 |
| cross-pin | 50 | 引脚映射 7、外设/寄存器 7、模块接线 6、工具链命令 6、错误码 7、API 对照 9、移植/验证 8 |
| cross-toolchain | 47 | 引脚映射 6、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 7、API 对照 9、移植/验证 7 |
| cross-error | 56 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 9、API 对照 10、移植/验证 9 |
| cross-wiring | 42 | 引脚映射 6、外设/寄存器 6、模块接线 5、工具链命令 5、错误码 6、API 对照 8、移植/验证 6 |
| cross-porting | 60 | 引脚映射 8、外设/寄存器 9、模块接线 6、工具链命令 7、错误码 9、API 对照 11、移植/验证 10 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-cross-api-pinout-001.md](./r02-cross-api-pinout-001.md) | 引脚映射 | cross-api | GPIO 输入输出与上下拉 | 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ RP2040 · R02-001） |
| [r02-cross-api-pinout-002.md](./r02-cross-api-pinout-002.md) | 引脚映射 | cross-api | 中断引脚与边沿触发映射 | 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ RP2350 · R02-002） |
| [r02-cross-api-pinout-003.md](./r02-cross-api-pinout-003.md) | 引脚映射 | cross-api | 定时器通道与 PWM 输出引脚 | 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S3 ↔ nRF52 · R02-003） |
| [r02-cross-api-pinout-004.md](./r02-cross-api-pinout-004.md) | 引脚映射 | cross-api | 跨平台引脚复用与调试接口 | 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ nRF5340 · R02-004） |
| [r02-cross-api-pinout-005.md](./r02-cross-api-pinout-005.md) | 引脚映射 | cross-api | 低功耗唤醒引脚 | 跨平台 API 对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ nRF54 · R02-005） |
| [r02-cross-api-pinout-006.md](./r02-cross-api-pinout-006.md) | 引脚映射 | cross-api | 启动/Strapping 与复位引脚 | 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ ATmega328P · R02-006） |
| [r02-cross-api-pinout-007.md](./r02-cross-api-pinout-007.md) | 引脚映射 | cross-api | ADC/模拟输入与参考电压 | 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-S3 ↔ ATtiny · R02-007） |
| [r02-cross-api-pinout-008.md](./r02-cross-api-pinout-008.md) | 引脚映射 | cross-api | I2C/SPI/UART 复用引脚 | 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-S3 ↔ 经典 8051 · R02-008） |
| [r02-cross-api-pinout-009.md](./r02-cross-api-pinout-009.md) | 引脚映射 | cross-api | 板载 LED 与按键引脚 | 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：板载 LED 与按键引脚（ESP32-S3 ↔ STC8 · R02-009） |
| [r02-cross-api-periph-001.md](./r02-cross-api-periph-001.md) | 外设/寄存器 | cross-api | 跨平台 PWM 通道配置对照 | 跨平台 API 对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R02-001） |
| [r02-cross-api-periph-002.md](./r02-cross-api-periph-002.md) | 外设/寄存器 | cross-api | 跨平台死区/刹车/安全停机对照 | 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32 classic ↔ ESP32-C3 · R02-002） |
| [r02-cross-api-periph-003.md](./r02-cross-api-periph-003.md) | 外设/寄存器 | cross-api | 低功耗模式与唤醒寄存器 | 跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32 classic ↔ STM32F4 · R02-003） |
| [r02-cross-api-periph-004.md](./r02-cross-api-periph-004.md) | 外设/寄存器 | cross-api | 跨平台看门狗寄存器对照 | 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32 classic ↔ STM32F1 · R02-004） |
| [r02-cross-api-periph-005.md](./r02-cross-api-periph-005.md) | 外设/寄存器 | cross-api | 外设时钟使能与复位 | 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：外设时钟使能与复位（ESP32 classic ↔ STM32G4 · R02-005） |
| [r02-cross-api-periph-006.md](./r02-cross-api-periph-006.md) | 外设/寄存器 | cross-api | 跨平台引脚复用寄存器对照 | 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32L4/L4+ · R02-006） |
| [r02-cross-api-periph-007.md](./r02-cross-api-periph-007.md) | 外设/寄存器 | cross-api | 跨平台输入捕获/编码器对照 | 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ RP2040 · R02-007） |
| [r02-cross-api-periph-008.md](./r02-cross-api-periph-008.md) | 外设/寄存器 | cross-api | ADC/比较器触发与采样寄存器 | 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32 classic ↔ RP2350 · R02-008） |
| [r02-cross-api-periph-009.md](./r02-cross-api-periph-009.md) | 外设/寄存器 | cross-api | RTC/低功耗定时器对照 | 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：RTC/低功耗定时器对照（ESP32 classic ↔ nRF52 · R02-009） |
| [r02-cross-api-periph-010.md](./r02-cross-api-periph-010.md) | 外设/寄存器 | cross-api | 跨平台 DMA/事件联动对照 | 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：跨平台 DMA/事件联动对照（ESP32 classic ↔ nRF5340 · R02-010） |
| [r02-cross-api-wiring-001.md](./r02-cross-api-wiring-001.md) | 模块接线 | cross-api | 光敏/LDR 与 ADC 分压 | 跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ 经典 8051 · R02-001） |
| [r02-cross-api-wiring-002.md](./r02-cross-api-wiring-002.md) | 模块接线 | cross-api | 1-Wire DS18B20 温度传感器 | 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ STC8 · R02-002） |
| [r02-cross-api-wiring-003.md](./r02-cross-api-wiring-003.md) | 模块接线 | cross-api | 电机驱动 A4988/TB6612 | 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ MSP430G2 LaunchPad · R02-003） |
| [r02-cross-api-wiring-004.md](./r02-cross-api-wiring-004.md) | 模块接线 | cross-api | 旋转编码器 + 定时器正交解码 | 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ MSP430F5529 · R02-004） |
| [r02-cross-api-wiring-005.md](./r02-cross-api-wiring-005.md) | 模块接线 | cross-api | 中断按键与低功耗唤醒 | 跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ 树莓派 3/4/5/Zero · R02-005） |
| [r02-cross-api-wiring-006.md](./r02-cross-api-wiring-006.md) | 模块接线 | cross-api | 多模块共地与电源分配 | 跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：多模块共地与电源分配（ESP32 classic ↔ RK3568/RK3566/RK3588 · R02-006） |
| [r02-cross-api-wiring-007.md](./r02-cross-api-wiring-007.md) | 模块接线 | cross-api | 电平转换 3.3V/5V 模块 | 跨平台 API 对照｜ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：电平转换 3.3V/5V 模块（ESP32 classic ↔ 全志 H3/H6/A64/D1 · R02-007） |
| [r02-cross-api-wiring-008.md](./r02-cross-api-wiring-008.md) | 模块接线 | cross-api | 看门狗复位与外部复位电路 | 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：看门狗复位与外部复位电路（ESP32-C3 ↔ STM32F4 · R02-008） |
| [r02-cross-api-toolchain-001.md](./r02-cross-api-toolchain-001.md) | 工具链命令 | cross-api | CMake/Kconfig 配置 | 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ nRF52 · R02-001） |
| [r02-cross-api-toolchain-002.md](./r02-cross-api-toolchain-002.md) | 工具链命令 | cross-api | OpenOCD/GDB 脚本 | 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ nRF5340 · R02-002） |
| [r02-cross-api-toolchain-003.md](./r02-cross-api-toolchain-003.md) | 工具链命令 | cross-api | USB/串口设备权限排查 | 跨平台 API 对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：USB/串口设备权限排查（ESP32-C3 ↔ nRF54 · R02-003） |
| [r02-cross-api-toolchain-004.md](./r02-cross-api-toolchain-004.md) | 工具链命令 | cross-api | 批量编译与复现构建 | 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：批量编译与复现构建（ESP32-C3 ↔ ATmega328P · R02-004） |
| [r02-cross-api-toolchain-005.md](./r02-cross-api-toolchain-005.md) | 工具链命令 | cross-api | 迁移后的工具链切换 | 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ ATtiny · R02-005） |
| [r02-cross-api-toolchain-006.md](./r02-cross-api-toolchain-006.md) | 工具链命令 | cross-api | SDK 安装与版本检查 | 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：SDK 安装与版本检查（ESP32-C3 ↔ 经典 8051 · R02-006） |
| [r02-cross-api-toolchain-007.md](./r02-cross-api-toolchain-007.md) | 工具链命令 | cross-api | 目标芯片/板级选择 | 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：目标芯片/板级选择（ESP32-C3 ↔ STC8 · R02-007） |
| [r02-cross-api-toolchain-008.md](./r02-cross-api-toolchain-008.md) | 工具链命令 | cross-api | 构建与编译命令 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：构建与编译命令（ESP32-C3 ↔ MSP430G2 LaunchPad · R02-008） |
| [r02-cross-api-toolchain-009.md](./r02-cross-api-toolchain-009.md) | 工具链命令 | cross-api | 烧录与下载命令 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：烧录与下载命令（ESP32-C3 ↔ MSP430F5529 · R02-009） |
| [r02-cross-api-error-001.md](./r02-cross-api-error-001.md) | 错误码 | cross-api | 崩溃/HardFault/panic 对照 | 跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：崩溃/HardFault/panic 对照（STM32F4 ↔ STM32G4 · R02-001） |
| [r02-cross-api-error-002.md](./r02-cross-api-error-002.md) | 错误码 | cross-api | GPIO 输出无效/引脚占用 | 跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：GPIO 输出无效/引脚占用（STM32F4 ↔ STM32L4/L4+ · R02-002） |
| [r02-cross-api-error-003.md](./r02-cross-api-error-003.md) | 错误码 | cross-api | 中断不进与中断风暴 | 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：中断不进与中断风暴（STM32F4 ↔ RP2040 · R02-003） |
| [r02-cross-api-error-004.md](./r02-cross-api-error-004.md) | 错误码 | cross-api | 定时器/PWM 无输出 | 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ RP2350 · R02-004） |
| [r02-cross-api-error-005.md](./r02-cross-api-error-005.md) | 错误码 | cross-api | 时钟/波特率偏差 | 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：时钟/波特率偏差（STM32F4 ↔ nRF52 · R02-005） |
| [r02-cross-api-error-006.md](./r02-cross-api-error-006.md) | 错误码 | cross-api | 低功耗无法唤醒/电流偏高 | 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ nRF5340 · R02-006） |
| [r02-cross-api-error-007.md](./r02-cross-api-error-007.md) | 错误码 | cross-api | 看门狗复位循环 | 跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：看门狗复位循环（STM32F4 ↔ nRF54 · R02-007） |
| [r02-cross-api-error-008.md](./r02-cross-api-error-008.md) | 错误码 | cross-api | 烧录/下载连接失败 | 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：烧录/下载连接失败（STM32F4 ↔ ATmega328P · R02-008） |
| [r02-cross-api-error-009.md](./r02-cross-api-error-009.md) | 错误码 | cross-api | Flash/FRAM/EEPROM 读写错误 | 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：Flash/FRAM/EEPROM 读写错误（STM32F4 ↔ ATtiny · R02-009） |
| [r02-cross-api-error-010.md](./r02-cross-api-error-010.md) | 错误码 | cross-api | I2C/SPI 通信 NACK/超时 | 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：I2C/SPI 通信 NACK/超时（STM32F4 ↔ 经典 8051 · R02-010） |
| [r02-cross-api-api-001.md](./r02-cross-api-api-001.md) | API 对照 | cross-api | 低功耗进入与唤醒 API | 跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R02-001） |
| [r02-cross-api-api-002.md](./r02-cross-api-api-002.md) | API 对照 | cross-api | 看门狗 API | 跨平台 API 对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：看门狗 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R02-002） |
| [r02-cross-api-api-003.md](./r02-cross-api-api-003.md) | API 对照 | cross-api | RTC/低功耗定时 API | 跨平台 API 对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R02-003） |
| [r02-cross-api-api-004.md](./r02-cross-api-api-004.md) | API 对照 | cross-api | 外设时钟配置 API | 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：外设时钟配置 API（STM32F1 ↔ STM32G4 · R02-004） |
| [r02-cross-api-api-005.md](./r02-cross-api-api-005.md) | API 对照 | cross-api | GPIO 复用/引脚配置 API | 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：GPIO 复用/引脚配置 API（STM32F1 ↔ STM32L4/L4+ · R02-005） |
| [r02-cross-api-api-006.md](./r02-cross-api-api-006.md) | API 对照 | cross-api | 跨平台中断优先级 API 对照 | 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：跨平台中断优先级 API 对照（STM32F1 ↔ RP2040 · R02-006） |
| [r02-cross-api-api-007.md](./r02-cross-api-api-007.md) | API 对照 | cross-api | 延时/系统时基 API | 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：延时/系统时基 API（STM32F1 ↔ RP2350 · R02-007） |
| [r02-cross-api-api-008.md](./r02-cross-api-api-008.md) | API 对照 | cross-api | ADC 触发定时器 API | 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ nRF52 · R02-008） |
| [r02-cross-api-api-009.md](./r02-cross-api-api-009.md) | API 对照 | cross-api | DMA 与定时器联动 API | 跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：DMA 与定时器联动 API（STM32F1 ↔ nRF5340 · R02-009） |
| [r02-cross-api-api-010.md](./r02-cross-api-api-010.md) | API 对照 | cross-api | 错误处理/返回码 API | 跨平台 API 对照｜STM32F1 ↔ nRF54 API 对照速查表：错误处理/返回码 API（STM32F1 ↔ nRF54 · R02-010） |
| [r02-cross-api-api-011.md](./r02-cross-api-api-011.md) | API 对照 | cross-api | 不同 SDK 版本 API 差异 | 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：不同 SDK 版本 API 差异（STM32F1 ↔ ATmega328P · R02-011） |
| [r02-cross-api-api-012.md](./r02-cross-api-api-012.md) | API 对照 | cross-api | 轮询 vs 中断 vs DMA 选择 | 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：轮询 vs 中断 vs DMA 选择（STM32F1 ↔ ATtiny · R02-012） |
| [r02-cross-api-api-013.md](./r02-cross-api-api-013.md) | API 对照 | cross-api | 跨平台并发与 ISR 协作对照 | 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：跨平台并发与 ISR 协作对照（STM32F1 ↔ 经典 8051 · R02-013） |
| [r02-cross-api-porting-001.md](./r02-cross-api-porting-001.md) | 移植/验证 | cross-api | 引脚复用与启动约束迁移 | 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——引脚复用与启动约束迁移（STM32F1 ↔ STC8 · R02-001） |
| [r02-cross-api-porting-002.md](./r02-cross-api-porting-002.md) | 移植/验证 | cross-api | RTOS/SDK 适配迁移 | 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32F1 ↔ MSP430G2 LaunchPad · R02-002） |
| [r02-cross-api-porting-003.md](./r02-cross-api-porting-003.md) | 移植/验证 | cross-api | 调试引脚与烧录接口迁移 | 跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——调试引脚与烧录接口迁移（STM32F1 ↔ MSP430F5529 · R02-003） |
| [r02-cross-api-porting-004.md](./r02-cross-api-porting-004.md) | 移植/验证 | cross-api | RTC/低功耗定时迁移 | 跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——RTC/低功耗定时迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-004） |
| [r02-cross-api-porting-005.md](./r02-cross-api-porting-005.md) | 移植/验证 | cross-api | ADC/比较器迁移 | 跨平台 API 对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——ADC/比较器迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R02-005） |
| [r02-cross-api-porting-006.md](./r02-cross-api-porting-006.md) | 移植/验证 | cross-api | DMA/缓存一致性迁移 | 跨平台 API 对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——DMA/缓存一致性迁移（STM32F1 ↔ 全志 H3/H6/A64/D1 · R02-006） |
| [r02-cross-api-porting-007.md](./r02-cross-api-porting-007.md) | 移植/验证 | cross-api | 错误码/日志语义迁移 | 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——错误码/日志语义迁移（STM32G4 ↔ STM32L4/L4+ · R02-007） |
| [r02-cross-api-porting-008.md](./r02-cross-api-porting-008.md) | 移植/验证 | cross-api | 看门狗/复位源迁移 | 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——看门狗/复位源迁移（STM32G4 ↔ RP2040 · R02-008） |
| [r02-cross-api-porting-009.md](./r02-cross-api-porting-009.md) | 移植/验证 | cross-api | 定时精度与分频迁移 | 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——定时精度与分频迁移（STM32G4 ↔ RP2350 · R02-009） |
| [r02-cross-api-porting-010.md](./r02-cross-api-porting-010.md) | 移植/验证 | cross-api | 量产与可制造性迁移 | 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——量产与可制造性迁移（STM32G4 ↔ nRF52 · R02-010） |
| [r02-cross-api-porting-011.md](./r02-cross-api-porting-011.md) | 移植/验证 | cross-api | GPIO 与引脚映射迁移 | 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——GPIO 与引脚映射迁移（STM32G4 ↔ nRF5340 · R02-011） |
| [r02-cross-error-pinout-001.md](./r02-cross-error-pinout-001.md) | 引脚映射 | cross-error | GPIO 输入输出与上下拉 | 跨平台错误码对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ STM32F4 · R02-001） |
| [r02-cross-error-pinout-002.md](./r02-cross-error-pinout-002.md) | 引脚映射 | cross-error | 中断引脚与边沿触发映射 | 跨平台错误码对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ STM32F1 · R02-002） |
| [r02-cross-error-pinout-003.md](./r02-cross-error-pinout-003.md) | 引脚映射 | cross-error | 定时器通道与 PWM 输出引脚 | 跨平台错误码对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S3 ↔ STM32G4 · R02-003） |
| [r02-cross-error-pinout-004.md](./r02-cross-error-pinout-004.md) | 引脚映射 | cross-error | 跨平台引脚复用与调试接口 | 跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ STM32L4/L4+ · R02-004） |
| [r02-cross-error-pinout-005.md](./r02-cross-error-pinout-005.md) | 引脚映射 | cross-error | 低功耗唤醒引脚 | 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ RP2040 · R02-005） |
| [r02-cross-error-pinout-006.md](./r02-cross-error-pinout-006.md) | 引脚映射 | cross-error | 启动/Strapping 与复位引脚 | 跨平台错误码对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ RP2350 · R02-006） |
| [r02-cross-error-pinout-007.md](./r02-cross-error-pinout-007.md) | 引脚映射 | cross-error | ADC/模拟输入与参考电压 | 跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-S3 ↔ nRF52 · R02-007） |
| [r02-cross-error-periph-001.md](./r02-cross-error-periph-001.md) | 外设/寄存器 | cross-error | 跨平台 PWM 通道配置对照 | 跨平台错误码对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ MSP430G2 LaunchPad · R02-001） |
| [r02-cross-error-periph-002.md](./r02-cross-error-periph-002.md) | 外设/寄存器 | cross-error | 跨平台死区/刹车/安全停机对照 | 跨平台错误码对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32-S3 ↔ MSP430F5529 · R02-002） |
| [r02-cross-error-periph-003.md](./r02-cross-error-periph-003.md) | 外设/寄存器 | cross-error | 低功耗模式与唤醒寄存器 | 跨平台错误码对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R02-003） |
| [r02-cross-error-periph-004.md](./r02-cross-error-periph-004.md) | 外设/寄存器 | cross-error | 跨平台看门狗寄存器对照 | 跨平台错误码对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R02-004） |
| [r02-cross-error-periph-005.md](./r02-cross-error-periph-005.md) | 外设/寄存器 | cross-error | 外设时钟使能与复位 | 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：外设时钟使能与复位（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R02-005） |
| [r02-cross-error-periph-006.md](./r02-cross-error-periph-006.md) | 外设/寄存器 | cross-error | 跨平台引脚复用寄存器对照 | 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ ESP32-C3 · R02-006） |
| [r02-cross-error-periph-007.md](./r02-cross-error-periph-007.md) | 外设/寄存器 | cross-error | 跨平台输入捕获/编码器对照 | 跨平台错误码对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ STM32F4 · R02-007） |
| [r02-cross-error-periph-008.md](./r02-cross-error-periph-008.md) | 外设/寄存器 | cross-error | ADC/比较器触发与采样寄存器 | 跨平台错误码对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32 classic ↔ STM32F1 · R02-008） |
| [r02-cross-error-wiring-001.md](./r02-cross-error-wiring-001.md) | 模块接线 | cross-error | 光敏/LDR 与 ADC 分压 | 跨平台错误码对照｜ESP32 classic ↔ nRF5340 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ nRF5340 · R02-001） |
| [r02-cross-error-wiring-002.md](./r02-cross-error-wiring-002.md) | 模块接线 | cross-error | 1-Wire DS18B20 温度传感器 | 跨平台错误码对照｜ESP32 classic ↔ nRF54 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ nRF54 · R02-002） |
| [r02-cross-error-wiring-003.md](./r02-cross-error-wiring-003.md) | 模块接线 | cross-error | 电机驱动 A4988/TB6612 | 跨平台错误码对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ ATmega328P · R02-003） |
| [r02-cross-error-wiring-004.md](./r02-cross-error-wiring-004.md) | 模块接线 | cross-error | 旋转编码器 + 定时器正交解码 | 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ ATtiny · R02-004） |
| [r02-cross-error-wiring-005.md](./r02-cross-error-wiring-005.md) | 模块接线 | cross-error | 中断按键与低功耗唤醒 | 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ 经典 8051 · R02-005） |
| [r02-cross-error-wiring-006.md](./r02-cross-error-wiring-006.md) | 模块接线 | cross-error | 多模块共地与电源分配 | 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：多模块共地与电源分配（ESP32 classic ↔ STC8 · R02-006） |
| [r02-cross-error-toolchain-001.md](./r02-cross-error-toolchain-001.md) | 工具链命令 | cross-error | CMake/Kconfig 配置 | 跨平台错误码对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ STM32G4 · R02-001） |
| [r02-cross-error-toolchain-002.md](./r02-cross-error-toolchain-002.md) | 工具链命令 | cross-error | OpenOCD/GDB 脚本 | 跨平台错误码对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ STM32L4/L4+ · R02-002） |
| [r02-cross-error-toolchain-003.md](./r02-cross-error-toolchain-003.md) | 工具链命令 | cross-error | USB/串口设备权限排查 | 跨平台错误码对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：USB/串口设备权限排查（ESP32-C3 ↔ RP2040 · R02-003） |
| [r02-cross-error-toolchain-004.md](./r02-cross-error-toolchain-004.md) | 工具链命令 | cross-error | 批量编译与复现构建 | 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：批量编译与复现构建（ESP32-C3 ↔ RP2350 · R02-004） |
| [r02-cross-error-toolchain-005.md](./r02-cross-error-toolchain-005.md) | 工具链命令 | cross-error | 迁移后的工具链切换 | 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ nRF52 · R02-005） |
| [r02-cross-error-toolchain-006.md](./r02-cross-error-toolchain-006.md) | 工具链命令 | cross-error | SDK 安装与版本检查 | 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SDK 安装与版本检查（ESP32-C3 ↔ nRF5340 · R02-006） |
| [r02-cross-error-toolchain-007.md](./r02-cross-error-toolchain-007.md) | 工具链命令 | cross-error | 目标芯片/板级选择 | 跨平台错误码对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：目标芯片/板级选择（ESP32-C3 ↔ nRF54 · R02-007） |
| [r02-cross-error-error-001.md](./r02-cross-error-error-001.md) | 错误码 | cross-error | 崩溃/HardFault/panic 对照 | 跨平台错误码对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：崩溃/HardFault/panic 对照（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R02-001） |
| [r02-cross-error-error-002.md](./r02-cross-error-error-002.md) | 错误码 | cross-error | GPIO 输出无效/引脚占用 | 跨平台错误码对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R02-002） |
| [r02-cross-error-error-003.md](./r02-cross-error-error-003.md) | 错误码 | cross-error | 中断不进与中断风暴 | 跨平台错误码对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：中断不进与中断风暴（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R02-003） |
| [r02-cross-error-error-004.md](./r02-cross-error-error-004.md) | 错误码 | cross-error | 定时器/PWM 无输出 | 跨平台错误码对照｜STM32F4 ↔ STM32F1 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ STM32F1 · R02-004） |
| [r02-cross-error-error-005.md](./r02-cross-error-error-005.md) | 错误码 | cross-error | 时钟/波特率偏差 | 跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：时钟/波特率偏差（STM32F4 ↔ STM32G4 · R02-005） |
| [r02-cross-error-error-006.md](./r02-cross-error-error-006.md) | 错误码 | cross-error | 低功耗无法唤醒/电流偏高 | 跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ STM32L4/L4+ · R02-006） |
| [r02-cross-error-error-007.md](./r02-cross-error-error-007.md) | 错误码 | cross-error | 看门狗复位循环 | 跨平台错误码对照｜STM32F4 ↔ RP2040 错误码速查表：看门狗复位循环（STM32F4 ↔ RP2040 · R02-007） |
| [r02-cross-error-error-008.md](./r02-cross-error-error-008.md) | 错误码 | cross-error | 烧录/下载连接失败 | 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：烧录/下载连接失败（STM32F4 ↔ RP2350 · R02-008） |
| [r02-cross-error-error-009.md](./r02-cross-error-error-009.md) | 错误码 | cross-error | Flash/FRAM/EEPROM 读写错误 | 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：Flash/FRAM/EEPROM 读写错误（STM32F4 ↔ nRF52 · R02-009） |
| [r02-cross-error-api-001.md](./r02-cross-error-api-001.md) | API 对照 | cross-error | 低功耗进入与唤醒 API | 跨平台错误码对照｜STM32F4 ↔ 经典 8051 API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ 经典 8051 · R02-001） |
| [r02-cross-error-api-002.md](./r02-cross-error-api-002.md) | API 对照 | cross-error | 看门狗 API | 跨平台错误码对照｜STM32F4 ↔ STC8 API 对照速查表：看门狗 API（STM32F4 ↔ STC8 · R02-002） |
| [r02-cross-error-api-003.md](./r02-cross-error-api-003.md) | API 对照 | cross-error | RTC/低功耗定时 API | 跨平台错误码对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ MSP430G2 LaunchPad · R02-003） |
| [r02-cross-error-api-004.md](./r02-cross-error-api-004.md) | API 对照 | cross-error | 外设时钟配置 API | 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：外设时钟配置 API（STM32F4 ↔ MSP430F5529 · R02-004） |
| [r02-cross-error-api-005.md](./r02-cross-error-api-005.md) | API 对照 | cross-error | GPIO 复用/引脚配置 API | 跨平台错误码对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：GPIO 复用/引脚配置 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R02-005） |
| [r02-cross-error-api-006.md](./r02-cross-error-api-006.md) | API 对照 | cross-error | 跨平台中断优先级 API 对照 | 跨平台错误码对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：跨平台中断优先级 API 对照（STM32F4 ↔ RK3568/RK3566/RK3588 · R02-006） |
| [r02-cross-error-api-007.md](./r02-cross-error-api-007.md) | API 对照 | cross-error | 延时/系统时基 API | 跨平台错误码对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：延时/系统时基 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R02-007） |
| [r02-cross-error-api-008.md](./r02-cross-error-api-008.md) | API 对照 | cross-error | ADC 触发定时器 API | 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ STM32G4 · R02-008） |
| [r02-cross-error-api-009.md](./r02-cross-error-api-009.md) | API 对照 | cross-error | DMA 与定时器联动 API | 跨平台错误码对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：DMA 与定时器联动 API（STM32F1 ↔ STM32L4/L4+ · R02-009） |
| [r02-cross-error-api-010.md](./r02-cross-error-api-010.md) | API 对照 | cross-error | 错误处理/返回码 API | 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：错误处理/返回码 API（STM32F1 ↔ RP2040 · R02-010） |
| [r02-cross-error-porting-001.md](./r02-cross-error-porting-001.md) | 移植/验证 | cross-error | 引脚复用与启动约束迁移 | 跨平台错误码对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——引脚复用与启动约束迁移（STM32F1 ↔ nRF54 · R02-001） |
| [r02-cross-error-porting-002.md](./r02-cross-error-porting-002.md) | 移植/验证 | cross-error | RTOS/SDK 适配迁移 | 跨平台错误码对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——RTOS/SDK 适配迁移（STM32F1 ↔ ATmega328P · R02-002） |
| [r02-cross-error-porting-003.md](./r02-cross-error-porting-003.md) | 移植/验证 | cross-error | 调试引脚与烧录接口迁移 | 跨平台错误码对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——调试引脚与烧录接口迁移（STM32F1 ↔ ATtiny · R02-003） |
| [r02-cross-error-porting-004.md](./r02-cross-error-porting-004.md) | 移植/验证 | cross-error | RTC/低功耗定时迁移 | 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——RTC/低功耗定时迁移（STM32F1 ↔ 经典 8051 · R02-004） |
| [r02-cross-error-porting-005.md](./r02-cross-error-porting-005.md) | 移植/验证 | cross-error | ADC/比较器迁移 | 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC/比较器迁移（STM32F1 ↔ STC8 · R02-005） |
| [r02-cross-error-porting-006.md](./r02-cross-error-porting-006.md) | 移植/验证 | cross-error | DMA/缓存一致性迁移 | 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——DMA/缓存一致性迁移（STM32F1 ↔ MSP430G2 LaunchPad · R02-006） |
| [r02-cross-error-porting-007.md](./r02-cross-error-porting-007.md) | 移植/验证 | cross-error | 错误码/日志语义迁移 | 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——错误码/日志语义迁移（STM32F1 ↔ MSP430F5529 · R02-007） |
| [r02-cross-error-porting-008.md](./r02-cross-error-porting-008.md) | 移植/验证 | cross-error | 看门狗/复位源迁移 | 跨平台错误码对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——看门狗/复位源迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-008） |
| [r02-cross-error-porting-009.md](./r02-cross-error-porting-009.md) | 移植/验证 | cross-error | 定时精度与分频迁移 | 跨平台错误码对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——定时精度与分频迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R02-009） |
| [r02-cross-peripheral-pinout-001.md](./r02-cross-peripheral-pinout-001.md) | 引脚映射 | cross-peripheral | GPIO 输入输出与上下拉 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ STM32F4 · R02-001） |
| [r02-cross-peripheral-pinout-002.md](./r02-cross-peripheral-pinout-002.md) | 引脚映射 | cross-peripheral | 中断引脚与边沿触发映射 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ STM32F1 · R02-002） |
| [r02-cross-peripheral-pinout-003.md](./r02-cross-peripheral-pinout-003.md) | 引脚映射 | cross-peripheral | 定时器通道与 PWM 输出引脚 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S3 ↔ STM32G4 · R02-003） |
| [r02-cross-peripheral-pinout-004.md](./r02-cross-peripheral-pinout-004.md) | 引脚映射 | cross-peripheral | 跨平台引脚复用与调试接口 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ STM32L4/L4+ · R02-004） |
| [r02-cross-peripheral-pinout-005.md](./r02-cross-peripheral-pinout-005.md) | 引脚映射 | cross-peripheral | 低功耗唤醒引脚 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ RP2040 · R02-005） |
| [r02-cross-peripheral-pinout-006.md](./r02-cross-peripheral-pinout-006.md) | 引脚映射 | cross-peripheral | 启动/Strapping 与复位引脚 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ RP2350 · R02-006） |
| [r02-cross-peripheral-pinout-007.md](./r02-cross-peripheral-pinout-007.md) | 引脚映射 | cross-peripheral | ADC/模拟输入与参考电压 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-S3 ↔ nRF52 · R02-007） |
| [r02-cross-peripheral-periph-001.md](./r02-cross-peripheral-periph-001.md) | 外设/寄存器 | cross-peripheral | 跨平台 PWM 通道配置对照 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ MSP430G2 LaunchPad · R02-001） |
| [r02-cross-peripheral-periph-002.md](./r02-cross-peripheral-periph-002.md) | 外设/寄存器 | cross-peripheral | 跨平台死区/刹车/安全停机对照 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32-S3 ↔ MSP430F5529 · R02-002） |
| [r02-cross-peripheral-periph-003.md](./r02-cross-peripheral-periph-003.md) | 外设/寄存器 | cross-peripheral | 低功耗模式与唤醒寄存器 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R02-003） |
| [r02-cross-peripheral-periph-004.md](./r02-cross-peripheral-periph-004.md) | 外设/寄存器 | cross-peripheral | 跨平台看门狗寄存器对照 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R02-004） |
| [r02-cross-peripheral-periph-005.md](./r02-cross-peripheral-periph-005.md) | 外设/寄存器 | cross-peripheral | 外设时钟使能与复位 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：外设时钟使能与复位（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R02-005） |
| [r02-cross-peripheral-periph-006.md](./r02-cross-peripheral-periph-006.md) | 外设/寄存器 | cross-peripheral | 跨平台引脚复用寄存器对照 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ ESP32-C3 · R02-006） |
| [r02-cross-peripheral-periph-007.md](./r02-cross-peripheral-periph-007.md) | 外设/寄存器 | cross-peripheral | 跨平台输入捕获/编码器对照 | 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ STM32F4 · R02-007） |
| [r02-cross-peripheral-periph-008.md](./r02-cross-peripheral-periph-008.md) | 外设/寄存器 | cross-peripheral | ADC/比较器触发与采样寄存器 | 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32 classic ↔ STM32F1 · R02-008） |
| [r02-cross-peripheral-wiring-001.md](./r02-cross-peripheral-wiring-001.md) | 模块接线 | cross-peripheral | 光敏/LDR 与 ADC 分压 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ nRF5340 · R02-001） |
| [r02-cross-peripheral-wiring-002.md](./r02-cross-peripheral-wiring-002.md) | 模块接线 | cross-peripheral | 1-Wire DS18B20 温度传感器 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ nRF54 · R02-002） |
| [r02-cross-peripheral-wiring-003.md](./r02-cross-peripheral-wiring-003.md) | 模块接线 | cross-peripheral | 电机驱动 A4988/TB6612 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ ATmega328P · R02-003） |
| [r02-cross-peripheral-wiring-004.md](./r02-cross-peripheral-wiring-004.md) | 模块接线 | cross-peripheral | 旋转编码器 + 定时器正交解码 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ ATtiny · R02-004） |
| [r02-cross-peripheral-wiring-005.md](./r02-cross-peripheral-wiring-005.md) | 模块接线 | cross-peripheral | 中断按键与低功耗唤醒 | 跨平台外设/寄存器对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ 经典 8051 · R02-005） |
| [r02-cross-peripheral-wiring-006.md](./r02-cross-peripheral-wiring-006.md) | 模块接线 | cross-peripheral | 多模块共地与电源分配 | 跨平台外设/寄存器对照｜ESP32 classic ↔ STC8 模块接线速查表：多模块共地与电源分配（ESP32 classic ↔ STC8 · R02-006） |
| [r02-cross-peripheral-toolchain-001.md](./r02-cross-peripheral-toolchain-001.md) | 工具链命令 | cross-peripheral | CMake/Kconfig 配置 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ STM32G4 · R02-001） |
| [r02-cross-peripheral-toolchain-002.md](./r02-cross-peripheral-toolchain-002.md) | 工具链命令 | cross-peripheral | OpenOCD/GDB 脚本 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ STM32L4/L4+ · R02-002） |
| [r02-cross-peripheral-toolchain-003.md](./r02-cross-peripheral-toolchain-003.md) | 工具链命令 | cross-peripheral | USB/串口设备权限排查 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：USB/串口设备权限排查（ESP32-C3 ↔ RP2040 · R02-003） |
| [r02-cross-peripheral-toolchain-004.md](./r02-cross-peripheral-toolchain-004.md) | 工具链命令 | cross-peripheral | 批量编译与复现构建 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：批量编译与复现构建（ESP32-C3 ↔ RP2350 · R02-004） |
| [r02-cross-peripheral-toolchain-005.md](./r02-cross-peripheral-toolchain-005.md) | 工具链命令 | cross-peripheral | 迁移后的工具链切换 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ nRF52 · R02-005） |
| [r02-cross-peripheral-toolchain-006.md](./r02-cross-peripheral-toolchain-006.md) | 工具链命令 | cross-peripheral | SDK 安装与版本检查 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SDK 安装与版本检查（ESP32-C3 ↔ nRF5340 · R02-006） |
| [r02-cross-peripheral-toolchain-007.md](./r02-cross-peripheral-toolchain-007.md) | 工具链命令 | cross-peripheral | 目标芯片/板级选择 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：目标芯片/板级选择（ESP32-C3 ↔ nRF54 · R02-007） |
| [r02-cross-peripheral-error-001.md](./r02-cross-peripheral-error-001.md) | 错误码 | cross-peripheral | 崩溃/HardFault/panic 对照 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：崩溃/HardFault/panic 对照（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R02-001） |
| [r02-cross-peripheral-error-002.md](./r02-cross-peripheral-error-002.md) | 错误码 | cross-peripheral | GPIO 输出无效/引脚占用 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R02-002） |
| [r02-cross-peripheral-error-003.md](./r02-cross-peripheral-error-003.md) | 错误码 | cross-peripheral | 中断不进与中断风暴 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：中断不进与中断风暴（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R02-003） |
| [r02-cross-peripheral-error-004.md](./r02-cross-peripheral-error-004.md) | 错误码 | cross-peripheral | 定时器/PWM 无输出 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ STM32F1 · R02-004） |
| [r02-cross-peripheral-error-005.md](./r02-cross-peripheral-error-005.md) | 错误码 | cross-peripheral | 时钟/波特率偏差 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：时钟/波特率偏差（STM32F4 ↔ STM32G4 · R02-005） |
| [r02-cross-peripheral-error-006.md](./r02-cross-peripheral-error-006.md) | 错误码 | cross-peripheral | 低功耗无法唤醒/电流偏高 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ STM32L4/L4+ · R02-006） |
| [r02-cross-peripheral-error-007.md](./r02-cross-peripheral-error-007.md) | 错误码 | cross-peripheral | 看门狗复位循环 | 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：看门狗复位循环（STM32F4 ↔ RP2040 · R02-007） |
| [r02-cross-peripheral-error-008.md](./r02-cross-peripheral-error-008.md) | 错误码 | cross-peripheral | 烧录/下载连接失败 | 跨平台外设/寄存器对照｜STM32F4 ↔ RP2350 错误码速查表：烧录/下载连接失败（STM32F4 ↔ RP2350 · R02-008） |
| [r02-cross-peripheral-api-001.md](./r02-cross-peripheral-api-001.md) | API 对照 | cross-peripheral | 低功耗进入与唤醒 API | 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ 经典 8051 · R02-001） |
| [r02-cross-peripheral-api-002.md](./r02-cross-peripheral-api-002.md) | API 对照 | cross-peripheral | 看门狗 API | 跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：看门狗 API（STM32F4 ↔ STC8 · R02-002） |
| [r02-cross-peripheral-api-003.md](./r02-cross-peripheral-api-003.md) | API 对照 | cross-peripheral | RTC/低功耗定时 API | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ MSP430G2 LaunchPad · R02-003） |
| [r02-cross-peripheral-api-004.md](./r02-cross-peripheral-api-004.md) | API 对照 | cross-peripheral | 外设时钟配置 API | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：外设时钟配置 API（STM32F4 ↔ MSP430F5529 · R02-004） |
| [r02-cross-peripheral-api-005.md](./r02-cross-peripheral-api-005.md) | API 对照 | cross-peripheral | GPIO 复用/引脚配置 API | 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：GPIO 复用/引脚配置 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R02-005） |
| [r02-cross-peripheral-api-006.md](./r02-cross-peripheral-api-006.md) | API 对照 | cross-peripheral | 跨平台中断优先级 API 对照 | 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：跨平台中断优先级 API 对照（STM32F4 ↔ RK3568/RK3566/RK3588 · R02-006） |
| [r02-cross-peripheral-api-007.md](./r02-cross-peripheral-api-007.md) | API 对照 | cross-peripheral | 延时/系统时基 API | 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：延时/系统时基 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R02-007） |
| [r02-cross-peripheral-api-008.md](./r02-cross-peripheral-api-008.md) | API 对照 | cross-peripheral | ADC 触发定时器 API | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32G4 API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ STM32G4 · R02-008） |
| [r02-cross-peripheral-api-009.md](./r02-cross-peripheral-api-009.md) | API 对照 | cross-peripheral | DMA 与定时器联动 API | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：DMA 与定时器联动 API（STM32F1 ↔ STM32L4/L4+ · R02-009） |
| [r02-cross-peripheral-api-010.md](./r02-cross-peripheral-api-010.md) | API 对照 | cross-peripheral | 错误处理/返回码 API | 跨平台外设/寄存器对照｜STM32F1 ↔ RP2040 API 对照速查表：错误处理/返回码 API（STM32F1 ↔ RP2040 · R02-010） |
| [r02-cross-peripheral-porting-001.md](./r02-cross-peripheral-porting-001.md) | 移植/验证 | cross-peripheral | 引脚复用与启动约束迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——引脚复用与启动约束迁移（STM32F1 ↔ nRF54 · R02-001） |
| [r02-cross-peripheral-porting-002.md](./r02-cross-peripheral-porting-002.md) | 移植/验证 | cross-peripheral | RTOS/SDK 适配迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——RTOS/SDK 适配迁移（STM32F1 ↔ ATmega328P · R02-002） |
| [r02-cross-peripheral-porting-003.md](./r02-cross-peripheral-porting-003.md) | 移植/验证 | cross-peripheral | 调试引脚与烧录接口迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——调试引脚与烧录接口迁移（STM32F1 ↔ ATtiny · R02-003） |
| [r02-cross-peripheral-porting-004.md](./r02-cross-peripheral-porting-004.md) | 移植/验证 | cross-peripheral | RTC/低功耗定时迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——RTC/低功耗定时迁移（STM32F1 ↔ 经典 8051 · R02-004） |
| [r02-cross-peripheral-porting-005.md](./r02-cross-peripheral-porting-005.md) | 移植/验证 | cross-peripheral | ADC/比较器迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC/比较器迁移（STM32F1 ↔ STC8 · R02-005） |
| [r02-cross-peripheral-porting-006.md](./r02-cross-peripheral-porting-006.md) | 移植/验证 | cross-peripheral | DMA/缓存一致性迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——DMA/缓存一致性迁移（STM32F1 ↔ MSP430G2 LaunchPad · R02-006） |
| [r02-cross-peripheral-porting-007.md](./r02-cross-peripheral-porting-007.md) | 移植/验证 | cross-peripheral | 错误码/日志语义迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——错误码/日志语义迁移（STM32F1 ↔ MSP430F5529 · R02-007） |
| [r02-cross-peripheral-porting-008.md](./r02-cross-peripheral-porting-008.md) | 移植/验证 | cross-peripheral | 看门狗/复位源迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——看门狗/复位源迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-008） |
| [r02-cross-peripheral-porting-009.md](./r02-cross-peripheral-porting-009.md) | 移植/验证 | cross-peripheral | 定时精度与分频迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——定时精度与分频迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R02-009） |
| [r02-cross-pin-pinout-001.md](./r02-cross-pin-pinout-001.md) | 引脚映射 | cross-pin | GPIO 输入输出与上下拉 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ STM32F1 · R02-001） |
| [r02-cross-pin-pinout-002.md](./r02-cross-pin-pinout-002.md) | 引脚映射 | cross-pin | 中断引脚与边沿触发映射 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ STM32G4 · R02-002） |
| [r02-cross-pin-pinout-003.md](./r02-cross-pin-pinout-003.md) | 引脚映射 | cross-pin | 定时器通道与 PWM 输出引脚 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S3 ↔ STM32L4/L4+ · R02-003） |
| [r02-cross-pin-pinout-004.md](./r02-cross-pin-pinout-004.md) | 引脚映射 | cross-pin | 跨平台引脚复用与调试接口 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ RP2040 · R02-004） |
| [r02-cross-pin-pinout-005.md](./r02-cross-pin-pinout-005.md) | 引脚映射 | cross-pin | 低功耗唤醒引脚 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ RP2350 · R02-005） |
| [r02-cross-pin-pinout-006.md](./r02-cross-pin-pinout-006.md) | 引脚映射 | cross-pin | 启动/Strapping 与复位引脚 | 跨平台引脚复用与电气｜ESP32-S3 ↔ nRF52 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ nRF52 · R02-006） |
| [r02-cross-pin-pinout-007.md](./r02-cross-pin-pinout-007.md) | 引脚映射 | cross-pin | ADC/模拟输入与参考电压 | 跨平台引脚复用与电气｜ESP32-S3 ↔ nRF5340 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-S3 ↔ nRF5340 · R02-007） |
| [r02-cross-pin-periph-001.md](./r02-cross-pin-periph-001.md) | 外设/寄存器 | cross-pin | 跨平台 PWM 通道配置对照 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ MSP430F5529 · R02-001） |
| [r02-cross-pin-periph-002.md](./r02-cross-pin-periph-002.md) | 外设/寄存器 | cross-pin | 跨平台死区/刹车/安全停机对照 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R02-002） |
| [r02-cross-pin-periph-003.md](./r02-cross-pin-periph-003.md) | 外设/寄存器 | cross-pin | 低功耗模式与唤醒寄存器 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R02-003） |
| [r02-cross-pin-periph-004.md](./r02-cross-pin-periph-004.md) | 外设/寄存器 | cross-pin | 跨平台看门狗寄存器对照 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R02-004） |
| [r02-cross-pin-periph-005.md](./r02-cross-pin-periph-005.md) | 外设/寄存器 | cross-pin | 外设时钟使能与复位 | 跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：外设时钟使能与复位（ESP32 classic ↔ ESP32-C3 · R02-005） |
| [r02-cross-pin-periph-006.md](./r02-cross-pin-periph-006.md) | 外设/寄存器 | cross-pin | 跨平台引脚复用寄存器对照 | 跨平台引脚复用与电气｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32F4 · R02-006） |
| [r02-cross-pin-periph-007.md](./r02-cross-pin-periph-007.md) | 外设/寄存器 | cross-pin | 跨平台输入捕获/编码器对照 | 跨平台引脚复用与电气｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ STM32F1 · R02-007） |
| [r02-cross-pin-wiring-001.md](./r02-cross-pin-wiring-001.md) | 模块接线 | cross-pin | 光敏/LDR 与 ADC 分压 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ nRF54 · R02-001） |
| [r02-cross-pin-wiring-002.md](./r02-cross-pin-wiring-002.md) | 模块接线 | cross-pin | 1-Wire DS18B20 温度传感器 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ ATmega328P · R02-002） |
| [r02-cross-pin-wiring-003.md](./r02-cross-pin-wiring-003.md) | 模块接线 | cross-pin | 电机驱动 A4988/TB6612 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ ATtiny · R02-003） |
| [r02-cross-pin-wiring-004.md](./r02-cross-pin-wiring-004.md) | 模块接线 | cross-pin | 旋转编码器 + 定时器正交解码 | 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ 经典 8051 · R02-004） |
| [r02-cross-pin-wiring-005.md](./r02-cross-pin-wiring-005.md) | 模块接线 | cross-pin | 中断按键与低功耗唤醒 | 跨平台引脚复用与电气｜ESP32 classic ↔ STC8 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ STC8 · R02-005） |
| [r02-cross-pin-wiring-006.md](./r02-cross-pin-wiring-006.md) | 模块接线 | cross-pin | 多模块共地与电源分配 | 跨平台引脚复用与电气｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：多模块共地与电源分配（ESP32 classic ↔ MSP430G2 LaunchPad · R02-006） |
| [r02-cross-pin-toolchain-001.md](./r02-cross-pin-toolchain-001.md) | 工具链命令 | cross-pin | CMake/Kconfig 配置 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ STM32L4/L4+ · R02-001） |
| [r02-cross-pin-toolchain-002.md](./r02-cross-pin-toolchain-002.md) | 工具链命令 | cross-pin | OpenOCD/GDB 脚本 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ RP2040 · R02-002） |
| [r02-cross-pin-toolchain-003.md](./r02-cross-pin-toolchain-003.md) | 工具链命令 | cross-pin | USB/串口设备权限排查 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：USB/串口设备权限排查（ESP32-C3 ↔ RP2350 · R02-003） |
| [r02-cross-pin-toolchain-004.md](./r02-cross-pin-toolchain-004.md) | 工具链命令 | cross-pin | 批量编译与复现构建 | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：批量编译与复现构建（ESP32-C3 ↔ nRF52 · R02-004） |
| [r02-cross-pin-toolchain-005.md](./r02-cross-pin-toolchain-005.md) | 工具链命令 | cross-pin | 迁移后的工具链切换 | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF5340 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ nRF5340 · R02-005） |
| [r02-cross-pin-toolchain-006.md](./r02-cross-pin-toolchain-006.md) | 工具链命令 | cross-pin | SDK 安装与版本检查 | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF54 工具链命令速查表：SDK 安装与版本检查（ESP32-C3 ↔ nRF54 · R02-006） |
| [r02-cross-pin-error-001.md](./r02-cross-pin-error-001.md) | 错误码 | cross-pin | 崩溃/HardFault/panic 对照 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：崩溃/HardFault/panic 对照（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R02-001） |
| [r02-cross-pin-error-002.md](./r02-cross-pin-error-002.md) | 错误码 | cross-pin | GPIO 输出无效/引脚占用 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R02-002） |
| [r02-cross-pin-error-003.md](./r02-cross-pin-error-003.md) | 错误码 | cross-pin | 中断不进与中断风暴 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：中断不进与中断风暴（STM32F4 ↔ STM32F1 · R02-003） |
| [r02-cross-pin-error-004.md](./r02-cross-pin-error-004.md) | 错误码 | cross-pin | 定时器/PWM 无输出 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32G4 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ STM32G4 · R02-004） |
| [r02-cross-pin-error-005.md](./r02-cross-pin-error-005.md) | 错误码 | cross-pin | 时钟/波特率偏差 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：时钟/波特率偏差（STM32F4 ↔ STM32L4/L4+ · R02-005） |
| [r02-cross-pin-error-006.md](./r02-cross-pin-error-006.md) | 错误码 | cross-pin | 低功耗无法唤醒/电流偏高 | 跨平台引脚复用与电气｜STM32F4 ↔ RP2040 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ RP2040 · R02-006） |
| [r02-cross-pin-error-007.md](./r02-cross-pin-error-007.md) | 错误码 | cross-pin | 看门狗复位循环 | 跨平台引脚复用与电气｜STM32F4 ↔ RP2350 错误码速查表：看门狗复位循环（STM32F4 ↔ RP2350 · R02-007） |
| [r02-cross-pin-api-001.md](./r02-cross-pin-api-001.md) | API 对照 | cross-pin | 低功耗进入与唤醒 API | 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ STC8 · R02-001） |
| [r02-cross-pin-api-002.md](./r02-cross-pin-api-002.md) | API 对照 | cross-pin | 看门狗 API | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：看门狗 API（STM32F4 ↔ MSP430G2 LaunchPad · R02-002） |
| [r02-cross-pin-api-003.md](./r02-cross-pin-api-003.md) | API 对照 | cross-pin | RTC/低功耗定时 API | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ MSP430F5529 · R02-003） |
| [r02-cross-pin-api-004.md](./r02-cross-pin-api-004.md) | API 对照 | cross-pin | 外设时钟配置 API | 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：外设时钟配置 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R02-004） |
| [r02-cross-pin-api-005.md](./r02-cross-pin-api-005.md) | API 对照 | cross-pin | GPIO 复用/引脚配置 API | 跨平台引脚复用与电气｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：GPIO 复用/引脚配置 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R02-005） |
| [r02-cross-pin-api-006.md](./r02-cross-pin-api-006.md) | API 对照 | cross-pin | 跨平台中断优先级 API 对照 | 跨平台引脚复用与电气｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：跨平台中断优先级 API 对照（STM32F4 ↔ 全志 H3/H6/A64/D1 · R02-006） |
| [r02-cross-pin-api-007.md](./r02-cross-pin-api-007.md) | API 对照 | cross-pin | 延时/系统时基 API | 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：延时/系统时基 API（STM32F1 ↔ STM32G4 · R02-007） |
| [r02-cross-pin-api-008.md](./r02-cross-pin-api-008.md) | API 对照 | cross-pin | ADC 触发定时器 API | 跨平台引脚复用与电气｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ STM32L4/L4+ · R02-008） |
| [r02-cross-pin-api-009.md](./r02-cross-pin-api-009.md) | API 对照 | cross-pin | DMA 与定时器联动 API | 跨平台引脚复用与电气｜STM32F1 ↔ RP2040 API 对照速查表：DMA 与定时器联动 API（STM32F1 ↔ RP2040 · R02-009） |
| [r02-cross-pin-porting-001.md](./r02-cross-pin-porting-001.md) | 移植/验证 | cross-pin | 引脚复用与启动约束迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——引脚复用与启动约束迁移（STM32F1 ↔ ATmega328P · R02-001） |
| [r02-cross-pin-porting-002.md](./r02-cross-pin-porting-002.md) | 移植/验证 | cross-pin | RTOS/SDK 适配迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——RTOS/SDK 适配迁移（STM32F1 ↔ ATtiny · R02-002） |
| [r02-cross-pin-porting-003.md](./r02-cross-pin-porting-003.md) | 移植/验证 | cross-pin | 调试引脚与烧录接口迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——调试引脚与烧录接口迁移（STM32F1 ↔ 经典 8051 · R02-003） |
| [r02-cross-pin-porting-004.md](./r02-cross-pin-porting-004.md) | 移植/验证 | cross-pin | RTC/低功耗定时迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——RTC/低功耗定时迁移（STM32F1 ↔ STC8 · R02-004） |
| [r02-cross-pin-porting-005.md](./r02-cross-pin-porting-005.md) | 移植/验证 | cross-pin | ADC/比较器迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——ADC/比较器迁移（STM32F1 ↔ MSP430G2 LaunchPad · R02-005） |
| [r02-cross-pin-porting-006.md](./r02-cross-pin-porting-006.md) | 移植/验证 | cross-pin | DMA/缓存一致性迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——DMA/缓存一致性迁移（STM32F1 ↔ MSP430F5529 · R02-006） |
| [r02-cross-pin-porting-007.md](./r02-cross-pin-porting-007.md) | 移植/验证 | cross-pin | 错误码/日志语义迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——错误码/日志语义迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-007） |
| [r02-cross-pin-porting-008.md](./r02-cross-pin-porting-008.md) | 移植/验证 | cross-pin | 看门狗/复位源迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——看门狗/复位源迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R02-008） |
| [r02-cross-porting-pinout-001.md](./r02-cross-porting-pinout-001.md) | 引脚映射 | cross-porting | GPIO 输入输出与上下拉 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ RP2040 · R02-001） |
| [r02-cross-porting-pinout-002.md](./r02-cross-porting-pinout-002.md) | 引脚映射 | cross-porting | 中断引脚与边沿触发映射 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ RP2350 · R02-002） |
| [r02-cross-porting-pinout-003.md](./r02-cross-porting-pinout-003.md) | 引脚映射 | cross-porting | 定时器通道与 PWM 输出引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S3 ↔ nRF52 · R02-003） |
| [r02-cross-porting-pinout-004.md](./r02-cross-porting-pinout-004.md) | 引脚映射 | cross-porting | 跨平台引脚复用与调试接口 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ nRF5340 · R02-004） |
| [r02-cross-porting-pinout-005.md](./r02-cross-porting-pinout-005.md) | 引脚映射 | cross-porting | 低功耗唤醒引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ nRF54 · R02-005） |
| [r02-cross-porting-pinout-006.md](./r02-cross-porting-pinout-006.md) | 引脚映射 | cross-porting | 启动/Strapping 与复位引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ ATmega328P · R02-006） |
| [r02-cross-porting-pinout-007.md](./r02-cross-porting-pinout-007.md) | 引脚映射 | cross-porting | ADC/模拟输入与参考电压 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ ATtiny 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-S3 ↔ ATtiny · R02-007） |
| [r02-cross-porting-pinout-008.md](./r02-cross-porting-pinout-008.md) | 引脚映射 | cross-porting | I2C/SPI/UART 复用引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-S3 ↔ 经典 8051 · R02-008） |
| [r02-cross-porting-periph-001.md](./r02-cross-porting-periph-001.md) | 外设/寄存器 | cross-porting | 跨平台 PWM 通道配置对照 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R02-001） |
| [r02-cross-porting-periph-002.md](./r02-cross-porting-periph-002.md) | 外设/寄存器 | cross-porting | 跨平台死区/刹车/安全停机对照 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32 classic ↔ ESP32-C3 · R02-002） |
| [r02-cross-porting-periph-003.md](./r02-cross-porting-periph-003.md) | 外设/寄存器 | cross-porting | 低功耗模式与唤醒寄存器 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32 classic ↔ STM32F4 · R02-003） |
| [r02-cross-porting-periph-004.md](./r02-cross-porting-periph-004.md) | 外设/寄存器 | cross-porting | 跨平台看门狗寄存器对照 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32 classic ↔ STM32F1 · R02-004） |
| [r02-cross-porting-periph-005.md](./r02-cross-porting-periph-005.md) | 外设/寄存器 | cross-porting | 外设时钟使能与复位 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：外设时钟使能与复位（ESP32 classic ↔ STM32G4 · R02-005） |
| [r02-cross-porting-periph-006.md](./r02-cross-porting-periph-006.md) | 外设/寄存器 | cross-porting | 跨平台引脚复用寄存器对照 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32L4/L4+ · R02-006） |
| [r02-cross-porting-periph-007.md](./r02-cross-porting-periph-007.md) | 外设/寄存器 | cross-porting | 跨平台输入捕获/编码器对照 | 跨平台移植指南+验证清单｜ESP32 classic ↔ RP2040 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ RP2040 · R02-007） |
| [r02-cross-porting-periph-008.md](./r02-cross-porting-periph-008.md) | 外设/寄存器 | cross-porting | ADC/比较器触发与采样寄存器 | 跨平台移植指南+验证清单｜ESP32 classic ↔ RP2350 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32 classic ↔ RP2350 · R02-008） |
| [r02-cross-porting-periph-009.md](./r02-cross-porting-periph-009.md) | 外设/寄存器 | cross-porting | RTC/低功耗定时器对照 | 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF52 外设/寄存器速查表：RTC/低功耗定时器对照（ESP32 classic ↔ nRF52 · R02-009） |
| [r02-cross-porting-wiring-001.md](./r02-cross-porting-wiring-001.md) | 模块接线 | cross-porting | 光敏/LDR 与 ADC 分压 | 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ 经典 8051 · R02-001） |
| [r02-cross-porting-wiring-002.md](./r02-cross-porting-wiring-002.md) | 模块接线 | cross-porting | 1-Wire DS18B20 温度传感器 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ STC8 · R02-002） |
| [r02-cross-porting-wiring-003.md](./r02-cross-porting-wiring-003.md) | 模块接线 | cross-porting | 电机驱动 A4988/TB6612 | 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ MSP430G2 LaunchPad · R02-003） |
| [r02-cross-porting-wiring-004.md](./r02-cross-porting-wiring-004.md) | 模块接线 | cross-porting | 旋转编码器 + 定时器正交解码 | 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430F5529 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ MSP430F5529 · R02-004） |
| [r02-cross-porting-wiring-005.md](./r02-cross-porting-wiring-005.md) | 模块接线 | cross-porting | 中断按键与低功耗唤醒 | 跨平台移植指南+验证清单｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ 树莓派 3/4/5/Zero · R02-005） |
| [r02-cross-porting-wiring-006.md](./r02-cross-porting-wiring-006.md) | 模块接线 | cross-porting | 多模块共地与电源分配 | 跨平台移植指南+验证清单｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：多模块共地与电源分配（ESP32 classic ↔ RK3568/RK3566/RK3588 · R02-006） |
| [r02-cross-porting-toolchain-001.md](./r02-cross-porting-toolchain-001.md) | 工具链命令 | cross-porting | CMake/Kconfig 配置 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ nRF52 · R02-001） |
| [r02-cross-porting-toolchain-002.md](./r02-cross-porting-toolchain-002.md) | 工具链命令 | cross-porting | OpenOCD/GDB 脚本 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ nRF5340 · R02-002） |
| [r02-cross-porting-toolchain-003.md](./r02-cross-porting-toolchain-003.md) | 工具链命令 | cross-porting | USB/串口设备权限排查 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54 工具链命令速查表：USB/串口设备权限排查（ESP32-C3 ↔ nRF54 · R02-003） |
| [r02-cross-porting-toolchain-004.md](./r02-cross-porting-toolchain-004.md) | 工具链命令 | cross-porting | 批量编译与复现构建 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：批量编译与复现构建（ESP32-C3 ↔ ATmega328P · R02-004） |
| [r02-cross-porting-toolchain-005.md](./r02-cross-porting-toolchain-005.md) | 工具链命令 | cross-porting | 迁移后的工具链切换 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATtiny 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ ATtiny · R02-005） |
| [r02-cross-porting-toolchain-006.md](./r02-cross-porting-toolchain-006.md) | 工具链命令 | cross-porting | SDK 安装与版本检查 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：SDK 安装与版本检查（ESP32-C3 ↔ 经典 8051 · R02-006） |
| [r02-cross-porting-toolchain-007.md](./r02-cross-porting-toolchain-007.md) | 工具链命令 | cross-porting | 目标芯片/板级选择 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ STC8 工具链命令速查表：目标芯片/板级选择（ESP32-C3 ↔ STC8 · R02-007） |
| [r02-cross-porting-error-001.md](./r02-cross-porting-error-001.md) | 错误码 | cross-porting | 崩溃/HardFault/panic 对照 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：崩溃/HardFault/panic 对照（STM32F4 ↔ STM32G4 · R02-001） |
| [r02-cross-porting-error-002.md](./r02-cross-porting-error-002.md) | 错误码 | cross-porting | GPIO 输出无效/引脚占用 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：GPIO 输出无效/引脚占用（STM32F4 ↔ STM32L4/L4+ · R02-002） |
| [r02-cross-porting-error-003.md](./r02-cross-porting-error-003.md) | 错误码 | cross-porting | 中断不进与中断风暴 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：中断不进与中断风暴（STM32F4 ↔ RP2040 · R02-003） |
| [r02-cross-porting-error-004.md](./r02-cross-porting-error-004.md) | 错误码 | cross-porting | 定时器/PWM 无输出 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ RP2350 · R02-004） |
| [r02-cross-porting-error-005.md](./r02-cross-porting-error-005.md) | 错误码 | cross-porting | 时钟/波特率偏差 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：时钟/波特率偏差（STM32F4 ↔ nRF52 · R02-005） |
| [r02-cross-porting-error-006.md](./r02-cross-porting-error-006.md) | 错误码 | cross-porting | 低功耗无法唤醒/电流偏高 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ nRF5340 · R02-006） |
| [r02-cross-porting-error-007.md](./r02-cross-porting-error-007.md) | 错误码 | cross-porting | 看门狗复位循环 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF54 错误码速查表：看门狗复位循环（STM32F4 ↔ nRF54 · R02-007） |
| [r02-cross-porting-error-008.md](./r02-cross-porting-error-008.md) | 错误码 | cross-porting | 烧录/下载连接失败 | 跨平台移植指南+验证清单｜STM32F4 ↔ ATmega328P 错误码速查表：烧录/下载连接失败（STM32F4 ↔ ATmega328P · R02-008） |
| [r02-cross-porting-error-009.md](./r02-cross-porting-error-009.md) | 错误码 | cross-porting | Flash/FRAM/EEPROM 读写错误 | 跨平台移植指南+验证清单｜STM32F4 ↔ ATtiny 错误码速查表：Flash/FRAM/EEPROM 读写错误（STM32F4 ↔ ATtiny · R02-009） |
| [r02-cross-porting-api-001.md](./r02-cross-porting-api-001.md) | API 对照 | cross-porting | 低功耗进入与唤醒 API | 跨平台移植指南+验证清单｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R02-001） |
| [r02-cross-porting-api-002.md](./r02-cross-porting-api-002.md) | API 对照 | cross-porting | 看门狗 API | 跨平台移植指南+验证清单｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：看门狗 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R02-002） |
| [r02-cross-porting-api-003.md](./r02-cross-porting-api-003.md) | API 对照 | cross-porting | RTC/低功耗定时 API | 跨平台移植指南+验证清单｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R02-003） |
| [r02-cross-porting-api-004.md](./r02-cross-porting-api-004.md) | API 对照 | cross-porting | 外设时钟配置 API | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：外设时钟配置 API（STM32F1 ↔ STM32G4 · R02-004） |
| [r02-cross-porting-api-005.md](./r02-cross-porting-api-005.md) | API 对照 | cross-porting | GPIO 复用/引脚配置 API | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：GPIO 复用/引脚配置 API（STM32F1 ↔ STM32L4/L4+ · R02-005） |
| [r02-cross-porting-api-006.md](./r02-cross-porting-api-006.md) | API 对照 | cross-porting | 跨平台中断优先级 API 对照 | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：跨平台中断优先级 API 对照（STM32F1 ↔ RP2040 · R02-006） |
| [r02-cross-porting-api-007.md](./r02-cross-porting-api-007.md) | API 对照 | cross-porting | 延时/系统时基 API | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：延时/系统时基 API（STM32F1 ↔ RP2350 · R02-007） |
| [r02-cross-porting-api-008.md](./r02-cross-porting-api-008.md) | API 对照 | cross-porting | ADC 触发定时器 API | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ nRF52 · R02-008） |
| [r02-cross-porting-api-009.md](./r02-cross-porting-api-009.md) | API 对照 | cross-porting | DMA 与定时器联动 API | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF5340 API 对照速查表：DMA 与定时器联动 API（STM32F1 ↔ nRF5340 · R02-009） |
| [r02-cross-porting-api-010.md](./r02-cross-porting-api-010.md) | API 对照 | cross-porting | 错误处理/返回码 API | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF54 API 对照速查表：错误处理/返回码 API（STM32F1 ↔ nRF54 · R02-010） |
| [r02-cross-porting-api-011.md](./r02-cross-porting-api-011.md) | API 对照 | cross-porting | 不同 SDK 版本 API 差异 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P API 对照速查表：不同 SDK 版本 API 差异（STM32F1 ↔ ATmega328P · R02-011） |
| [r02-cross-porting-porting-001.md](./r02-cross-porting-porting-001.md) | 移植/验证 | cross-porting | 引脚复用与启动约束迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——引脚复用与启动约束迁移（STM32F1 ↔ STC8 · R02-001） |
| [r02-cross-porting-porting-002.md](./r02-cross-porting-porting-002.md) | 移植/验证 | cross-porting | RTOS/SDK 适配迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32F1 ↔ MSP430G2 LaunchPad · R02-002） |
| [r02-cross-porting-porting-003.md](./r02-cross-porting-porting-003.md) | 移植/验证 | cross-porting | 调试引脚与烧录接口迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——调试引脚与烧录接口迁移（STM32F1 ↔ MSP430F5529 · R02-003） |
| [r02-cross-porting-porting-004.md](./r02-cross-porting-porting-004.md) | 移植/验证 | cross-porting | RTC/低功耗定时迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——RTC/低功耗定时迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-004） |
| [r02-cross-porting-porting-005.md](./r02-cross-porting-porting-005.md) | 移植/验证 | cross-porting | ADC/比较器迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——ADC/比较器迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R02-005） |
| [r02-cross-porting-porting-006.md](./r02-cross-porting-porting-006.md) | 移植/验证 | cross-porting | DMA/缓存一致性迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——DMA/缓存一致性迁移（STM32F1 ↔ 全志 H3/H6/A64/D1 · R02-006） |
| [r02-cross-porting-porting-007.md](./r02-cross-porting-porting-007.md) | 移植/验证 | cross-porting | 错误码/日志语义迁移 | 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——错误码/日志语义迁移（STM32G4 ↔ STM32L4/L4+ · R02-007） |
| [r02-cross-porting-porting-008.md](./r02-cross-porting-porting-008.md) | 移植/验证 | cross-porting | 看门狗/复位源迁移 | 跨平台移植指南+验证清单｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——看门狗/复位源迁移（STM32G4 ↔ RP2040 · R02-008） |
| [r02-cross-porting-porting-009.md](./r02-cross-porting-porting-009.md) | 移植/验证 | cross-porting | 定时精度与分频迁移 | 跨平台移植指南+验证清单｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——定时精度与分频迁移（STM32G4 ↔ RP2350 · R02-009） |
| [r02-cross-porting-porting-010.md](./r02-cross-porting-porting-010.md) | 移植/验证 | cross-porting | 量产与可制造性迁移 | 跨平台移植指南+验证清单｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——量产与可制造性迁移（STM32G4 ↔ nRF52 · R02-010） |
| [r02-cross-toolchain-pinout-001.md](./r02-cross-toolchain-pinout-001.md) | 引脚映射 | cross-toolchain | GPIO 输入输出与上下拉 | 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ STM32G4 · R02-001） |
| [r02-cross-toolchain-pinout-002.md](./r02-cross-toolchain-pinout-002.md) | 引脚映射 | cross-toolchain | 中断引脚与边沿触发映射 | 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ STM32L4/L4+ · R02-002） |
| [r02-cross-toolchain-pinout-003.md](./r02-cross-toolchain-pinout-003.md) | 引脚映射 | cross-toolchain | 定时器通道与 PWM 输出引脚 | 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S3 ↔ RP2040 · R02-003） |
| [r02-cross-toolchain-pinout-004.md](./r02-cross-toolchain-pinout-004.md) | 引脚映射 | cross-toolchain | 跨平台引脚复用与调试接口 | 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ RP2350 · R02-004） |
| [r02-cross-toolchain-pinout-005.md](./r02-cross-toolchain-pinout-005.md) | 引脚映射 | cross-toolchain | 低功耗唤醒引脚 | 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ nRF52 · R02-005） |
| [r02-cross-toolchain-pinout-006.md](./r02-cross-toolchain-pinout-006.md) | 引脚映射 | cross-toolchain | 启动/Strapping 与复位引脚 | 跨平台工具链命令｜ESP32-S3 ↔ nRF5340 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ nRF5340 · R02-006） |
| [r02-cross-toolchain-periph-001.md](./r02-cross-toolchain-periph-001.md) | 外设/寄存器 | cross-toolchain | 跨平台 PWM 通道配置对照 | 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R02-001） |
| [r02-cross-toolchain-periph-002.md](./r02-cross-toolchain-periph-002.md) | 外设/寄存器 | cross-toolchain | 跨平台死区/刹车/安全停机对照 | 跨平台工具链命令｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R02-002） |
| [r02-cross-toolchain-periph-003.md](./r02-cross-toolchain-periph-003.md) | 外设/寄存器 | cross-toolchain | 低功耗模式与唤醒寄存器 | 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R02-003） |
| [r02-cross-toolchain-periph-004.md](./r02-cross-toolchain-periph-004.md) | 外设/寄存器 | cross-toolchain | 跨平台看门狗寄存器对照 | 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32 classic ↔ ESP32-C3 · R02-004） |
| [r02-cross-toolchain-periph-005.md](./r02-cross-toolchain-periph-005.md) | 外设/寄存器 | cross-toolchain | 外设时钟使能与复位 | 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：外设时钟使能与复位（ESP32 classic ↔ STM32F4 · R02-005） |
| [r02-cross-toolchain-periph-006.md](./r02-cross-toolchain-periph-006.md) | 外设/寄存器 | cross-toolchain | 跨平台引脚复用寄存器对照 | 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32F1 · R02-006） |
| [r02-cross-toolchain-periph-007.md](./r02-cross-toolchain-periph-007.md) | 外设/寄存器 | cross-toolchain | 跨平台输入捕获/编码器对照 | 跨平台工具链命令｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ STM32G4 · R02-007） |
| [r02-cross-toolchain-wiring-001.md](./r02-cross-toolchain-wiring-001.md) | 模块接线 | cross-toolchain | 光敏/LDR 与 ADC 分压 | 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ ATmega328P · R02-001） |
| [r02-cross-toolchain-wiring-002.md](./r02-cross-toolchain-wiring-002.md) | 模块接线 | cross-toolchain | 1-Wire DS18B20 温度传感器 | 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ ATtiny · R02-002） |
| [r02-cross-toolchain-wiring-003.md](./r02-cross-toolchain-wiring-003.md) | 模块接线 | cross-toolchain | 电机驱动 A4988/TB6612 | 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ 经典 8051 · R02-003） |
| [r02-cross-toolchain-wiring-004.md](./r02-cross-toolchain-wiring-004.md) | 模块接线 | cross-toolchain | 旋转编码器 + 定时器正交解码 | 跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ STC8 · R02-004） |
| [r02-cross-toolchain-wiring-005.md](./r02-cross-toolchain-wiring-005.md) | 模块接线 | cross-toolchain | 中断按键与低功耗唤醒 | 跨平台工具链命令｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ MSP430G2 LaunchPad · R02-005） |
| [r02-cross-toolchain-toolchain-001.md](./r02-cross-toolchain-toolchain-001.md) | 工具链命令 | cross-toolchain | CMake/Kconfig 配置 | 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ RP2040 · R02-001） |
| [r02-cross-toolchain-toolchain-002.md](./r02-cross-toolchain-toolchain-002.md) | 工具链命令 | cross-toolchain | OpenOCD/GDB 脚本 | 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ RP2350 · R02-002） |
| [r02-cross-toolchain-toolchain-003.md](./r02-cross-toolchain-toolchain-003.md) | 工具链命令 | cross-toolchain | USB/串口设备权限排查 | 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：USB/串口设备权限排查（ESP32-C3 ↔ nRF52 · R02-003） |
| [r02-cross-toolchain-toolchain-004.md](./r02-cross-toolchain-toolchain-004.md) | 工具链命令 | cross-toolchain | 批量编译与复现构建 | 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：批量编译与复现构建（ESP32-C3 ↔ nRF5340 · R02-004） |
| [r02-cross-toolchain-toolchain-005.md](./r02-cross-toolchain-toolchain-005.md) | 工具链命令 | cross-toolchain | 迁移后的工具链切换 | 跨平台工具链命令｜ESP32-C3 ↔ nRF54 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ nRF54 · R02-005） |
| [r02-cross-toolchain-toolchain-006.md](./r02-cross-toolchain-toolchain-006.md) | 工具链命令 | cross-toolchain | SDK 安装与版本检查 | 跨平台工具链命令｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：SDK 安装与版本检查（ESP32-C3 ↔ ATmega328P · R02-006） |
| [r02-cross-toolchain-error-001.md](./r02-cross-toolchain-error-001.md) | 错误码 | cross-toolchain | 崩溃/HardFault/panic 对照 | 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：崩溃/HardFault/panic 对照（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R02-001） |
| [r02-cross-toolchain-error-002.md](./r02-cross-toolchain-error-002.md) | 错误码 | cross-toolchain | GPIO 输出无效/引脚占用 | 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：GPIO 输出无效/引脚占用（STM32F4 ↔ STM32F1 · R02-002） |
| [r02-cross-toolchain-error-003.md](./r02-cross-toolchain-error-003.md) | 错误码 | cross-toolchain | 中断不进与中断风暴 | 跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：中断不进与中断风暴（STM32F4 ↔ STM32G4 · R02-003） |
| [r02-cross-toolchain-error-004.md](./r02-cross-toolchain-error-004.md) | 错误码 | cross-toolchain | 定时器/PWM 无输出 | 跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ STM32L4/L4+ · R02-004） |
| [r02-cross-toolchain-error-005.md](./r02-cross-toolchain-error-005.md) | 错误码 | cross-toolchain | 时钟/波特率偏差 | 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：时钟/波特率偏差（STM32F4 ↔ RP2040 · R02-005） |
| [r02-cross-toolchain-error-006.md](./r02-cross-toolchain-error-006.md) | 错误码 | cross-toolchain | 低功耗无法唤醒/电流偏高 | 跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ RP2350 · R02-006） |
| [r02-cross-toolchain-error-007.md](./r02-cross-toolchain-error-007.md) | 错误码 | cross-toolchain | 看门狗复位循环 | 跨平台工具链命令｜STM32F4 ↔ nRF52 错误码速查表：看门狗复位循环（STM32F4 ↔ nRF52 · R02-007） |
| [r02-cross-toolchain-api-001.md](./r02-cross-toolchain-api-001.md) | API 对照 | cross-toolchain | 低功耗进入与唤醒 API | 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ MSP430G2 LaunchPad · R02-001） |
| [r02-cross-toolchain-api-002.md](./r02-cross-toolchain-api-002.md) | API 对照 | cross-toolchain | 看门狗 API | 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗 API（STM32F4 ↔ MSP430F5529 · R02-002） |
| [r02-cross-toolchain-api-003.md](./r02-cross-toolchain-api-003.md) | API 对照 | cross-toolchain | RTC/低功耗定时 API | 跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R02-003） |
| [r02-cross-toolchain-api-004.md](./r02-cross-toolchain-api-004.md) | API 对照 | cross-toolchain | 外设时钟配置 API | 跨平台工具链命令｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：外设时钟配置 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R02-004） |
| [r02-cross-toolchain-api-005.md](./r02-cross-toolchain-api-005.md) | API 对照 | cross-toolchain | GPIO 复用/引脚配置 API | 跨平台工具链命令｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：GPIO 复用/引脚配置 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R02-005） |
| [r02-cross-toolchain-api-006.md](./r02-cross-toolchain-api-006.md) | API 对照 | cross-toolchain | 跨平台中断优先级 API 对照 | 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：跨平台中断优先级 API 对照（STM32F1 ↔ STM32G4 · R02-006） |
| [r02-cross-toolchain-api-007.md](./r02-cross-toolchain-api-007.md) | API 对照 | cross-toolchain | 延时/系统时基 API | 跨平台工具链命令｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：延时/系统时基 API（STM32F1 ↔ STM32L4/L4+ · R02-007） |
| [r02-cross-toolchain-api-008.md](./r02-cross-toolchain-api-008.md) | API 对照 | cross-toolchain | ADC 触发定时器 API | 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ RP2040 · R02-008） |
| [r02-cross-toolchain-api-009.md](./r02-cross-toolchain-api-009.md) | API 对照 | cross-toolchain | DMA 与定时器联动 API | 跨平台工具链命令｜STM32F1 ↔ RP2350 API 对照速查表：DMA 与定时器联动 API（STM32F1 ↔ RP2350 · R02-009） |
| [r02-cross-toolchain-porting-001.md](./r02-cross-toolchain-porting-001.md) | 移植/验证 | cross-toolchain | 引脚复用与启动约束迁移 | 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——引脚复用与启动约束迁移（STM32F1 ↔ ATtiny · R02-001） |
| [r02-cross-toolchain-porting-002.md](./r02-cross-toolchain-porting-002.md) | 移植/验证 | cross-toolchain | RTOS/SDK 适配迁移 | 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——RTOS/SDK 适配迁移（STM32F1 ↔ 经典 8051 · R02-002） |
| [r02-cross-toolchain-porting-003.md](./r02-cross-toolchain-porting-003.md) | 移植/验证 | cross-toolchain | 调试引脚与烧录接口迁移 | 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——调试引脚与烧录接口迁移（STM32F1 ↔ STC8 · R02-003） |
| [r02-cross-toolchain-porting-004.md](./r02-cross-toolchain-porting-004.md) | 移植/验证 | cross-toolchain | RTC/低功耗定时迁移 | 跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——RTC/低功耗定时迁移（STM32F1 ↔ MSP430G2 LaunchPad · R02-004） |
| [r02-cross-toolchain-porting-005.md](./r02-cross-toolchain-porting-005.md) | 移植/验证 | cross-toolchain | ADC/比较器迁移 | 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——ADC/比较器迁移（STM32F1 ↔ MSP430F5529 · R02-005） |
| [r02-cross-toolchain-porting-006.md](./r02-cross-toolchain-porting-006.md) | 移植/验证 | cross-toolchain | DMA/缓存一致性迁移 | 跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——DMA/缓存一致性迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-006） |
| [r02-cross-toolchain-porting-007.md](./r02-cross-toolchain-porting-007.md) | 移植/验证 | cross-toolchain | 错误码/日志语义迁移 | 跨平台工具链命令｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——错误码/日志语义迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R02-007） |
| [r02-cross-wiring-pinout-001.md](./r02-cross-wiring-pinout-001.md) | 引脚映射 | cross-wiring | GPIO 输入输出与上下拉 | 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ STM32L4/L4+ · R02-001） |
| [r02-cross-wiring-pinout-002.md](./r02-cross-wiring-pinout-002.md) | 引脚映射 | cross-wiring | 中断引脚与边沿触发映射 | 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ RP2040 · R02-002） |
| [r02-cross-wiring-pinout-003.md](./r02-cross-wiring-pinout-003.md) | 引脚映射 | cross-wiring | 定时器通道与 PWM 输出引脚 | 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S3 ↔ RP2350 · R02-003） |
| [r02-cross-wiring-pinout-004.md](./r02-cross-wiring-pinout-004.md) | 引脚映射 | cross-wiring | 跨平台引脚复用与调试接口 | 跨平台模块接线｜ESP32-S3 ↔ nRF52 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ nRF52 · R02-004） |
| [r02-cross-wiring-pinout-005.md](./r02-cross-wiring-pinout-005.md) | 引脚映射 | cross-wiring | 低功耗唤醒引脚 | 跨平台模块接线｜ESP32-S3 ↔ nRF5340 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ nRF5340 · R02-005） |
| [r02-cross-wiring-pinout-006.md](./r02-cross-wiring-pinout-006.md) | 引脚映射 | cross-wiring | 启动/Strapping 与复位引脚 | 跨平台模块接线｜ESP32-S3 ↔ nRF54 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ nRF54 · R02-006） |
| [r02-cross-wiring-periph-001.md](./r02-cross-wiring-periph-001.md) | 外设/寄存器 | cross-wiring | 跨平台 PWM 通道配置对照 | 跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R02-001） |
| [r02-cross-wiring-periph-002.md](./r02-cross-wiring-periph-002.md) | 外设/寄存器 | cross-wiring | 跨平台死区/刹车/安全停机对照 | 跨平台模块接线｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R02-002） |
| [r02-cross-wiring-periph-003.md](./r02-cross-wiring-periph-003.md) | 外设/寄存器 | cross-wiring | 低功耗模式与唤醒寄存器 | 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32 classic ↔ ESP32-C3 · R02-003） |
| [r02-cross-wiring-periph-004.md](./r02-cross-wiring-periph-004.md) | 外设/寄存器 | cross-wiring | 跨平台看门狗寄存器对照 | 跨平台模块接线｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32 classic ↔ STM32F4 · R02-004） |
| [r02-cross-wiring-periph-005.md](./r02-cross-wiring-periph-005.md) | 外设/寄存器 | cross-wiring | 外设时钟使能与复位 | 跨平台模块接线｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：外设时钟使能与复位（ESP32 classic ↔ STM32F1 · R02-005） |
| [r02-cross-wiring-periph-006.md](./r02-cross-wiring-periph-006.md) | 外设/寄存器 | cross-wiring | 跨平台引脚复用寄存器对照 | 跨平台模块接线｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32G4 · R02-006） |
| [r02-cross-wiring-wiring-001.md](./r02-cross-wiring-wiring-001.md) | 模块接线 | cross-wiring | 光敏/LDR 与 ADC 分压 | 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ ATtiny · R02-001） |
| [r02-cross-wiring-wiring-002.md](./r02-cross-wiring-wiring-002.md) | 模块接线 | cross-wiring | 1-Wire DS18B20 温度传感器 | 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32 classic ↔ 经典 8051 · R02-002） |
| [r02-cross-wiring-wiring-003.md](./r02-cross-wiring-wiring-003.md) | 模块接线 | cross-wiring | 电机驱动 A4988/TB6612 | 跨平台模块接线｜ESP32 classic ↔ STC8 模块接线速查表：电机驱动 A4988/TB6612（ESP32 classic ↔ STC8 · R02-003） |
| [r02-cross-wiring-wiring-004.md](./r02-cross-wiring-wiring-004.md) | 模块接线 | cross-wiring | 旋转编码器 + 定时器正交解码 | 跨平台模块接线｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32 classic ↔ MSP430G2 LaunchPad · R02-004） |
| [r02-cross-wiring-wiring-005.md](./r02-cross-wiring-wiring-005.md) | 模块接线 | cross-wiring | 中断按键与低功耗唤醒 | 跨平台模块接线｜ESP32 classic ↔ MSP430F5529 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ MSP430F5529 · R02-005） |
| [r02-cross-wiring-toolchain-001.md](./r02-cross-wiring-toolchain-001.md) | 工具链命令 | cross-wiring | CMake/Kconfig 配置 | 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3 ↔ RP2350 · R02-001） |
| [r02-cross-wiring-toolchain-002.md](./r02-cross-wiring-toolchain-002.md) | 工具链命令 | cross-wiring | OpenOCD/GDB 脚本 | 跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ nRF52 · R02-002） |
| [r02-cross-wiring-toolchain-003.md](./r02-cross-wiring-toolchain-003.md) | 工具链命令 | cross-wiring | USB/串口设备权限排查 | 跨平台模块接线｜ESP32-C3 ↔ nRF5340 工具链命令速查表：USB/串口设备权限排查（ESP32-C3 ↔ nRF5340 · R02-003） |
| [r02-cross-wiring-toolchain-004.md](./r02-cross-wiring-toolchain-004.md) | 工具链命令 | cross-wiring | 批量编译与复现构建 | 跨平台模块接线｜ESP32-C3 ↔ nRF54 工具链命令速查表：批量编译与复现构建（ESP32-C3 ↔ nRF54 · R02-004） |
| [r02-cross-wiring-toolchain-005.md](./r02-cross-wiring-toolchain-005.md) | 工具链命令 | cross-wiring | 迁移后的工具链切换 | 跨平台模块接线｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ ATmega328P · R02-005） |
| [r02-cross-wiring-error-001.md](./r02-cross-wiring-error-001.md) | 错误码 | cross-wiring | 崩溃/HardFault/panic 对照 | 跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：崩溃/HardFault/panic 对照（STM32F4 ↔ STM32F1 · R02-001） |
| [r02-cross-wiring-error-002.md](./r02-cross-wiring-error-002.md) | 错误码 | cross-wiring | GPIO 输出无效/引脚占用 | 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：GPIO 输出无效/引脚占用（STM32F4 ↔ STM32G4 · R02-002） |
| [r02-cross-wiring-error-003.md](./r02-cross-wiring-error-003.md) | 错误码 | cross-wiring | 中断不进与中断风暴 | 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：中断不进与中断风暴（STM32F4 ↔ STM32L4/L4+ · R02-003） |
| [r02-cross-wiring-error-004.md](./r02-cross-wiring-error-004.md) | 错误码 | cross-wiring | 定时器/PWM 无输出 | 跨平台模块接线｜STM32F4 ↔ RP2040 错误码速查表：定时器/PWM 无输出（STM32F4 ↔ RP2040 · R02-004） |
| [r02-cross-wiring-error-005.md](./r02-cross-wiring-error-005.md) | 错误码 | cross-wiring | 时钟/波特率偏差 | 跨平台模块接线｜STM32F4 ↔ RP2350 错误码速查表：时钟/波特率偏差（STM32F4 ↔ RP2350 · R02-005） |
| [r02-cross-wiring-error-006.md](./r02-cross-wiring-error-006.md) | 错误码 | cross-wiring | 低功耗无法唤醒/电流偏高 | 跨平台模块接线｜STM32F4 ↔ nRF52 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ nRF52 · R02-006） |
| [r02-cross-wiring-api-001.md](./r02-cross-wiring-api-001.md) | API 对照 | cross-wiring | 低功耗进入与唤醒 API | 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ MSP430F5529 · R02-001） |
| [r02-cross-wiring-api-002.md](./r02-cross-wiring-api-002.md) | API 对照 | cross-wiring | 看门狗 API | 跨平台模块接线｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：看门狗 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R02-002） |
| [r02-cross-wiring-api-003.md](./r02-cross-wiring-api-003.md) | API 对照 | cross-wiring | RTC/低功耗定时 API | 跨平台模块接线｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R02-003） |
| [r02-cross-wiring-api-004.md](./r02-cross-wiring-api-004.md) | API 对照 | cross-wiring | 外设时钟配置 API | 跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：外设时钟配置 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R02-004） |
| [r02-cross-wiring-api-005.md](./r02-cross-wiring-api-005.md) | API 对照 | cross-wiring | GPIO 复用/引脚配置 API | 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：GPIO 复用/引脚配置 API（STM32F1 ↔ STM32G4 · R02-005） |
| [r02-cross-wiring-api-006.md](./r02-cross-wiring-api-006.md) | API 对照 | cross-wiring | 跨平台中断优先级 API 对照 | 跨平台模块接线｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：跨平台中断优先级 API 对照（STM32F1 ↔ STM32L4/L4+ · R02-006） |
| [r02-cross-wiring-api-007.md](./r02-cross-wiring-api-007.md) | API 对照 | cross-wiring | 延时/系统时基 API | 跨平台模块接线｜STM32F1 ↔ RP2040 API 对照速查表：延时/系统时基 API（STM32F1 ↔ RP2040 · R02-007） |
| [r02-cross-wiring-api-008.md](./r02-cross-wiring-api-008.md) | API 对照 | cross-wiring | ADC 触发定时器 API | 跨平台模块接线｜STM32F1 ↔ RP2350 API 对照速查表：ADC 触发定时器 API（STM32F1 ↔ RP2350 · R02-008） |
| [r02-cross-wiring-porting-001.md](./r02-cross-wiring-porting-001.md) | 移植/验证 | cross-wiring | 引脚复用与启动约束迁移 | 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——引脚复用与启动约束迁移（STM32F1 ↔ 经典 8051 · R02-001） |
| [r02-cross-wiring-porting-002.md](./r02-cross-wiring-porting-002.md) | 移植/验证 | cross-wiring | RTOS/SDK 适配迁移 | 跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——RTOS/SDK 适配迁移（STM32F1 ↔ STC8 · R02-002） |
| [r02-cross-wiring-porting-003.md](./r02-cross-wiring-porting-003.md) | 移植/验证 | cross-wiring | 调试引脚与烧录接口迁移 | 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——调试引脚与烧录接口迁移（STM32F1 ↔ MSP430G2 LaunchPad · R02-003） |
| [r02-cross-wiring-porting-004.md](./r02-cross-wiring-porting-004.md) | 移植/验证 | cross-wiring | RTC/低功耗定时迁移 | 跨平台模块接线｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——RTC/低功耗定时迁移（STM32F1 ↔ MSP430F5529 · R02-004） |
| [r02-cross-wiring-porting-005.md](./r02-cross-wiring-porting-005.md) | 移植/验证 | cross-wiring | ADC/比较器迁移 | 跨平台模块接线｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——ADC/比较器迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R02-005） |
| [r02-cross-wiring-porting-006.md](./r02-cross-wiring-porting-006.md) | 移植/验证 | cross-wiring | DMA/缓存一致性迁移 | 跨平台模块接线｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——DMA/缓存一致性迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R02-006） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 380 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 7 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| cross-api | 70 | 引脚映射 9、外设/寄存器 10、模块接线 8、工具链命令 9、错误码 10、API 对照 13、移植/验证 11 |
| cross-peripheral | 55 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 8、API 对照 10、移植/验证 9 |
| cross-pin | 50 | 引脚映射 7、外设/寄存器 7、模块接线 6、工具链命令 6、错误码 7、API 对照 9、移植/验证 8 |
| cross-toolchain | 47 | 引脚映射 6、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 7、API 对照 9、移植/验证 7 |
| cross-error | 56 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 9、API 对照 10、移植/验证 9 |
| cross-wiring | 42 | 引脚映射 6、外设/寄存器 6、模块接线 5、工具链命令 5、错误码 6、API 对照 8、移植/验证 6 |
| cross-porting | 60 | 引脚映射 8、外设/寄存器 9、模块接线 6、工具链命令 7、错误码 9、API 对照 11、移植/验证 10 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-cross-api-pinout-001.md](./r03-cross-api-pinout-001.md) | 引脚映射 | cross-api | UART：UART RS232/RS485 收发器与方向引脚 | 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（ESP32-S3 ↔ RP2040 · R03-001） |
| [r03-cross-api-pinout-002.md](./r03-cross-api-pinout-002.md) | 引脚映射 | cross-api | UART：UART 自动下载与 BOOT 控制引脚 | 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（ESP32-S3 ↔ RP2350 · R03-002） |
| [r03-cross-api-pinout-003.md](./r03-cross-api-pinout-003.md) | 引脚映射 | cross-api | UART：LPUART/低功耗串口引脚与唤醒 | 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（ESP32-S3 ↔ nRF52 · R03-003） |
| [r03-cross-api-pinout-004.md](./r03-cross-api-pinout-004.md) | 引脚映射 | cross-api | UART：UART 多实例复用与引脚重映射 | 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-S3 ↔ nRF5340 · R03-004） |
| [r03-cross-api-pinout-005.md](./r03-cross-api-pinout-005.md) | 引脚映射 | cross-api | UART：UART 隔离/浪涌保护与共地引脚 | 跨平台 API 对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ nRF54 · R03-005） |
| [r03-cross-api-pinout-006.md](./r03-cross-api-pinout-006.md) | 引脚映射 | cross-api | UART：UART 波特率误差与晶振时钟引脚 | 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ ATmega328P · R03-006） |
| [r03-cross-api-pinout-007.md](./r03-cross-api-pinout-007.md) | 引脚映射 | cross-api | CAN：CAN TX/RX 收发器引脚与终端电阻 | 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-S3 ↔ ATtiny · R03-007） |
| [r03-cross-api-pinout-008.md](./r03-cross-api-pinout-008.md) | 引脚映射 | cross-api | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ 经典 8051 · R03-008） |
| [r03-cross-api-pinout-009.md](./r03-cross-api-pinout-009.md) | 引脚映射 | cross-api | CAN：CAN 隔离收发器与共模电感引脚 | 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ESP32-S3 ↔ STC8 · R03-009） |
| [r03-cross-api-periph-001.md](./r03-cross-api-periph-001.md) | 外设/寄存器 | cross-api | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | 跨平台 API 对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-001） |
| [r03-cross-api-periph-002.md](./r03-cross-api-periph-002.md) | 外设/寄存器 | cross-api | CAN：CAN 接收过滤器与 FIFO 寄存器 | 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32 classic ↔ ESP32-C3 · R03-002） |
| [r03-cross-api-periph-003.md](./r03-cross-api-periph-003.md) | 外设/寄存器 | cross-api | CAN：CAN 中断使能与错误状态寄存器 | 跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（ESP32 classic ↔ STM32F4 · R03-003） |
| [r03-cross-api-periph-004.md](./r03-cross-api-periph-004.md) | 外设/寄存器 | cross-api | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（ESP32 classic ↔ STM32F1 · R03-004） |
| [r03-cross-api-periph-005.md](./r03-cross-api-periph-005.md) | 外设/寄存器 | cross-api | CAN：CAN/CAN FD 数据段位定时与帧格式 | 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式（ESP32 classic ↔ STM32G4 · R03-005） |
| [r03-cross-api-periph-006.md](./r03-cross-api-periph-006.md) | 外设/寄存器 | cross-api | CAN：CAN 收发器待机/使能与唤醒寄存器 | 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32 classic ↔ STM32L4/L4+ · R03-006） |
| [r03-cross-api-periph-007.md](./r03-cross-api-periph-007.md) | 外设/寄存器 | cross-api | I2C：I2C 控制寄存器与 START/STOP 命令序列 | 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32 classic ↔ RP2040 · R03-007） |
| [r03-cross-api-periph-008.md](./r03-cross-api-periph-008.md) | 外设/寄存器 | cross-api | I2C：I2C 地址寄存器与读写位配置 | 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32 classic ↔ RP2350 · R03-008） |
| [r03-cross-api-periph-009.md](./r03-cross-api-periph-009.md) | 外设/寄存器 | cross-api | I2C：I2C 时钟分频/时序寄存器计算 | 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32 classic ↔ nRF52 · R03-009） |
| [r03-cross-api-periph-010.md](./r03-cross-api-periph-010.md) | 外设/寄存器 | cross-api | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ nRF5340 · R03-010） |
| [r03-cross-api-wiring-001.md](./r03-cross-api-wiring-001.md) | 模块接线 | cross-api | I2C：I2C 电平转换模块 3.3V/5V 接线 | 跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（ESP32 classic ↔ 经典 8051 · R03-001） |
| [r03-cross-api-wiring-002.md](./r03-cross-api-wiring-002.md) | 模块接线 | cross-api | I2C：I2C 长线延长器/缓冲器接线 | 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32 classic ↔ STC8 · R03-002） |
| [r03-cross-api-wiring-003.md](./r03-cross-api-wiring-003.md) | 模块接线 | cross-api | I2C：I2C 隔离器与共地处理 | 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：I2C 隔离器与共地处理（ESP32 classic ↔ MSP430G2 LaunchPad · R03-003） |
| [r03-cross-api-wiring-004.md](./r03-cross-api-wiring-004.md) | 模块接线 | cross-api | I2C：I2C 时钟拉伸模块与挂死恢复 | 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ MSP430F5529 · R03-004） |
| [r03-cross-api-wiring-005.md](./r03-cross-api-wiring-005.md) | 模块接线 | cross-api | I2C：I2C 上拉电阻选型与总线电容 | 跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ 树莓派 3/4/5/Zero · R03-005） |
| [r03-cross-api-wiring-006.md](./r03-cross-api-wiring-006.md) | 模块接线 | cross-api | I2C：I2C 逻辑分析仪抓包接线 | 跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ RK3568/RK3566/RK3588 · R03-006） |
| [r03-cross-api-wiring-007.md](./r03-cross-api-wiring-007.md) | 模块接线 | cross-api | SPI：SPI TFT/OLED 屏模块接线 | 跨平台 API 对照｜ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ 全志 H3/H6/A64/D1 · R03-007） |
| [r03-cross-api-wiring-008.md](./r03-cross-api-wiring-008.md) | 模块接线 | cross-api | SPI：SPI Flash/EEPROM 模块接线 | 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32-C3 ↔ STM32F4 · R03-008） |
| [r03-cross-api-toolchain-001.md](./r03-cross-api-toolchain-001.md) | 工具链命令 | cross-api | SPI：SPI 逻辑分析仪模式解码命令 | 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：SPI 逻辑分析仪模式解码命令（ESP32-C3 ↔ nRF52 · R03-001） |
| [r03-cross-api-toolchain-002.md](./r03-cross-api-toolchain-002.md) | 工具链命令 | cross-api | SPI：SPI Flash ID/读写擦除命令 | 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI Flash ID/读写擦除命令（ESP32-C3 ↔ nRF5340 · R03-002） |
| [r03-cross-api-toolchain-003.md](./r03-cross-api-toolchain-003.md) | 工具链命令 | cross-api | SPI：SPI 时钟/CS 波形与示波器测量 | 跨平台 API 对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（ESP32-C3 ↔ nRF54 · R03-003） |
| [r03-cross-api-toolchain-004.md](./r03-cross-api-toolchain-004.md) | 工具链命令 | cross-api | SPI：SPI DMA 吞吐测试与性能命令 | 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI DMA 吞吐测试与性能命令（ESP32-C3 ↔ ATmega328P · R03-004） |
| [r03-cross-api-toolchain-005.md](./r03-cross-api-toolchain-005.md) | 工具链命令 | cross-api | SPI：SPI 设备树/spidev 测试命令 | 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C3 ↔ ATtiny · R03-005） |
| [r03-cross-api-toolchain-006.md](./r03-cross-api-toolchain-006.md) | 工具链命令 | cross-api | SPI：SPI 错误日志与寄存器 dump 命令 | 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ 经典 8051 · R03-006） |
| [r03-cross-api-toolchain-007.md](./r03-cross-api-toolchain-007.md) | 工具链命令 | cross-api | UART：UART 串口工具与波特率测试命令 | 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：UART 串口工具与波特率测试命令（ESP32-C3 ↔ STC8 · R03-007） |
| [r03-cross-api-toolchain-008.md](./r03-cross-api-toolchain-008.md) | 工具链命令 | cross-api | UART：UART 日志捕获与时间戳命令 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ MSP430G2 LaunchPad · R03-008） |
| [r03-cross-api-toolchain-009.md](./r03-cross-api-toolchain-009.md) | 工具链命令 | cross-api | UART：UART 回环/收发压力测试命令 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ MSP430F5529 · R03-009） |
| [r03-cross-api-error-001.md](./r03-cross-api-error-001.md) | 错误码 | cross-api | UART：UART 校验错误 PE 与配置不匹配 | 跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：UART 校验错误 PE 与配置不匹配（STM32F4 ↔ STM32G4 · R03-001） |
| [r03-cross-api-error-002.md](./r03-cross-api-error-002.md) | 错误码 | cross-api | UART：UART 波特率误差/乱码错误 | 跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：UART 波特率误差/乱码错误（STM32F4 ↔ STM32L4/L4+ · R03-002） |
| [r03-cross-api-error-003.md](./r03-cross-api-error-003.md) | 错误码 | cross-api | UART：UART TX/RX 接反/未共地错误 | 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：UART TX/RX 接反/未共地错误（STM32F4 ↔ RP2040 · R03-003） |
| [r03-cross-api-error-004.md](./r03-cross-api-error-004.md) | 错误码 | cross-api | UART：UART 流控 CTS 阻塞/死锁 | 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：UART 流控 CTS 阻塞/死锁（STM32F4 ↔ RP2350 · R03-004） |
| [r03-cross-api-error-005.md](./r03-cross-api-error-005.md) | 错误码 | cross-api | UART：UART DMA+IDLE 丢帧/分包错误 | 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：UART DMA+IDLE 丢帧/分包错误（STM32F4 ↔ nRF52 · R03-005） |
| [r03-cross-api-error-006.md](./r03-cross-api-error-006.md) | 错误码 | cross-api | UART：UART RS485 方向切换丢包错误 | 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：UART RS485 方向切换丢包错误（STM32F4 ↔ nRF5340 · R03-006） |
| [r03-cross-api-error-007.md](./r03-cross-api-error-007.md) | 错误码 | cross-api | CAN：CAN 无 ACK/错误帧与总线关闭 | 跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：CAN 无 ACK/错误帧与总线关闭（STM32F4 ↔ nRF54 · R03-007） |
| [r03-cross-api-error-008.md](./r03-cross-api-error-008.md) | 错误码 | cross-api | CAN：CAN 终端缺失与反射错误 | 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ ATmega328P · R03-008） |
| [r03-cross-api-error-009.md](./r03-cross-api-error-009.md) | 错误码 | cross-api | CAN：CAN 位定时/采样点不匹配错误 | 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ ATtiny · R03-009） |
| [r03-cross-api-error-010.md](./r03-cross-api-error-010.md) | 错误码 | cross-api | CAN：CAN 波特率不匹配与错误被动 | 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ 经典 8051 · R03-010） |
| [r03-cross-api-api-001.md](./r03-cross-api-api-001.md) | API 对照 | cross-api | CAN：CAN 报文接收与过滤器 API | 跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：CAN 报文接收与过滤器 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-001） |
| [r03-cross-api-api-002.md](./r03-cross-api-api-002.md) | API 对照 | cross-api | CAN：CAN 中断/回调与错误处理 API | 跨平台 API 对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：CAN 中断/回调与错误处理 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-002） |
| [r03-cross-api-api-003.md](./r03-cross-api-api-003.md) | API 对照 | cross-api | CAN：CAN 错误状态/恢复 API | 跨平台 API 对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：CAN 错误状态/恢复 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R03-003） |
| [r03-cross-api-api-004.md](./r03-cross-api-api-004.md) | API 对照 | cross-api | CAN：CAN/CAN FD 帧格式与发送 API | 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：CAN/CAN FD 帧格式与发送 API（STM32F1 ↔ STM32G4 · R03-004） |
| [r03-cross-api-api-005.md](./r03-cross-api-api-005.md) | API 对照 | cross-api | CAN：CAN 收发器控制/低功耗 API | 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：CAN 收发器控制/低功耗 API（STM32F1 ↔ STM32L4/L4+ · R03-005） |
| [r03-cross-api-api-006.md](./r03-cross-api-api-006.md) | API 对照 | cross-api | CAN：CAN 不同 SDK/协议栈 API 差异 | 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F1 ↔ RP2040 · R03-006） |
| [r03-cross-api-api-007.md](./r03-cross-api-api-007.md) | API 对照 | cross-api | I2C：I2C 主机初始化与写寄存器 API | 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F1 ↔ RP2350 · R03-007） |
| [r03-cross-api-api-008.md](./r03-cross-api-api-008.md) | API 对照 | cross-api | I2C：I2C 读寄存器/批量读写 API | 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：I2C 读寄存器/批量读写 API（STM32F1 ↔ nRF52 · R03-008） |
| [r03-cross-api-api-009.md](./r03-cross-api-api-009.md) | API 对照 | cross-api | I2C：I2C 设备探测/地址扫描 API | 跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：I2C 设备探测/地址扫描 API（STM32F1 ↔ nRF5340 · R03-009） |
| [r03-cross-api-api-010.md](./r03-cross-api-api-010.md) | API 对照 | cross-api | I2C：I2C 中断/回调与异步传输 API | 跨平台 API 对照｜STM32F1 ↔ nRF54 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F1 ↔ nRF54 · R03-010） |
| [r03-cross-api-api-011.md](./r03-cross-api-api-011.md) | API 对照 | cross-api | I2C：I2C DMA 传输与超时 API | 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：I2C DMA 传输与超时 API（STM32F1 ↔ ATmega328P · R03-011） |
| [r03-cross-api-api-012.md](./r03-cross-api-api-012.md) | API 对照 | cross-api | I2C：I2C 从机模式与回调 API | 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：I2C 从机模式与回调 API（STM32F1 ↔ ATtiny · R03-012） |
| [r03-cross-api-api-013.md](./r03-cross-api-api-013.md) | API 对照 | cross-api | I2C：I2C 总线复位/错误恢复 API | 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ 经典 8051 · R03-013） |
| [r03-cross-api-porting-001.md](./r03-cross-api-porting-001.md) | 移植/验证 | cross-api | I2C：I2C 时钟/时序与地址迁移 | 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——I2C 时钟/时序与地址迁移（STM32F1 ↔ STC8 · R03-001） |
| [r03-cross-api-porting-002.md](./r03-cross-api-porting-002.md) | 移植/验证 | cross-api | I2C：I2C 中断/DMA 迁移 | 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——I2C 中断/DMA 迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-002） |
| [r03-cross-api-porting-003.md](./r03-cross-api-porting-003.md) | 移植/验证 | cross-api | I2C：I2C 错误码与恢复逻辑迁移 | 跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——I2C 错误码与恢复逻辑迁移（STM32F1 ↔ MSP430F5529 · R03-003） |
| [r03-cross-api-porting-004.md](./r03-cross-api-porting-004.md) | 移植/验证 | cross-api | I2C：I2C 从机模式迁移 | 跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——I2C 从机模式迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-004） |
| [r03-cross-api-porting-005.md](./r03-cross-api-porting-005.md) | 移植/验证 | cross-api | I2C：I2C 驱动分层与测试迁移 | 跨平台 API 对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——I2C 驱动分层与测试迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R03-005） |
| [r03-cross-api-porting-006.md](./r03-cross-api-porting-006.md) | 移植/验证 | cross-api | I2C：I2C 多从机/总线拓扑迁移 | 跨平台 API 对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——I2C 多从机/总线拓扑迁移（STM32F1 ↔ 全志 H3/H6/A64/D1 · R03-006） |
| [r03-cross-api-porting-007.md](./r03-cross-api-porting-007.md) | 移植/验证 | cross-api | SPI：SPI 主机/模式配置迁移 | 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——SPI 主机/模式配置迁移（STM32G4 ↔ STM32L4/L4+ · R03-007） |
| [r03-cross-api-porting-008.md](./r03-cross-api-porting-008.md) | 移植/验证 | cross-api | SPI：SPI 引脚/CS/电平迁移 | 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——SPI 引脚/CS/电平迁移（STM32G4 ↔ RP2040 · R03-008） |
| [r03-cross-api-porting-009.md](./r03-cross-api-porting-009.md) | 移植/验证 | cross-api | SPI：SPI 时钟/CPOL/CPHA 迁移 | 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——SPI 时钟/CPOL/CPHA 迁移（STM32G4 ↔ RP2350 · R03-009） |
| [r03-cross-api-porting-010.md](./r03-cross-api-porting-010.md) | 移植/验证 | cross-api | SPI：SPI DMA/中断迁移 | 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——SPI DMA/中断迁移（STM32G4 ↔ nRF52 · R03-010） |
| [r03-cross-api-porting-011.md](./r03-cross-api-porting-011.md) | 移植/验证 | cross-api | SPI：SPI 多从机/设备模型迁移 | 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——SPI 多从机/设备模型迁移（STM32G4 ↔ nRF5340 · R03-011） |
| [r03-cross-error-pinout-001.md](./r03-cross-error-pinout-001.md) | 引脚映射 | cross-error | CAN：CAN TX/RX 收发器引脚与终端电阻 | 跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-S3 ↔ STM32L4/L4+ · R03-001） |
| [r03-cross-error-pinout-002.md](./r03-cross-error-pinout-002.md) | 引脚映射 | cross-error | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ RP2040 · R03-002） |
| [r03-cross-error-pinout-003.md](./r03-cross-error-pinout-003.md) | 引脚映射 | cross-error | CAN：CAN 隔离收发器与共模电感引脚 | 跨平台错误码对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ESP32-S3 ↔ RP2350 · R03-003） |
| [r03-cross-error-pinout-004.md](./r03-cross-error-pinout-004.md) | 引脚映射 | cross-error | CAN：CAN 位定时与采样点时钟源引脚 | 跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ nRF52 · R03-004） |
| [r03-cross-error-pinout-005.md](./r03-cross-error-pinout-005.md) | 引脚映射 | cross-error | CAN：CAN 过滤器与接收引脚复用 | 跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-S3 ↔ nRF5340 · R03-005） |
| [r03-cross-error-pinout-006.md](./r03-cross-error-pinout-006.md) | 引脚映射 | cross-error | CAN：CAN 低功耗唤醒与待机控制引脚 | 跨平台错误码对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ESP32-S3 ↔ nRF54 · R03-006） |
| [r03-cross-error-pinout-007.md](./r03-cross-error-pinout-007.md) | 引脚映射 | cross-error | CAN：CAN 总线拓扑、分支长度与终端测量 | 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ESP32-S3 ↔ ATmega328P · R03-007） |
| [r03-cross-error-periph-001.md](./r03-cross-error-periph-001.md) | 外设/寄存器 | cross-error | I2C：I2C 控制寄存器与 START/STOP 命令序列 | 跨平台错误码对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-001） |
| [r03-cross-error-periph-002.md](./r03-cross-error-periph-002.md) | 外设/寄存器 | cross-error | I2C：I2C 地址寄存器与读写位配置 | 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-002） |
| [r03-cross-error-periph-003.md](./r03-cross-error-periph-003.md) | 外设/寄存器 | cross-error | I2C：I2C 时钟分频/时序寄存器计算 | 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32 classic ↔ ESP32-C3 · R03-003） |
| [r03-cross-error-periph-004.md](./r03-cross-error-periph-004.md) | 外设/寄存器 | cross-error | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 跨平台错误码对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ STM32F4 · R03-004） |
| [r03-cross-error-periph-005.md](./r03-cross-error-periph-005.md) | 外设/寄存器 | cross-error | I2C：I2C 中断使能、标志清除与服务函数 | 跨平台错误码对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ESP32 classic ↔ STM32F1 · R03-005） |
| [r03-cross-error-periph-006.md](./r03-cross-error-periph-006.md) | 外设/寄存器 | cross-error | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | 跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32 classic ↔ STM32G4 · R03-006） |
| [r03-cross-error-periph-007.md](./r03-cross-error-periph-007.md) | 外设/寄存器 | cross-error | I2C：I2C 时钟拉伸与超时恢复寄存器 | 跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（ESP32 classic ↔ STM32L4/L4+ · R03-007） |
| [r03-cross-error-periph-008.md](./r03-cross-error-periph-008.md) | 外设/寄存器 | cross-error | I2C：I2C 从机地址过滤与双地址配置 | 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ESP32 classic ↔ RP2040 · R03-008） |
| [r03-cross-error-wiring-001.md](./r03-cross-error-wiring-001.md) | 模块接线 | cross-error | SPI：SPI TFT/OLED 屏模块接线 | 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATtiny · R03-001） |
| [r03-cross-error-wiring-002.md](./r03-cross-error-wiring-002.md) | 模块接线 | cross-error | SPI：SPI Flash/EEPROM 模块接线 | 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ 经典 8051 · R03-002） |
| [r03-cross-error-wiring-003.md](./r03-cross-error-wiring-003.md) | 模块接线 | cross-error | SPI：SPI 多从机片选与共用总线 | 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ STC8 · R03-003） |
| [r03-cross-error-wiring-004.md](./r03-cross-error-wiring-004.md) | 模块接线 | cross-error | SPI：SPI 电平转换与串联电阻接线 | 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：SPI 电平转换与串联电阻接线（ESP32 classic ↔ MSP430G2 LaunchPad · R03-004） |
| [r03-cross-error-wiring-005.md](./r03-cross-error-wiring-005.md) | 模块接线 | cross-error | SPI：SPI 逻辑分析仪与示波器接线 | 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：SPI 逻辑分析仪与示波器接线（ESP32 classic ↔ MSP430F5529 · R03-005） |
| [r03-cross-error-wiring-006.md](./r03-cross-error-wiring-006.md) | 模块接线 | cross-error | SPI：SPI 长线/背板与时钟完整性 | 跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32 classic ↔ 树莓派 3/4/5/Zero · R03-006） |
| [r03-cross-error-toolchain-001.md](./r03-cross-error-toolchain-001.md) | 工具链命令 | cross-error | UART：UART 串口工具与波特率测试命令 | 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：UART 串口工具与波特率测试命令（ESP32-C3 ↔ RP2350 · R03-001） |
| [r03-cross-error-toolchain-002.md](./r03-cross-error-toolchain-002.md) | 工具链命令 | cross-error | UART：UART 日志捕获与时间戳命令 | 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ nRF52 · R03-002） |
| [r03-cross-error-toolchain-003.md](./r03-cross-error-toolchain-003.md) | 工具链命令 | cross-error | UART：UART 回环/收发压力测试命令 | 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ nRF5340 · R03-003） |
| [r03-cross-error-toolchain-004.md](./r03-cross-error-toolchain-004.md) | 工具链命令 | cross-error | UART：UART RS485 方向切换测试命令 | 跨平台错误码对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：UART RS485 方向切换测试命令（ESP32-C3 ↔ nRF54 · R03-004） |
| [r03-cross-error-toolchain-005.md](./r03-cross-error-toolchain-005.md) | 工具链命令 | cross-error | UART：UART DMA/中断吞吐测试命令 | 跨平台错误码对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：UART DMA/中断吞吐测试命令（ESP32-C3 ↔ ATmega328P · R03-005） |
| [r03-cross-error-toolchain-006.md](./r03-cross-error-toolchain-006.md) | 工具链命令 | cross-error | UART：UART 固件烧录与自动下载命令 | 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：UART 固件烧录与自动下载命令（ESP32-C3 ↔ ATtiny · R03-006） |
| [r03-cross-error-toolchain-007.md](./r03-cross-error-toolchain-007.md) | 工具链命令 | cross-error | UART：UART 线序/电平测量命令 | 跨平台错误码对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：UART 线序/电平测量命令（ESP32-C3 ↔ 经典 8051 · R03-007） |
| [r03-cross-error-error-001.md](./r03-cross-error-error-001.md) | 错误码 | cross-error | CAN：CAN 无 ACK/错误帧与总线关闭 | 跨平台错误码对照｜STM32F4 ↔ STM32F1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（STM32F4 ↔ STM32F1 · R03-001） |
| [r03-cross-error-error-002.md](./r03-cross-error-error-002.md) | 错误码 | cross-error | CAN：CAN 终端缺失与反射错误 | 跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ STM32G4 · R03-002） |
| [r03-cross-error-error-003.md](./r03-cross-error-error-003.md) | 错误码 | cross-error | CAN：CAN 位定时/采样点不匹配错误 | 跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ STM32L4/L4+ · R03-003） |
| [r03-cross-error-error-004.md](./r03-cross-error-error-004.md) | 错误码 | cross-error | CAN：CAN 波特率不匹配与错误被动 | 跨平台错误码对照｜STM32F4 ↔ RP2040 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ RP2040 · R03-004） |
| [r03-cross-error-error-005.md](./r03-cross-error-error-005.md) | 错误码 | cross-error | CAN：CAN 过滤器/FIFO 溢出丢帧 | 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32F4 ↔ RP2350 · R03-005） |
| [r03-cross-error-error-006.md](./r03-cross-error-error-006.md) | 错误码 | cross-error | CAN：CAN 仲裁丢失与优先级反转 | 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：CAN 仲裁丢失与优先级反转（STM32F4 ↔ nRF52 · R03-006） |
| [r03-cross-error-error-007.md](./r03-cross-error-error-007.md) | 错误码 | cross-error | CAN：CAN 收发器待机/电平错误 | 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：CAN 收发器待机/电平错误（STM32F4 ↔ nRF5340 · R03-007） |
| [r03-cross-error-error-008.md](./r03-cross-error-error-008.md) | 错误码 | cross-error | CAN：CAN 隔离器/共模干扰错误 | 跨平台错误码对照｜STM32F4 ↔ nRF54 错误码速查表：CAN 隔离器/共模干扰错误（STM32F4 ↔ nRF54 · R03-008） |
| [r03-cross-error-error-009.md](./r03-cross-error-error-009.md) | 错误码 | cross-error | I2C：I2C NACK/地址无应答错误 | 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：I2C NACK/地址无应答错误（STM32F4 ↔ ATmega328P · R03-009） |
| [r03-cross-error-api-001.md](./r03-cross-error-api-001.md) | API 对照 | cross-error | I2C：I2C 主机初始化与写寄存器 API | 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F4 ↔ MSP430F5529 · R03-001） |
| [r03-cross-error-api-002.md](./r03-cross-error-api-002.md) | API 对照 | cross-error | I2C：I2C 读寄存器/批量读写 API | 跨平台错误码对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 读寄存器/批量读写 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-002） |
| [r03-cross-error-api-003.md](./r03-cross-error-api-003.md) | API 对照 | cross-error | I2C：I2C 设备探测/地址扫描 API | 跨平台错误码对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：I2C 设备探测/地址扫描 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-003） |
| [r03-cross-error-api-004.md](./r03-cross-error-api-004.md) | API 对照 | cross-error | I2C：I2C 中断/回调与异步传输 API | 跨平台错误码对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R03-004） |
| [r03-cross-error-api-005.md](./r03-cross-error-api-005.md) | API 对照 | cross-error | I2C：I2C DMA 传输与超时 API | 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：I2C DMA 传输与超时 API（STM32F1 ↔ STM32G4 · R03-005） |
| [r03-cross-error-api-006.md](./r03-cross-error-api-006.md) | API 对照 | cross-error | I2C：I2C 从机模式与回调 API | 跨平台错误码对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：I2C 从机模式与回调 API（STM32F1 ↔ STM32L4/L4+ · R03-006） |
| [r03-cross-error-api-007.md](./r03-cross-error-api-007.md) | API 对照 | cross-error | I2C：I2C 总线复位/错误恢复 API | 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ RP2040 · R03-007） |
| [r03-cross-error-api-008.md](./r03-cross-error-api-008.md) | API 对照 | cross-error | I2C：I2C 不同 SDK 版本 API 差异 | 跨平台错误码对照｜STM32F1 ↔ RP2350 API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32F1 ↔ RP2350 · R03-008） |
| [r03-cross-error-api-009.md](./r03-cross-error-api-009.md) | API 对照 | cross-error | SPI：SPI 主机初始化与模式 API | 跨平台错误码对照｜STM32F1 ↔ nRF52 API 对照速查表：SPI 主机初始化与模式 API（STM32F1 ↔ nRF52 · R03-009） |
| [r03-cross-error-api-010.md](./r03-cross-error-api-010.md) | API 对照 | cross-error | SPI：SPI 阻塞发送/接收/全双工 API | 跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32F1 ↔ nRF5340 · R03-010） |
| [r03-cross-error-porting-001.md](./r03-cross-error-porting-001.md) | 移植/验证 | cross-error | SPI：SPI 主机/模式配置迁移 | 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——SPI 主机/模式配置迁移（STM32F1 ↔ 经典 8051 · R03-001） |
| [r03-cross-error-porting-002.md](./r03-cross-error-porting-002.md) | 移植/验证 | cross-error | SPI：SPI 引脚/CS/电平迁移 | 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——SPI 引脚/CS/电平迁移（STM32F1 ↔ STC8 · R03-002） |
| [r03-cross-error-porting-003.md](./r03-cross-error-porting-003.md) | 移植/验证 | cross-error | SPI：SPI 时钟/CPOL/CPHA 迁移 | 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-003） |
| [r03-cross-error-porting-004.md](./r03-cross-error-porting-004.md) | 移植/验证 | cross-error | SPI：SPI DMA/中断迁移 | 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——SPI DMA/中断迁移（STM32F1 ↔ MSP430F5529 · R03-004） |
| [r03-cross-error-porting-005.md](./r03-cross-error-porting-005.md) | 移植/验证 | cross-error | SPI：SPI 多从机/设备模型迁移 | 跨平台错误码对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——SPI 多从机/设备模型迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-005） |
| [r03-cross-error-porting-006.md](./r03-cross-error-porting-006.md) | 移植/验证 | cross-error | SPI：SPI Flash/屏驱动迁移 | 跨平台错误码对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——SPI Flash/屏驱动迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R03-006） |
| [r03-cross-error-porting-007.md](./r03-cross-error-porting-007.md) | 移植/验证 | cross-error | SPI：SPI 错误处理与重试迁移 | 跨平台错误码对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——SPI 错误处理与重试迁移（STM32F1 ↔ 全志 H3/H6/A64/D1 · R03-007） |
| [r03-cross-error-porting-008.md](./r03-cross-error-porting-008.md) | 移植/验证 | cross-error | SPI：SPI 四线 QSPI 迁移 | 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——SPI 四线 QSPI 迁移（STM32G4 ↔ STM32L4/L4+ · R03-008） |
| [r03-cross-error-porting-009.md](./r03-cross-error-porting-009.md) | 移植/验证 | cross-error | UART：UART 初始化/波特率迁移 | 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——UART 初始化/波特率迁移（STM32G4 ↔ RP2040 · R03-009） |
| [r03-cross-peripheral-pinout-001.md](./r03-cross-peripheral-pinout-001.md) | 引脚映射 | cross-peripheral | UART：UART 多实例复用与引脚重映射 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-S3 ↔ ESP32-C3 · R03-001） |
| [r03-cross-peripheral-pinout-002.md](./r03-cross-peripheral-pinout-002.md) | 引脚映射 | cross-peripheral | UART：UART 隔离/浪涌保护与共地引脚 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ STM32F4 · R03-002） |
| [r03-cross-peripheral-pinout-003.md](./r03-cross-peripheral-pinout-003.md) | 引脚映射 | cross-peripheral | UART：UART 波特率误差与晶振时钟引脚 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ STM32F1 · R03-003） |
| [r03-cross-peripheral-pinout-004.md](./r03-cross-peripheral-pinout-004.md) | 引脚映射 | cross-peripheral | CAN：CAN TX/RX 收发器引脚与终端电阻 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-S3 ↔ STM32G4 · R03-004） |
| [r03-cross-peripheral-pinout-005.md](./r03-cross-peripheral-pinout-005.md) | 引脚映射 | cross-peripheral | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ STM32L4/L4+ · R03-005） |
| [r03-cross-peripheral-pinout-006.md](./r03-cross-peripheral-pinout-006.md) | 引脚映射 | cross-peripheral | CAN：CAN 隔离收发器与共模电感引脚 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ESP32-S3 ↔ RP2040 · R03-006） |
| [r03-cross-peripheral-pinout-007.md](./r03-cross-peripheral-pinout-007.md) | 引脚映射 | cross-peripheral | CAN：CAN 位定时与采样点时钟源引脚 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ RP2350 · R03-007） |
| [r03-cross-peripheral-periph-001.md](./r03-cross-peripheral-periph-001.md) | 外设/寄存器 | cross-peripheral | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STC8 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（ESP32-S3 ↔ STC8 · R03-001） |
| [r03-cross-peripheral-periph-002.md](./r03-cross-peripheral-periph-002.md) | 外设/寄存器 | cross-peripheral | CAN：CAN/CAN FD 数据段位定时与帧格式 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式（ESP32-S3 ↔ MSP430G2 LaunchPad · R03-002） |
| [r03-cross-peripheral-periph-003.md](./r03-cross-peripheral-periph-003.md) | 外设/寄存器 | cross-peripheral | CAN：CAN 收发器待机/使能与唤醒寄存器 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-S3 ↔ MSP430F5529 · R03-003） |
| [r03-cross-peripheral-periph-004.md](./r03-cross-peripheral-periph-004.md) | 外设/寄存器 | cross-peripheral | I2C：I2C 控制寄存器与 START/STOP 命令序列 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-004） |
| [r03-cross-peripheral-periph-005.md](./r03-cross-peripheral-periph-005.md) | 外设/寄存器 | cross-peripheral | I2C：I2C 地址寄存器与读写位配置 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-005） |
| [r03-cross-peripheral-periph-006.md](./r03-cross-peripheral-periph-006.md) | 外设/寄存器 | cross-peripheral | I2C：I2C 时钟分频/时序寄存器计算 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-006） |
| [r03-cross-peripheral-periph-007.md](./r03-cross-peripheral-periph-007.md) | 外设/寄存器 | cross-peripheral | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ ESP32-C3 · R03-007） |
| [r03-cross-peripheral-periph-008.md](./r03-cross-peripheral-periph-008.md) | 外设/寄存器 | cross-peripheral | I2C：I2C 中断使能、标志清除与服务函数 | 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ESP32 classic ↔ STM32F4 · R03-008） |
| [r03-cross-peripheral-wiring-001.md](./r03-cross-peripheral-wiring-001.md) | 模块接线 | cross-peripheral | I2C：I2C 时钟拉伸模块与挂死恢复 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ nRF52 · R03-001） |
| [r03-cross-peripheral-wiring-002.md](./r03-cross-peripheral-wiring-002.md) | 模块接线 | cross-peripheral | I2C：I2C 上拉电阻选型与总线电容 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ nRF5340 · R03-002） |
| [r03-cross-peripheral-wiring-003.md](./r03-cross-peripheral-wiring-003.md) | 模块接线 | cross-peripheral | I2C：I2C 逻辑分析仪抓包接线 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ nRF54 · R03-003） |
| [r03-cross-peripheral-wiring-004.md](./r03-cross-peripheral-wiring-004.md) | 模块接线 | cross-peripheral | SPI：SPI TFT/OLED 屏模块接线 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-004） |
| [r03-cross-peripheral-wiring-005.md](./r03-cross-peripheral-wiring-005.md) | 模块接线 | cross-peripheral | SPI：SPI Flash/EEPROM 模块接线 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ ATtiny · R03-005） |
| [r03-cross-peripheral-wiring-006.md](./r03-cross-peripheral-wiring-006.md) | 模块接线 | cross-peripheral | SPI：SPI 多从机片选与共用总线 | 跨平台外设/寄存器对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ 经典 8051 · R03-006） |
| [r03-cross-peripheral-toolchain-001.md](./r03-cross-peripheral-toolchain-001.md) | 工具链命令 | cross-peripheral | SPI：SPI DMA 吞吐测试与性能命令 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：SPI DMA 吞吐测试与性能命令（ESP32-C3 ↔ STM32F1 · R03-001） |
| [r03-cross-peripheral-toolchain-002.md](./r03-cross-peripheral-toolchain-002.md) | 工具链命令 | cross-peripheral | SPI：SPI 设备树/spidev 测试命令 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C3 ↔ STM32G4 · R03-002） |
| [r03-cross-peripheral-toolchain-003.md](./r03-cross-peripheral-toolchain-003.md) | 工具链命令 | cross-peripheral | SPI：SPI 错误日志与寄存器 dump 命令 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ STM32L4/L4+ · R03-003） |
| [r03-cross-peripheral-toolchain-004.md](./r03-cross-peripheral-toolchain-004.md) | 工具链命令 | cross-peripheral | UART：UART 串口工具与波特率测试命令 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：UART 串口工具与波特率测试命令（ESP32-C3 ↔ RP2040 · R03-004） |
| [r03-cross-peripheral-toolchain-005.md](./r03-cross-peripheral-toolchain-005.md) | 工具链命令 | cross-peripheral | UART：UART 日志捕获与时间戳命令 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ RP2350 · R03-005） |
| [r03-cross-peripheral-toolchain-006.md](./r03-cross-peripheral-toolchain-006.md) | 工具链命令 | cross-peripheral | UART：UART 回环/收发压力测试命令 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ nRF52 · R03-006） |
| [r03-cross-peripheral-toolchain-007.md](./r03-cross-peripheral-toolchain-007.md) | 工具链命令 | cross-peripheral | UART：UART RS485 方向切换测试命令 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：UART RS485 方向切换测试命令（ESP32-C3 ↔ nRF5340 · R03-007） |
| [r03-cross-peripheral-error-001.md](./r03-cross-peripheral-error-001.md) | 错误码 | cross-peripheral | UART：UART 流控 CTS 阻塞/死锁 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：UART 流控 CTS 阻塞/死锁（ESP32-C3 ↔ MSP430F5529 · R03-001） |
| [r03-cross-peripheral-error-002.md](./r03-cross-peripheral-error-002.md) | 错误码 | cross-peripheral | UART：UART DMA+IDLE 丢帧/分包错误 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：UART DMA+IDLE 丢帧/分包错误（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R03-002） |
| [r03-cross-peripheral-error-003.md](./r03-cross-peripheral-error-003.md) | 错误码 | cross-peripheral | UART：UART RS485 方向切换丢包错误 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：UART RS485 方向切换丢包错误（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-003） |
| [r03-cross-peripheral-error-004.md](./r03-cross-peripheral-error-004.md) | 错误码 | cross-peripheral | CAN：CAN 无 ACK/错误帧与总线关闭 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-004） |
| [r03-cross-peripheral-error-005.md](./r03-cross-peripheral-error-005.md) | 错误码 | cross-peripheral | CAN：CAN 终端缺失与反射错误 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ STM32F1 · R03-005） |
| [r03-cross-peripheral-error-006.md](./r03-cross-peripheral-error-006.md) | 错误码 | cross-peripheral | CAN：CAN 位定时/采样点不匹配错误 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ STM32G4 · R03-006） |
| [r03-cross-peripheral-error-007.md](./r03-cross-peripheral-error-007.md) | 错误码 | cross-peripheral | CAN：CAN 波特率不匹配与错误被动 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ STM32L4/L4+ · R03-007） |
| [r03-cross-peripheral-error-008.md](./r03-cross-peripheral-error-008.md) | 错误码 | cross-peripheral | CAN：CAN 过滤器/FIFO 溢出丢帧 | 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32F4 ↔ RP2040 · R03-008） |
| [r03-cross-peripheral-api-001.md](./r03-cross-peripheral-api-001.md) | API 对照 | cross-peripheral | CAN：CAN/CAN FD 帧格式与发送 API | 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：CAN/CAN FD 帧格式与发送 API（STM32F4 ↔ ATtiny · R03-001） |
| [r03-cross-peripheral-api-002.md](./r03-cross-peripheral-api-002.md) | API 对照 | cross-peripheral | CAN：CAN 收发器控制/低功耗 API | 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F4 ↔ 经典 8051 · R03-002） |
| [r03-cross-peripheral-api-003.md](./r03-cross-peripheral-api-003.md) | API 对照 | cross-peripheral | CAN：CAN 不同 SDK/协议栈 API 差异 | 跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F4 ↔ STC8 · R03-003） |
| [r03-cross-peripheral-api-004.md](./r03-cross-peripheral-api-004.md) | API 对照 | cross-peripheral | I2C：I2C 主机初始化与写寄存器 API | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-004） |
| [r03-cross-peripheral-api-005.md](./r03-cross-peripheral-api-005.md) | API 对照 | cross-peripheral | I2C：I2C 读寄存器/批量读写 API | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：I2C 读寄存器/批量读写 API（STM32F4 ↔ MSP430F5529 · R03-005） |
| [r03-cross-peripheral-api-006.md](./r03-cross-peripheral-api-006.md) | API 对照 | cross-peripheral | I2C：I2C 设备探测/地址扫描 API | 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-006） |
| [r03-cross-peripheral-api-007.md](./r03-cross-peripheral-api-007.md) | API 对照 | cross-peripheral | I2C：I2C 中断/回调与异步传输 API | 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-007） |
| [r03-cross-peripheral-api-008.md](./r03-cross-peripheral-api-008.md) | API 对照 | cross-peripheral | I2C：I2C DMA 传输与超时 API | 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：I2C DMA 传输与超时 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R03-008） |
| [r03-cross-peripheral-api-009.md](./r03-cross-peripheral-api-009.md) | API 对照 | cross-peripheral | I2C：I2C 从机模式与回调 API | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32G4 API 对照速查表：I2C 从机模式与回调 API（STM32F1 ↔ STM32G4 · R03-009） |
| [r03-cross-peripheral-api-010.md](./r03-cross-peripheral-api-010.md) | API 对照 | cross-peripheral | I2C：I2C 总线复位/错误恢复 API | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ STM32L4/L4+ · R03-010） |
| [r03-cross-peripheral-porting-001.md](./r03-cross-peripheral-porting-001.md) | 移植/验证 | cross-peripheral | I2C：I2C 从机模式迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——I2C 从机模式迁移（STM32F1 ↔ nRF5340 · R03-001） |
| [r03-cross-peripheral-porting-002.md](./r03-cross-peripheral-porting-002.md) | 移植/验证 | cross-peripheral | I2C：I2C 驱动分层与测试迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——I2C 驱动分层与测试迁移（STM32F1 ↔ nRF54 · R03-002） |
| [r03-cross-peripheral-porting-003.md](./r03-cross-peripheral-porting-003.md) | 移植/验证 | cross-peripheral | I2C：I2C 多从机/总线拓扑迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——I2C 多从机/总线拓扑迁移（STM32F1 ↔ ATmega328P · R03-003） |
| [r03-cross-peripheral-porting-004.md](./r03-cross-peripheral-porting-004.md) | 移植/验证 | cross-peripheral | SPI：SPI 主机/模式配置迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI 主机/模式配置迁移（STM32F1 ↔ ATtiny · R03-004） |
| [r03-cross-peripheral-porting-005.md](./r03-cross-peripheral-porting-005.md) | 移植/验证 | cross-peripheral | SPI：SPI 引脚/CS/电平迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——SPI 引脚/CS/电平迁移（STM32F1 ↔ 经典 8051 · R03-005） |
| [r03-cross-peripheral-porting-006.md](./r03-cross-peripheral-porting-006.md) | 移植/验证 | cross-peripheral | SPI：SPI 时钟/CPOL/CPHA 迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ STC8 · R03-006） |
| [r03-cross-peripheral-porting-007.md](./r03-cross-peripheral-porting-007.md) | 移植/验证 | cross-peripheral | SPI：SPI DMA/中断迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——SPI DMA/中断迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-007） |
| [r03-cross-peripheral-porting-008.md](./r03-cross-peripheral-porting-008.md) | 移植/验证 | cross-peripheral | SPI：SPI 多从机/设备模型迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——SPI 多从机/设备模型迁移（STM32F1 ↔ MSP430F5529 · R03-008） |
| [r03-cross-peripheral-porting-009.md](./r03-cross-peripheral-porting-009.md) | 移植/验证 | cross-peripheral | SPI：SPI Flash/屏驱动迁移 | 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——SPI Flash/屏驱动迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-009） |
| [r03-cross-pin-pinout-001.md](./r03-cross-pin-pinout-001.md) | 引脚映射 | cross-pin | CAN：CAN 低功耗唤醒与待机控制引脚 | 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ESP32-S3 ↔ ESP32-C3 · R03-001） |
| [r03-cross-pin-pinout-002.md](./r03-cross-pin-pinout-002.md) | 引脚映射 | cross-pin | CAN：CAN 总线拓扑、分支长度与终端测量 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ESP32-S3 ↔ STM32F4 · R03-002） |
| [r03-cross-pin-pinout-003.md](./r03-cross-pin-pinout-003.md) | 引脚映射 | cross-pin | CAN：CAN 错误帧与总线故障引脚排查 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ESP32-S3 ↔ STM32F1 · R03-003） |
| [r03-cross-pin-pinout-004.md](./r03-cross-pin-pinout-004.md) | 引脚映射 | cross-pin | I2C：I2C SDA/SCL 引脚映射与上拉位置 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（ESP32-S3 ↔ STM32G4 · R03-004） |
| [r03-cross-pin-pinout-005.md](./r03-cross-pin-pinout-005.md) | 引脚映射 | cross-pin | I2C：I2C 多实例引脚复用与重映射 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：I2C 多实例引脚复用与重映射（ESP32-S3 ↔ STM32L4/L4+ · R03-005） |
| [r03-cross-pin-pinout-006.md](./r03-cross-pin-pinout-006.md) | 引脚映射 | cross-pin | I2C：I2C 开漏输出与 5V 电平转换引脚 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ESP32-S3 ↔ RP2040 · R03-006） |
| [r03-cross-pin-pinout-007.md](./r03-cross-pin-pinout-007.md) | 引脚映射 | cross-pin | I2C：I2C 时钟拉伸与总线恢复引脚 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ESP32-S3 ↔ RP2350 · R03-007） |
| [r03-cross-pin-periph-001.md](./r03-cross-pin-periph-001.md) | 外设/寄存器 | cross-pin | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32-S3 ↔ STC8 · R03-001） |
| [r03-cross-pin-periph-002.md](./r03-cross-pin-periph-002.md) | 外设/寄存器 | cross-pin | I2C：I2C 时钟拉伸与超时恢复寄存器 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（ESP32-S3 ↔ MSP430G2 LaunchPad · R03-002） |
| [r03-cross-pin-periph-003.md](./r03-cross-pin-periph-003.md) | 外设/寄存器 | cross-pin | I2C：I2C 从机地址过滤与双地址配置 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ESP32-S3 ↔ MSP430F5529 · R03-003） |
| [r03-cross-pin-periph-004.md](./r03-cross-pin-periph-004.md) | 外设/寄存器 | cross-pin | SPI：SPI 控制寄存器 CR1/CR2 配置 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-004） |
| [r03-cross-pin-periph-005.md](./r03-cross-pin-periph-005.md) | 外设/寄存器 | cross-pin | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-005） |
| [r03-cross-pin-periph-006.md](./r03-cross-pin-periph-006.md) | 外设/寄存器 | cross-pin | SPI：SPI 波特率预分频与时钟模式 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-006） |
| [r03-cross-pin-periph-007.md](./r03-cross-pin-periph-007.md) | 外设/寄存器 | cross-pin | SPI：SPI 数据寄存器与 8/16 位帧 | 跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（ESP32 classic ↔ ESP32-C3 · R03-007） |
| [r03-cross-pin-wiring-001.md](./r03-cross-pin-wiring-001.md) | 模块接线 | cross-pin | SPI：SPI 长线/背板与时钟完整性 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32 classic ↔ nRF52 · R03-001） |
| [r03-cross-pin-wiring-002.md](./r03-cross-pin-wiring-002.md) | 模块接线 | cross-pin | SPI：SPI 移位寄存器/数码管扩展接线 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：SPI 移位寄存器/数码管扩展接线（ESP32 classic ↔ nRF5340 · R03-002） |
| [r03-cross-pin-wiring-003.md](./r03-cross-pin-wiring-003.md) | 模块接线 | cross-pin | SPI：SPI SD 卡模块接线与电平 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：SPI SD 卡模块接线与电平（ESP32 classic ↔ nRF54 · R03-003） |
| [r03-cross-pin-wiring-004.md](./r03-cross-pin-wiring-004.md) | 模块接线 | cross-pin | UART：USB-TTL 串口模块接线与共地 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32 classic ↔ ATmega328P · R03-004） |
| [r03-cross-pin-wiring-005.md](./r03-cross-pin-wiring-005.md) | 模块接线 | cross-pin | UART：UART GPS/蓝牙模块接线 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：UART GPS/蓝牙模块接线（ESP32 classic ↔ ATtiny · R03-005） |
| [r03-cross-pin-wiring-006.md](./r03-cross-pin-wiring-006.md) | 模块接线 | cross-pin | UART：UART RS232 电平转换接线 | 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：UART RS232 电平转换接线（ESP32 classic ↔ 经典 8051 · R03-006） |
| [r03-cross-pin-toolchain-001.md](./r03-cross-pin-toolchain-001.md) | 工具链命令 | cross-pin | UART：UART 固件烧录与自动下载命令 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：UART 固件烧录与自动下载命令（ESP32-C3 ↔ STM32F1 · R03-001） |
| [r03-cross-pin-toolchain-002.md](./r03-cross-pin-toolchain-002.md) | 工具链命令 | cross-pin | UART：UART 线序/电平测量命令 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：UART 线序/电平测量命令（ESP32-C3 ↔ STM32G4 · R03-002） |
| [r03-cross-pin-toolchain-003.md](./r03-cross-pin-toolchain-003.md) | 工具链命令 | cross-pin | UART：UART 协议解析与校验脚本命令 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：UART 协议解析与校验脚本命令（ESP32-C3 ↔ STM32L4/L4+ · R03-003） |
| [r03-cross-pin-toolchain-004.md](./r03-cross-pin-toolchain-004.md) | 工具链命令 | cross-pin | CAN：CAN 接口配置与 bitrate 设置命令 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（ESP32-C3 ↔ RP2040 · R03-004） |
| [r03-cross-pin-toolchain-005.md](./r03-cross-pin-toolchain-005.md) | 工具链命令 | cross-pin | CAN：CAN 报文收发 candump/cansend 命令 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ESP32-C3 ↔ RP2350 · R03-005） |
| [r03-cross-pin-toolchain-006.md](./r03-cross-pin-toolchain-006.md) | 工具链命令 | cross-pin | CAN：CAN 错误计数与状态查询命令 | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：CAN 错误计数与状态查询命令（ESP32-C3 ↔ nRF52 · R03-006） |
| [r03-cross-pin-error-001.md](./r03-cross-pin-error-001.md) | 错误码 | cross-pin | CAN：CAN 仲裁丢失与优先级反转 | 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：CAN 仲裁丢失与优先级反转（ESP32-C3 ↔ MSP430F5529 · R03-001） |
| [r03-cross-pin-error-002.md](./r03-cross-pin-error-002.md) | 错误码 | cross-pin | CAN：CAN 收发器待机/电平错误 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：CAN 收发器待机/电平错误（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R03-002） |
| [r03-cross-pin-error-003.md](./r03-cross-pin-error-003.md) | 错误码 | cross-pin | CAN：CAN 隔离器/共模干扰错误 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：CAN 隔离器/共模干扰错误（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-003） |
| [r03-cross-pin-error-004.md](./r03-cross-pin-error-004.md) | 错误码 | cross-pin | I2C：I2C NACK/地址无应答错误 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：I2C NACK/地址无应答错误（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-004） |
| [r03-cross-pin-error-005.md](./r03-cross-pin-error-005.md) | 错误码 | cross-pin | I2C：I2C 仲裁丢失与多主冲突 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：I2C 仲裁丢失与多主冲突（STM32F4 ↔ STM32F1 · R03-005） |
| [r03-cross-pin-error-006.md](./r03-cross-pin-error-006.md) | 错误码 | cross-pin | I2C：I2C 总线忙/SCL 被拉低超时 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32G4 错误码速查表：I2C 总线忙/SCL 被拉低超时（STM32F4 ↔ STM32G4 · R03-006） |
| [r03-cross-pin-error-007.md](./r03-cross-pin-error-007.md) | 错误码 | cross-pin | I2C：I2C 时钟拉伸超时与恢复失败 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：I2C 时钟拉伸超时与恢复失败（STM32F4 ↔ STM32L4/L4+ · R03-007） |
| [r03-cross-pin-api-001.md](./r03-cross-pin-api-001.md) | API 对照 | cross-pin | I2C：I2C 从机模式与回调 API | 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：I2C 从机模式与回调 API（STM32F4 ↔ ATtiny · R03-001） |
| [r03-cross-pin-api-002.md](./r03-cross-pin-api-002.md) | API 对照 | cross-pin | I2C：I2C 总线复位/错误恢复 API | 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：I2C 总线复位/错误恢复 API（STM32F4 ↔ 经典 8051 · R03-002） |
| [r03-cross-pin-api-003.md](./r03-cross-pin-api-003.md) | API 对照 | cross-pin | I2C：I2C 不同 SDK 版本 API 差异 | 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32F4 ↔ STC8 · R03-003） |
| [r03-cross-pin-api-004.md](./r03-cross-pin-api-004.md) | API 对照 | cross-pin | SPI：SPI 主机初始化与模式 API | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：SPI 主机初始化与模式 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-004） |
| [r03-cross-pin-api-005.md](./r03-cross-pin-api-005.md) | API 对照 | cross-pin | SPI：SPI 阻塞发送/接收/全双工 API | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32F4 ↔ MSP430F5529 · R03-005） |
| [r03-cross-pin-api-006.md](./r03-cross-pin-api-006.md) | API 对照 | cross-pin | SPI：SPI DMA/中断传输 API | 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：SPI DMA/中断传输 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-006） |
| [r03-cross-pin-api-007.md](./r03-cross-pin-api-007.md) | API 对照 | cross-pin | SPI：SPI 多从机设备添加/片选 API | 跨平台引脚复用与电气｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：SPI 多从机设备添加/片选 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-007） |
| [r03-cross-pin-api-008.md](./r03-cross-pin-api-008.md) | API 对照 | cross-pin | SPI：SPI 传输超时/错误处理 API | 跨平台引脚复用与电气｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：SPI 传输超时/错误处理 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R03-008） |
| [r03-cross-pin-api-009.md](./r03-cross-pin-api-009.md) | API 对照 | cross-pin | SPI：SPI QSPI/四线模式 API | 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：SPI QSPI/四线模式 API（STM32F1 ↔ STM32G4 · R03-009） |
| [r03-cross-pin-porting-001.md](./r03-cross-pin-porting-001.md) | 移植/验证 | cross-pin | SPI：SPI Flash/屏驱动迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——SPI Flash/屏驱动迁移（STM32F1 ↔ nRF5340 · R03-001） |
| [r03-cross-pin-porting-002.md](./r03-cross-pin-porting-002.md) | 移植/验证 | cross-pin | SPI：SPI 错误处理与重试迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——SPI 错误处理与重试迁移（STM32F1 ↔ nRF54 · R03-002） |
| [r03-cross-pin-porting-003.md](./r03-cross-pin-porting-003.md) | 移植/验证 | cross-pin | SPI：SPI 四线 QSPI 迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——SPI 四线 QSPI 迁移（STM32F1 ↔ ATmega328P · R03-003） |
| [r03-cross-pin-porting-004.md](./r03-cross-pin-porting-004.md) | 移植/验证 | cross-pin | UART：UART 初始化/波特率迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——UART 初始化/波特率迁移（STM32F1 ↔ ATtiny · R03-004） |
| [r03-cross-pin-porting-005.md](./r03-cross-pin-porting-005.md) | 移植/验证 | cross-pin | UART：UART 引脚/流控迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——UART 引脚/流控迁移（STM32F1 ↔ 经典 8051 · R03-005） |
| [r03-cross-pin-porting-006.md](./r03-cross-pin-porting-006.md) | 移植/验证 | cross-pin | UART：UART 中断/DMA/IDLE 迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——UART 中断/DMA/IDLE 迁移（STM32F1 ↔ STC8 · R03-006） |
| [r03-cross-pin-porting-007.md](./r03-cross-pin-porting-007.md) | 移植/验证 | cross-pin | UART：UART RS485 方向控制迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——UART RS485 方向控制迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-007） |
| [r03-cross-pin-porting-008.md](./r03-cross-pin-porting-008.md) | 移植/验证 | cross-pin | UART：UART 错误回调迁移 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——UART 错误回调迁移（STM32F1 ↔ MSP430F5529 · R03-008） |
| [r03-cross-porting-pinout-001.md](./r03-cross-porting-pinout-001.md) | 引脚映射 | cross-porting | UART：UART 多实例复用与引脚重映射 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32F1 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-S3 ↔ STM32F1 · R03-001） |
| [r03-cross-porting-pinout-002.md](./r03-cross-porting-pinout-002.md) | 引脚映射 | cross-porting | UART：UART 隔离/浪涌保护与共地引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ STM32G4 · R03-002） |
| [r03-cross-porting-pinout-003.md](./r03-cross-porting-pinout-003.md) | 引脚映射 | cross-porting | UART：UART 波特率误差与晶振时钟引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ STM32L4/L4+ · R03-003） |
| [r03-cross-porting-pinout-004.md](./r03-cross-porting-pinout-004.md) | 引脚映射 | cross-porting | CAN：CAN TX/RX 收发器引脚与终端电阻 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-S3 ↔ RP2040 · R03-004） |
| [r03-cross-porting-pinout-005.md](./r03-cross-porting-pinout-005.md) | 引脚映射 | cross-porting | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ RP2350 · R03-005） |
| [r03-cross-porting-pinout-006.md](./r03-cross-porting-pinout-006.md) | 引脚映射 | cross-porting | CAN：CAN 隔离收发器与共模电感引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ESP32-S3 ↔ nRF52 · R03-006） |
| [r03-cross-porting-pinout-007.md](./r03-cross-porting-pinout-007.md) | 引脚映射 | cross-porting | CAN：CAN 位定时与采样点时钟源引脚 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ nRF5340 · R03-007） |
| [r03-cross-porting-pinout-008.md](./r03-cross-porting-pinout-008.md) | 引脚映射 | cross-porting | CAN：CAN 过滤器与接收引脚复用 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-S3 ↔ nRF54 · R03-008） |
| [r03-cross-porting-periph-001.md](./r03-cross-porting-periph-001.md) | 外设/寄存器 | cross-porting | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（ESP32-S3 ↔ MSP430F5529 · R03-001） |
| [r03-cross-porting-periph-002.md](./r03-cross-porting-periph-002.md) | 外设/寄存器 | cross-porting | CAN：CAN/CAN FD 数据段位定时与帧格式 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-002） |
| [r03-cross-porting-periph-003.md](./r03-cross-porting-periph-003.md) | 外设/寄存器 | cross-porting | CAN：CAN 收发器待机/使能与唤醒寄存器 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-003） |
| [r03-cross-porting-periph-004.md](./r03-cross-porting-periph-004.md) | 外设/寄存器 | cross-porting | I2C：I2C 控制寄存器与 START/STOP 命令序列 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-004） |
| [r03-cross-porting-periph-005.md](./r03-cross-porting-periph-005.md) | 外设/寄存器 | cross-porting | I2C：I2C 地址寄存器与读写位配置 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32 classic ↔ ESP32-C3 · R03-005） |
| [r03-cross-porting-periph-006.md](./r03-cross-porting-periph-006.md) | 外设/寄存器 | cross-porting | I2C：I2C 时钟分频/时序寄存器计算 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32 classic ↔ STM32F4 · R03-006） |
| [r03-cross-porting-periph-007.md](./r03-cross-porting-periph-007.md) | 外设/寄存器 | cross-porting | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ STM32F1 · R03-007） |
| [r03-cross-porting-periph-008.md](./r03-cross-porting-periph-008.md) | 外设/寄存器 | cross-porting | I2C：I2C 中断使能、标志清除与服务函数 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ESP32 classic ↔ STM32G4 · R03-008） |
| [r03-cross-porting-periph-009.md](./r03-cross-porting-periph-009.md) | 外设/寄存器 | cross-porting | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32 classic ↔ STM32L4/L4+ · R03-009） |
| [r03-cross-porting-wiring-001.md](./r03-cross-porting-wiring-001.md) | 模块接线 | cross-porting | I2C：I2C 时钟拉伸模块与挂死恢复 | 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ nRF54 · R03-001） |
| [r03-cross-porting-wiring-002.md](./r03-cross-porting-wiring-002.md) | 模块接线 | cross-porting | I2C：I2C 上拉电阻选型与总线电容 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ ATmega328P · R03-002） |
| [r03-cross-porting-wiring-003.md](./r03-cross-porting-wiring-003.md) | 模块接线 | cross-porting | I2C：I2C 逻辑分析仪抓包接线 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ ATtiny · R03-003） |
| [r03-cross-porting-wiring-004.md](./r03-cross-porting-wiring-004.md) | 模块接线 | cross-porting | SPI：SPI TFT/OLED 屏模块接线 | 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ 经典 8051 · R03-004） |
| [r03-cross-porting-wiring-005.md](./r03-cross-porting-wiring-005.md) | 模块接线 | cross-porting | SPI：SPI Flash/EEPROM 模块接线 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ STC8 · R03-005） |
| [r03-cross-porting-wiring-006.md](./r03-cross-porting-wiring-006.md) | 模块接线 | cross-porting | SPI：SPI 多从机片选与共用总线 | 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ MSP430G2 LaunchPad · R03-006） |
| [r03-cross-porting-toolchain-001.md](./r03-cross-porting-toolchain-001.md) | 工具链命令 | cross-porting | SPI：SPI DMA 吞吐测试与性能命令 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI DMA 吞吐测试与性能命令（ESP32-C3 ↔ STM32L4/L4+ · R03-001） |
| [r03-cross-porting-toolchain-002.md](./r03-cross-porting-toolchain-002.md) | 工具链命令 | cross-porting | SPI：SPI 设备树/spidev 测试命令 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2040 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C3 ↔ RP2040 · R03-002） |
| [r03-cross-porting-toolchain-003.md](./r03-cross-porting-toolchain-003.md) | 工具链命令 | cross-porting | SPI：SPI 错误日志与寄存器 dump 命令 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ RP2350 · R03-003） |
| [r03-cross-porting-toolchain-004.md](./r03-cross-porting-toolchain-004.md) | 工具链命令 | cross-porting | UART：UART 串口工具与波特率测试命令 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 串口工具与波特率测试命令（ESP32-C3 ↔ nRF52 · R03-004） |
| [r03-cross-porting-toolchain-005.md](./r03-cross-porting-toolchain-005.md) | 工具链命令 | cross-porting | UART：UART 日志捕获与时间戳命令 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ nRF5340 · R03-005） |
| [r03-cross-porting-toolchain-006.md](./r03-cross-porting-toolchain-006.md) | 工具链命令 | cross-porting | UART：UART 回环/收发压力测试命令 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ nRF54 · R03-006） |
| [r03-cross-porting-toolchain-007.md](./r03-cross-porting-toolchain-007.md) | 工具链命令 | cross-porting | UART：UART RS485 方向切换测试命令 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：UART RS485 方向切换测试命令（ESP32-C3 ↔ ATmega328P · R03-007） |
| [r03-cross-porting-error-001.md](./r03-cross-porting-error-001.md) | 错误码 | cross-porting | UART：UART 流控 CTS 阻塞/死锁 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：UART 流控 CTS 阻塞/死锁（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-001） |
| [r03-cross-porting-error-002.md](./r03-cross-porting-error-002.md) | 错误码 | cross-porting | UART：UART DMA+IDLE 丢帧/分包错误 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：UART DMA+IDLE 丢帧/分包错误（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-002） |
| [r03-cross-porting-error-003.md](./r03-cross-porting-error-003.md) | 错误码 | cross-porting | UART：UART RS485 方向切换丢包错误 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：UART RS485 方向切换丢包错误（STM32F4 ↔ STM32F1 · R03-003） |
| [r03-cross-porting-error-004.md](./r03-cross-porting-error-004.md) | 错误码 | cross-porting | CAN：CAN 无 ACK/错误帧与总线关闭 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：CAN 无 ACK/错误帧与总线关闭（STM32F4 ↔ STM32G4 · R03-004） |
| [r03-cross-porting-error-005.md](./r03-cross-porting-error-005.md) | 错误码 | cross-porting | CAN：CAN 终端缺失与反射错误 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ STM32L4/L4+ · R03-005） |
| [r03-cross-porting-error-006.md](./r03-cross-porting-error-006.md) | 错误码 | cross-porting | CAN：CAN 位定时/采样点不匹配错误 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ RP2040 · R03-006） |
| [r03-cross-porting-error-007.md](./r03-cross-porting-error-007.md) | 错误码 | cross-porting | CAN：CAN 波特率不匹配与错误被动 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ RP2350 · R03-007） |
| [r03-cross-porting-error-008.md](./r03-cross-porting-error-008.md) | 错误码 | cross-porting | CAN：CAN 过滤器/FIFO 溢出丢帧 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32F4 ↔ nRF52 · R03-008） |
| [r03-cross-porting-error-009.md](./r03-cross-porting-error-009.md) | 错误码 | cross-porting | CAN：CAN 仲裁丢失与优先级反转 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：CAN 仲裁丢失与优先级反转（STM32F4 ↔ nRF5340 · R03-009） |
| [r03-cross-porting-api-001.md](./r03-cross-porting-api-001.md) | API 对照 | cross-porting | CAN：CAN/CAN FD 帧格式与发送 API | 跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：CAN/CAN FD 帧格式与发送 API（STM32F4 ↔ STC8 · R03-001） |
| [r03-cross-porting-api-002.md](./r03-cross-porting-api-002.md) | API 对照 | cross-porting | CAN：CAN 收发器控制/低功耗 API | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：CAN 收发器控制/低功耗 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-002） |
| [r03-cross-porting-api-003.md](./r03-cross-porting-api-003.md) | API 对照 | cross-porting | CAN：CAN 不同 SDK/协议栈 API 差异 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F4 ↔ MSP430F5529 · R03-003） |
| [r03-cross-porting-api-004.md](./r03-cross-porting-api-004.md) | API 对照 | cross-porting | I2C：I2C 主机初始化与写寄存器 API | 跨平台移植指南+验证清单｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-004） |
| [r03-cross-porting-api-005.md](./r03-cross-porting-api-005.md) | API 对照 | cross-porting | I2C：I2C 读寄存器/批量读写 API | 跨平台移植指南+验证清单｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：I2C 读寄存器/批量读写 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-005） |
| [r03-cross-porting-api-006.md](./r03-cross-porting-api-006.md) | API 对照 | cross-porting | I2C：I2C 设备探测/地址扫描 API | 跨平台移植指南+验证清单｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：I2C 设备探测/地址扫描 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R03-006） |
| [r03-cross-porting-api-007.md](./r03-cross-porting-api-007.md) | API 对照 | cross-porting | I2C：I2C 中断/回调与异步传输 API | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F1 ↔ STM32G4 · R03-007） |
| [r03-cross-porting-api-008.md](./r03-cross-porting-api-008.md) | API 对照 | cross-porting | I2C：I2C DMA 传输与超时 API | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：I2C DMA 传输与超时 API（STM32F1 ↔ STM32L4/L4+ · R03-008） |
| [r03-cross-porting-api-009.md](./r03-cross-porting-api-009.md) | API 对照 | cross-porting | I2C：I2C 从机模式与回调 API | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：I2C 从机模式与回调 API（STM32F1 ↔ RP2040 · R03-009） |
| [r03-cross-porting-api-010.md](./r03-cross-porting-api-010.md) | API 对照 | cross-porting | I2C：I2C 总线复位/错误恢复 API | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ RP2350 · R03-010） |
| [r03-cross-porting-api-011.md](./r03-cross-porting-api-011.md) | API 对照 | cross-porting | I2C：I2C 不同 SDK 版本 API 差异 | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32F1 ↔ nRF52 · R03-011） |
| [r03-cross-porting-porting-001.md](./r03-cross-porting-porting-001.md) | 移植/验证 | cross-porting | I2C：I2C 从机模式迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——I2C 从机模式迁移（STM32F1 ↔ ATmega328P · R03-001） |
| [r03-cross-porting-porting-002.md](./r03-cross-porting-porting-002.md) | 移植/验证 | cross-porting | I2C：I2C 驱动分层与测试迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——I2C 驱动分层与测试迁移（STM32F1 ↔ ATtiny · R03-002） |
| [r03-cross-porting-porting-003.md](./r03-cross-porting-porting-003.md) | 移植/验证 | cross-porting | I2C：I2C 多从机/总线拓扑迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——I2C 多从机/总线拓扑迁移（STM32F1 ↔ 经典 8051 · R03-003） |
| [r03-cross-porting-porting-004.md](./r03-cross-porting-porting-004.md) | 移植/验证 | cross-porting | SPI：SPI 主机/模式配置迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——SPI 主机/模式配置迁移（STM32F1 ↔ STC8 · R03-004） |
| [r03-cross-porting-porting-005.md](./r03-cross-porting-porting-005.md) | 移植/验证 | cross-porting | SPI：SPI 引脚/CS/电平迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——SPI 引脚/CS/电平迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-005） |
| [r03-cross-porting-porting-006.md](./r03-cross-porting-porting-006.md) | 移植/验证 | cross-porting | SPI：SPI 时钟/CPOL/CPHA 迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ MSP430F5529 · R03-006） |
| [r03-cross-porting-porting-007.md](./r03-cross-porting-porting-007.md) | 移植/验证 | cross-porting | SPI：SPI DMA/中断迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——SPI DMA/中断迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-007） |
| [r03-cross-porting-porting-008.md](./r03-cross-porting-porting-008.md) | 移植/验证 | cross-porting | SPI：SPI 多从机/设备模型迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——SPI 多从机/设备模型迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R03-008） |
| [r03-cross-porting-porting-009.md](./r03-cross-porting-porting-009.md) | 移植/验证 | cross-porting | SPI：SPI Flash/屏驱动迁移 | 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——SPI Flash/屏驱动迁移（STM32F1 ↔ 全志 H3/H6/A64/D1 · R03-009） |
| [r03-cross-porting-porting-010.md](./r03-cross-porting-porting-010.md) | 移植/验证 | cross-porting | SPI：SPI 错误处理与重试迁移 | 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——SPI 错误处理与重试迁移（STM32G4 ↔ STM32L4/L4+ · R03-010） |
| [r03-cross-toolchain-pinout-001.md](./r03-cross-toolchain-pinout-001.md) | 引脚映射 | cross-toolchain | UART：UART 波特率误差与晶振时钟引脚 | 跨平台工具链命令｜ESP32-S3 ↔ STM32F1 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ STM32F1 · R03-001） |
| [r03-cross-toolchain-pinout-002.md](./r03-cross-toolchain-pinout-002.md) | 引脚映射 | cross-toolchain | CAN：CAN TX/RX 收发器引脚与终端电阻 | 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-S3 ↔ STM32G4 · R03-002） |
| [r03-cross-toolchain-pinout-003.md](./r03-cross-toolchain-pinout-003.md) | 引脚映射 | cross-toolchain | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ STM32L4/L4+ · R03-003） |
| [r03-cross-toolchain-pinout-004.md](./r03-cross-toolchain-pinout-004.md) | 引脚映射 | cross-toolchain | CAN：CAN 隔离收发器与共模电感引脚 | 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ESP32-S3 ↔ RP2040 · R03-004） |
| [r03-cross-toolchain-pinout-005.md](./r03-cross-toolchain-pinout-005.md) | 引脚映射 | cross-toolchain | CAN：CAN 位定时与采样点时钟源引脚 | 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ RP2350 · R03-005） |
| [r03-cross-toolchain-pinout-006.md](./r03-cross-toolchain-pinout-006.md) | 引脚映射 | cross-toolchain | CAN：CAN 过滤器与接收引脚复用 | 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-S3 ↔ nRF52 · R03-006） |
| [r03-cross-toolchain-periph-001.md](./r03-cross-toolchain-periph-001.md) | 外设/寄存器 | cross-toolchain | CAN：CAN 收发器待机/使能与唤醒寄存器 | 跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-S3 ↔ MSP430F5529 · R03-001） |
| [r03-cross-toolchain-periph-002.md](./r03-cross-toolchain-periph-002.md) | 外设/寄存器 | cross-toolchain | I2C：I2C 控制寄存器与 START/STOP 命令序列 | 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-002） |
| [r03-cross-toolchain-periph-003.md](./r03-cross-toolchain-periph-003.md) | 外设/寄存器 | cross-toolchain | I2C：I2C 地址寄存器与读写位配置 | 跨平台工具链命令｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-003） |
| [r03-cross-toolchain-periph-004.md](./r03-cross-toolchain-periph-004.md) | 外设/寄存器 | cross-toolchain | I2C：I2C 时钟分频/时序寄存器计算 | 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-004） |
| [r03-cross-toolchain-periph-005.md](./r03-cross-toolchain-periph-005.md) | 外设/寄存器 | cross-toolchain | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ ESP32-C3 · R03-005） |
| [r03-cross-toolchain-periph-006.md](./r03-cross-toolchain-periph-006.md) | 外设/寄存器 | cross-toolchain | I2C：I2C 中断使能、标志清除与服务函数 | 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ESP32 classic ↔ STM32F4 · R03-006） |
| [r03-cross-toolchain-periph-007.md](./r03-cross-toolchain-periph-007.md) | 外设/寄存器 | cross-toolchain | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32 classic ↔ STM32F1 · R03-007） |
| [r03-cross-toolchain-wiring-001.md](./r03-cross-toolchain-wiring-001.md) | 模块接线 | cross-toolchain | I2C：I2C 逻辑分析仪抓包接线 | 跨平台工具链命令｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ nRF54 · R03-001） |
| [r03-cross-toolchain-wiring-002.md](./r03-cross-toolchain-wiring-002.md) | 模块接线 | cross-toolchain | SPI：SPI TFT/OLED 屏模块接线 | 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-002） |
| [r03-cross-toolchain-wiring-003.md](./r03-cross-toolchain-wiring-003.md) | 模块接线 | cross-toolchain | SPI：SPI Flash/EEPROM 模块接线 | 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ ATtiny · R03-003） |
| [r03-cross-toolchain-wiring-004.md](./r03-cross-toolchain-wiring-004.md) | 模块接线 | cross-toolchain | SPI：SPI 多从机片选与共用总线 | 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ 经典 8051 · R03-004） |
| [r03-cross-toolchain-wiring-005.md](./r03-cross-toolchain-wiring-005.md) | 模块接线 | cross-toolchain | SPI：SPI 电平转换与串联电阻接线 | 跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：SPI 电平转换与串联电阻接线（ESP32 classic ↔ STC8 · R03-005） |
| [r03-cross-toolchain-toolchain-001.md](./r03-cross-toolchain-toolchain-001.md) | 工具链命令 | cross-toolchain | SPI：SPI 错误日志与寄存器 dump 命令 | 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ STM32L4/L4+ · R03-001） |
| [r03-cross-toolchain-toolchain-002.md](./r03-cross-toolchain-toolchain-002.md) | 工具链命令 | cross-toolchain | UART：UART 串口工具与波特率测试命令 | 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：UART 串口工具与波特率测试命令（ESP32-C3 ↔ RP2040 · R03-002） |
| [r03-cross-toolchain-toolchain-003.md](./r03-cross-toolchain-toolchain-003.md) | 工具链命令 | cross-toolchain | UART：UART 日志捕获与时间戳命令 | 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ RP2350 · R03-003） |
| [r03-cross-toolchain-toolchain-004.md](./r03-cross-toolchain-toolchain-004.md) | 工具链命令 | cross-toolchain | UART：UART 回环/收发压力测试命令 | 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ nRF52 · R03-004） |
| [r03-cross-toolchain-toolchain-005.md](./r03-cross-toolchain-toolchain-005.md) | 工具链命令 | cross-toolchain | UART：UART RS485 方向切换测试命令 | 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：UART RS485 方向切换测试命令（ESP32-C3 ↔ nRF5340 · R03-005） |
| [r03-cross-toolchain-toolchain-006.md](./r03-cross-toolchain-toolchain-006.md) | 工具链命令 | cross-toolchain | UART：UART DMA/中断吞吐测试命令 | 跨平台工具链命令｜ESP32-C3 ↔ nRF54 工具链命令速查表：UART DMA/中断吞吐测试命令（ESP32-C3 ↔ nRF54 · R03-006） |
| [r03-cross-toolchain-error-001.md](./r03-cross-toolchain-error-001.md) | 错误码 | cross-toolchain | UART：UART RS485 方向切换丢包错误 | 跨平台工具链命令｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：UART RS485 方向切换丢包错误（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-001） |
| [r03-cross-toolchain-error-002.md](./r03-cross-toolchain-error-002.md) | 错误码 | cross-toolchain | CAN：CAN 无 ACK/错误帧与总线关闭 | 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-002） |
| [r03-cross-toolchain-error-003.md](./r03-cross-toolchain-error-003.md) | 错误码 | cross-toolchain | CAN：CAN 终端缺失与反射错误 | 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ STM32F1 · R03-003） |
| [r03-cross-toolchain-error-004.md](./r03-cross-toolchain-error-004.md) | 错误码 | cross-toolchain | CAN：CAN 位定时/采样点不匹配错误 | 跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ STM32G4 · R03-004） |
| [r03-cross-toolchain-error-005.md](./r03-cross-toolchain-error-005.md) | 错误码 | cross-toolchain | CAN：CAN 波特率不匹配与错误被动 | 跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ STM32L4/L4+ · R03-005） |
| [r03-cross-toolchain-error-006.md](./r03-cross-toolchain-error-006.md) | 错误码 | cross-toolchain | CAN：CAN 过滤器/FIFO 溢出丢帧 | 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32F4 ↔ RP2040 · R03-006） |
| [r03-cross-toolchain-error-007.md](./r03-cross-toolchain-error-007.md) | 错误码 | cross-toolchain | CAN：CAN 仲裁丢失与优先级反转 | 跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：CAN 仲裁丢失与优先级反转（STM32F4 ↔ RP2350 · R03-007） |
| [r03-cross-toolchain-api-001.md](./r03-cross-toolchain-api-001.md) | API 对照 | cross-toolchain | CAN：CAN 不同 SDK/协议栈 API 差异 | 跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F4 ↔ STC8 · R03-001） |
| [r03-cross-toolchain-api-002.md](./r03-cross-toolchain-api-002.md) | API 对照 | cross-toolchain | I2C：I2C 主机初始化与写寄存器 API | 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-002） |
| [r03-cross-toolchain-api-003.md](./r03-cross-toolchain-api-003.md) | API 对照 | cross-toolchain | I2C：I2C 读寄存器/批量读写 API | 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：I2C 读寄存器/批量读写 API（STM32F4 ↔ MSP430F5529 · R03-003） |
| [r03-cross-toolchain-api-004.md](./r03-cross-toolchain-api-004.md) | API 对照 | cross-toolchain | I2C：I2C 设备探测/地址扫描 API | 跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-004） |
| [r03-cross-toolchain-api-005.md](./r03-cross-toolchain-api-005.md) | API 对照 | cross-toolchain | I2C：I2C 中断/回调与异步传输 API | 跨平台工具链命令｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-005） |
| [r03-cross-toolchain-api-006.md](./r03-cross-toolchain-api-006.md) | API 对照 | cross-toolchain | I2C：I2C DMA 传输与超时 API | 跨平台工具链命令｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：I2C DMA 传输与超时 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R03-006） |
| [r03-cross-toolchain-api-007.md](./r03-cross-toolchain-api-007.md) | API 对照 | cross-toolchain | I2C：I2C 从机模式与回调 API | 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：I2C 从机模式与回调 API（STM32F1 ↔ STM32G4 · R03-007） |
| [r03-cross-toolchain-api-008.md](./r03-cross-toolchain-api-008.md) | API 对照 | cross-toolchain | I2C：I2C 总线复位/错误恢复 API | 跨平台工具链命令｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ STM32L4/L4+ · R03-008） |
| [r03-cross-toolchain-api-009.md](./r03-cross-toolchain-api-009.md) | API 对照 | cross-toolchain | I2C：I2C 不同 SDK 版本 API 差异 | 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32F1 ↔ RP2040 · R03-009） |
| [r03-cross-toolchain-porting-001.md](./r03-cross-toolchain-porting-001.md) | 移植/验证 | cross-toolchain | I2C：I2C 多从机/总线拓扑迁移 | 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——I2C 多从机/总线拓扑迁移（STM32F1 ↔ ATmega328P · R03-001） |
| [r03-cross-toolchain-porting-002.md](./r03-cross-toolchain-porting-002.md) | 移植/验证 | cross-toolchain | SPI：SPI 主机/模式配置迁移 | 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI 主机/模式配置迁移（STM32F1 ↔ ATtiny · R03-002） |
| [r03-cross-toolchain-porting-003.md](./r03-cross-toolchain-porting-003.md) | 移植/验证 | cross-toolchain | SPI：SPI 引脚/CS/电平迁移 | 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——SPI 引脚/CS/电平迁移（STM32F1 ↔ 经典 8051 · R03-003） |
| [r03-cross-toolchain-porting-004.md](./r03-cross-toolchain-porting-004.md) | 移植/验证 | cross-toolchain | SPI：SPI 时钟/CPOL/CPHA 迁移 | 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ STC8 · R03-004） |
| [r03-cross-toolchain-porting-005.md](./r03-cross-toolchain-porting-005.md) | 移植/验证 | cross-toolchain | SPI：SPI DMA/中断迁移 | 跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——SPI DMA/中断迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-005） |
| [r03-cross-toolchain-porting-006.md](./r03-cross-toolchain-porting-006.md) | 移植/验证 | cross-toolchain | SPI：SPI 多从机/设备模型迁移 | 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——SPI 多从机/设备模型迁移（STM32F1 ↔ MSP430F5529 · R03-006） |
| [r03-cross-toolchain-porting-007.md](./r03-cross-toolchain-porting-007.md) | 移植/验证 | cross-toolchain | SPI：SPI Flash/屏驱动迁移 | 跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——SPI Flash/屏驱动迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-007） |
| [r03-cross-wiring-pinout-001.md](./r03-cross-wiring-pinout-001.md) | 引脚映射 | cross-wiring | UART：UART 隔离/浪涌保护与共地引脚 | 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ STM32F4 · R03-001） |
| [r03-cross-wiring-pinout-002.md](./r03-cross-wiring-pinout-002.md) | 引脚映射 | cross-wiring | UART：UART 波特率误差与晶振时钟引脚 | 跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ STM32F1 · R03-002） |
| [r03-cross-wiring-pinout-003.md](./r03-cross-wiring-pinout-003.md) | 引脚映射 | cross-wiring | CAN：CAN TX/RX 收发器引脚与终端电阻 | 跨平台模块接线｜ESP32-S3 ↔ STM32G4 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-S3 ↔ STM32G4 · R03-003） |
| [r03-cross-wiring-pinout-004.md](./r03-cross-wiring-pinout-004.md) | 引脚映射 | cross-wiring | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ STM32L4/L4+ · R03-004） |
| [r03-cross-wiring-pinout-005.md](./r03-cross-wiring-pinout-005.md) | 引脚映射 | cross-wiring | CAN：CAN 隔离收发器与共模电感引脚 | 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ESP32-S3 ↔ RP2040 · R03-005） |
| [r03-cross-wiring-pinout-006.md](./r03-cross-wiring-pinout-006.md) | 引脚映射 | cross-wiring | CAN：CAN 位定时与采样点时钟源引脚 | 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ RP2350 · R03-006） |
| [r03-cross-wiring-periph-001.md](./r03-cross-wiring-periph-001.md) | 外设/寄存器 | cross-wiring | CAN：CAN/CAN FD 数据段位定时与帧格式 | 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式（ESP32-S3 ↔ MSP430G2 LaunchPad · R03-001） |
| [r03-cross-wiring-periph-002.md](./r03-cross-wiring-periph-002.md) | 外设/寄存器 | cross-wiring | CAN：CAN 收发器待机/使能与唤醒寄存器 | 跨平台模块接线｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-S3 ↔ MSP430F5529 · R03-002） |
| [r03-cross-wiring-periph-003.md](./r03-cross-wiring-periph-003.md) | 外设/寄存器 | cross-wiring | I2C：I2C 控制寄存器与 START/STOP 命令序列 | 跨平台模块接线｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-003） |
| [r03-cross-wiring-periph-004.md](./r03-cross-wiring-periph-004.md) | 外设/寄存器 | cross-wiring | I2C：I2C 地址寄存器与读写位配置 | 跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-004） |
| [r03-cross-wiring-periph-005.md](./r03-cross-wiring-periph-005.md) | 外设/寄存器 | cross-wiring | I2C：I2C 时钟分频/时序寄存器计算 | 跨平台模块接线｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-005） |
| [r03-cross-wiring-periph-006.md](./r03-cross-wiring-periph-006.md) | 外设/寄存器 | cross-wiring | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ ESP32-C3 · R03-006） |
| [r03-cross-wiring-wiring-001.md](./r03-cross-wiring-wiring-001.md) | 模块接线 | cross-wiring | I2C：I2C 上拉电阻选型与总线电容 | 跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ nRF5340 · R03-001） |
| [r03-cross-wiring-wiring-002.md](./r03-cross-wiring-wiring-002.md) | 模块接线 | cross-wiring | I2C：I2C 逻辑分析仪抓包接线 | 跨平台模块接线｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ nRF54 · R03-002） |
| [r03-cross-wiring-wiring-003.md](./r03-cross-wiring-wiring-003.md) | 模块接线 | cross-wiring | SPI：SPI TFT/OLED 屏模块接线 | 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-003） |
| [r03-cross-wiring-wiring-004.md](./r03-cross-wiring-wiring-004.md) | 模块接线 | cross-wiring | SPI：SPI Flash/EEPROM 模块接线 | 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ ATtiny · R03-004） |
| [r03-cross-wiring-wiring-005.md](./r03-cross-wiring-wiring-005.md) | 模块接线 | cross-wiring | SPI：SPI 多从机片选与共用总线 | 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ 经典 8051 · R03-005） |
| [r03-cross-wiring-toolchain-001.md](./r03-cross-wiring-toolchain-001.md) | 工具链命令 | cross-wiring | SPI：SPI 设备树/spidev 测试命令 | 跨平台模块接线｜ESP32-C3 ↔ STM32G4 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C3 ↔ STM32G4 · R03-001） |
| [r03-cross-wiring-toolchain-002.md](./r03-cross-wiring-toolchain-002.md) | 工具链命令 | cross-wiring | SPI：SPI 错误日志与寄存器 dump 命令 | 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ STM32L4/L4+ · R03-002） |
| [r03-cross-wiring-toolchain-003.md](./r03-cross-wiring-toolchain-003.md) | 工具链命令 | cross-wiring | UART：UART 串口工具与波特率测试命令 | 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：UART 串口工具与波特率测试命令（ESP32-C3 ↔ RP2040 · R03-003） |
| [r03-cross-wiring-toolchain-004.md](./r03-cross-wiring-toolchain-004.md) | 工具链命令 | cross-wiring | UART：UART 日志捕获与时间戳命令 | 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ RP2350 · R03-004） |
| [r03-cross-wiring-toolchain-005.md](./r03-cross-wiring-toolchain-005.md) | 工具链命令 | cross-wiring | UART：UART 回环/收发压力测试命令 | 跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ nRF52 · R03-005） |
| [r03-cross-wiring-error-001.md](./r03-cross-wiring-error-001.md) | 错误码 | cross-wiring | UART：UART DMA+IDLE 丢帧/分包错误 | 跨平台模块接线｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：UART DMA+IDLE 丢帧/分包错误（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R03-001） |
| [r03-cross-wiring-error-002.md](./r03-cross-wiring-error-002.md) | 错误码 | cross-wiring | UART：UART RS485 方向切换丢包错误 | 跨平台模块接线｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：UART RS485 方向切换丢包错误（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-002） |
| [r03-cross-wiring-error-003.md](./r03-cross-wiring-error-003.md) | 错误码 | cross-wiring | CAN：CAN 无 ACK/错误帧与总线关闭 | 跨平台模块接线｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-003） |
| [r03-cross-wiring-error-004.md](./r03-cross-wiring-error-004.md) | 错误码 | cross-wiring | CAN：CAN 终端缺失与反射错误 | 跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ STM32F1 · R03-004） |
| [r03-cross-wiring-error-005.md](./r03-cross-wiring-error-005.md) | 错误码 | cross-wiring | CAN：CAN 位定时/采样点不匹配错误 | 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ STM32G4 · R03-005） |
| [r03-cross-wiring-error-006.md](./r03-cross-wiring-error-006.md) | 错误码 | cross-wiring | CAN：CAN 波特率不匹配与错误被动 | 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ STM32L4/L4+ · R03-006） |
| [r03-cross-wiring-api-001.md](./r03-cross-wiring-api-001.md) | API 对照 | cross-wiring | CAN：CAN 收发器控制/低功耗 API | 跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F4 ↔ 经典 8051 · R03-001） |
| [r03-cross-wiring-api-002.md](./r03-cross-wiring-api-002.md) | API 对照 | cross-wiring | CAN：CAN 不同 SDK/协议栈 API 差异 | 跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F4 ↔ STC8 · R03-002） |
| [r03-cross-wiring-api-003.md](./r03-cross-wiring-api-003.md) | API 对照 | cross-wiring | I2C：I2C 主机初始化与写寄存器 API | 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-003） |
| [r03-cross-wiring-api-004.md](./r03-cross-wiring-api-004.md) | API 对照 | cross-wiring | I2C：I2C 读寄存器/批量读写 API | 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：I2C 读寄存器/批量读写 API（STM32F4 ↔ MSP430F5529 · R03-004） |
| [r03-cross-wiring-api-005.md](./r03-cross-wiring-api-005.md) | API 对照 | cross-wiring | I2C：I2C 设备探测/地址扫描 API | 跨平台模块接线｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-005） |
| [r03-cross-wiring-api-006.md](./r03-cross-wiring-api-006.md) | API 对照 | cross-wiring | I2C：I2C 中断/回调与异步传输 API | 跨平台模块接线｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-006） |
| [r03-cross-wiring-api-007.md](./r03-cross-wiring-api-007.md) | API 对照 | cross-wiring | I2C：I2C DMA 传输与超时 API | 跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：I2C DMA 传输与超时 API（STM32F4 ↔ 全志 H3/H6/A64/D1 · R03-007） |
| [r03-cross-wiring-api-008.md](./r03-cross-wiring-api-008.md) | API 对照 | cross-wiring | I2C：I2C 从机模式与回调 API | 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：I2C 从机模式与回调 API（STM32F1 ↔ STM32G4 · R03-008） |
| [r03-cross-wiring-porting-001.md](./r03-cross-wiring-porting-001.md) | 移植/验证 | cross-wiring | I2C：I2C 驱动分层与测试迁移 | 跨平台模块接线｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——I2C 驱动分层与测试迁移（STM32F1 ↔ nRF54 · R03-001） |
| [r03-cross-wiring-porting-002.md](./r03-cross-wiring-porting-002.md) | 移植/验证 | cross-wiring | I2C：I2C 多从机/总线拓扑迁移 | 跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——I2C 多从机/总线拓扑迁移（STM32F1 ↔ ATmega328P · R03-002） |
| [r03-cross-wiring-porting-003.md](./r03-cross-wiring-porting-003.md) | 移植/验证 | cross-wiring | SPI：SPI 主机/模式配置迁移 | 跨平台模块接线｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI 主机/模式配置迁移（STM32F1 ↔ ATtiny · R03-003） |
| [r03-cross-wiring-porting-004.md](./r03-cross-wiring-porting-004.md) | 移植/验证 | cross-wiring | SPI：SPI 引脚/CS/电平迁移 | 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——SPI 引脚/CS/电平迁移（STM32F1 ↔ 经典 8051 · R03-004） |
| [r03-cross-wiring-porting-005.md](./r03-cross-wiring-porting-005.md) | 移植/验证 | cross-wiring | SPI：SPI 时钟/CPOL/CPHA 迁移 | 跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ STC8 · R03-005） |
| [r03-cross-wiring-porting-006.md](./r03-cross-wiring-porting-006.md) | 移植/验证 | cross-wiring | SPI：SPI DMA/中断迁移 | 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——SPI DMA/中断迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-006） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 380 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 7 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 63 |
| PWM/定时输出 | 56 |
| 电源/低功耗 | 89 |
| 电机/执行器 | 96 |
| 电池/充电管理 | 76 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| cross-api | 70 | 引脚映射 9、外设/寄存器 10、模块接线 8、工具链命令 9、错误码 10、API 对照 13、移植/验证 11 |
| cross-peripheral | 55 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 8、API 对照 10、移植/验证 9 |
| cross-pin | 50 | 引脚映射 7、外设/寄存器 7、模块接线 6、工具链命令 6、错误码 7、API 对照 9、移植/验证 8 |
| cross-toolchain | 47 | 引脚映射 6、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 7、API 对照 9、移植/验证 7 |
| cross-error | 56 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 9、API 对照 10、移植/验证 9 |
| cross-wiring | 42 | 引脚映射 6、外设/寄存器 6、模块接线 5、工具链命令 5、错误码 6、API 对照 8、移植/验证 6 |
| cross-porting | 60 | 引脚映射 8、外设/寄存器 9、模块接线 6、工具链命令 7、错误码 9、API 对照 11、移植/验证 10 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-cross-api-pinout-001.md](./r04-cross-api-pinout-001.md) | 引脚映射 | cross-api | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-001） |
| [r04-cross-api-pinout-002.md](./r04-cross-api-pinout-002.md) | 引脚映射 | cross-api | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-002） |
| [r04-cross-api-pinout-003.md](./r04-cross-api-pinout-003.md) | 引脚映射 | cross-api | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-003） |
| [r04-cross-api-pinout-004.md](./r04-cross-api-pinout-004.md) | 引脚映射 | cross-api | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-S3 ↔ nRF5340 · R04-004） |
| [r04-cross-api-pinout-005.md](./r04-cross-api-pinout-005.md) | 引脚映射 | cross-api | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ESP32-S3 ↔ nRF54 · R04-005） |
| [r04-cross-api-pinout-006.md](./r04-cross-api-pinout-006.md) | 引脚映射 | cross-api | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-S3 ↔ ATmega328P · R04-006） |
| [r04-cross-api-pinout-007.md](./r04-cross-api-pinout-007.md) | 引脚映射 | cross-api | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3 ↔ ATtiny · R04-007） |
| [r04-cross-api-pinout-008.md](./r04-cross-api-pinout-008.md) | 引脚映射 | cross-api | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-S3 ↔ 经典 8051 · R04-008） |
| [r04-cross-api-pinout-009.md](./r04-cross-api-pinout-009.md) | 引脚映射 | cross-api | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S3 ↔ STC8 · R04-009） |
| [r04-cross-api-periph-001.md](./r04-cross-api-periph-001.md) | 外设/寄存器 | cross-api | 电源/低功耗：电源去耦与地回流（寄存器与配置） | 跨平台 API 对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-001） |
| [r04-cross-api-periph-002.md](./r04-cross-api-periph-002.md) | 外设/寄存器 | cross-api | 电源/低功耗：复位与上电时序（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-002） |
| [r04-cross-api-periph-003.md](./r04-cross-api-periph-003.md) | 外设/寄存器 | cross-api | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-003） |
| [r04-cross-api-periph-004.md](./r04-cross-api-periph-004.md) | 外设/寄存器 | cross-api | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-004） |
| [r04-cross-api-periph-005.md](./r04-cross-api-periph-005.md) | 外设/寄存器 | cross-api | 电源/低功耗：核心电压与电源域（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ESP32 classic ↔ STM32G4 · R04-005） |
| [r04-cross-api-periph-006.md](./r04-cross-api-periph-006.md) | 外设/寄存器 | cross-api | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32 classic ↔ STM32L4/L4+ · R04-006） |
| [r04-cross-api-periph-007.md](./r04-cross-api-periph-007.md) | 外设/寄存器 | cross-api | 电源/低功耗：保险丝与反接保护（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32 classic ↔ RP2040 · R04-007） |
| [r04-cross-api-periph-008.md](./r04-cross-api-periph-008.md) | 外设/寄存器 | cross-api | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32 classic ↔ RP2350 · R04-008） |
| [r04-cross-api-periph-009.md](./r04-cross-api-periph-009.md) | 外设/寄存器 | cross-api | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32 classic ↔ nRF52 · R04-009） |
| [r04-cross-api-periph-010.md](./r04-cross-api-periph-010.md) | 外设/寄存器 | cross-api | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（ESP32 classic ↔ nRF5340 · R04-010） |
| [r04-cross-api-wiring-001.md](./r04-cross-api-wiring-001.md) | 模块接线 | cross-api | 电机/执行器：舵机供电与 PWM（接线与保护） | 跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：舵机供电与 PWM（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-001） |
| [r04-cross-api-wiring-002.md](./r04-cross-api-wiring-002.md) | 模块接线 | cross-api | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ STC8 · R04-002） |
| [r04-cross-api-wiring-003.md](./r04-cross-api-wiring-003.md) | 模块接线 | cross-api | 电池/充电管理：电池电压采样与分压（接线与保护） | 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-003） |
| [r04-cross-api-wiring-004.md](./r04-cross-api-wiring-004.md) | 模块接线 | cross-api | 电池/充电管理：充电芯片使能与状态（接线与保护） | 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ MSP430F5529 · R04-004） |
| [r04-cross-api-wiring-005.md](./r04-cross-api-wiring-005.md) | 模块接线 | cross-api | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | 跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32 classic ↔ 树莓派 3/4/5/Zero · R04-005） |
| [r04-cross-api-wiring-006.md](./r04-cross-api-wiring-006.md) | 模块接线 | cross-api | 电池/充电管理：NTC 温度采样（接线与保护） | 跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：NTC 温度采样（接线与保护）（ESP32 classic ↔ RK3568/RK3566/RK3588 · R04-006） |
| [r04-cross-api-wiring-007.md](./r04-cross-api-wiring-007.md) | 模块接线 | cross-api | 电池/充电管理：欠压与过流保护（接线与保护） | 跨平台 API 对照｜ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：欠压与过流保护（接线与保护）（ESP32 classic ↔ 全志 H3/H6/A64/D1 · R04-007） |
| [r04-cross-api-wiring-008.md](./r04-cross-api-wiring-008.md) | 模块接线 | cross-api | 电池/充电管理：电池保护板与均衡（接线与保护） | 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：电池保护板与均衡（接线与保护）（ESP32-C3 ↔ STM32F4 · R04-008） |
| [r04-cross-api-toolchain-001.md](./r04-cross-api-toolchain-001.md) | 工具链命令 | cross-api | ADC/模拟采样：ADC 分压采样与量程换算（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（ESP32-C3 ↔ nRF52 · R04-001） |
| [r04-cross-api-toolchain-002.md](./r04-cross-api-toolchain-002.md) | 工具链命令 | cross-api | ADC/模拟采样：ADC 多通道扫描与 DMA（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-002） |
| [r04-cross-api-toolchain-003.md](./r04-cross-api-toolchain-003.md) | 工具链命令 | cross-api | ADC/模拟采样：ADC 校准与线性化（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：ADC 校准与线性化（命令与验证）（ESP32-C3 ↔ nRF54 · R04-003） |
| [r04-cross-api-toolchain-004.md](./r04-cross-api-toolchain-004.md) | 工具链命令 | cross-api | ADC/模拟采样：ADC 噪声滤波与平均值（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（ESP32-C3 ↔ ATmega328P · R04-004） |
| [r04-cross-api-toolchain-005.md](./r04-cross-api-toolchain-005.md) | 工具链命令 | cross-api | ADC/模拟采样：ADC 过压保护与误差预算（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（ESP32-C3 ↔ ATtiny · R04-005） |
| [r04-cross-api-toolchain-006.md](./r04-cross-api-toolchain-006.md) | 工具链命令 | cross-api | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（ESP32-C3 ↔ 经典 8051 · R04-006） |
| [r04-cross-api-toolchain-007.md](./r04-cross-api-toolchain-007.md) | 工具链命令 | cross-api | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（ESP32-C3 ↔ STC8 · R04-007） |
| [r04-cross-api-toolchain-008.md](./r04-cross-api-toolchain-008.md) | 工具链命令 | cross-api | PWM/定时输出：PWM 互补输出与死区（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：PWM 互补输出与死区（命令与验证）（ESP32-C3 ↔ MSP430G2 LaunchPad · R04-008） |
| [r04-cross-api-toolchain-009.md](./r04-cross-api-toolchain-009.md) | 工具链命令 | cross-api | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（ESP32-C3 ↔ MSP430F5529 · R04-009） |
| [r04-cross-api-error-001.md](./r04-cross-api-error-001.md) | 错误码 | cross-api | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（STM32F4 ↔ STM32G4 · R04-001） |
| [r04-cross-api-error-002.md](./r04-cross-api-error-002.md) | 错误码 | cross-api | 电机/执行器：H 桥互补 PWM 与死区（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-002） |
| [r04-cross-api-error-003.md](./r04-cross-api-error-003.md) | 错误码 | cross-api | 电机/执行器：步进电机脉冲与方向（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：步进电机脉冲与方向（定位与恢复）（STM32F4 ↔ RP2040 · R04-003） |
| [r04-cross-api-error-004.md](./r04-cross-api-error-004.md) | 错误码 | cross-api | 电机/执行器：编码器 A/B 相输入（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：编码器 A/B 相输入（定位与恢复）（STM32F4 ↔ RP2350 · R04-004） |
| [r04-cross-api-error-005.md](./r04-cross-api-error-005.md) | 错误码 | cross-api | 电机/执行器：电机电流采样（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：电机电流采样（定位与恢复）（STM32F4 ↔ nRF52 · R04-005） |
| [r04-cross-api-error-006.md](./r04-cross-api-error-006.md) | 错误码 | cross-api | 电机/执行器：限位开关与急停输入（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：限位开关与急停输入（定位与恢复）（STM32F4 ↔ nRF5340 · R04-006） |
| [r04-cross-api-error-007.md](./r04-cross-api-error-007.md) | 错误码 | cross-api | 电机/执行器：舵机供电与 PWM（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：舵机供电与 PWM（定位与恢复）（STM32F4 ↔ nRF54 · R04-007） |
| [r04-cross-api-error-008.md](./r04-cross-api-error-008.md) | 错误码 | cross-api | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32F4 ↔ ATmega328P · R04-008） |
| [r04-cross-api-error-009.md](./r04-cross-api-error-009.md) | 错误码 | cross-api | 电池/充电管理：电池电压采样与分压（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：电池电压采样与分压（定位与恢复）（STM32F4 ↔ ATtiny · R04-009） |
| [r04-cross-api-error-010.md](./r04-cross-api-error-010.md) | 错误码 | cross-api | 电池/充电管理：充电芯片使能与状态（定位与恢复） | 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：充电芯片使能与状态（定位与恢复）（STM32F4 ↔ 经典 8051 · R04-010） |
| [r04-cross-api-api-001.md](./r04-cross-api-api-001.md) | API 对照 | cross-api | 电源/低功耗：复位与上电时序（API 与寄存器） | 跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：复位与上电时序（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-001） |
| [r04-cross-api-api-002.md](./r04-cross-api-api-002.md) | API 对照 | cross-api | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 跨平台 API 对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-002） |
| [r04-cross-api-api-003.md](./r04-cross-api-api-003.md) | API 对照 | cross-api | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | 跨平台 API 对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-003） |
| [r04-cross-api-api-004.md](./r04-cross-api-api-004.md) | API 对照 | cross-api | 电源/低功耗：核心电压与电源域（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：核心电压与电源域（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-004） |
| [r04-cross-api-api-005.md](./r04-cross-api-api-005.md) | API 对照 | cross-api | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32F1 ↔ STM32L4/L4+ · R04-005） |
| [r04-cross-api-api-006.md](./r04-cross-api-api-006.md) | API 对照 | cross-api | 电源/低功耗：保险丝与反接保护（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：保险丝与反接保护（API 与寄存器）（STM32F1 ↔ RP2040 · R04-006） |
| [r04-cross-api-api-007.md](./r04-cross-api-api-007.md) | API 对照 | cross-api | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32F1 ↔ RP2350 · R04-007） |
| [r04-cross-api-api-008.md](./r04-cross-api-api-008.md) | API 对照 | cross-api | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（STM32F1 ↔ nRF52 · R04-008） |
| [r04-cross-api-api-009.md](./r04-cross-api-api-009.md) | API 对照 | cross-api | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32F1 ↔ nRF5340 · R04-009） |
| [r04-cross-api-api-010.md](./r04-cross-api-api-010.md) | API 对照 | cross-api | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ nRF54 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32F1 ↔ nRF54 · R04-010） |
| [r04-cross-api-api-011.md](./r04-cross-api-api-011.md) | API 对照 | cross-api | 电机/执行器：电机电流采样（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：电机电流采样（API 与寄存器）（STM32F1 ↔ ATmega328P · R04-011） |
| [r04-cross-api-api-012.md](./r04-cross-api-api-012.md) | API 对照 | cross-api | 电机/执行器：限位开关与急停输入（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：限位开关与急停输入（API 与寄存器）（STM32F1 ↔ ATtiny · R04-012） |
| [r04-cross-api-api-013.md](./r04-cross-api-api-013.md) | API 对照 | cross-api | 电机/执行器：舵机供电与 PWM（API 与寄存器） | 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F1 ↔ 经典 8051 · R04-013） |
| [r04-cross-api-porting-001.md](./r04-cross-api-porting-001.md) | 移植/验证 | cross-api | 电池/充电管理：欠压与过流保护（迁移与回归） | 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——欠压与过流保护（迁移与回归）（STM32F1 ↔ STC8 · R04-001） |
| [r04-cross-api-porting-002.md](./r04-cross-api-porting-002.md) | 移植/验证 | cross-api | 电池/充电管理：电池保护板与均衡（迁移与回归） | 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——电池保护板与均衡（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-002） |
| [r04-cross-api-porting-003.md](./r04-cross-api-porting-003.md) | 移植/验证 | cross-api | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | 跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——电源路径与 USB 电池切换（迁移与回归）（STM32F1 ↔ MSP430F5529 · R04-003） |
| [r04-cross-api-porting-004.md](./r04-cross-api-porting-004.md) | 移植/验证 | cross-api | 电池/充电管理：低功耗续航与休眠（迁移与回归） | 跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——低功耗续航与休眠（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-004） |
| [r04-cross-api-porting-005.md](./r04-cross-api-porting-005.md) | 移植/验证 | cross-api | ADC/模拟采样：ADC 通道分配与输入引脚（迁移与回归） | 跨平台 API 对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——ADC 通道分配与输入引脚（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-005） |
| [r04-cross-api-porting-006.md](./r04-cross-api-porting-006.md) | 移植/验证 | cross-api | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | 跨平台 API 对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ 全志 H3/H6/A64/D1 · R04-006） |
| [r04-cross-api-porting-007.md](./r04-cross-api-porting-007.md) | 移植/验证 | cross-api | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——ADC 采样时间与输入阻抗（迁移与回归）（STM32G4 ↔ STM32L4/L4+ · R04-007） |
| [r04-cross-api-porting-008.md](./r04-cross-api-porting-008.md) | 移植/验证 | cross-api | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——ADC 分压采样与量程换算（迁移与回归）（STM32G4 ↔ RP2040 · R04-008） |
| [r04-cross-api-porting-009.md](./r04-cross-api-porting-009.md) | 移植/验证 | cross-api | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——ADC 多通道扫描与 DMA（迁移与回归）（STM32G4 ↔ RP2350 · R04-009） |
| [r04-cross-api-porting-010.md](./r04-cross-api-porting-010.md) | 移植/验证 | cross-api | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——ADC 校准与线性化（迁移与回归）（STM32G4 ↔ nRF52 · R04-010） |
| [r04-cross-api-porting-011.md](./r04-cross-api-porting-011.md) | 移植/验证 | cross-api | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——ADC 噪声滤波与平均值（迁移与回归）（STM32G4 ↔ nRF5340 · R04-011） |
| [r04-cross-error-pinout-001.md](./r04-cross-error-pinout-001.md) | 引脚映射 | cross-error | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | 跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-001） |
| [r04-cross-error-pinout-002.md](./r04-cross-error-pinout-002.md) | 引脚映射 | cross-error | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-002） |
| [r04-cross-error-pinout-003.md](./r04-cross-error-pinout-003.md) | 引脚映射 | cross-error | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | 跨平台错误码对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-003） |
| [r04-cross-error-pinout-004.md](./r04-cross-error-pinout-004.md) | 引脚映射 | cross-error | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | 跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-004） |
| [r04-cross-error-pinout-005.md](./r04-cross-error-pinout-005.md) | 引脚映射 | cross-error | PWM/定时输出：PWM 调光与限流（引脚与电气） | 跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-S3 ↔ nRF5340 · R04-005） |
| [r04-cross-error-pinout-006.md](./r04-cross-error-pinout-006.md) | 引脚映射 | cross-error | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | 跨平台错误码对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ESP32-S3 ↔ nRF54 · R04-006） |
| [r04-cross-error-pinout-007.md](./r04-cross-error-pinout-007.md) | 引脚映射 | cross-error | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-S3 ↔ ATmega328P · R04-007） |
| [r04-cross-error-periph-001.md](./r04-cross-error-periph-001.md) | 外设/寄存器 | cross-error | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | 跨平台错误码对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-001） |
| [r04-cross-error-periph-002.md](./r04-cross-error-periph-002.md) | 外设/寄存器 | cross-error | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-002） |
| [r04-cross-error-periph-003.md](./r04-cross-error-periph-003.md) | 外设/寄存器 | cross-error | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-003） |
| [r04-cross-error-periph-004.md](./r04-cross-error-periph-004.md) | 外设/寄存器 | cross-error | PWM/定时输出：PWM 调光与限流（寄存器与配置） | 跨平台错误码对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-004） |
| [r04-cross-error-periph-005.md](./r04-cross-error-periph-005.md) | 外设/寄存器 | cross-error | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | 跨平台错误码对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-005） |
| [r04-cross-error-periph-006.md](./r04-cross-error-periph-006.md) | 外设/寄存器 | cross-error | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | 跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（ESP32 classic ↔ STM32G4 · R04-006） |
| [r04-cross-error-periph-007.md](./r04-cross-error-periph-007.md) | 外设/寄存器 | cross-error | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | 跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32 classic ↔ STM32L4/L4+ · R04-007） |
| [r04-cross-error-periph-008.md](./r04-cross-error-periph-008.md) | 外设/寄存器 | cross-error | 电源/低功耗：主电源输入与稳压（寄存器与配置） | 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32 classic ↔ RP2040 · R04-008） |
| [r04-cross-error-wiring-001.md](./r04-cross-error-wiring-001.md) | 模块接线 | cross-error | 电池/充电管理：NTC 温度采样（接线与保护） | 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：NTC 温度采样（接线与保护）（ESP32 classic ↔ ATtiny · R04-001） |
| [r04-cross-error-wiring-002.md](./r04-cross-error-wiring-002.md) | 模块接线 | cross-error | 电池/充电管理：欠压与过流保护（接线与保护） | 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：欠压与过流保护（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-002） |
| [r04-cross-error-wiring-003.md](./r04-cross-error-wiring-003.md) | 模块接线 | cross-error | 电池/充电管理：电池保护板与均衡（接线与保护） | 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：电池保护板与均衡（接线与保护）（ESP32 classic ↔ STC8 · R04-003） |
| [r04-cross-error-wiring-004.md](./r04-cross-error-wiring-004.md) | 模块接线 | cross-error | 电池/充电管理：电源路径与 USB 电池切换（接线与保护） | 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-004） |
| [r04-cross-error-wiring-005.md](./r04-cross-error-wiring-005.md) | 模块接线 | cross-error | 电池/充电管理：低功耗续航与休眠（接线与保护） | 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32 classic ↔ MSP430F5529 · R04-005） |
| [r04-cross-error-wiring-006.md](./r04-cross-error-wiring-006.md) | 模块接线 | cross-error | ADC/模拟采样：ADC 通道分配与输入引脚（接线与保护） | 跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（ESP32 classic ↔ 树莓派 3/4/5/Zero · R04-006） |
| [r04-cross-error-toolchain-001.md](./r04-cross-error-toolchain-001.md) | 工具链命令 | cross-error | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（ESP32-C3 ↔ RP2350 · R04-001） |
| [r04-cross-error-toolchain-002.md](./r04-cross-error-toolchain-002.md) | 工具链命令 | cross-error | ADC/模拟采样：ADC 采样时间与输入阻抗（命令与验证） | 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（ESP32-C3 ↔ nRF52 · R04-002） |
| [r04-cross-error-toolchain-003.md](./r04-cross-error-toolchain-003.md) | 工具链命令 | cross-error | ADC/模拟采样：ADC 分压采样与量程换算（命令与验证） | 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-003） |
| [r04-cross-error-toolchain-004.md](./r04-cross-error-toolchain-004.md) | 工具链命令 | cross-error | ADC/模拟采样：ADC 多通道扫描与 DMA（命令与验证） | 跨平台错误码对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（ESP32-C3 ↔ nRF54 · R04-004） |
| [r04-cross-error-toolchain-005.md](./r04-cross-error-toolchain-005.md) | 工具链命令 | cross-error | ADC/模拟采样：ADC 校准与线性化（命令与验证） | 跨平台错误码对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：ADC 校准与线性化（命令与验证）（ESP32-C3 ↔ ATmega328P · R04-005） |
| [r04-cross-error-toolchain-006.md](./r04-cross-error-toolchain-006.md) | 工具链命令 | cross-error | ADC/模拟采样：ADC 噪声滤波与平均值（命令与验证） | 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（ESP32-C3 ↔ ATtiny · R04-006） |
| [r04-cross-error-toolchain-007.md](./r04-cross-error-toolchain-007.md) | 工具链命令 | cross-error | ADC/模拟采样：ADC 过压保护与误差预算（命令与验证） | 跨平台错误码对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（ESP32-C3 ↔ 经典 8051 · R04-007） |
| [r04-cross-error-error-001.md](./r04-cross-error-error-001.md) | 错误码 | cross-error | PWM/定时输出：PWM 刹车与急停保护（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ STM32F1 错误码速查表：PWM 刹车与急停保护（定位与恢复）（STM32F4 ↔ STM32F1 · R04-001） |
| [r04-cross-error-error-002.md](./r04-cross-error-error-002.md) | 错误码 | cross-error | PWM/定时输出：PWM 高频驱动与走线（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：PWM 高频驱动与走线（定位与恢复）（STM32F4 ↔ STM32G4 · R04-002） |
| [r04-cross-error-error-003.md](./r04-cross-error-error-003.md) | 错误码 | cross-error | 电源/低功耗：主电源输入与稳压（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：主电源输入与稳压（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-003） |
| [r04-cross-error-error-004.md](./r04-cross-error-error-004.md) | 错误码 | cross-error | 电源/低功耗：电源去耦与地回流（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ RP2040 错误码速查表：电源去耦与地回流（定位与恢复）（STM32F4 ↔ RP2040 · R04-004） |
| [r04-cross-error-error-005.md](./r04-cross-error-error-005.md) | 错误码 | cross-error | 电源/低功耗：复位与上电时序（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：复位与上电时序（定位与恢复）（STM32F4 ↔ RP2350 · R04-005） |
| [r04-cross-error-error-006.md](./r04-cross-error-error-006.md) | 错误码 | cross-error | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（STM32F4 ↔ nRF52 · R04-006） |
| [r04-cross-error-error-007.md](./r04-cross-error-error-007.md) | 错误码 | cross-error | 电源/低功耗：低功耗模式与唤醒（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：低功耗模式与唤醒（定位与恢复）（STM32F4 ↔ nRF5340 · R04-007） |
| [r04-cross-error-error-008.md](./r04-cross-error-error-008.md) | 错误码 | cross-error | 电源/低功耗：核心电压与电源域（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ nRF54 错误码速查表：核心电压与电源域（定位与恢复）（STM32F4 ↔ nRF54 · R04-008） |
| [r04-cross-error-error-009.md](./r04-cross-error-error-009.md) | 错误码 | cross-error | 电源/低功耗：电流采样与功耗测量（定位与恢复） | 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：电流采样与功耗测量（定位与恢复）（STM32F4 ↔ ATmega328P · R04-009） |
| [r04-cross-error-api-001.md](./r04-cross-error-api-001.md) | API 对照 | cross-error | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-001） |
| [r04-cross-error-api-002.md](./r04-cross-error-api-002.md) | API 对照 | cross-error | 电机/执行器：电机电流采样（API 与寄存器） | 跨平台错误码对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：电机电流采样（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-002） |
| [r04-cross-error-api-003.md](./r04-cross-error-api-003.md) | API 对照 | cross-error | 电机/执行器：限位开关与急停输入（API 与寄存器） | 跨平台错误码对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：限位开关与急停输入（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-003） |
| [r04-cross-error-api-004.md](./r04-cross-error-api-004.md) | API 对照 | cross-error | 电机/执行器：舵机供电与 PWM（API 与寄存器） | 跨平台错误码对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-004） |
| [r04-cross-error-api-005.md](./r04-cross-error-api-005.md) | API 对照 | cross-error | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-005） |
| [r04-cross-error-api-006.md](./r04-cross-error-api-006.md) | API 对照 | cross-error | 电池/充电管理：电池电压采样与分压（API 与寄存器） | 跨平台错误码对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：电池电压采样与分压（API 与寄存器）（STM32F1 ↔ STM32L4/L4+ · R04-006） |
| [r04-cross-error-api-007.md](./r04-cross-error-api-007.md) | API 对照 | cross-error | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F1 ↔ RP2040 · R04-007） |
| [r04-cross-error-api-008.md](./r04-cross-error-api-008.md) | API 对照 | cross-error | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | 跨平台错误码对照｜STM32F1 ↔ RP2350 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F1 ↔ RP2350 · R04-008） |
| [r04-cross-error-api-009.md](./r04-cross-error-api-009.md) | API 对照 | cross-error | 电池/充电管理：NTC 温度采样（API 与寄存器） | 跨平台错误码对照｜STM32F1 ↔ nRF52 API 对照速查表：NTC 温度采样（API 与寄存器）（STM32F1 ↔ nRF52 · R04-009） |
| [r04-cross-error-api-010.md](./r04-cross-error-api-010.md) | API 对照 | cross-error | 电池/充电管理：欠压与过流保护（API 与寄存器） | 跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：欠压与过流保护（API 与寄存器）（STM32F1 ↔ nRF5340 · R04-010） |
| [r04-cross-error-porting-001.md](./r04-cross-error-porting-001.md) | 移植/验证 | cross-error | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——PWM 定时器与输出通道（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-001） |
| [r04-cross-error-porting-002.md](./r04-cross-error-porting-002.md) | 移植/验证 | cross-error | PWM/定时输出：PWM 频率与占空比计算（迁移与回归） | 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——PWM 频率与占空比计算（迁移与回归）（STM32F1 ↔ STC8 · R04-002） |
| [r04-cross-error-porting-003.md](./r04-cross-error-porting-003.md) | 移植/验证 | cross-error | PWM/定时输出：PWM 互补输出与死区（迁移与回归） | 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——PWM 互补输出与死区（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-003） |
| [r04-cross-error-porting-004.md](./r04-cross-error-porting-004.md) | 移植/验证 | cross-error | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——PWM 舵机 50Hz 控制（迁移与回归）（STM32F1 ↔ MSP430F5529 · R04-004） |
| [r04-cross-error-porting-005.md](./r04-cross-error-porting-005.md) | 移植/验证 | cross-error | PWM/定时输出：PWM 调光与限流（迁移与回归） | 跨平台错误码对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——PWM 调光与限流（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-005） |
| [r04-cross-error-porting-006.md](./r04-cross-error-porting-006.md) | 移植/验证 | cross-error | PWM/定时输出：PWM 输入捕获与编码器（迁移与回归） | 跨平台错误码对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——PWM 输入捕获与编码器（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-006） |
| [r04-cross-error-porting-007.md](./r04-cross-error-porting-007.md) | 移植/验证 | cross-error | PWM/定时输出：PWM 刹车与急停保护（迁移与回归） | 跨平台错误码对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——PWM 刹车与急停保护（迁移与回归）（STM32F1 ↔ 全志 H3/H6/A64/D1 · R04-007） |
| [r04-cross-error-porting-008.md](./r04-cross-error-porting-008.md) | 移植/验证 | cross-error | PWM/定时输出：PWM 高频驱动与走线（迁移与回归） | 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——PWM 高频驱动与走线（迁移与回归）（STM32G4 ↔ STM32L4/L4+ · R04-008） |
| [r04-cross-error-porting-009.md](./r04-cross-error-porting-009.md) | 移植/验证 | cross-error | 电源/低功耗：主电源输入与稳压（迁移与回归） | 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——主电源输入与稳压（迁移与回归）（STM32G4 ↔ RP2040 · R04-009） |
| [r04-cross-peripheral-pinout-001.md](./r04-cross-peripheral-pinout-001.md) | 引脚映射 | cross-peripheral | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-S3 ↔ ESP32-C3 · R04-001） |
| [r04-cross-peripheral-pinout-002.md](./r04-cross-peripheral-pinout-002.md) | 引脚映射 | cross-peripheral | PWM/定时输出：PWM 调光与限流（引脚与电气） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-S3 ↔ STM32F4 · R04-002） |
| [r04-cross-peripheral-pinout-003.md](./r04-cross-peripheral-pinout-003.md) | 引脚映射 | cross-peripheral | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-003） |
| [r04-cross-peripheral-pinout-004.md](./r04-cross-peripheral-pinout-004.md) | 引脚映射 | cross-peripheral | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-004） |
| [r04-cross-peripheral-pinout-005.md](./r04-cross-peripheral-pinout-005.md) | 引脚映射 | cross-peripheral | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-005） |
| [r04-cross-peripheral-pinout-006.md](./r04-cross-peripheral-pinout-006.md) | 引脚映射 | cross-peripheral | 电源/低功耗：主电源输入与稳压（引脚与电气） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-006） |
| [r04-cross-peripheral-pinout-007.md](./r04-cross-peripheral-pinout-007.md) | 引脚映射 | cross-peripheral | 电源/低功耗：电源去耦与地回流（引脚与电气） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：电源去耦与地回流（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-007） |
| [r04-cross-peripheral-periph-001.md](./r04-cross-peripheral-periph-001.md) | 外设/寄存器 | cross-peripheral | 电源/低功耗：保险丝与反接保护（寄存器与配置） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STC8 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32-S3 ↔ STC8 · R04-001） |
| [r04-cross-peripheral-periph-002.md](./r04-cross-peripheral-periph-002.md) | 外设/寄存器 | cross-peripheral | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32-S3 ↔ MSP430G2 LaunchPad · R04-002） |
| [r04-cross-peripheral-periph-003.md](./r04-cross-peripheral-periph-003.md) | 外设/寄存器 | cross-peripheral | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-003） |
| [r04-cross-peripheral-periph-004.md](./r04-cross-peripheral-periph-004.md) | 外设/寄存器 | cross-peripheral | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-004） |
| [r04-cross-peripheral-periph-005.md](./r04-cross-peripheral-periph-005.md) | 外设/寄存器 | cross-peripheral | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-005） |
| [r04-cross-peripheral-periph-006.md](./r04-cross-peripheral-periph-006.md) | 外设/寄存器 | cross-peripheral | 电机/执行器：电机电流采样（寄存器与配置） | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电机电流采样（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-006） |
| [r04-cross-peripheral-periph-007.md](./r04-cross-peripheral-periph-007.md) | 外设/寄存器 | cross-peripheral | 电机/执行器：限位开关与急停输入（寄存器与配置） | 跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-007） |
| [r04-cross-peripheral-periph-008.md](./r04-cross-peripheral-periph-008.md) | 外设/寄存器 | cross-peripheral | 电机/执行器：舵机供电与 PWM（寄存器与配置） | 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-008） |
| [r04-cross-peripheral-wiring-001.md](./r04-cross-peripheral-wiring-001.md) | 模块接线 | cross-peripheral | 电机/执行器：电机电流采样（接线与保护） | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：电机电流采样（接线与保护）（ESP32 classic ↔ nRF52 · R04-001） |
| [r04-cross-peripheral-wiring-002.md](./r04-cross-peripheral-wiring-002.md) | 模块接线 | cross-peripheral | 电机/执行器：限位开关与急停输入（接线与保护） | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：限位开关与急停输入（接线与保护）（ESP32 classic ↔ nRF5340 · R04-002） |
| [r04-cross-peripheral-wiring-003.md](./r04-cross-peripheral-wiring-003.md) | 模块接线 | cross-peripheral | 电机/执行器：舵机供电与 PWM（接线与保护） | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54 模块接线速查表：舵机供电与 PWM（接线与保护）（ESP32 classic ↔ nRF54 · R04-003） |
| [r04-cross-peripheral-wiring-004.md](./r04-cross-peripheral-wiring-004.md) | 模块接线 | cross-peripheral | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ ATmega328P · R04-004） |
| [r04-cross-peripheral-wiring-005.md](./r04-cross-peripheral-wiring-005.md) | 模块接线 | cross-peripheral | 电池/充电管理：电池电压采样与分压（接线与保护） | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32 classic ↔ ATtiny · R04-005） |
| [r04-cross-peripheral-wiring-006.md](./r04-cross-peripheral-wiring-006.md) | 模块接线 | cross-peripheral | 电池/充电管理：充电芯片使能与状态（接线与保护） | 跨平台外设/寄存器对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-006） |
| [r04-cross-peripheral-toolchain-001.md](./r04-cross-peripheral-toolchain-001.md) | 工具链命令 | cross-peripheral | PWM/定时输出：PWM 调光与限流（命令与验证） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：PWM 调光与限流（命令与验证）（ESP32-C3 ↔ STM32F1 · R04-001） |
| [r04-cross-peripheral-toolchain-002.md](./r04-cross-peripheral-toolchain-002.md) | 工具链命令 | cross-peripheral | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（ESP32-C3 ↔ STM32G4 · R04-002） |
| [r04-cross-peripheral-toolchain-003.md](./r04-cross-peripheral-toolchain-003.md) | 工具链命令 | cross-peripheral | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-003） |
| [r04-cross-peripheral-toolchain-004.md](./r04-cross-peripheral-toolchain-004.md) | 工具链命令 | cross-peripheral | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（ESP32-C3 ↔ RP2040 · R04-004） |
| [r04-cross-peripheral-toolchain-005.md](./r04-cross-peripheral-toolchain-005.md) | 工具链命令 | cross-peripheral | 电源/低功耗：主电源输入与稳压（命令与验证） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：主电源输入与稳压（命令与验证）（ESP32-C3 ↔ RP2350 · R04-005） |
| [r04-cross-peripheral-toolchain-006.md](./r04-cross-peripheral-toolchain-006.md) | 工具链命令 | cross-peripheral | 电源/低功耗：电源去耦与地回流（命令与验证） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：电源去耦与地回流（命令与验证）（ESP32-C3 ↔ nRF52 · R04-006） |
| [r04-cross-peripheral-toolchain-007.md](./r04-cross-peripheral-toolchain-007.md) | 工具链命令 | cross-peripheral | 电源/低功耗：复位与上电时序（命令与验证） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：复位与上电时序（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-007） |
| [r04-cross-peripheral-error-001.md](./r04-cross-peripheral-error-001.md) | 错误码 | cross-peripheral | 电源/低功耗：核心电压与电源域（定位与恢复） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：核心电压与电源域（定位与恢复）（ESP32-C3 ↔ MSP430F5529 · R04-001） |
| [r04-cross-peripheral-error-002.md](./r04-cross-peripheral-error-002.md) | 错误码 | cross-peripheral | 电源/低功耗：电流采样与功耗测量（定位与恢复） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：电流采样与功耗测量（定位与恢复）（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R04-002） |
| [r04-cross-peripheral-error-003.md](./r04-cross-peripheral-error-003.md) | 错误码 | cross-peripheral | 电源/低功耗：保险丝与反接保护（定位与恢复） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：保险丝与反接保护（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-003） |
| [r04-cross-peripheral-error-004.md](./r04-cross-peripheral-error-004.md) | 错误码 | cross-peripheral | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-004） |
| [r04-cross-peripheral-error-005.md](./r04-cross-peripheral-error-005.md) | 错误码 | cross-peripheral | 电机/执行器：H 桥互补 PWM 与死区（定位与恢复） | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（STM32F4 ↔ STM32F1 · R04-005） |
| [r04-cross-peripheral-error-006.md](./r04-cross-peripheral-error-006.md) | 错误码 | cross-peripheral | 电机/执行器：步进电机脉冲与方向（定位与恢复） | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：步进电机脉冲与方向（定位与恢复）（STM32F4 ↔ STM32G4 · R04-006） |
| [r04-cross-peripheral-error-007.md](./r04-cross-peripheral-error-007.md) | 错误码 | cross-peripheral | 电机/执行器：编码器 A/B 相输入（定位与恢复） | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：编码器 A/B 相输入（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-007） |
| [r04-cross-peripheral-error-008.md](./r04-cross-peripheral-error-008.md) | 错误码 | cross-peripheral | 电机/执行器：电机电流采样（定位与恢复） | 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：电机电流采样（定位与恢复）（STM32F4 ↔ RP2040 · R04-008） |
| [r04-cross-peripheral-api-001.md](./r04-cross-peripheral-api-001.md) | API 对照 | cross-peripheral | 电机/执行器：舵机供电与 PWM（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F4 ↔ ATtiny · R04-001） |
| [r04-cross-peripheral-api-002.md](./r04-cross-peripheral-api-002.md) | API 对照 | cross-peripheral | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-002） |
| [r04-cross-peripheral-api-003.md](./r04-cross-peripheral-api-003.md) | API 对照 | cross-peripheral | 电池/充电管理：电池电压采样与分压（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：电池电压采样与分压（API 与寄存器）（STM32F4 ↔ STC8 · R04-003） |
| [r04-cross-peripheral-api-004.md](./r04-cross-peripheral-api-004.md) | API 对照 | cross-peripheral | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-004） |
| [r04-cross-peripheral-api-005.md](./r04-cross-peripheral-api-005.md) | API 对照 | cross-peripheral | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-005） |
| [r04-cross-peripheral-api-006.md](./r04-cross-peripheral-api-006.md) | API 对照 | cross-peripheral | 电池/充电管理：NTC 温度采样（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：NTC 温度采样（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-006） |
| [r04-cross-peripheral-api-007.md](./r04-cross-peripheral-api-007.md) | API 对照 | cross-peripheral | 电池/充电管理：欠压与过流保护（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：欠压与过流保护（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-007） |
| [r04-cross-peripheral-api-008.md](./r04-cross-peripheral-api-008.md) | API 对照 | cross-peripheral | 电池/充电管理：电池保护板与均衡（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：电池保护板与均衡（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-008） |
| [r04-cross-peripheral-api-009.md](./r04-cross-peripheral-api-009.md) | API 对照 | cross-peripheral | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32G4 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-009） |
| [r04-cross-peripheral-api-010.md](./r04-cross-peripheral-api-010.md) | API 对照 | cross-peripheral | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32F1 ↔ STM32L4/L4+ · R04-010） |
| [r04-cross-peripheral-porting-001.md](./r04-cross-peripheral-porting-001.md) | 移植/验证 | cross-peripheral | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——模拟电源 AVCC/VDDA 与参考（迁移与回归）（STM32F1 ↔ nRF5340 · R04-001） |
| [r04-cross-peripheral-porting-002.md](./r04-cross-peripheral-porting-002.md) | 移植/验证 | cross-peripheral | 电源/低功耗：低功耗模式与唤醒（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——低功耗模式与唤醒（迁移与回归）（STM32F1 ↔ nRF54 · R04-002） |
| [r04-cross-peripheral-porting-003.md](./r04-cross-peripheral-porting-003.md) | 移植/验证 | cross-peripheral | 电源/低功耗：核心电压与电源域（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——核心电压与电源域（迁移与回归）（STM32F1 ↔ ATmega328P · R04-003） |
| [r04-cross-peripheral-porting-004.md](./r04-cross-peripheral-porting-004.md) | 移植/验证 | cross-peripheral | 电源/低功耗：电流采样与功耗测量（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——电流采样与功耗测量（迁移与回归）（STM32F1 ↔ ATtiny · R04-004） |
| [r04-cross-peripheral-porting-005.md](./r04-cross-peripheral-porting-005.md) | 移植/验证 | cross-peripheral | 电源/低功耗：保险丝与反接保护（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——保险丝与反接保护（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-005） |
| [r04-cross-peripheral-porting-006.md](./r04-cross-peripheral-porting-006.md) | 移植/验证 | cross-peripheral | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F1 ↔ STC8 · R04-006） |
| [r04-cross-peripheral-porting-007.md](./r04-cross-peripheral-porting-007.md) | 移植/验证 | cross-peripheral | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——H 桥互补 PWM 与死区（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-007） |
| [r04-cross-peripheral-porting-008.md](./r04-cross-peripheral-porting-008.md) | 移植/验证 | cross-peripheral | 电机/执行器：步进电机脉冲与方向（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——步进电机脉冲与方向（迁移与回归）（STM32F1 ↔ MSP430F5529 · R04-008） |
| [r04-cross-peripheral-porting-009.md](./r04-cross-peripheral-porting-009.md) | 移植/验证 | cross-peripheral | 电机/执行器：编码器 A/B 相输入（迁移与回归） | 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——编码器 A/B 相输入（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-009） |
| [r04-cross-pin-pinout-001.md](./r04-cross-pin-pinout-001.md) | 引脚映射 | cross-pin | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（ESP32-S3 ↔ ESP32-C3 · R04-001） |
| [r04-cross-pin-pinout-002.md](./r04-cross-pin-pinout-002.md) | 引脚映射 | cross-pin | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（ESP32-S3 ↔ STM32F4 · R04-002） |
| [r04-cross-pin-pinout-003.md](./r04-cross-pin-pinout-003.md) | 引脚映射 | cross-pin | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-003） |
| [r04-cross-pin-pinout-004.md](./r04-cross-pin-pinout-004.md) | 引脚映射 | cross-pin | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-004） |
| [r04-cross-pin-pinout-005.md](./r04-cross-pin-pinout-005.md) | 引脚映射 | cross-pin | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-005） |
| [r04-cross-pin-pinout-006.md](./r04-cross-pin-pinout-006.md) | 引脚映射 | cross-pin | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-006） |
| [r04-cross-pin-pinout-007.md](./r04-cross-pin-pinout-007.md) | 引脚映射 | cross-pin | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-007） |
| [r04-cross-pin-periph-001.md](./r04-cross-pin-periph-001.md) | 外设/寄存器 | cross-pin | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32-S3 ↔ STC8 · R04-001） |
| [r04-cross-pin-periph-002.md](./r04-cross-pin-periph-002.md) | 外设/寄存器 | cross-pin | 电池/充电管理：NTC 温度采样（寄存器与配置） | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（ESP32-S3 ↔ MSP430G2 LaunchPad · R04-002） |
| [r04-cross-pin-periph-003.md](./r04-cross-pin-periph-003.md) | 外设/寄存器 | cross-pin | 电池/充电管理：欠压与过流保护（寄存器与配置） | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-003） |
| [r04-cross-pin-periph-004.md](./r04-cross-pin-periph-004.md) | 外设/寄存器 | cross-pin | 电池/充电管理：电池保护板与均衡（寄存器与配置） | 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-004） |
| [r04-cross-pin-periph-005.md](./r04-cross-pin-periph-005.md) | 外设/寄存器 | cross-pin | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-005） |
| [r04-cross-pin-periph-006.md](./r04-cross-pin-periph-006.md) | 外设/寄存器 | cross-pin | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-006） |
| [r04-cross-pin-periph-007.md](./r04-cross-pin-periph-007.md) | 外设/寄存器 | cross-pin | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | 跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-007） |
| [r04-cross-pin-wiring-001.md](./r04-cross-pin-wiring-001.md) | 模块接线 | cross-pin | 电源/低功耗：低功耗模式与唤醒（接线与保护） | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32 classic ↔ nRF52 · R04-001） |
| [r04-cross-pin-wiring-002.md](./r04-cross-pin-wiring-002.md) | 模块接线 | cross-pin | 电源/低功耗：核心电压与电源域（接线与保护） | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：核心电压与电源域（接线与保护）（ESP32 classic ↔ nRF5340 · R04-002） |
| [r04-cross-pin-wiring-003.md](./r04-cross-pin-wiring-003.md) | 模块接线 | cross-pin | 电源/低功耗：电流采样与功耗测量（接线与保护） | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：电流采样与功耗测量（接线与保护）（ESP32 classic ↔ nRF54 · R04-003） |
| [r04-cross-pin-wiring-004.md](./r04-cross-pin-wiring-004.md) | 模块接线 | cross-pin | 电源/低功耗：保险丝与反接保护（接线与保护） | 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：保险丝与反接保护（接线与保护）（ESP32 classic ↔ ATmega328P · R04-004） |
| [r04-cross-pin-wiring-005.md](./r04-cross-pin-wiring-005.md) | 模块接线 | cross-pin | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32 classic ↔ ATtiny · R04-005） |
| [r04-cross-pin-wiring-006.md](./r04-cross-pin-wiring-006.md) | 模块接线 | cross-pin | 电机/执行器：H 桥互补 PWM 与死区（接线与保护） | 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-006） |
| [r04-cross-pin-toolchain-001.md](./r04-cross-pin-toolchain-001.md) | 工具链命令 | cross-pin | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-C3 ↔ STM32F1 · R04-001） |
| [r04-cross-pin-toolchain-002.md](./r04-cross-pin-toolchain-002.md) | 工具链命令 | cross-pin | 电池/充电管理：NTC 温度采样（命令与验证） | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-C3 ↔ STM32G4 · R04-002） |
| [r04-cross-pin-toolchain-003.md](./r04-cross-pin-toolchain-003.md) | 工具链命令 | cross-pin | 电池/充电管理：欠压与过流保护（命令与验证） | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：欠压与过流保护（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-003） |
| [r04-cross-pin-toolchain-004.md](./r04-cross-pin-toolchain-004.md) | 工具链命令 | cross-pin | 电池/充电管理：电池保护板与均衡（命令与验证） | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：电池保护板与均衡（命令与验证）（ESP32-C3 ↔ RP2040 · R04-004） |
| [r04-cross-pin-toolchain-005.md](./r04-cross-pin-toolchain-005.md) | 工具链命令 | cross-pin | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（ESP32-C3 ↔ RP2350 · R04-005） |
| [r04-cross-pin-toolchain-006.md](./r04-cross-pin-toolchain-006.md) | 工具链命令 | cross-pin | 电池/充电管理：低功耗续航与休眠（命令与验证） | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：低功耗续航与休眠（命令与验证）（ESP32-C3 ↔ nRF52 · R04-006） |
| [r04-cross-pin-error-001.md](./r04-cross-pin-error-001.md) | 错误码 | cross-pin | 电池/充电管理：欠压与过流保护（定位与恢复） | 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：欠压与过流保护（定位与恢复）（ESP32-C3 ↔ MSP430F5529 · R04-001） |
| [r04-cross-pin-error-002.md](./r04-cross-pin-error-002.md) | 错误码 | cross-pin | 电池/充电管理：电池保护板与均衡（定位与恢复） | 跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：电池保护板与均衡（定位与恢复）（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R04-002） |
| [r04-cross-pin-error-003.md](./r04-cross-pin-error-003.md) | 错误码 | cross-pin | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-003） |
| [r04-cross-pin-error-004.md](./r04-cross-pin-error-004.md) | 错误码 | cross-pin | 电池/充电管理：低功耗续航与休眠（定位与恢复） | 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：低功耗续航与休眠（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-004） |
| [r04-cross-pin-error-005.md](./r04-cross-pin-error-005.md) | 错误码 | cross-pin | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | 跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32F4 ↔ STM32F1 · R04-005） |
| [r04-cross-pin-error-006.md](./r04-cross-pin-error-006.md) | 错误码 | cross-pin | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | 跨平台引脚复用与电气｜STM32F4 ↔ STM32G4 错误码速查表：ADC 参考电压与去耦（定位与恢复）（STM32F4 ↔ STM32G4 · R04-006） |
| [r04-cross-pin-error-007.md](./r04-cross-pin-error-007.md) | 错误码 | cross-pin | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | 跨平台引脚复用与电气｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-007） |
| [r04-cross-pin-api-001.md](./r04-cross-pin-api-001.md) | API 对照 | cross-pin | 电源/低功耗：复位与上电时序（API 与寄存器） | 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：复位与上电时序（API 与寄存器）（STM32F4 ↔ ATtiny · R04-001） |
| [r04-cross-pin-api-002.md](./r04-cross-pin-api-002.md) | API 对照 | cross-pin | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-002） |
| [r04-cross-pin-api-003.md](./r04-cross-pin-api-003.md) | API 对照 | cross-pin | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F4 ↔ STC8 · R04-003） |
| [r04-cross-pin-api-004.md](./r04-cross-pin-api-004.md) | API 对照 | cross-pin | 电源/低功耗：核心电压与电源域（API 与寄存器） | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：核心电压与电源域（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-004） |
| [r04-cross-pin-api-005.md](./r04-cross-pin-api-005.md) | API 对照 | cross-pin | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-005） |
| [r04-cross-pin-api-006.md](./r04-cross-pin-api-006.md) | API 对照 | cross-pin | 电源/低功耗：保险丝与反接保护（API 与寄存器） | 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：保险丝与反接保护（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-006） |
| [r04-cross-pin-api-007.md](./r04-cross-pin-api-007.md) | API 对照 | cross-pin | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | 跨平台引脚复用与电气｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-007） |
| [r04-cross-pin-api-008.md](./r04-cross-pin-api-008.md) | API 对照 | cross-pin | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | 跨平台引脚复用与电气｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-008） |
| [r04-cross-pin-api-009.md](./r04-cross-pin-api-009.md) | API 对照 | cross-pin | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-009） |
| [r04-cross-pin-porting-001.md](./r04-cross-pin-porting-001.md) | 移植/验证 | cross-pin | 电池/充电管理：低功耗续航与休眠（迁移与回归） | 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——低功耗续航与休眠（迁移与回归）（STM32F1 ↔ nRF5340 · R04-001） |
| [r04-cross-pin-porting-002.md](./r04-cross-pin-porting-002.md) | 移植/验证 | cross-pin | ADC/模拟采样：ADC 通道分配与输入引脚（迁移与回归） | 跨平台引脚复用与电气｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——ADC 通道分配与输入引脚（迁移与回归）（STM32F1 ↔ nRF54 · R04-002） |
| [r04-cross-pin-porting-003.md](./r04-cross-pin-porting-003.md) | 移植/验证 | cross-pin | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ ATmega328P · R04-003） |
| [r04-cross-pin-porting-004.md](./r04-cross-pin-porting-004.md) | 移植/验证 | cross-pin | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——ADC 采样时间与输入阻抗（迁移与回归）（STM32F1 ↔ ATtiny · R04-004） |
| [r04-cross-pin-porting-005.md](./r04-cross-pin-porting-005.md) | 移植/验证 | cross-pin | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | 跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——ADC 分压采样与量程换算（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-005） |
| [r04-cross-pin-porting-006.md](./r04-cross-pin-porting-006.md) | 移植/验证 | cross-pin | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC 多通道扫描与 DMA（迁移与回归）（STM32F1 ↔ STC8 · R04-006） |
| [r04-cross-pin-porting-007.md](./r04-cross-pin-porting-007.md) | 移植/验证 | cross-pin | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——ADC 校准与线性化（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-007） |
| [r04-cross-pin-porting-008.md](./r04-cross-pin-porting-008.md) | 移植/验证 | cross-pin | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——ADC 噪声滤波与平均值（迁移与回归）（STM32F1 ↔ MSP430F5529 · R04-008） |
| [r04-cross-porting-pinout-001.md](./r04-cross-porting-pinout-001.md) | 引脚映射 | cross-porting | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32F1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-001） |
| [r04-cross-porting-pinout-002.md](./r04-cross-porting-pinout-002.md) | 引脚映射 | cross-porting | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-002） |
| [r04-cross-porting-pinout-003.md](./r04-cross-porting-pinout-003.md) | 引脚映射 | cross-porting | 电机/执行器：步进电机脉冲与方向（引脚与电气） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-003） |
| [r04-cross-porting-pinout-004.md](./r04-cross-porting-pinout-004.md) | 引脚映射 | cross-porting | 电机/执行器：编码器 A/B 相输入（引脚与电气） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-004） |
| [r04-cross-porting-pinout-005.md](./r04-cross-porting-pinout-005.md) | 引脚映射 | cross-porting | 电机/执行器：电机电流采样（引脚与电气） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：电机电流采样（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-005） |
| [r04-cross-porting-pinout-006.md](./r04-cross-porting-pinout-006.md) | 引脚映射 | cross-porting | 电机/执行器：限位开关与急停输入（引脚与电气） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：限位开关与急停输入（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-006） |
| [r04-cross-porting-pinout-007.md](./r04-cross-porting-pinout-007.md) | 引脚映射 | cross-porting | 电机/执行器：舵机供电与 PWM（引脚与电气） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：舵机供电与 PWM（引脚与电气）（ESP32-S3 ↔ nRF5340 · R04-007） |
| [r04-cross-porting-pinout-008.md](./r04-cross-porting-pinout-008.md) | 引脚映射 | cross-porting | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（ESP32-S3 ↔ nRF54 · R04-008） |
| [r04-cross-porting-periph-001.md](./r04-cross-porting-periph-001.md) | 外设/寄存器 | cross-porting | 电机/执行器：舵机供电与 PWM（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-001） |
| [r04-cross-porting-periph-002.md](./r04-cross-porting-periph-002.md) | 外设/寄存器 | cross-porting | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-002） |
| [r04-cross-porting-periph-003.md](./r04-cross-porting-periph-003.md) | 外设/寄存器 | cross-porting | 电池/充电管理：电池电压采样与分压（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-003） |
| [r04-cross-porting-periph-004.md](./r04-cross-porting-periph-004.md) | 外设/寄存器 | cross-porting | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-004） |
| [r04-cross-porting-periph-005.md](./r04-cross-porting-periph-005.md) | 外设/寄存器 | cross-porting | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-005） |
| [r04-cross-porting-periph-006.md](./r04-cross-porting-periph-006.md) | 外设/寄存器 | cross-porting | 电池/充电管理：NTC 温度采样（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-006） |
| [r04-cross-porting-periph-007.md](./r04-cross-porting-periph-007.md) | 外设/寄存器 | cross-porting | 电池/充电管理：欠压与过流保护（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-007） |
| [r04-cross-porting-periph-008.md](./r04-cross-porting-periph-008.md) | 外设/寄存器 | cross-porting | 电池/充电管理：电池保护板与均衡（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ESP32 classic ↔ STM32G4 · R04-008） |
| [r04-cross-porting-periph-009.md](./r04-cross-porting-periph-009.md) | 外设/寄存器 | cross-porting | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（ESP32 classic ↔ STM32L4/L4+ · R04-009） |
| [r04-cross-porting-wiring-001.md](./r04-cross-porting-wiring-001.md) | 模块接线 | cross-porting | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32 classic ↔ nRF54 · R04-001） |
| [r04-cross-porting-wiring-002.md](./r04-cross-porting-wiring-002.md) | 模块接线 | cross-porting | 电源/低功耗：低功耗模式与唤醒（接线与保护） | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32 classic ↔ ATmega328P · R04-002） |
| [r04-cross-porting-wiring-003.md](./r04-cross-porting-wiring-003.md) | 模块接线 | cross-porting | 电源/低功耗：核心电压与电源域（接线与保护） | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：核心电压与电源域（接线与保护）（ESP32 classic ↔ ATtiny · R04-003） |
| [r04-cross-porting-wiring-004.md](./r04-cross-porting-wiring-004.md) | 模块接线 | cross-porting | 电源/低功耗：电流采样与功耗测量（接线与保护） | 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：电流采样与功耗测量（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-004） |
| [r04-cross-porting-wiring-005.md](./r04-cross-porting-wiring-005.md) | 模块接线 | cross-porting | 电源/低功耗：保险丝与反接保护（接线与保护） | 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：保险丝与反接保护（接线与保护）（ESP32 classic ↔ STC8 · R04-005） |
| [r04-cross-porting-wiring-006.md](./r04-cross-porting-wiring-006.md) | 模块接线 | cross-porting | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-006） |
| [r04-cross-porting-toolchain-001.md](./r04-cross-porting-toolchain-001.md) | 工具链命令 | cross-porting | 电源/低功耗：主电源输入与稳压（命令与验证） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：主电源输入与稳压（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-001） |
| [r04-cross-porting-toolchain-002.md](./r04-cross-porting-toolchain-002.md) | 工具链命令 | cross-porting | 电源/低功耗：电源去耦与地回流（命令与验证） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2040 工具链命令速查表：电源去耦与地回流（命令与验证）（ESP32-C3 ↔ RP2040 · R04-002） |
| [r04-cross-porting-toolchain-003.md](./r04-cross-porting-toolchain-003.md) | 工具链命令 | cross-porting | 电源/低功耗：复位与上电时序（命令与验证） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：复位与上电时序（命令与验证）（ESP32-C3 ↔ RP2350 · R04-003） |
| [r04-cross-porting-toolchain-004.md](./r04-cross-porting-toolchain-004.md) | 工具链命令 | cross-porting | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（ESP32-C3 ↔ nRF52 · R04-004） |
| [r04-cross-porting-toolchain-005.md](./r04-cross-porting-toolchain-005.md) | 工具链命令 | cross-porting | 电源/低功耗：低功耗模式与唤醒（命令与验证） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-005） |
| [r04-cross-porting-toolchain-006.md](./r04-cross-porting-toolchain-006.md) | 工具链命令 | cross-porting | 电源/低功耗：核心电压与电源域（命令与验证） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54 工具链命令速查表：核心电压与电源域（命令与验证）（ESP32-C3 ↔ nRF54 · R04-006） |
| [r04-cross-porting-toolchain-007.md](./r04-cross-porting-toolchain-007.md) | 工具链命令 | cross-porting | 电源/低功耗：电流采样与功耗测量（命令与验证） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：电流采样与功耗测量（命令与验证）（ESP32-C3 ↔ ATmega328P · R04-007） |
| [r04-cross-porting-error-001.md](./r04-cross-porting-error-001.md) | 错误码 | cross-porting | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-001） |
| [r04-cross-porting-error-002.md](./r04-cross-porting-error-002.md) | 错误码 | cross-porting | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：ADC 参考电压与去耦（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-002） |
| [r04-cross-porting-error-003.md](./r04-cross-porting-error-003.md) | 错误码 | cross-porting | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STM32F4 ↔ STM32F1 · R04-003） |
| [r04-cross-porting-error-004.md](./r04-cross-porting-error-004.md) | 错误码 | cross-porting | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（STM32F4 ↔ STM32G4 · R04-004） |
| [r04-cross-porting-error-005.md](./r04-cross-porting-error-005.md) | 错误码 | cross-porting | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-005） |
| [r04-cross-porting-error-006.md](./r04-cross-porting-error-006.md) | 错误码 | cross-porting | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：ADC 校准与线性化（定位与恢复）（STM32F4 ↔ RP2040 · R04-006） |
| [r04-cross-porting-error-007.md](./r04-cross-porting-error-007.md) | 错误码 | cross-porting | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（STM32F4 ↔ RP2350 · R04-007） |
| [r04-cross-porting-error-008.md](./r04-cross-porting-error-008.md) | 错误码 | cross-porting | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（STM32F4 ↔ nRF52 · R04-008） |
| [r04-cross-porting-error-009.md](./r04-cross-porting-error-009.md) | 错误码 | cross-porting | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：PWM 定时器与输出通道（定位与恢复）（STM32F4 ↔ nRF5340 · R04-009） |
| [r04-cross-porting-api-001.md](./r04-cross-porting-api-001.md) | API 对照 | cross-porting | PWM/定时输出：PWM 刹车与急停保护（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：PWM 刹车与急停保护（API 与寄存器）（STM32F4 ↔ STC8 · R04-001） |
| [r04-cross-porting-api-002.md](./r04-cross-porting-api-002.md) | API 对照 | cross-porting | PWM/定时输出：PWM 高频驱动与走线（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：PWM 高频驱动与走线（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-002） |
| [r04-cross-porting-api-003.md](./r04-cross-porting-api-003.md) | API 对照 | cross-porting | 电源/低功耗：主电源输入与稳压（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：主电源输入与稳压（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-003） |
| [r04-cross-porting-api-004.md](./r04-cross-porting-api-004.md) | API 对照 | cross-porting | 电源/低功耗：电源去耦与地回流（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：电源去耦与地回流（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-004） |
| [r04-cross-porting-api-005.md](./r04-cross-porting-api-005.md) | API 对照 | cross-porting | 电源/低功耗：复位与上电时序（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：复位与上电时序（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-005） |
| [r04-cross-porting-api-006.md](./r04-cross-porting-api-006.md) | API 对照 | cross-porting | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-006） |
| [r04-cross-porting-api-007.md](./r04-cross-porting-api-007.md) | API 对照 | cross-porting | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-007） |
| [r04-cross-porting-api-008.md](./r04-cross-porting-api-008.md) | API 对照 | cross-porting | 电源/低功耗：核心电压与电源域（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：核心电压与电源域（API 与寄存器）（STM32F1 ↔ STM32L4/L4+ · R04-008） |
| [r04-cross-porting-api-009.md](./r04-cross-porting-api-009.md) | API 对照 | cross-porting | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32F1 ↔ RP2040 · R04-009） |
| [r04-cross-porting-api-010.md](./r04-cross-porting-api-010.md) | API 对照 | cross-porting | 电源/低功耗：保险丝与反接保护（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：保险丝与反接保护（API 与寄存器）（STM32F1 ↔ RP2350 · R04-010） |
| [r04-cross-porting-api-011.md](./r04-cross-porting-api-011.md) | API 对照 | cross-porting | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32F1 ↔ nRF52 · R04-011） |
| [r04-cross-porting-porting-001.md](./r04-cross-porting-porting-001.md) | 移植/验证 | cross-porting | 电池/充电管理：NTC 温度采样（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——NTC 温度采样（迁移与回归）（STM32F1 ↔ ATmega328P · R04-001） |
| [r04-cross-porting-porting-002.md](./r04-cross-porting-porting-002.md) | 移植/验证 | cross-porting | 电池/充电管理：欠压与过流保护（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——欠压与过流保护（迁移与回归）（STM32F1 ↔ ATtiny · R04-002） |
| [r04-cross-porting-porting-003.md](./r04-cross-porting-porting-003.md) | 移植/验证 | cross-porting | 电池/充电管理：电池保护板与均衡（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——电池保护板与均衡（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-003） |
| [r04-cross-porting-porting-004.md](./r04-cross-porting-porting-004.md) | 移植/验证 | cross-porting | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——电源路径与 USB 电池切换（迁移与回归）（STM32F1 ↔ STC8 · R04-004） |
| [r04-cross-porting-porting-005.md](./r04-cross-porting-porting-005.md) | 移植/验证 | cross-porting | 电池/充电管理：低功耗续航与休眠（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——低功耗续航与休眠（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-005） |
| [r04-cross-porting-porting-006.md](./r04-cross-porting-porting-006.md) | 移植/验证 | cross-porting | ADC/模拟采样：ADC 通道分配与输入引脚（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——ADC 通道分配与输入引脚（迁移与回归）（STM32F1 ↔ MSP430F5529 · R04-006） |
| [r04-cross-porting-porting-007.md](./r04-cross-porting-porting-007.md) | 移植/验证 | cross-porting | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-007） |
| [r04-cross-porting-porting-008.md](./r04-cross-porting-porting-008.md) | 移植/验证 | cross-porting | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——ADC 采样时间与输入阻抗（迁移与回归）（STM32F1 ↔ RK3568/RK3566/RK3588 · R04-008） |
| [r04-cross-porting-porting-009.md](./r04-cross-porting-porting-009.md) | 移植/验证 | cross-porting | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——ADC 分压采样与量程换算（迁移与回归）（STM32F1 ↔ 全志 H3/H6/A64/D1 · R04-009） |
| [r04-cross-porting-porting-010.md](./r04-cross-porting-porting-010.md) | 移植/验证 | cross-porting | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——ADC 多通道扫描与 DMA（迁移与回归）（STM32G4 ↔ STM32L4/L4+ · R04-010） |
| [r04-cross-toolchain-pinout-001.md](./r04-cross-toolchain-pinout-001.md) | 引脚映射 | cross-toolchain | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | 跨平台工具链命令｜ESP32-S3 ↔ STM32F1 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-001） |
| [r04-cross-toolchain-pinout-002.md](./r04-cross-toolchain-pinout-002.md) | 引脚映射 | cross-toolchain | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-002） |
| [r04-cross-toolchain-pinout-003.md](./r04-cross-toolchain-pinout-003.md) | 引脚映射 | cross-toolchain | PWM/定时输出：PWM 调光与限流（引脚与电气） | 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-003） |
| [r04-cross-toolchain-pinout-004.md](./r04-cross-toolchain-pinout-004.md) | 引脚映射 | cross-toolchain | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-004） |
| [r04-cross-toolchain-pinout-005.md](./r04-cross-toolchain-pinout-005.md) | 引脚映射 | cross-toolchain | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-005） |
| [r04-cross-toolchain-pinout-006.md](./r04-cross-toolchain-pinout-006.md) | 引脚映射 | cross-toolchain | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-006） |
| [r04-cross-toolchain-periph-001.md](./r04-cross-toolchain-periph-001.md) | 外设/寄存器 | cross-toolchain | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-001） |
| [r04-cross-toolchain-periph-002.md](./r04-cross-toolchain-periph-002.md) | 外设/寄存器 | cross-toolchain | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-002） |
| [r04-cross-toolchain-periph-003.md](./r04-cross-toolchain-periph-003.md) | 外设/寄存器 | cross-toolchain | 电源/低功耗：核心电压与电源域（寄存器与配置） | 跨平台工具链命令｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-003） |
| [r04-cross-toolchain-periph-004.md](./r04-cross-toolchain-periph-004.md) | 外设/寄存器 | cross-toolchain | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-004） |
| [r04-cross-toolchain-periph-005.md](./r04-cross-toolchain-periph-005.md) | 外设/寄存器 | cross-toolchain | 电源/低功耗：保险丝与反接保护（寄存器与配置） | 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-005） |
| [r04-cross-toolchain-periph-006.md](./r04-cross-toolchain-periph-006.md) | 外设/寄存器 | cross-toolchain | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-006） |
| [r04-cross-toolchain-periph-007.md](./r04-cross-toolchain-periph-007.md) | 外设/寄存器 | cross-toolchain | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-007） |
| [r04-cross-toolchain-wiring-001.md](./r04-cross-toolchain-wiring-001.md) | 模块接线 | cross-toolchain | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | 跨平台工具链命令｜ESP32 classic ↔ nRF54 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ nRF54 · R04-001） |
| [r04-cross-toolchain-wiring-002.md](./r04-cross-toolchain-wiring-002.md) | 模块接线 | cross-toolchain | 电池/充电管理：电池电压采样与分压（接线与保护） | 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32 classic ↔ ATmega328P · R04-002） |
| [r04-cross-toolchain-wiring-003.md](./r04-cross-toolchain-wiring-003.md) | 模块接线 | cross-toolchain | 电池/充电管理：充电芯片使能与状态（接线与保护） | 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ ATtiny · R04-003） |
| [r04-cross-toolchain-wiring-004.md](./r04-cross-toolchain-wiring-004.md) | 模块接线 | cross-toolchain | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-004） |
| [r04-cross-toolchain-wiring-005.md](./r04-cross-toolchain-wiring-005.md) | 模块接线 | cross-toolchain | 电池/充电管理：NTC 温度采样（接线与保护） | 跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：NTC 温度采样（接线与保护）（ESP32 classic ↔ STC8 · R04-005） |
| [r04-cross-toolchain-toolchain-001.md](./r04-cross-toolchain-toolchain-001.md) | 工具链命令 | cross-toolchain | 电机/执行器：步进电机脉冲与方向（命令与验证） | 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：步进电机脉冲与方向（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-001） |
| [r04-cross-toolchain-toolchain-002.md](./r04-cross-toolchain-toolchain-002.md) | 工具链命令 | cross-toolchain | 电机/执行器：编码器 A/B 相输入（命令与验证） | 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：编码器 A/B 相输入（命令与验证）（ESP32-C3 ↔ RP2040 · R04-002） |
| [r04-cross-toolchain-toolchain-003.md](./r04-cross-toolchain-toolchain-003.md) | 工具链命令 | cross-toolchain | 电机/执行器：电机电流采样（命令与验证） | 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：电机电流采样（命令与验证）（ESP32-C3 ↔ RP2350 · R04-003） |
| [r04-cross-toolchain-toolchain-004.md](./r04-cross-toolchain-toolchain-004.md) | 工具链命令 | cross-toolchain | 电机/执行器：限位开关与急停输入（命令与验证） | 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：限位开关与急停输入（命令与验证）（ESP32-C3 ↔ nRF52 · R04-004） |
| [r04-cross-toolchain-toolchain-005.md](./r04-cross-toolchain-toolchain-005.md) | 工具链命令 | cross-toolchain | 电机/执行器：舵机供电与 PWM（命令与验证） | 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：舵机供电与 PWM（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-005） |
| [r04-cross-toolchain-toolchain-006.md](./r04-cross-toolchain-toolchain-006.md) | 工具链命令 | cross-toolchain | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | 跨平台工具链命令｜ESP32-C3 ↔ nRF54 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（ESP32-C3 ↔ nRF54 · R04-006） |
| [r04-cross-toolchain-error-001.md](./r04-cross-toolchain-error-001.md) | 错误码 | cross-toolchain | 电机/执行器：步进电机脉冲与方向（定位与恢复） | 跨平台工具链命令｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：步进电机脉冲与方向（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-001） |
| [r04-cross-toolchain-error-002.md](./r04-cross-toolchain-error-002.md) | 错误码 | cross-toolchain | 电机/执行器：编码器 A/B 相输入（定位与恢复） | 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：编码器 A/B 相输入（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-002） |
| [r04-cross-toolchain-error-003.md](./r04-cross-toolchain-error-003.md) | 错误码 | cross-toolchain | 电机/执行器：电机电流采样（定位与恢复） | 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：电机电流采样（定位与恢复）（STM32F4 ↔ STM32F1 · R04-003） |
| [r04-cross-toolchain-error-004.md](./r04-cross-toolchain-error-004.md) | 错误码 | cross-toolchain | 电机/执行器：限位开关与急停输入（定位与恢复） | 跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：限位开关与急停输入（定位与恢复）（STM32F4 ↔ STM32G4 · R04-004） |
| [r04-cross-toolchain-error-005.md](./r04-cross-toolchain-error-005.md) | 错误码 | cross-toolchain | 电机/执行器：舵机供电与 PWM（定位与恢复） | 跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：舵机供电与 PWM（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-005） |
| [r04-cross-toolchain-error-006.md](./r04-cross-toolchain-error-006.md) | 错误码 | cross-toolchain | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32F4 ↔ RP2040 · R04-006） |
| [r04-cross-toolchain-error-007.md](./r04-cross-toolchain-error-007.md) | 错误码 | cross-toolchain | 电池/充电管理：电池电压采样与分压（定位与恢复） | 跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：电池电压采样与分压（定位与恢复）（STM32F4 ↔ RP2350 · R04-007） |
| [r04-cross-toolchain-api-001.md](./r04-cross-toolchain-api-001.md) | API 对照 | cross-toolchain | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | 跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STM32F4 ↔ STC8 · R04-001） |
| [r04-cross-toolchain-api-002.md](./r04-cross-toolchain-api-002.md) | API 对照 | cross-toolchain | 电源/低功耗：保险丝与反接保护（API 与寄存器） | 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：保险丝与反接保护（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-002） |
| [r04-cross-toolchain-api-003.md](./r04-cross-toolchain-api-003.md) | API 对照 | cross-toolchain | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-003） |
| [r04-cross-toolchain-api-004.md](./r04-cross-toolchain-api-004.md) | API 对照 | cross-toolchain | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | 跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-004） |
| [r04-cross-toolchain-api-005.md](./r04-cross-toolchain-api-005.md) | API 对照 | cross-toolchain | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | 跨平台工具链命令｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-005） |
| [r04-cross-toolchain-api-006.md](./r04-cross-toolchain-api-006.md) | API 对照 | cross-toolchain | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | 跨平台工具链命令｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-006） |
| [r04-cross-toolchain-api-007.md](./r04-cross-toolchain-api-007.md) | API 对照 | cross-toolchain | 电机/执行器：电机电流采样（API 与寄存器） | 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：电机电流采样（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-007） |
| [r04-cross-toolchain-api-008.md](./r04-cross-toolchain-api-008.md) | API 对照 | cross-toolchain | 电机/执行器：限位开关与急停输入（API 与寄存器） | 跨平台工具链命令｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：限位开关与急停输入（API 与寄存器）（STM32F1 ↔ STM32L4/L4+ · R04-008） |
| [r04-cross-toolchain-api-009.md](./r04-cross-toolchain-api-009.md) | API 对照 | cross-toolchain | 电机/执行器：舵机供电与 PWM（API 与寄存器） | 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：舵机供电与 PWM（API 与寄存器）（STM32F1 ↔ RP2040 · R04-009） |
| [r04-cross-toolchain-porting-001.md](./r04-cross-toolchain-porting-001.md) | 移植/验证 | cross-toolchain | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F1 ↔ ATmega328P · R04-001） |
| [r04-cross-toolchain-porting-002.md](./r04-cross-toolchain-porting-002.md) | 移植/验证 | cross-toolchain | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——H 桥互补 PWM 与死区（迁移与回归）（STM32F1 ↔ ATtiny · R04-002） |
| [r04-cross-toolchain-porting-003.md](./r04-cross-toolchain-porting-003.md) | 移植/验证 | cross-toolchain | 电机/执行器：步进电机脉冲与方向（迁移与回归） | 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——步进电机脉冲与方向（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-003） |
| [r04-cross-toolchain-porting-004.md](./r04-cross-toolchain-porting-004.md) | 移植/验证 | cross-toolchain | 电机/执行器：编码器 A/B 相输入（迁移与回归） | 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——编码器 A/B 相输入（迁移与回归）（STM32F1 ↔ STC8 · R04-004） |
| [r04-cross-toolchain-porting-005.md](./r04-cross-toolchain-porting-005.md) | 移植/验证 | cross-toolchain | 电机/执行器：电机电流采样（迁移与回归） | 跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——电机电流采样（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-005） |
| [r04-cross-toolchain-porting-006.md](./r04-cross-toolchain-porting-006.md) | 移植/验证 | cross-toolchain | 电机/执行器：限位开关与急停输入（迁移与回归） | 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——限位开关与急停输入（迁移与回归）（STM32F1 ↔ MSP430F5529 · R04-006） |
| [r04-cross-toolchain-porting-007.md](./r04-cross-toolchain-porting-007.md) | 移植/验证 | cross-toolchain | 电机/执行器：舵机供电与 PWM（迁移与回归） | 跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——舵机供电与 PWM（迁移与回归）（STM32F1 ↔ 树莓派 3/4/5/Zero · R04-007） |
| [r04-cross-wiring-pinout-001.md](./r04-cross-wiring-pinout-001.md) | 引脚映射 | cross-wiring | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-S3 ↔ STM32F4 · R04-001） |
| [r04-cross-wiring-pinout-002.md](./r04-cross-wiring-pinout-002.md) | 引脚映射 | cross-wiring | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | 跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-002） |
| [r04-cross-wiring-pinout-003.md](./r04-cross-wiring-pinout-003.md) | 引脚映射 | cross-wiring | 电源/低功耗：核心电压与电源域（引脚与电气） | 跨平台模块接线｜ESP32-S3 ↔ STM32G4 引脚映射速查表：核心电压与电源域（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-003） |
| [r04-cross-wiring-pinout-004.md](./r04-cross-wiring-pinout-004.md) | 引脚映射 | cross-wiring | 电源/低功耗：电流采样与功耗测量（引脚与电气） | 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：电流采样与功耗测量（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-004） |
| [r04-cross-wiring-pinout-005.md](./r04-cross-wiring-pinout-005.md) | 引脚映射 | cross-wiring | 电源/低功耗：保险丝与反接保护（引脚与电气） | 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：保险丝与反接保护（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-005） |
| [r04-cross-wiring-pinout-006.md](./r04-cross-wiring-pinout-006.md) | 引脚映射 | cross-wiring | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-006） |
| [r04-cross-wiring-periph-001.md](./r04-cross-wiring-periph-001.md) | 外设/寄存器 | cross-wiring | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-S3 ↔ MSP430G2 LaunchPad · R04-001） |
| [r04-cross-wiring-periph-002.md](./r04-cross-wiring-periph-002.md) | 外设/寄存器 | cross-wiring | 电源/低功耗：主电源输入与稳压（寄存器与配置） | 跨平台模块接线｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-002） |
| [r04-cross-wiring-periph-003.md](./r04-cross-wiring-periph-003.md) | 外设/寄存器 | cross-wiring | 电源/低功耗：电源去耦与地回流（寄存器与配置） | 跨平台模块接线｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-003） |
| [r04-cross-wiring-periph-004.md](./r04-cross-wiring-periph-004.md) | 外设/寄存器 | cross-wiring | 电源/低功耗：复位与上电时序（寄存器与配置） | 跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-004） |
| [r04-cross-wiring-periph-005.md](./r04-cross-wiring-periph-005.md) | 外设/寄存器 | cross-wiring | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 跨平台模块接线｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-005） |
| [r04-cross-wiring-periph-006.md](./r04-cross-wiring-periph-006.md) | 外设/寄存器 | cross-wiring | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-006） |
| [r04-cross-wiring-wiring-001.md](./r04-cross-wiring-wiring-001.md) | 模块接线 | cross-wiring | 电机/执行器：舵机供电与 PWM（接线与保护） | 跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：舵机供电与 PWM（接线与保护）（ESP32 classic ↔ nRF5340 · R04-001） |
| [r04-cross-wiring-wiring-002.md](./r04-cross-wiring-wiring-002.md) | 模块接线 | cross-wiring | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | 跨平台模块接线｜ESP32 classic ↔ nRF54 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ nRF54 · R04-002） |
| [r04-cross-wiring-wiring-003.md](./r04-cross-wiring-wiring-003.md) | 模块接线 | cross-wiring | 电池/充电管理：电池电压采样与分压（接线与保护） | 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32 classic ↔ ATmega328P · R04-003） |
| [r04-cross-wiring-wiring-004.md](./r04-cross-wiring-wiring-004.md) | 模块接线 | cross-wiring | 电池/充电管理：充电芯片使能与状态（接线与保护） | 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ ATtiny · R04-004） |
| [r04-cross-wiring-wiring-005.md](./r04-cross-wiring-wiring-005.md) | 模块接线 | cross-wiring | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-005） |
| [r04-cross-wiring-toolchain-001.md](./r04-cross-wiring-toolchain-001.md) | 工具链命令 | cross-wiring | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | 跨平台模块接线｜ESP32-C3 ↔ STM32G4 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（ESP32-C3 ↔ STM32G4 · R04-001） |
| [r04-cross-wiring-toolchain-002.md](./r04-cross-wiring-toolchain-002.md) | 工具链命令 | cross-wiring | 电源/低功耗：低功耗模式与唤醒（命令与验证） | 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ESP32-C3 ↔ STM32L4/L4+ · R04-002） |
| [r04-cross-wiring-toolchain-003.md](./r04-cross-wiring-toolchain-003.md) | 工具链命令 | cross-wiring | 电源/低功耗：核心电压与电源域（命令与验证） | 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：核心电压与电源域（命令与验证）（ESP32-C3 ↔ RP2040 · R04-003） |
| [r04-cross-wiring-toolchain-004.md](./r04-cross-wiring-toolchain-004.md) | 工具链命令 | cross-wiring | 电源/低功耗：电流采样与功耗测量（命令与验证） | 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：电流采样与功耗测量（命令与验证）（ESP32-C3 ↔ RP2350 · R04-004） |
| [r04-cross-wiring-toolchain-005.md](./r04-cross-wiring-toolchain-005.md) | 工具链命令 | cross-wiring | 电源/低功耗：保险丝与反接保护（命令与验证） | 跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：保险丝与反接保护（命令与验证）（ESP32-C3 ↔ nRF52 · R04-005） |
| [r04-cross-wiring-error-001.md](./r04-cross-wiring-error-001.md) | 错误码 | cross-wiring | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | 跨平台模块接线｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R04-001） |
| [r04-cross-wiring-error-002.md](./r04-cross-wiring-error-002.md) | 错误码 | cross-wiring | PWM/定时输出：PWM 调光与限流（定位与恢复） | 跨平台模块接线｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：PWM 调光与限流（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-002） |
| [r04-cross-wiring-error-003.md](./r04-cross-wiring-error-003.md) | 错误码 | cross-wiring | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | 跨平台模块接线｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-003） |
| [r04-cross-wiring-error-004.md](./r04-cross-wiring-error-004.md) | 错误码 | cross-wiring | PWM/定时输出：PWM 刹车与急停保护（定位与恢复） | 跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：PWM 刹车与急停保护（定位与恢复）（STM32F4 ↔ STM32F1 · R04-004） |
| [r04-cross-wiring-error-005.md](./r04-cross-wiring-error-005.md) | 错误码 | cross-wiring | PWM/定时输出：PWM 高频驱动与走线（定位与恢复） | 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：PWM 高频驱动与走线（定位与恢复）（STM32F4 ↔ STM32G4 · R04-005） |
| [r04-cross-wiring-error-006.md](./r04-cross-wiring-error-006.md) | 错误码 | cross-wiring | 电源/低功耗：主电源输入与稳压（定位与恢复） | 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：主电源输入与稳压（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-006） |
| [r04-cross-wiring-api-001.md](./r04-cross-wiring-api-001.md) | API 对照 | cross-wiring | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | 跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-001） |
| [r04-cross-wiring-api-002.md](./r04-cross-wiring-api-002.md) | API 对照 | cross-wiring | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | 跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F4 ↔ STC8 · R04-002） |
| [r04-cross-wiring-api-003.md](./r04-cross-wiring-api-003.md) | API 对照 | cross-wiring | 电池/充电管理：NTC 温度采样（API 与寄存器） | 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：NTC 温度采样（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-003） |
| [r04-cross-wiring-api-004.md](./r04-cross-wiring-api-004.md) | API 对照 | cross-wiring | 电池/充电管理：欠压与过流保护（API 与寄存器） | 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：欠压与过流保护（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-004） |
| [r04-cross-wiring-api-005.md](./r04-cross-wiring-api-005.md) | API 对照 | cross-wiring | 电池/充电管理：电池保护板与均衡（API 与寄存器） | 跨平台模块接线｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：电池保护板与均衡（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-005） |
| [r04-cross-wiring-api-006.md](./r04-cross-wiring-api-006.md) | API 对照 | cross-wiring | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | 跨平台模块接线｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-006） |
| [r04-cross-wiring-api-007.md](./r04-cross-wiring-api-007.md) | API 对照 | cross-wiring | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | 跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-007） |
| [r04-cross-wiring-api-008.md](./r04-cross-wiring-api-008.md) | API 对照 | cross-wiring | ADC/模拟采样：ADC 通道分配与输入引脚（API 与寄存器） | 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-008） |
| [r04-cross-wiring-porting-001.md](./r04-cross-wiring-porting-001.md) | 移植/验证 | cross-wiring | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | 跨平台模块接线｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ nRF54 · R04-001） |
| [r04-cross-wiring-porting-002.md](./r04-cross-wiring-porting-002.md) | 移植/验证 | cross-wiring | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | 跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——ADC 采样时间与输入阻抗（迁移与回归）（STM32F1 ↔ ATmega328P · R04-002） |
| [r04-cross-wiring-porting-003.md](./r04-cross-wiring-porting-003.md) | 移植/验证 | cross-wiring | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | 跨平台模块接线｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——ADC 分压采样与量程换算（迁移与回归）（STM32F1 ↔ ATtiny · R04-003） |
| [r04-cross-wiring-porting-004.md](./r04-cross-wiring-porting-004.md) | 移植/验证 | cross-wiring | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——ADC 多通道扫描与 DMA（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-004） |
| [r04-cross-wiring-porting-005.md](./r04-cross-wiring-porting-005.md) | 移植/验证 | cross-wiring | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | 跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC 校准与线性化（迁移与回归）（STM32F1 ↔ STC8 · R04-005） |
| [r04-cross-wiring-porting-006.md](./r04-cross-wiring-porting-006.md) | 移植/验证 | cross-wiring | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——ADC 噪声滤波与平均值（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-006） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 380 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 7 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 47 |
| BLE/蓝牙低功耗（`ble`） | 46 |
| 以太网/LwIP（`ethernet`） | 45 |
| Thread/Zigbee/802.15.4（`thread`） | 45 |
| LoRaWAN/Sub-GHz（`lorawan`） | 48 |
| MQTT/HTTP/应用协议（`mqtt`） | 51 |
| TLS/DTLS/安全连接（`tls`） | 49 |
| TCP/UDP/IP/网络调试（`network`） | 49 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| cross-api | 70 | 引脚映射 9、外设/寄存器 10、模块接线 8、工具链命令 9、错误码 10、API 对照 13、移植/验证 11 |
| cross-peripheral | 55 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 8、API 对照 10、移植/验证 9 |
| cross-pin | 50 | 引脚映射 7、外设/寄存器 7、模块接线 6、工具链命令 6、错误码 7、API 对照 9、移植/验证 8 |
| cross-toolchain | 47 | 引脚映射 6、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 7、API 对照 9、移植/验证 7 |
| cross-error | 56 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 9、API 对照 10、移植/验证 9 |
| cross-wiring | 42 | 引脚映射 6、外设/寄存器 6、模块接线 5、工具链命令 5、错误码 6、API 对照 8、移植/验证 6 |
| cross-porting | 60 | 引脚映射 8、外设/寄存器 9、模块接线 6、工具链命令 7、错误码 9、API 对照 11、移植/验证 10 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-cross-api-pinout-001.md](./r05-cross-api-pinout-001.md) | 引脚映射 | cross-api | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：网络命名空间/容器网络（ESP32-S3 ↔ RP2040 · R05-001） |
| [r05-cross-api-pinout-002.md](./r05-cross-api-pinout-002.md) | 引脚映射 | cross-api | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：Wi-Fi OTA 下载与校验（ESP32-S3 ↔ RP2350 · R05-002） |
| [r05-cross-api-pinout-003.md](./r05-cross-api-pinout-003.md) | 引脚映射 | cross-api | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：BLE 抓包（Sniffer/btmon）（ESP32-S3 ↔ nRF52 · R05-003） |
| [r05-cross-api-pinout-004.md](./r05-cross-api-pinout-004.md) | 引脚映射 | cross-api | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：以太网 RMII/MII 引脚与时钟（ESP32-S3 ↔ nRF5340 · R05-004） |
| [r05-cross-api-pinout-005.md](./r05-cross-api-pinout-005.md) | 引脚映射 | cross-api | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | 跨平台 API 对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：Thread 节点角色（Leader/Router/Child）（ESP32-S3 ↔ nRF54 · R05-005） |
| [r05-cross-api-pinout-006.md](./r05-cross-api-pinout-006.md) | 引脚映射 | cross-api | LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率 | 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：LoRaWAN 扩频因子 SF/带宽/编码率（ESP32-S3 ↔ ATmega328P · R05-006） |
| [r05-cross-api-pinout-007.md](./r05-cross-api-pinout-007.md) | 引脚映射 | cross-api | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：MQTT 遗嘱消息与 Retain（ESP32-S3 ↔ ATtiny · R05-007） |
| [r05-cross-api-pinout-008.md](./r05-cross-api-pinout-008.md) | 引脚映射 | cross-api | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：双向认证 mTLS 客户端证书（ESP32-S3 ↔ 经典 8051 · R05-008） |
| [r05-cross-api-pinout-009.md](./r05-cross-api-pinout-009.md) | 引脚映射 | cross-api | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：Socket 非阻塞与超时（ESP32-S3 ↔ STC8 · R05-009） |
| [r05-cross-api-periph-001.md](./r05-cross-api-periph-001.md) | 外设/寄存器 | cross-api | TCP/UDP/IP/网络调试：路由与默认网关 | 跨平台 API 对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：路由与默认网关（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-001） |
| [r05-cross-api-periph-002.md](./r05-cross-api-periph-002.md) | 外设/寄存器 | cross-api | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：Wi-Fi WPA2/WPA3 认证（ESP32 classic ↔ ESP32-C3 · R05-002） |
| [r05-cross-api-periph-003.md](./r05-cross-api-periph-003.md) | 外设/寄存器 | cross-api | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | 跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：BLE 低功耗连接间隔（ESP32 classic ↔ STM32F4 · R05-003） |
| [r05-cross-api-periph-004.md](./r05-cross-api-periph-004.md) | 外设/寄存器 | cross-api | 以太网/LwIP：以太网吞吐与丢包测试 | 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：以太网吞吐与丢包测试（ESP32 classic ↔ STM32F1 · R05-004） |
| [r05-cross-api-periph-005.md](./r05-cross-api-periph-005.md) | 外设/寄存器 | cross-api | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：Thread 抓包（802.15.4 Sniffer）（ESP32 classic ↔ STM32G4 · R05-005） |
| [r05-cross-api-periph-006.md](./r05-cross-api-periph-006.md) | 外设/寄存器 | cross-api | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LoRa 干扰与信道扫描（ESP32 classic ↔ STM32L4/L4+ · R05-006） |
| [r05-cross-api-periph-007.md](./r05-cross-api-periph-007.md) | 外设/寄存器 | cross-api | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：MQTT 吞吐与内存预算（ESP32 classic ↔ RP2040 · R05-007） |
| [r05-cross-api-periph-008.md](./r05-cross-api-periph-008.md) | 外设/寄存器 | cross-api | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：TLS 1.2/1.3 握手与证书链（ESP32 classic ↔ RP2350 · R05-008） |
| [r05-cross-api-periph-009.md](./r05-cross-api-periph-009.md) | 外设/寄存器 | cross-api | TCP/UDP/IP/网络调试：UDP 广播与单播 | 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：UDP 广播与单播（ESP32 classic ↔ nRF52 · R05-009） |
| [r05-cross-api-periph-010.md](./r05-cross-api-periph-010.md) | 外设/寄存器 | cross-api | Wi-Fi/802.11：Wi-Fi 信道与 20/40 MHz 带宽 | 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：Wi-Fi 信道与 20/40 MHz 带宽（ESP32 classic ↔ nRF5340 · R05-010） |
| [r05-cross-api-wiring-001.md](./r05-cross-api-wiring-001.md) | 模块接线 | cross-api | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | 跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：MQTT 抓包（Wireshark/tshark）（ESP32 classic ↔ 经典 8051 · R05-001） |
| [r05-cross-api-wiring-002.md](./r05-cross-api-wiring-002.md) | 模块接线 | cross-api | TLS/DTLS/安全连接：安全启动与密钥存储 | 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：安全启动与密钥存储（ESP32 classic ↔ STC8 · R05-002） |
| [r05-cross-api-wiring-003.md](./r05-cross-api-wiring-003.md) | 模块接线 | cross-api | TCP/UDP/IP/网络调试：TCP 服务器与客户端 | 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：TCP 服务器与客户端（ESP32 classic ↔ MSP430G2 LaunchPad · R05-003） |
| [r05-cross-api-wiring-004.md](./r05-cross-api-wiring-004.md) | 模块接线 | cross-api | Wi-Fi/802.11：Wi-Fi AP 热点与 NAT | 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：Wi-Fi AP 热点与 NAT（ESP32 classic ↔ MSP430F5529 · R05-004） |
| [r05-cross-api-wiring-005.md](./r05-cross-api-wiring-005.md) | 模块接线 | cross-api | BLE/蓝牙低功耗：BLE GATT 服务与特征值 | 跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：BLE GATT 服务与特征值（ESP32 classic ↔ 树莓派 3/4/5/Zero · R05-005） |
| [r05-cross-api-wiring-006.md](./r05-cross-api-wiring-006.md) | 模块接线 | cross-api | 以太网/LwIP：LwIP netif 初始化 | 跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：LwIP netif 初始化（ESP32 classic ↔ RK3568/RK3566/RK3588 · R05-006） |
| [r05-cross-api-wiring-007.md](./r05-cross-api-wiring-007.md) | 模块接线 | cross-api | Thread/Zigbee/802.15.4：Thread UDP/CoAP 通信 | 跨平台 API 对照｜ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：Thread UDP/CoAP 通信（ESP32 classic ↔ 全志 H3/H6/A64/D1 · R05-007） |
| [r05-cross-api-wiring-008.md](./r05-cross-api-wiring-008.md) | 模块接线 | cross-api | LoRaWAN/Sub-GHz：LoRaWAN 接收窗口 RX1/RX2 | 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：LoRaWAN 接收窗口 RX1/RX2（ESP32-C3 ↔ STM32F4 · R05-008） |
| [r05-cross-api-toolchain-001.md](./r05-cross-api-toolchain-001.md) | 工具链命令 | cross-api | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：MQTT over TLS 与 8883（ESP32-C3 ↔ nRF52 · R05-001） |
| [r05-cross-api-toolchain-002.md](./r05-cross-api-toolchain-002.md) | 工具链命令 | cross-api | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：PSA Crypto/硬件加密加速（按型号）（ESP32-C3 ↔ nRF5340 · R05-002） |
| [r05-cross-api-toolchain-003.md](./r05-cross-api-toolchain-003.md) | 工具链命令 | cross-api | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | 跨平台 API 对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：网络抓包 tcpdump/Wireshark（ESP32-C3 ↔ nRF54 · R05-003） |
| [r05-cross-api-toolchain-004.md](./r05-cross-api-toolchain-004.md) | 工具链命令 | cross-api | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：Wi-Fi 2.4 GHz 频段选择（ESP32-C3 ↔ ATmega328P · R05-004） |
| [r05-cross-api-toolchain-005.md](./r05-cross-api-toolchain-005.md) | 工具链命令 | cross-api | BLE/蓝牙低功耗：BLE OTA/DFU | 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：BLE OTA/DFU（ESP32-C3 ↔ ATtiny · R05-005） |
| [r05-cross-api-toolchain-006.md](./r05-cross-api-toolchain-006.md) | 工具链命令 | cross-api | 以太网/LwIP：以太网变压器与 RJ45 接线 | 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：以太网变压器与 RJ45 接线（ESP32-C3 ↔ 经典 8051 · R05-006） |
| [r05-cross-api-toolchain-007.md](./r05-cross-api-toolchain-007.md) | 工具链命令 | cross-api | Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存 | 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：Thread 与 Wi-Fi 共存（ESP32-C3 ↔ STC8 · R05-007） |
| [r05-cross-api-toolchain-008.md](./r05-cross-api-toolchain-008.md) | 工具链命令 | cross-api | LoRaWAN/Sub-GHz：LoRa 低功耗测量与电池寿命 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：LoRa 低功耗测量与电池寿命（ESP32-C3 ↔ MSP430G2 LaunchPad · R05-008） |
| [r05-cross-api-toolchain-009.md](./r05-cross-api-toolchain-009.md) | 工具链命令 | cross-api | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：MQTT 抓包（Wireshark/tshark）（ESP32-C3 ↔ MSP430F5529 · R05-009） |
| [r05-cross-api-error-001.md](./r05-cross-api-error-001.md) | 错误码 | cross-api | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | 跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：Thread 边界路由器防火墙/前缀（STM32F4 ↔ STM32G4 · R05-001） |
| [r05-cross-api-error-002.md](./r05-cross-api-error-002.md) | 错误码 | cross-api | LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP | 跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：LoRaWAN 入网 OTAA/ABP（STM32F4 ↔ STM32L4/L4+ · R05-002） |
| [r05-cross-api-error-003.md](./r05-cross-api-error-003.md) | 错误码 | cross-api | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：MQTT PUBLISH QoS0/1/2（STM32F4 ↔ RP2040 · R05-003） |
| [r05-cross-api-error-004.md](./r05-cross-api-error-004.md) | 错误码 | cross-api | TLS/DTLS/安全连接：CA 证书与时间校验 | 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：CA 证书与时间校验（STM32F4 ↔ RP2350 · R05-004） |
| [r05-cross-api-error-005.md](./r05-cross-api-error-005.md) | 错误码 | cross-api | TCP/UDP/IP/网络调试：DNS 解析与缓存 | 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：DNS 解析与缓存（STM32F4 ↔ nRF52 · R05-005） |
| [r05-cross-api-error-006.md](./r05-cross-api-error-006.md) | 错误码 | cross-api | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：Wi-Fi 配网（SoftAP/BLE/按键）（STM32F4 ↔ nRF5340 · R05-006） |
| [r05-cross-api-error-007.md](./r05-cross-api-error-007.md) | 错误码 | cross-api | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | 跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：BLE 安全连接 LE Secure Connections（STM32F4 ↔ nRF54 · R05-007） |
| [r05-cross-api-error-008.md](./r05-cross-api-error-008.md) | 错误码 | cross-api | 以太网/LwIP：LwIP UDP 与广播 | 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：LwIP UDP 与广播（STM32F4 ↔ ATmega328P · R05-008） |
| [r05-cross-api-error-009.md](./r05-cross-api-error-009.md) | 错误码 | cross-api | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：Zigbee 协调器与路由（STM32F4 ↔ ATtiny · R05-009） |
| [r05-cross-api-error-010.md](./r05-cross-api-error-010.md) | 错误码 | cross-api | LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位 | 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：SX1262 SPI 接线与复位（STM32F4 ↔ 经典 8051 · R05-010） |
| [r05-cross-api-api-001.md](./r05-cross-api-api-001.md) | API 对照 | cross-api | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | 跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：MQTT 抓包（Wireshark/tshark）（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-001） |
| [r05-cross-api-api-002.md](./r05-cross-api-api-002.md) | API 对照 | cross-api | TLS/DTLS/安全连接：安全启动与密钥存储 | 跨平台 API 对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：安全启动与密钥存储（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-002） |
| [r05-cross-api-api-003.md](./r05-cross-api-api-003.md) | API 对照 | cross-api | TCP/UDP/IP/网络调试：TCP 服务器与客户端 | 跨平台 API 对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：TCP 服务器与客户端（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-003） |
| [r05-cross-api-api-004.md](./r05-cross-api-api-004.md) | API 对照 | cross-api | Wi-Fi/802.11：Wi-Fi AP 热点与 NAT | 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：Wi-Fi AP 热点与 NAT（STM32F1 ↔ STM32G4 · R05-004） |
| [r05-cross-api-api-005.md](./r05-cross-api-api-005.md) | API 对照 | cross-api | BLE/蓝牙低功耗：BLE GATT 服务与特征值 | 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：BLE GATT 服务与特征值（STM32F1 ↔ STM32L4/L4+ · R05-005） |
| [r05-cross-api-api-006.md](./r05-cross-api-api-006.md) | API 对照 | cross-api | 以太网/LwIP：LwIP netif 初始化 | 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：LwIP netif 初始化（STM32F1 ↔ RP2040 · R05-006） |
| [r05-cross-api-api-007.md](./r05-cross-api-api-007.md) | API 对照 | cross-api | Thread/Zigbee/802.15.4：Thread UDP/CoAP 通信 | 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：Thread UDP/CoAP 通信（STM32F1 ↔ RP2350 · R05-007） |
| [r05-cross-api-api-008.md](./r05-cross-api-api-008.md) | API 对照 | cross-api | LoRaWAN/Sub-GHz：LoRaWAN 接收窗口 RX1/RX2 | 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：LoRaWAN 接收窗口 RX1/RX2（STM32F1 ↔ nRF52 · R05-008） |
| [r05-cross-api-api-009.md](./r05-cross-api-api-009.md) | API 对照 | cross-api | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | 跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：MQTT over TLS 与 8883（STM32F1 ↔ nRF5340 · R05-009） |
| [r05-cross-api-api-010.md](./r05-cross-api-api-010.md) | API 对照 | cross-api | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | 跨平台 API 对照｜STM32F1 ↔ nRF54 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32F1 ↔ nRF54 · R05-010） |
| [r05-cross-api-api-011.md](./r05-cross-api-api-011.md) | API 对照 | cross-api | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：网络抓包 tcpdump/Wireshark（STM32F1 ↔ ATmega328P · R05-011） |
| [r05-cross-api-api-012.md](./r05-cross-api-api-012.md) | API 对照 | cross-api | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：Wi-Fi 2.4 GHz 频段选择（STM32F1 ↔ ATtiny · R05-012） |
| [r05-cross-api-api-013.md](./r05-cross-api-api-013.md) | API 对照 | cross-api | BLE/蓝牙低功耗：BLE OTA/DFU | 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：BLE OTA/DFU（STM32F1 ↔ 经典 8051 · R05-013） |
| [r05-cross-api-porting-001.md](./r05-cross-api-porting-001.md) | 移植/验证 | cross-api | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（R05-001） |
| [r05-cross-api-porting-002.md](./r05-cross-api-porting-002.md) | 移植/验证 | cross-api | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（R05-002） |
| [r05-cross-api-porting-003.md](./r05-cross-api-porting-003.md) | 移植/验证 | cross-api | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | 跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外接 AT 网关：MQTT 遗嘱消息与 Retain（R05-003） |
| [r05-cross-api-porting-004.md](./r05-cross-api-porting-004.md) | 移植/验证 | cross-api | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | 跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——双向认证 mTLS 客户端证书（R05-004） |
| [r05-cross-api-porting-005.md](./r05-cross-api-porting-005.md) | 移植/验证 | cross-api | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | 跨平台 API 对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——Socket 非阻塞与超时（R05-005） |
| [r05-cross-api-porting-006.md](./r05-cross-api-porting-006.md) | 移植/验证 | cross-api | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | 跨平台 API 对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——Wi-Fi 漫游与 RSSI 门限（R05-006） |
| [r05-cross-api-porting-007.md](./r05-cross-api-porting-007.md) | 移植/验证 | cross-api | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（R05-007） |
| [r05-cross-api-porting-008.md](./r05-cross-api-porting-008.md) | 移植/验证 | cross-api | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（R05-008） |
| [r05-cross-api-porting-009.md](./r05-cross-api-porting-009.md) | 移植/验证 | cross-api | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（R05-009） |
| [r05-cross-api-porting-010.md](./r05-cross-api-porting-010.md) | 移植/验证 | cross-api | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（R05-010） |
| [r05-cross-api-porting-011.md](./r05-cross-api-porting-011.md) | 移植/验证 | cross-api | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——AT 模组 MQTT 指令（R05-011） |
| [r05-cross-error-pinout-001.md](./r05-cross-error-pinout-001.md) | 引脚映射 | cross-error | 以太网/LwIP：PoE 供电与隔离 | 跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PoE 供电与隔离（ESP32-S3 ↔ STM32L4/L4+ · R05-001） |
| [r05-cross-error-pinout-002.md](./r05-cross-error-pinout-002.md) | 引脚映射 | cross-error | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：Matter over Thread 配网（ESP32-S3 ↔ RP2040 · R05-002） |
| [r05-cross-error-pinout-003.md](./r05-cross-error-pinout-003.md) | 引脚映射 | cross-error | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 跨平台错误码对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：LoRaWAN 网关/ChirpStack 联调（ESP32-S3 ↔ RP2350 · R05-003） |
| [r05-cross-error-pinout-004.md](./r05-cross-error-pinout-004.md) | 引脚映射 | cross-error | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：MQTT 主题设计与 QoS 选择（ESP32-S3 ↔ nRF52 · R05-004） |
| [r05-cross-error-pinout-005.md](./r05-cross-error-pinout-005.md) | 引脚映射 | cross-error | TLS/DTLS/安全连接：随机数熵源与 RNG | 跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：随机数熵源与 RNG（ESP32-S3 ↔ nRF5340 · R05-005） |
| [r05-cross-error-pinout-006.md](./r05-cross-error-pinout-006.md) | 引脚映射 | cross-error | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | 跨平台错误码对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：弱网/丢包/延迟模拟 tc netem（ESP32-S3 ↔ nRF54 · R05-006） |
| [r05-cross-error-pinout-007.md](./r05-cross-error-pinout-007.md) | 引脚映射 | cross-error | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：Wi-Fi STA 关联与 DHCP（ESP32-S3 ↔ ATmega328P · R05-007） |
| [r05-cross-error-periph-001.md](./r05-cross-error-periph-001.md) | 外设/寄存器 | cross-error | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | 跨平台错误码对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：双向认证 mTLS 客户端证书（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-001） |
| [r05-cross-error-periph-002.md](./r05-cross-error-periph-002.md) | 外设/寄存器 | cross-error | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：Socket 非阻塞与超时（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-002） |
| [r05-cross-error-periph-003.md](./r05-cross-error-periph-003.md) | 外设/寄存器 | cross-error | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：Wi-Fi 漫游与 RSSI 门限（ESP32 classic ↔ ESP32-C3 · R05-003） |
| [r05-cross-error-periph-004.md](./r05-cross-error-periph-004.md) | 外设/寄存器 | cross-error | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | 跨平台错误码对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：BLE 广播数据格式（AD Structure）（ESP32 classic ↔ STM32F4 · R05-004） |
| [r05-cross-error-periph-005.md](./r05-cross-error-periph-005.md) | 外设/寄存器 | cross-error | 以太网/LwIP：SPI 以太网 W5500 接线 | 跨平台错误码对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：SPI 以太网 W5500 接线（ESP32 classic ↔ STM32F1 · R05-005） |
| [r05-cross-error-periph-006.md](./r05-cross-error-periph-006.md) | 外设/寄存器 | cross-error | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | 跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：802.15.4 信道与发射功率（ESP32 classic ↔ STM32G4 · R05-006） |
| [r05-cross-error-periph-007.md](./r05-cross-error-periph-007.md) | 外设/寄存器 | cross-error | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | 跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LoRa 点对点/中继（ESP32 classic ↔ STM32L4/L4+ · R05-007） |
| [r05-cross-error-periph-008.md](./r05-cross-error-periph-008.md) | 外设/寄存器 | cross-error | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：AT 模组 MQTT 指令（ESP32 classic ↔ RP2040 · R05-008） |
| [r05-cross-error-wiring-001.md](./r05-cross-error-wiring-001.md) | 模块接线 | cross-error | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：MQTT CONNECT 与 Clean Session（ESP32 classic ↔ ATtiny · R05-001） |
| [r05-cross-error-wiring-002.md](./r05-cross-error-wiring-002.md) | 模块接线 | cross-error | TLS/DTLS/安全连接：mbedTLS 客户端配置 | 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：mbedTLS 客户端配置（ESP32 classic ↔ 经典 8051 · R05-002） |
| [r05-cross-error-wiring-003.md](./r05-cross-error-wiring-003.md) | 模块接线 | cross-error | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：DHCP 客户端与租约（ESP32 classic ↔ STC8 · R05-003） |
| [r05-cross-error-wiring-004.md](./r05-cross-error-wiring-004.md) | 模块接线 | cross-error | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：Wi-Fi 发射功率与射频校准（ESP32 classic ↔ MSP430G2 LaunchPad · R05-004） |
| [r05-cross-error-wiring-005.md](./r05-cross-error-wiring-005.md) | 模块接线 | cross-error | BLE/蓝牙低功耗：BLE 配对与绑定 | 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：BLE 配对与绑定（ESP32 classic ↔ MSP430F5529 · R05-005） |
| [r05-cross-error-wiring-006.md](./r05-cross-error-wiring-006.md) | 模块接线 | cross-error | 以太网/LwIP：LwIP TCP 服务器/客户端 | 跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：LwIP TCP 服务器/客户端（ESP32 classic ↔ 树莓派 3/4/5/Zero · R05-006） |
| [r05-cross-error-toolchain-001.md](./r05-cross-error-toolchain-001.md) | 工具链命令 | cross-error | 以太网/LwIP：LwIP DHCP 客户端 | 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：LwIP DHCP 客户端（ESP32-C3 ↔ RP2350 · R05-001） |
| [r05-cross-error-toolchain-002.md](./r05-cross-error-toolchain-002.md) | 工具链命令 | cross-error | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：Thread IPv6 地址与 SRP（ESP32-C3 ↔ nRF52 · R05-002） |
| [r05-cross-error-toolchain-003.md](./r05-cross-error-toolchain-003.md) | 工具链命令 | cross-error | LoRaWAN/Sub-GHz：LoRaWAN 确认帧 ACK 与重传 | 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：LoRaWAN 确认帧 ACK 与重传（ESP32-C3 ↔ nRF5340 · R05-003） |
| [r05-cross-error-toolchain-004.md](./r05-cross-error-toolchain-004.md) | 工具链命令 | cross-error | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | 跨平台错误码对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：MQTT 客户端 ID 冲突（ESP32-C3 ↔ nRF54 · R05-004） |
| [r05-cross-error-toolchain-005.md](./r05-cross-error-toolchain-005.md) | 工具链命令 | cross-error | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | 跨平台错误码对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：AT 模组 SSL 配置（AT+CIPSSL）（ESP32-C3 ↔ ATmega328P · R05-005） |
| [r05-cross-error-toolchain-006.md](./r05-cross-error-toolchain-006.md) | 工具链命令 | cross-error | TCP/UDP/IP/网络调试：路由与默认网关 | 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：路由与默认网关（ESP32-C3 ↔ ATtiny · R05-006） |
| [r05-cross-error-toolchain-007.md](./r05-cross-error-toolchain-007.md) | 工具链命令 | cross-error | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | 跨平台错误码对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：Wi-Fi WPA2/WPA3 认证（ESP32-C3 ↔ 经典 8051 · R05-007） |
| [r05-cross-error-error-001.md](./r05-cross-error-error-001.md) | 错误码 | cross-error | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | 跨平台错误码对照｜STM32F4 ↔ STM32F1 错误码速查表：Wi-Fi WPA2/WPA3 认证（STM32F4 ↔ STM32F1 · R05-001） |
| [r05-cross-error-error-002.md](./r05-cross-error-error-002.md) | 错误码 | cross-error | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | 跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：BLE 低功耗连接间隔（STM32F4 ↔ STM32G4 · R05-002） |
| [r05-cross-error-error-003.md](./r05-cross-error-error-003.md) | 错误码 | cross-error | 以太网/LwIP：以太网吞吐与丢包测试 | 跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：以太网吞吐与丢包测试（STM32F4 ↔ STM32L4/L4+ · R05-003） |
| [r05-cross-error-error-004.md](./r05-cross-error-error-004.md) | 错误码 | cross-error | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | 跨平台错误码对照｜STM32F4 ↔ RP2040 错误码速查表：Thread 抓包（802.15.4 Sniffer）（STM32F4 ↔ RP2040 · R05-004） |
| [r05-cross-error-error-005.md](./r05-cross-error-error-005.md) | 错误码 | cross-error | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：LoRa 干扰与信道扫描（STM32F4 ↔ RP2350 · R05-005） |
| [r05-cross-error-error-006.md](./r05-cross-error-error-006.md) | 错误码 | cross-error | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：MQTT 吞吐与内存预算（STM32F4 ↔ nRF52 · R05-006） |
| [r05-cross-error-error-007.md](./r05-cross-error-error-007.md) | 错误码 | cross-error | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：TLS 1.2/1.3 握手与证书链（STM32F4 ↔ nRF5340 · R05-007） |
| [r05-cross-error-error-008.md](./r05-cross-error-error-008.md) | 错误码 | cross-error | TCP/UDP/IP/网络调试：UDP 广播与单播 | 跨平台错误码对照｜STM32F4 ↔ nRF54 错误码速查表：UDP 广播与单播（STM32F4 ↔ nRF54 · R05-008） |
| [r05-cross-error-error-009.md](./r05-cross-error-error-009.md) | 错误码 | cross-error | Wi-Fi/802.11：Wi-Fi 信道与 20/40 MHz 带宽 | 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：Wi-Fi 信道与 20/40 MHz 带宽（STM32F4 ↔ ATmega328P · R05-009） |
| [r05-cross-error-api-001.md](./r05-cross-error-api-001.md) | API 对照 | cross-error | LoRaWAN/Sub-GHz：LoRaWAN 接收窗口 RX1/RX2 | 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：LoRaWAN 接收窗口 RX1/RX2（STM32F4 ↔ MSP430F5529 · R05-001） |
| [r05-cross-error-api-002.md](./r05-cross-error-api-002.md) | API 对照 | cross-error | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | 跨平台错误码对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：MQTT over TLS 与 8883（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-002） |
| [r05-cross-error-api-003.md](./r05-cross-error-api-003.md) | API 对照 | cross-error | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | 跨平台错误码对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-003） |
| [r05-cross-error-api-004.md](./r05-cross-error-api-004.md) | API 对照 | cross-error | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | 跨平台错误码对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：网络抓包 tcpdump/Wireshark（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-004） |
| [r05-cross-error-api-005.md](./r05-cross-error-api-005.md) | API 对照 | cross-error | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：Wi-Fi 2.4 GHz 频段选择（STM32F1 ↔ STM32G4 · R05-005） |
| [r05-cross-error-api-006.md](./r05-cross-error-api-006.md) | API 对照 | cross-error | BLE/蓝牙低功耗：BLE OTA/DFU | 跨平台错误码对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：BLE OTA/DFU（STM32F1 ↔ STM32L4/L4+ · R05-006） |
| [r05-cross-error-api-007.md](./r05-cross-error-api-007.md) | API 对照 | cross-error | 以太网/LwIP：以太网变压器与 RJ45 接线 | 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：以太网变压器与 RJ45 接线（STM32F1 ↔ RP2040 · R05-007） |
| [r05-cross-error-api-008.md](./r05-cross-error-api-008.md) | API 对照 | cross-error | Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存 | 跨平台错误码对照｜STM32F1 ↔ RP2350 API 对照速查表：Thread 与 Wi-Fi 共存（STM32F1 ↔ RP2350 · R05-008） |
| [r05-cross-error-api-009.md](./r05-cross-error-api-009.md) | API 对照 | cross-error | LoRaWAN/Sub-GHz：LoRa 低功耗测量与电池寿命 | 跨平台错误码对照｜STM32F1 ↔ nRF52 API 对照速查表：LoRa 低功耗测量与电池寿命（STM32F1 ↔ nRF52 · R05-009） |
| [r05-cross-error-api-010.md](./r05-cross-error-api-010.md) | API 对照 | cross-error | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | 跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：MQTT 抓包（Wireshark/tshark）（STM32F1 ↔ nRF5340 · R05-010） |
| [r05-cross-error-porting-001.md](./r05-cross-error-porting-001.md) | 移植/验证 | cross-error | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——AT 模组 MQTT 指令（R05-001） |
| [r05-cross-error-porting-002.md](./r05-cross-error-porting-002.md) | 移植/验证 | cross-error | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 AT 网关 TLS 抓包与日志（R05-002） |
| [r05-cross-error-porting-003.md](./r05-cross-error-porting-003.md) | 移植/验证 | cross-error | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接 AT 网关：网络命名空间/容器网络（R05-003） |
| [r05-cross-error-porting-004.md](./r05-cross-error-porting-004.md) | 移植/验证 | cross-error | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（R05-004） |
| [r05-cross-error-porting-005.md](./r05-cross-error-porting-005.md) | 移植/验证 | cross-error | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | 跨平台错误码对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——BLE 抓包（Sniffer/btmon）（R05-005） |
| [r05-cross-error-porting-006.md](./r05-cross-error-porting-006.md) | 移植/验证 | cross-error | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | 跨平台错误码对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——以太网 RMII/MII 引脚与时钟（R05-006） |
| [r05-cross-error-porting-007.md](./r05-cross-error-porting-007.md) | 移植/验证 | cross-error | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | 跨平台错误码对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——Thread 节点角色（Leader/Router/Child）（R05-007） |
| [r05-cross-error-porting-008.md](./r05-cross-error-porting-008.md) | 移植/验证 | cross-error | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（R05-008） |
| [r05-cross-error-porting-009.md](./r05-cross-error-porting-009.md) | 移植/验证 | cross-error | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——MQTT 遗嘱消息与 Retain（R05-009） |
| [r05-cross-peripheral-pinout-001.md](./r05-cross-peripheral-pinout-001.md) | 引脚映射 | cross-peripheral | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | 跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：BLE 安全连接 LE Secure Connections（ESP32-S3 ↔ ESP32-C3 · R05-001） |
| [r05-cross-peripheral-pinout-002.md](./r05-cross-peripheral-pinout-002.md) | 引脚映射 | cross-peripheral | 以太网/LwIP：LwIP UDP 与广播 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：LwIP UDP 与广播（ESP32-S3 ↔ STM32F4 · R05-002） |
| [r05-cross-peripheral-pinout-003.md](./r05-cross-peripheral-pinout-003.md) | 引脚映射 | cross-peripheral | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：Zigbee 协调器与路由（ESP32-S3 ↔ STM32F1 · R05-003） |
| [r05-cross-peripheral-pinout-004.md](./r05-cross-peripheral-pinout-004.md) | 引脚映射 | cross-peripheral | LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：SX1262 SPI 接线与复位（ESP32-S3 ↔ STM32G4 · R05-004） |
| [r05-cross-peripheral-pinout-005.md](./r05-cross-peripheral-pinout-005.md) | 引脚映射 | cross-peripheral | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CoAP 请求/响应与 Observe（ESP32-S3 ↔ STM32L4/L4+ · R05-005） |
| [r05-cross-peripheral-pinout-006.md](./r05-cross-peripheral-pinout-006.md) | 引脚映射 | cross-peripheral | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：MQTT over TLS 端口 8883（ESP32-S3 ↔ RP2040 · R05-006） |
| [r05-cross-peripheral-pinout-007.md](./r05-cross-peripheral-pinout-007.md) | 引脚映射 | cross-peripheral | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：防火墙 nftables/iptables（ESP32-S3 ↔ RP2350 · R05-007） |
| [r05-cross-peripheral-periph-001.md](./r05-cross-peripheral-periph-001.md) | 外设/寄存器 | cross-peripheral | BLE/蓝牙低功耗：BLE 多连接与连接调度 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STC8 外设/寄存器速查表：BLE 多连接与连接调度（ESP32-S3 ↔ STC8 · R05-001） |
| [r05-cross-peripheral-periph-002.md](./r05-cross-peripheral-periph-002.md) | 外设/寄存器 | cross-peripheral | 以太网/LwIP：MAC 地址与协议栈配置 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：MAC 地址与协议栈配置（ESP32-S3 ↔ MSP430G2 LaunchPad · R05-002） |
| [r05-cross-peripheral-periph-003.md](./r05-cross-peripheral-periph-003.md) | 外设/寄存器 | cross-peripheral | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：Thread 边界路由器防火墙/前缀（ESP32-S3 ↔ MSP430F5529 · R05-003） |
| [r05-cross-peripheral-periph-004.md](./r05-cross-peripheral-periph-004.md) | 外设/寄存器 | cross-peripheral | LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：LoRaWAN 入网 OTAA/ABP（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R05-004） |
| [r05-cross-peripheral-periph-005.md](./r05-cross-peripheral-periph-005.md) | 外设/寄存器 | cross-peripheral | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：MQTT PUBLISH QoS0/1/2（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-005） |
| [r05-cross-peripheral-periph-006.md](./r05-cross-peripheral-periph-006.md) | 外设/寄存器 | cross-peripheral | TLS/DTLS/安全连接：CA 证书与时间校验 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：CA 证书与时间校验（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-006） |
| [r05-cross-peripheral-periph-007.md](./r05-cross-peripheral-periph-007.md) | 外设/寄存器 | cross-peripheral | TCP/UDP/IP/网络调试：DNS 解析与缓存 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：DNS 解析与缓存（ESP32 classic ↔ ESP32-C3 · R05-007） |
| [r05-cross-peripheral-periph-008.md](./r05-cross-peripheral-periph-008.md) | 外设/寄存器 | cross-peripheral | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：Wi-Fi 配网（SoftAP/BLE/按键）（ESP32 classic ↔ STM32F4 · R05-008） |
| [r05-cross-peripheral-wiring-001.md](./r05-cross-peripheral-wiring-001.md) | 模块接线 | cross-peripheral | LoRaWAN/Sub-GHz：SX1262 寄存器/命令与错误 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：SX1262 寄存器/命令与错误（ESP32 classic ↔ nRF52 · R05-001） |
| [r05-cross-peripheral-wiring-002.md](./r05-cross-peripheral-wiring-002.md) | 模块接线 | cross-peripheral | MQTT/HTTP/应用协议：WebSocket 与即时消息 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：WebSocket 与即时消息（ESP32 classic ↔ nRF5340 · R05-002） |
| [r05-cross-peripheral-wiring-003.md](./r05-cross-peripheral-wiring-003.md) | 模块接线 | cross-peripheral | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54 模块接线速查表：HTTPS OTA 签名与防回滚（ESP32 classic ↔ nRF54 · R05-003） |
| [r05-cross-peripheral-wiring-004.md](./r05-cross-peripheral-wiring-004.md) | 模块接线 | cross-peripheral | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：iperf3 吞吐与丢包（ESP32 classic ↔ ATmega328P · R05-004） |
| [r05-cross-peripheral-wiring-005.md](./r05-cross-peripheral-wiring-005.md) | 模块接线 | cross-peripheral | Wi-Fi/802.11：Wi-Fi 共存（BLE/802.15.4） | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：Wi-Fi 共存（BLE/802.15.4）（ESP32 classic ↔ ATtiny · R05-005） |
| [r05-cross-peripheral-wiring-006.md](./r05-cross-peripheral-wiring-006.md) | 模块接线 | cross-peripheral | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | 跨平台外设/寄存器对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：BLE Mesh/Thread 共存（ESP32 classic ↔ 经典 8051 · R05-006） |
| [r05-cross-peripheral-toolchain-001.md](./r05-cross-peripheral-toolchain-001.md) | 工具链命令 | cross-peripheral | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：Wi-Fi 吞吐测试与 iperf（ESP32-C3 ↔ STM32F1 · R05-001） |
| [r05-cross-peripheral-toolchain-002.md](./r05-cross-peripheral-toolchain-002.md) | 工具链命令 | cross-peripheral | BLE/蓝牙低功耗：BLE 天线匹配与净空 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：BLE 天线匹配与净空（ESP32-C3 ↔ STM32G4 · R05-002） |
| [r05-cross-peripheral-toolchain-003.md](./r05-cross-peripheral-toolchain-003.md) | 工具链命令 | cross-peripheral | 以太网/LwIP：以太网低功耗/唤醒（按型号） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：以太网低功耗/唤醒（按型号）（ESP32-C3 ↔ STM32L4/L4+ · R05-003） |
| [r05-cross-peripheral-toolchain-004.md](./r05-cross-peripheral-toolchain-004.md) | 工具链命令 | cross-peripheral | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：Thread 安全与密钥轮换（ESP32-C3 ↔ RP2040 · R05-004） |
| [r05-cross-peripheral-toolchain-005.md](./r05-cross-peripheral-toolchain-005.md) | 工具链命令 | cross-peripheral | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：LoRaWAN 固件 OTA（按支持）（ESP32-C3 ↔ RP2350 · R05-005） |
| [r05-cross-peripheral-toolchain-006.md](./r05-cross-peripheral-toolchain-006.md) | 工具链命令 | cross-peripheral | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：MQTT CONNECT 与 Clean Session（ESP32-C3 ↔ nRF52 · R05-006） |
| [r05-cross-peripheral-toolchain-007.md](./r05-cross-peripheral-toolchain-007.md) | 工具链命令 | cross-peripheral | TLS/DTLS/安全连接：mbedTLS 客户端配置 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：mbedTLS 客户端配置（ESP32-C3 ↔ nRF5340 · R05-007） |
| [r05-cross-peripheral-error-001.md](./r05-cross-peripheral-error-001.md) | 错误码 | cross-peripheral | 以太网/LwIP：PHY 复位与地址（MDIO） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：PHY 复位与地址（MDIO）（ESP32-C3 ↔ MSP430F5529 · R05-001） |
| [r05-cross-peripheral-error-002.md](./r05-cross-peripheral-error-002.md) | 错误码 | cross-peripheral | Thread/Zigbee/802.15.4：Thread 网络参数（PAN ID/Channel/Master Key） | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：Thread 网络参数（PAN ID/Channel/Master Key）（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R05-002） |
| [r05-cross-peripheral-error-003.md](./r05-cross-peripheral-error-003.md) | 错误码 | cross-peripheral | LoRaWAN/Sub-GHz：LoRaWAN 发送占空比与空中时间 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：LoRaWAN 发送占空比与空中时间（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R05-003） |
| [r05-cross-peripheral-error-004.md](./r05-cross-peripheral-error-004.md) | 错误码 | cross-peripheral | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：MQTT Keep Alive 与 PINGREQ（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-004） |
| [r05-cross-peripheral-error-005.md](./r05-cross-peripheral-error-005.md) | 错误码 | cross-peripheral | TLS/DTLS/安全连接：TLS 会话恢复与内存 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：TLS 会话恢复与内存（STM32F4 ↔ STM32F1 · R05-005） |
| [r05-cross-peripheral-error-006.md](./r05-cross-peripheral-error-006.md) | 错误码 | cross-peripheral | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：TCP Keepalive 与重连（STM32F4 ↔ STM32G4 · R05-006） |
| [r05-cross-peripheral-error-007.md](./r05-cross-peripheral-error-007.md) | 错误码 | cross-peripheral | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：Wi-Fi 低功耗 Modem-sleep/TWT（STM32F4 ↔ STM32L4/L4+ · R05-007） |
| [r05-cross-peripheral-error-008.md](./r05-cross-peripheral-error-008.md) | 错误码 | cross-peripheral | BLE/蓝牙低功耗：BLE Beacon/iBeacon | 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：BLE Beacon/iBeacon（STM32F4 ↔ RP2040 · R05-008） |
| [r05-cross-peripheral-api-001.md](./r05-cross-peripheral-api-001.md) | API 对照 | cross-peripheral | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：以太网 RMII/MII 引脚与时钟（STM32F4 ↔ ATtiny · R05-001） |
| [r05-cross-peripheral-api-002.md](./r05-cross-peripheral-api-002.md) | API 对照 | cross-peripheral | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：Thread 节点角色（Leader/Router/Child）（STM32F4 ↔ 经典 8051 · R05-002） |
| [r05-cross-peripheral-api-003.md](./r05-cross-peripheral-api-003.md) | API 对照 | cross-peripheral | LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率 | 跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：LoRaWAN 扩频因子 SF/带宽/编码率（STM32F4 ↔ STC8 · R05-003） |
| [r05-cross-peripheral-api-004.md](./r05-cross-peripheral-api-004.md) | API 对照 | cross-peripheral | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：MQTT 遗嘱消息与 Retain（STM32F4 ↔ MSP430G2 LaunchPad · R05-004） |
| [r05-cross-peripheral-api-005.md](./r05-cross-peripheral-api-005.md) | API 对照 | cross-peripheral | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：双向认证 mTLS 客户端证书（STM32F4 ↔ MSP430F5529 · R05-005） |
| [r05-cross-peripheral-api-006.md](./r05-cross-peripheral-api-006.md) | API 对照 | cross-peripheral | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：Socket 非阻塞与超时（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-006） |
| [r05-cross-peripheral-api-007.md](./r05-cross-peripheral-api-007.md) | API 对照 | cross-peripheral | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：Wi-Fi 漫游与 RSSI 门限（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-007） |
| [r05-cross-peripheral-api-008.md](./r05-cross-peripheral-api-008.md) | API 对照 | cross-peripheral | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：BLE 广播数据格式（AD Structure）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-008） |
| [r05-cross-peripheral-api-009.md](./r05-cross-peripheral-api-009.md) | API 对照 | cross-peripheral | 以太网/LwIP：SPI 以太网 W5500 接线 | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32G4 API 对照速查表：SPI 以太网 W5500 接线（STM32F1 ↔ STM32G4 · R05-009） |
| [r05-cross-peripheral-api-010.md](./r05-cross-peripheral-api-010.md) | API 对照 | cross-peripheral | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：802.15.4 信道与发射功率（STM32F1 ↔ STM32L4/L4+ · R05-010） |
| [r05-cross-peripheral-porting-001.md](./r05-cross-peripheral-porting-001.md) | 移植/验证 | cross-peripheral | TCP/UDP/IP/网络调试：路由与默认网关 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——路由与默认网关（R05-001） |
| [r05-cross-peripheral-porting-002.md](./r05-cross-peripheral-porting-002.md) | 移植/验证 | cross-peripheral | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（R05-002） |
| [r05-cross-peripheral-porting-003.md](./r05-cross-peripheral-porting-003.md) | 移植/验证 | cross-peripheral | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（R05-003） |
| [r05-cross-peripheral-porting-004.md](./r05-cross-peripheral-porting-004.md) | 移植/验证 | cross-peripheral | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（R05-004） |
| [r05-cross-peripheral-porting-005.md](./r05-cross-peripheral-porting-005.md) | 移植/验证 | cross-peripheral | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（R05-005） |
| [r05-cross-peripheral-porting-006.md](./r05-cross-peripheral-porting-006.md) | 移植/验证 | cross-peripheral | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（R05-006） |
| [r05-cross-peripheral-porting-007.md](./r05-cross-peripheral-porting-007.md) | 移植/验证 | cross-peripheral | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接 AT 网关：MQTT 吞吐与内存预算（R05-007） |
| [r05-cross-peripheral-porting-008.md](./r05-cross-peripheral-porting-008.md) | 移植/验证 | cross-peripheral | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外接 AT 网关 TLS 1.2/1.3 握手与证书链（R05-008） |
| [r05-cross-peripheral-porting-009.md](./r05-cross-peripheral-porting-009.md) | 移植/验证 | cross-peripheral | TCP/UDP/IP/网络调试：UDP 广播与单播 | 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——UDP 广播与单播（R05-009） |
| [r05-cross-pin-pinout-001.md](./r05-cross-pin-pinout-001.md) | 引脚映射 | cross-pin | LoRaWAN/Sub-GHz：SX1262 寄存器/命令与错误 | 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SX1262 寄存器/命令与错误（ESP32-S3 ↔ ESP32-C3 · R05-001） |
| [r05-cross-pin-pinout-002.md](./r05-cross-pin-pinout-002.md) | 引脚映射 | cross-pin | MQTT/HTTP/应用协议：WebSocket 与即时消息 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：WebSocket 与即时消息（ESP32-S3 ↔ STM32F4 · R05-002） |
| [r05-cross-pin-pinout-003.md](./r05-cross-pin-pinout-003.md) | 引脚映射 | cross-pin | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：HTTPS OTA 签名与防回滚（ESP32-S3 ↔ STM32F1 · R05-003） |
| [r05-cross-pin-pinout-004.md](./r05-cross-pin-pinout-004.md) | 引脚映射 | cross-pin | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：iperf3 吞吐与丢包（ESP32-S3 ↔ STM32G4 · R05-004） |
| [r05-cross-pin-pinout-005.md](./r05-cross-pin-pinout-005.md) | 引脚映射 | cross-pin | Wi-Fi/802.11：Wi-Fi 共存（BLE/802.15.4） | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：Wi-Fi 共存（BLE/802.15.4）（ESP32-S3 ↔ STM32L4/L4+ · R05-005） |
| [r05-cross-pin-pinout-006.md](./r05-cross-pin-pinout-006.md) | 引脚映射 | cross-pin | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：BLE Mesh/Thread 共存（ESP32-S3 ↔ RP2040 · R05-006） |
| [r05-cross-pin-pinout-007.md](./r05-cross-pin-pinout-007.md) | 引脚映射 | cross-pin | 以太网/LwIP：以太网抓包与 ARP 排错 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：以太网抓包与 ARP 排错（ESP32-S3 ↔ RP2350 · R05-007） |
| [r05-cross-pin-periph-001.md](./r05-cross-pin-periph-001.md) | 外设/寄存器 | cross-pin | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：CoAP 请求/响应与 Observe（ESP32-S3 ↔ STC8 · R05-001） |
| [r05-cross-pin-periph-002.md](./r05-cross-pin-periph-002.md) | 外设/寄存器 | cross-pin | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：MQTT over TLS 端口 8883（ESP32-S3 ↔ MSP430G2 LaunchPad · R05-002） |
| [r05-cross-pin-periph-003.md](./r05-cross-pin-periph-003.md) | 外设/寄存器 | cross-pin | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：防火墙 nftables/iptables（ESP32-S3 ↔ MSP430F5529 · R05-003） |
| [r05-cross-pin-periph-004.md](./r05-cross-pin-periph-004.md) | 外设/寄存器 | cross-pin | Wi-Fi/802.11：Wi-Fi 断线重连与状态机 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：Wi-Fi 断线重连与状态机（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R05-004） |
| [r05-cross-pin-periph-005.md](./r05-cross-pin-periph-005.md) | 外设/寄存器 | cross-pin | BLE/蓝牙低功耗：BLE 多连接与连接调度 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：BLE 多连接与连接调度（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-005） |
| [r05-cross-pin-periph-006.md](./r05-cross-pin-periph-006.md) | 外设/寄存器 | cross-pin | 以太网/LwIP：MAC 地址与协议栈配置 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：MAC 地址与协议栈配置（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-006） |
| [r05-cross-pin-periph-007.md](./r05-cross-pin-periph-007.md) | 外设/寄存器 | cross-pin | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | 跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：Thread 边界路由器防火墙/前缀（ESP32 classic ↔ ESP32-C3 · R05-007） |
| [r05-cross-pin-wiring-001.md](./r05-cross-pin-wiring-001.md) | 模块接线 | cross-pin | 以太网/LwIP：W5500 Socket 寄存器与中断 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：W5500 Socket 寄存器与中断（ESP32 classic ↔ nRF52 · R05-001） |
| [r05-cross-pin-wiring-002.md](./r05-cross-pin-wiring-002.md) | 模块接线 | cross-pin | Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：802.15.4 帧格式与 ACK（ESP32 classic ↔ nRF5340 · R05-002） |
| [r05-cross-pin-wiring-003.md](./r05-cross-pin-wiring-003.md) | 模块接线 | cross-pin | LoRaWAN/Sub-GHz：LoRaWAN Class A/B/C 选型 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：LoRaWAN Class A/B/C 选型（ESP32 classic ↔ nRF54 · R05-003） |
| [r05-cross-pin-wiring-004.md](./r05-cross-pin-wiring-004.md) | 模块接线 | cross-pin | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：MQTT 网关桥接 BLE/Modbus（ESP32 classic ↔ ATmega328P · R05-004） |
| [r05-cross-pin-wiring-005.md](./r05-cross-pin-wiring-005.md) | 模块接线 | cross-pin | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：TLS 内存/栈占用优化（ESP32 classic ↔ ATtiny · R05-005） |
| [r05-cross-pin-wiring-006.md](./r05-cross-pin-wiring-006.md) | 模块接线 | cross-pin | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：代理 HTTP_PROXY 与 TLS（ESP32 classic ↔ 经典 8051 · R05-006） |
| [r05-cross-pin-toolchain-001.md](./r05-cross-pin-toolchain-001.md) | 工具链命令 | cross-pin | 以太网/LwIP：W5500 Socket 寄存器与中断 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：W5500 Socket 寄存器与中断（ESP32-C3 ↔ STM32F1 · R05-001） |
| [r05-cross-pin-toolchain-002.md](./r05-cross-pin-toolchain-002.md) | 工具链命令 | cross-pin | Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：802.15.4 帧格式与 ACK（ESP32-C3 ↔ STM32G4 · R05-002） |
| [r05-cross-pin-toolchain-003.md](./r05-cross-pin-toolchain-003.md) | 工具链命令 | cross-pin | LoRaWAN/Sub-GHz：LoRaWAN Class A/B/C 选型 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：LoRaWAN Class A/B/C 选型（ESP32-C3 ↔ STM32L4/L4+ · R05-003） |
| [r05-cross-pin-toolchain-004.md](./r05-cross-pin-toolchain-004.md) | 工具链命令 | cross-pin | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：MQTT 网关桥接 BLE/Modbus（ESP32-C3 ↔ RP2040 · R05-004） |
| [r05-cross-pin-toolchain-005.md](./r05-cross-pin-toolchain-005.md) | 工具链命令 | cross-pin | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：TLS 内存/栈占用优化（ESP32-C3 ↔ RP2350 · R05-005） |
| [r05-cross-pin-toolchain-006.md](./r05-cross-pin-toolchain-006.md) | 工具链命令 | cross-pin | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：代理 HTTP_PROXY 与 TLS（ESP32-C3 ↔ nRF52 · R05-006） |
| [r05-cross-pin-error-001.md](./r05-cross-pin-error-001.md) | 错误码 | cross-pin | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：Zigbee 协调器与路由（ESP32-C3 ↔ MSP430F5529 · R05-001） |
| [r05-cross-pin-error-002.md](./r05-cross-pin-error-002.md) | 错误码 | cross-pin | LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：SX1262 SPI 接线与复位（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R05-002） |
| [r05-cross-pin-error-003.md](./r05-cross-pin-error-003.md) | 错误码 | cross-pin | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：CoAP 请求/响应与 Observe（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R05-003） |
| [r05-cross-pin-error-004.md](./r05-cross-pin-error-004.md) | 错误码 | cross-pin | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：MQTT over TLS 端口 8883（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-004） |
| [r05-cross-pin-error-005.md](./r05-cross-pin-error-005.md) | 错误码 | cross-pin | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | 跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：防火墙 nftables/iptables（STM32F4 ↔ STM32F1 · R05-005） |
| [r05-cross-pin-error-006.md](./r05-cross-pin-error-006.md) | 错误码 | cross-pin | Wi-Fi/802.11：Wi-Fi 断线重连与状态机 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32G4 错误码速查表：Wi-Fi 断线重连与状态机（STM32F4 ↔ STM32G4 · R05-006） |
| [r05-cross-pin-error-007.md](./r05-cross-pin-error-007.md) | 错误码 | cross-pin | BLE/蓝牙低功耗：BLE 多连接与连接调度 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：BLE 多连接与连接调度（STM32F4 ↔ STM32L4/L4+ · R05-007） |
| [r05-cross-pin-api-001.md](./r05-cross-pin-api-001.md) | API 对照 | cross-pin | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：LwIP 内存与 pbuf 调优（STM32F4 ↔ ATtiny · R05-001） |
| [r05-cross-pin-api-002.md](./r05-cross-pin-api-002.md) | API 对照 | cross-pin | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：Wi-Fi 天线匹配与净空（STM32F4 ↔ 经典 8051 · R05-002） |
| [r05-cross-pin-api-003.md](./r05-cross-pin-api-003.md) | API 对照 | cross-pin | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：BLE 网关桥接 MQTT（STM32F4 ↔ STC8 · R05-003） |
| [r05-cross-pin-api-004.md](./r05-cross-pin-api-004.md) | API 对照 | cross-pin | 以太网/LwIP：PoE 供电与隔离 | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：PoE 供电与隔离（STM32F4 ↔ MSP430G2 LaunchPad · R05-004） |
| [r05-cross-pin-api-005.md](./r05-cross-pin-api-005.md) | API 对照 | cross-pin | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：Matter over Thread 配网（STM32F4 ↔ MSP430F5529 · R05-005） |
| [r05-cross-pin-api-006.md](./r05-cross-pin-api-006.md) | API 对照 | cross-pin | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：LoRaWAN 网关/ChirpStack 联调（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-006） |
| [r05-cross-pin-api-007.md](./r05-cross-pin-api-007.md) | API 对照 | cross-pin | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 跨平台引脚复用与电气｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：MQTT 主题设计与 QoS 选择（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-007） |
| [r05-cross-pin-api-008.md](./r05-cross-pin-api-008.md) | API 对照 | cross-pin | TLS/DTLS/安全连接：随机数熵源与 RNG | 跨平台引脚复用与电气｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：随机数熵源与 RNG（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-008） |
| [r05-cross-pin-api-009.md](./r05-cross-pin-api-009.md) | API 对照 | cross-pin | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：弱网/丢包/延迟模拟 tc netem（STM32F1 ↔ STM32G4 · R05-009） |
| [r05-cross-pin-porting-001.md](./r05-cross-pin-porting-001.md) | 移植/验证 | cross-pin | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——DTLS 与 UDP 安全（R05-001） |
| [r05-cross-pin-porting-002.md](./r05-cross-pin-porting-002.md) | 移植/验证 | cross-pin | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——LwIP 内存与 pbuf 调优（R05-002） |
| [r05-cross-pin-porting-003.md](./r05-cross-pin-porting-003.md) | 移植/验证 | cross-pin | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（R05-003） |
| [r05-cross-pin-porting-004.md](./r05-cross-pin-porting-004.md) | 移植/验证 | cross-pin | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（R05-004） |
| [r05-cross-pin-porting-005.md](./r05-cross-pin-porting-005.md) | 移植/验证 | cross-pin | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | 跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接以太网控制器（SPI W5500）：PoE 供电与隔离（R05-005） |
| [r05-cross-pin-porting-006.md](./r05-cross-pin-porting-006.md) | 移植/验证 | cross-pin | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（R05-006） |
| [r05-cross-pin-porting-007.md](./r05-cross-pin-porting-007.md) | 移植/验证 | cross-pin | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（R05-007） |
| [r05-cross-pin-porting-008.md](./r05-cross-pin-porting-008.md) | 移植/验证 | cross-pin | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外接 AT 网关：MQTT 主题设计与 QoS 选择（R05-008） |
| [r05-cross-porting-pinout-001.md](./r05-cross-porting-pinout-001.md) | 引脚映射 | cross-porting | BLE/蓝牙低功耗：BLE 配对与绑定 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32F1 引脚映射速查表：BLE 配对与绑定（ESP32-S3 ↔ STM32F1 · R05-001） |
| [r05-cross-porting-pinout-002.md](./r05-cross-porting-pinout-002.md) | 引脚映射 | cross-porting | 以太网/LwIP：LwIP TCP 服务器/客户端 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：LwIP TCP 服务器/客户端（ESP32-S3 ↔ STM32G4 · R05-002） |
| [r05-cross-porting-pinout-003.md](./r05-cross-porting-pinout-003.md) | 引脚映射 | cross-porting | Thread/Zigbee/802.15.4：Thread 低功耗睡眠终端（SED） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：Thread 低功耗睡眠终端（SED）（ESP32-S3 ↔ STM32L4/L4+ · R05-003） |
| [r05-cross-porting-pinout-004.md](./r05-cross-porting-pinout-004.md) | 引脚映射 | cross-porting | LoRaWAN/Sub-GHz：LoRa 天线匹配与净空 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：LoRa 天线匹配与净空（ESP32-S3 ↔ RP2040 · R05-004） |
| [r05-cross-porting-pinout-005.md](./r05-cross-porting-pinout-005.md) | 引脚映射 | cross-porting | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：HTTP/HTTPS 请求与 JSON（ESP32-S3 ↔ RP2350 · R05-005） |
| [r05-cross-porting-pinout-006.md](./r05-cross-porting-pinout-006.md) | 引脚映射 | cross-porting | TLS/DTLS/安全连接：X.509 证书解析与过期 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：X.509 证书解析与过期（ESP32-S3 ↔ nRF52 · R05-006） |
| [r05-cross-porting-pinout-007.md](./r05-cross-porting-pinout-007.md) | 引脚映射 | cross-porting | TCP/UDP/IP/网络调试：NAT 与端口转发 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：NAT 与端口转发（ESP32-S3 ↔ nRF5340 · R05-007） |
| [r05-cross-porting-pinout-008.md](./r05-cross-porting-pinout-008.md) | 引脚映射 | cross-porting | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54 引脚映射速查表：Wi-Fi 吞吐测试与 iperf（ESP32-S3 ↔ nRF54 · R05-008） |
| [r05-cross-porting-periph-001.md](./r05-cross-porting-periph-001.md) | 外设/寄存器 | cross-porting | BLE/蓝牙低功耗：BLE 天线匹配与净空 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：BLE 天线匹配与净空（ESP32-S3 ↔ MSP430F5529 · R05-001） |
| [r05-cross-porting-periph-002.md](./r05-cross-porting-periph-002.md) | 外设/寄存器 | cross-porting | 以太网/LwIP：以太网低功耗/唤醒（按型号） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：以太网低功耗/唤醒（按型号）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R05-002） |
| [r05-cross-porting-periph-003.md](./r05-cross-porting-periph-003.md) | 外设/寄存器 | cross-porting | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 安全与密钥轮换（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-003） |
| [r05-cross-porting-periph-004.md](./r05-cross-porting-periph-004.md) | 外设/寄存器 | cross-porting | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：LoRaWAN 固件 OTA（按支持）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-004） |
| [r05-cross-porting-periph-005.md](./r05-cross-porting-periph-005.md) | 外设/寄存器 | cross-porting | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：MQTT CONNECT 与 Clean Session（ESP32 classic ↔ ESP32-C3 · R05-005） |
| [r05-cross-porting-periph-006.md](./r05-cross-porting-periph-006.md) | 外设/寄存器 | cross-porting | TLS/DTLS/安全连接：mbedTLS 客户端配置 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：mbedTLS 客户端配置（ESP32 classic ↔ STM32F4 · R05-006） |
| [r05-cross-porting-periph-007.md](./r05-cross-porting-periph-007.md) | 外设/寄存器 | cross-porting | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：DHCP 客户端与租约（ESP32 classic ↔ STM32F1 · R05-007） |
| [r05-cross-porting-periph-008.md](./r05-cross-porting-periph-008.md) | 外设/寄存器 | cross-porting | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：Wi-Fi 发射功率与射频校准（ESP32 classic ↔ STM32G4 · R05-008） |
| [r05-cross-porting-periph-009.md](./r05-cross-porting-periph-009.md) | 外设/寄存器 | cross-porting | BLE/蓝牙低功耗：BLE 配对与绑定 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：BLE 配对与绑定（ESP32 classic ↔ STM32L4/L4+ · R05-009） |
| [r05-cross-porting-wiring-001.md](./r05-cross-porting-wiring-001.md) | 模块接线 | cross-porting | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54 模块接线速查表：Wi-Fi 漫游与 RSSI 门限（ESP32 classic ↔ nRF54 · R05-001） |
| [r05-cross-porting-wiring-002.md](./r05-cross-porting-wiring-002.md) | 模块接线 | cross-porting | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：BLE 广播数据格式（AD Structure）（ESP32 classic ↔ ATmega328P · R05-002） |
| [r05-cross-porting-wiring-003.md](./r05-cross-porting-wiring-003.md) | 模块接线 | cross-porting | 以太网/LwIP：SPI 以太网 W5500 接线 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：SPI 以太网 W5500 接线（ESP32 classic ↔ ATtiny · R05-003） |
| [r05-cross-porting-wiring-004.md](./r05-cross-porting-wiring-004.md) | 模块接线 | cross-porting | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：802.15.4 信道与发射功率（ESP32 classic ↔ 经典 8051 · R05-004） |
| [r05-cross-porting-wiring-005.md](./r05-cross-porting-wiring-005.md) | 模块接线 | cross-porting | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：LoRa 点对点/中继（ESP32 classic ↔ STC8 · R05-005） |
| [r05-cross-porting-wiring-006.md](./r05-cross-porting-wiring-006.md) | 模块接线 | cross-porting | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：AT 模组 MQTT 指令（ESP32 classic ↔ MSP430G2 LaunchPad · R05-006） |
| [r05-cross-porting-toolchain-001.md](./r05-cross-porting-toolchain-001.md) | 工具链命令 | cross-porting | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | 跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：PSA Crypto/硬件加密加速（按型号）（ESP32-C3 ↔ STM32L4/L4+ · R05-001） |
| [r05-cross-porting-toolchain-002.md](./r05-cross-porting-toolchain-002.md) | 工具链命令 | cross-porting | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2040 工具链命令速查表：网络抓包 tcpdump/Wireshark（ESP32-C3 ↔ RP2040 · R05-002） |
| [r05-cross-porting-toolchain-003.md](./r05-cross-porting-toolchain-003.md) | 工具链命令 | cross-porting | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：Wi-Fi 2.4 GHz 频段选择（ESP32-C3 ↔ RP2350 · R05-003） |
| [r05-cross-porting-toolchain-004.md](./r05-cross-porting-toolchain-004.md) | 工具链命令 | cross-porting | BLE/蓝牙低功耗：BLE OTA/DFU | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：BLE OTA/DFU（ESP32-C3 ↔ nRF52 · R05-004） |
| [r05-cross-porting-toolchain-005.md](./r05-cross-porting-toolchain-005.md) | 工具链命令 | cross-porting | 以太网/LwIP：以太网变压器与 RJ45 接线 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：以太网变压器与 RJ45 接线（ESP32-C3 ↔ nRF5340 · R05-005） |
| [r05-cross-porting-toolchain-006.md](./r05-cross-porting-toolchain-006.md) | 工具链命令 | cross-porting | Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54 工具链命令速查表：Thread 与 Wi-Fi 共存（ESP32-C3 ↔ nRF54 · R05-006） |
| [r05-cross-porting-toolchain-007.md](./r05-cross-porting-toolchain-007.md) | 工具链命令 | cross-porting | LoRaWAN/Sub-GHz：LoRa 低功耗测量与电池寿命 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：LoRa 低功耗测量与电池寿命（ESP32-C3 ↔ ATmega328P · R05-007） |
| [r05-cross-porting-error-001.md](./r05-cross-porting-error-001.md) | 错误码 | cross-porting | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：LoRaWAN ADR 与链路预算（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R05-001） |
| [r05-cross-porting-error-002.md](./r05-cross-porting-error-002.md) | 错误码 | cross-porting | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：MQTT 断线重连与退避（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-002） |
| [r05-cross-porting-error-003.md](./r05-cross-porting-error-003.md) | 错误码 | cross-porting | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：DTLS 与 UDP 安全（STM32F4 ↔ STM32F1 · R05-003） |
| [r05-cross-porting-error-004.md](./r05-cross-porting-error-004.md) | 错误码 | cross-porting | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：LwIP 内存与 pbuf 调优（STM32F4 ↔ STM32G4 · R05-004） |
| [r05-cross-porting-error-005.md](./r05-cross-porting-error-005.md) | 错误码 | cross-porting | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：Wi-Fi 天线匹配与净空（STM32F4 ↔ STM32L4/L4+ · R05-005） |
| [r05-cross-porting-error-006.md](./r05-cross-porting-error-006.md) | 错误码 | cross-porting | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：BLE 网关桥接 MQTT（STM32F4 ↔ RP2040 · R05-006） |
| [r05-cross-porting-error-007.md](./r05-cross-porting-error-007.md) | 错误码 | cross-porting | 以太网/LwIP：PoE 供电与隔离 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：PoE 供电与隔离（STM32F4 ↔ RP2350 · R05-007） |
| [r05-cross-porting-error-008.md](./r05-cross-porting-error-008.md) | 错误码 | cross-porting | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：Matter over Thread 配网（STM32F4 ↔ nRF52 · R05-008） |
| [r05-cross-porting-error-009.md](./r05-cross-porting-error-009.md) | 错误码 | cross-porting | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：LoRaWAN 网关/ChirpStack 联调（STM32F4 ↔ nRF5340 · R05-009） |
| [r05-cross-porting-api-001.md](./r05-cross-porting-api-001.md) | API 对照 | cross-porting | LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP | 跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：LoRaWAN 入网 OTAA/ABP（STM32F4 ↔ STC8 · R05-001） |
| [r05-cross-porting-api-002.md](./r05-cross-porting-api-002.md) | API 对照 | cross-porting | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：MQTT PUBLISH QoS0/1/2（STM32F4 ↔ MSP430G2 LaunchPad · R05-002） |
| [r05-cross-porting-api-003.md](./r05-cross-porting-api-003.md) | API 对照 | cross-porting | TLS/DTLS/安全连接：CA 证书与时间校验 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：CA 证书与时间校验（STM32F4 ↔ MSP430F5529 · R05-003） |
| [r05-cross-porting-api-004.md](./r05-cross-porting-api-004.md) | API 对照 | cross-porting | TCP/UDP/IP/网络调试：DNS 解析与缓存 | 跨平台移植指南+验证清单｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：DNS 解析与缓存（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-004） |
| [r05-cross-porting-api-005.md](./r05-cross-porting-api-005.md) | API 对照 | cross-porting | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | 跨平台移植指南+验证清单｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：Wi-Fi 配网（SoftAP/BLE/按键）（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-005） |
| [r05-cross-porting-api-006.md](./r05-cross-porting-api-006.md) | API 对照 | cross-porting | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | 跨平台移植指南+验证清单｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：BLE 安全连接 LE Secure Connections（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-006） |
| [r05-cross-porting-api-007.md](./r05-cross-porting-api-007.md) | API 对照 | cross-porting | 以太网/LwIP：LwIP UDP 与广播 | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：LwIP UDP 与广播（STM32F1 ↔ STM32G4 · R05-007） |
| [r05-cross-porting-api-008.md](./r05-cross-porting-api-008.md) | API 对照 | cross-porting | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：Zigbee 协调器与路由（STM32F1 ↔ STM32L4/L4+ · R05-008） |
| [r05-cross-porting-api-009.md](./r05-cross-porting-api-009.md) | API 对照 | cross-porting | LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位 | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：SX1262 SPI 接线与复位（STM32F1 ↔ RP2040 · R05-009） |
| [r05-cross-porting-api-010.md](./r05-cross-porting-api-010.md) | API 对照 | cross-porting | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：CoAP 请求/响应与 Observe（STM32F1 ↔ RP2350 · R05-010） |
| [r05-cross-porting-api-011.md](./r05-cross-porting-api-011.md) | API 对照 | cross-porting | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：MQTT over TLS 端口 8883（STM32F1 ↔ nRF52 · R05-011） |
| [r05-cross-porting-porting-001.md](./r05-cross-porting-porting-001.md) | 移植/验证 | cross-porting | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 AT 网关：MQTT 断线重连与退避（R05-001） |
| [r05-cross-porting-porting-002.md](./r05-cross-porting-porting-002.md) | 移植/验证 | cross-porting | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——外接 AT 网关：DTLS 与 UDP 安全（R05-002） |
| [r05-cross-porting-porting-003.md](./r05-cross-porting-porting-003.md) | 移植/验证 | cross-porting | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | 跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接 AT 网关：LwIP 内存与 pbuf 调优（R05-003） |
| [r05-cross-porting-porting-004.md](./r05-cross-porting-porting-004.md) | 移植/验证 | cross-porting | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（R05-004） |
| [r05-cross-porting-porting-005.md](./r05-cross-porting-porting-005.md) | 移植/验证 | cross-porting | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（R05-005） |
| [r05-cross-porting-porting-006.md](./r05-cross-porting-porting-006.md) | 移植/验证 | cross-porting | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外接以太网控制器（SPI W5500）：PoE 供电与隔离（R05-006） |
| [r05-cross-porting-porting-007.md](./r05-cross-porting-porting-007.md) | 移植/验证 | cross-porting | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——Matter over Thread 配网（R05-007） |
| [r05-cross-porting-porting-008.md](./r05-cross-porting-porting-008.md) | 移植/验证 | cross-porting | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——LoRaWAN 网关/ChirpStack 联调（R05-008） |
| [r05-cross-porting-porting-009.md](./r05-cross-porting-porting-009.md) | 移植/验证 | cross-porting | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——MQTT 主题设计与 QoS 选择（R05-009） |
| [r05-cross-porting-porting-010.md](./r05-cross-porting-porting-010.md) | 移植/验证 | cross-porting | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外接 AT 网关：随机数熵源与 RNG（R05-010） |
| [r05-cross-toolchain-pinout-001.md](./r05-cross-toolchain-pinout-001.md) | 引脚映射 | cross-toolchain | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | 跨平台工具链命令｜ESP32-S3 ↔ STM32F1 引脚映射速查表：BLE 广播数据格式（AD Structure）（ESP32-S3 ↔ STM32F1 · R05-001） |
| [r05-cross-toolchain-pinout-002.md](./r05-cross-toolchain-pinout-002.md) | 引脚映射 | cross-toolchain | 以太网/LwIP：SPI 以太网 W5500 接线 | 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：SPI 以太网 W5500 接线（ESP32-S3 ↔ STM32G4 · R05-002） |
| [r05-cross-toolchain-pinout-003.md](./r05-cross-toolchain-pinout-003.md) | 引脚映射 | cross-toolchain | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：802.15.4 信道与发射功率（ESP32-S3 ↔ STM32L4/L4+ · R05-003） |
| [r05-cross-toolchain-pinout-004.md](./r05-cross-toolchain-pinout-004.md) | 引脚映射 | cross-toolchain | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：LoRa 点对点/中继（ESP32-S3 ↔ RP2040 · R05-004） |
| [r05-cross-toolchain-pinout-005.md](./r05-cross-toolchain-pinout-005.md) | 引脚映射 | cross-toolchain | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：AT 模组 MQTT 指令（ESP32-S3 ↔ RP2350 · R05-005） |
| [r05-cross-toolchain-pinout-006.md](./r05-cross-toolchain-pinout-006.md) | 引脚映射 | cross-toolchain | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：TLS 抓包与密钥日志（ESP32-S3 ↔ nRF52 · R05-006） |
| [r05-cross-toolchain-periph-001.md](./r05-cross-toolchain-periph-001.md) | 外设/寄存器 | cross-toolchain | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：Matter over Thread 配网（ESP32-S3 ↔ MSP430F5529 · R05-001） |
| [r05-cross-toolchain-periph-002.md](./r05-cross-toolchain-periph-002.md) | 外设/寄存器 | cross-toolchain | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：LoRaWAN 网关/ChirpStack 联调（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R05-002） |
| [r05-cross-toolchain-periph-003.md](./r05-cross-toolchain-periph-003.md) | 外设/寄存器 | cross-toolchain | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 跨平台工具链命令｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：MQTT 主题设计与 QoS 选择（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-003） |
| [r05-cross-toolchain-periph-004.md](./r05-cross-toolchain-periph-004.md) | 外设/寄存器 | cross-toolchain | TLS/DTLS/安全连接：随机数熵源与 RNG | 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：随机数熵源与 RNG（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-004） |
| [r05-cross-toolchain-periph-005.md](./r05-cross-toolchain-periph-005.md) | 外设/寄存器 | cross-toolchain | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：弱网/丢包/延迟模拟 tc netem（ESP32 classic ↔ ESP32-C3 · R05-005） |
| [r05-cross-toolchain-periph-006.md](./r05-cross-toolchain-periph-006.md) | 外设/寄存器 | cross-toolchain | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：Wi-Fi STA 关联与 DHCP（ESP32 classic ↔ STM32F4 · R05-006） |
| [r05-cross-toolchain-periph-007.md](./r05-cross-toolchain-periph-007.md) | 外设/寄存器 | cross-toolchain | BLE/蓝牙低功耗：BLE 连接参数与 MTU | 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：BLE 连接参数与 MTU（ESP32 classic ↔ STM32F1 · R05-007） |
| [r05-cross-toolchain-wiring-001.md](./r05-cross-toolchain-wiring-001.md) | 模块接线 | cross-toolchain | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | 跨平台工具链命令｜ESP32 classic ↔ nRF54 模块接线速查表：MQTT 断线重连与退避（ESP32 classic ↔ nRF54 · R05-001） |
| [r05-cross-toolchain-wiring-002.md](./r05-cross-toolchain-wiring-002.md) | 模块接线 | cross-toolchain | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：DTLS 与 UDP 安全（ESP32 classic ↔ ATmega328P · R05-002） |
| [r05-cross-toolchain-wiring-003.md](./r05-cross-toolchain-wiring-003.md) | 模块接线 | cross-toolchain | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：LwIP 内存与 pbuf 调优（ESP32 classic ↔ ATtiny · R05-003） |
| [r05-cross-toolchain-wiring-004.md](./r05-cross-toolchain-wiring-004.md) | 模块接线 | cross-toolchain | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：Wi-Fi 天线匹配与净空（ESP32 classic ↔ 经典 8051 · R05-004） |
| [r05-cross-toolchain-wiring-005.md](./r05-cross-toolchain-wiring-005.md) | 模块接线 | cross-toolchain | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | 跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：BLE 网关桥接 MQTT（ESP32 classic ↔ STC8 · R05-005） |
| [r05-cross-toolchain-toolchain-001.md](./r05-cross-toolchain-toolchain-001.md) | 工具链命令 | cross-toolchain | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：双向认证 mTLS 客户端证书（ESP32-C3 ↔ STM32L4/L4+ · R05-001） |
| [r05-cross-toolchain-toolchain-002.md](./r05-cross-toolchain-toolchain-002.md) | 工具链命令 | cross-toolchain | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：Socket 非阻塞与超时（ESP32-C3 ↔ RP2040 · R05-002） |
| [r05-cross-toolchain-toolchain-003.md](./r05-cross-toolchain-toolchain-003.md) | 工具链命令 | cross-toolchain | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：Wi-Fi 漫游与 RSSI 门限（ESP32-C3 ↔ RP2350 · R05-003） |
| [r05-cross-toolchain-toolchain-004.md](./r05-cross-toolchain-toolchain-004.md) | 工具链命令 | cross-toolchain | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：BLE 广播数据格式（AD Structure）（ESP32-C3 ↔ nRF52 · R05-004） |
| [r05-cross-toolchain-toolchain-005.md](./r05-cross-toolchain-toolchain-005.md) | 工具链命令 | cross-toolchain | 以太网/LwIP：SPI 以太网 W5500 接线 | 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 以太网 W5500 接线（ESP32-C3 ↔ nRF5340 · R05-005） |
| [r05-cross-toolchain-toolchain-006.md](./r05-cross-toolchain-toolchain-006.md) | 工具链命令 | cross-toolchain | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | 跨平台工具链命令｜ESP32-C3 ↔ nRF54 工具链命令速查表：802.15.4 信道与发射功率（ESP32-C3 ↔ nRF54 · R05-006） |
| [r05-cross-toolchain-error-001.md](./r05-cross-toolchain-error-001.md) | 错误码 | cross-toolchain | Wi-Fi/802.11：ESP-NOW 点对点 | 跨平台工具链命令｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：ESP-NOW 点对点（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R05-001） |
| [r05-cross-toolchain-error-002.md](./r05-cross-toolchain-error-002.md) | 错误码 | cross-toolchain | BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY | 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：BLE 2M PHY 与 Coded PHY（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-002） |
| [r05-cross-toolchain-error-003.md](./r05-cross-toolchain-error-003.md) | 错误码 | cross-toolchain | 以太网/LwIP：以太网 DMA 描述符与缓冲 | 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：以太网 DMA 描述符与缓冲（STM32F4 ↔ STM32F1 · R05-003） |
| [r05-cross-toolchain-error-004.md](./r05-cross-toolchain-error-004.md) | 错误码 | cross-toolchain | Thread/Zigbee/802.15.4：Zigbee 应用层 ZCL 簇 | 跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：Zigbee 应用层 ZCL 簇（STM32F4 ↔ STM32G4 · R05-004） |
| [r05-cross-toolchain-error-005.md](./r05-cross-toolchain-error-005.md) | 错误码 | cross-toolchain | LoRaWAN/Sub-GHz：SX1262 寄存器/命令与错误 | 跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：SX1262 寄存器/命令与错误（STM32F4 ↔ STM32L4/L4+ · R05-005） |
| [r05-cross-toolchain-error-006.md](./r05-cross-toolchain-error-006.md) | 错误码 | cross-toolchain | MQTT/HTTP/应用协议：WebSocket 与即时消息 | 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：WebSocket 与即时消息（STM32F4 ↔ RP2040 · R05-006） |
| [r05-cross-toolchain-error-007.md](./r05-cross-toolchain-error-007.md) | 错误码 | cross-toolchain | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | 跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：HTTPS OTA 签名与防回滚（STM32F4 ↔ RP2350 · R05-007） |
| [r05-cross-toolchain-api-001.md](./r05-cross-toolchain-api-001.md) | API 对照 | cross-toolchain | TLS/DTLS/安全连接：安全启动与密钥存储 | 跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：安全启动与密钥存储（STM32F4 ↔ STC8 · R05-001） |
| [r05-cross-toolchain-api-002.md](./r05-cross-toolchain-api-002.md) | API 对照 | cross-toolchain | TCP/UDP/IP/网络调试：TCP 服务器与客户端 | 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：TCP 服务器与客户端（STM32F4 ↔ MSP430G2 LaunchPad · R05-002） |
| [r05-cross-toolchain-api-003.md](./r05-cross-toolchain-api-003.md) | API 对照 | cross-toolchain | Wi-Fi/802.11：Wi-Fi AP 热点与 NAT | 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：Wi-Fi AP 热点与 NAT（STM32F4 ↔ MSP430F5529 · R05-003） |
| [r05-cross-toolchain-api-004.md](./r05-cross-toolchain-api-004.md) | API 对照 | cross-toolchain | BLE/蓝牙低功耗：BLE GATT 服务与特征值 | 跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：BLE GATT 服务与特征值（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-004） |
| [r05-cross-toolchain-api-005.md](./r05-cross-toolchain-api-005.md) | API 对照 | cross-toolchain | 以太网/LwIP：LwIP netif 初始化 | 跨平台工具链命令｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：LwIP netif 初始化（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-005） |
| [r05-cross-toolchain-api-006.md](./r05-cross-toolchain-api-006.md) | API 对照 | cross-toolchain | Thread/Zigbee/802.15.4：Thread UDP/CoAP 通信 | 跨平台工具链命令｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：Thread UDP/CoAP 通信（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-006） |
| [r05-cross-toolchain-api-007.md](./r05-cross-toolchain-api-007.md) | API 对照 | cross-toolchain | LoRaWAN/Sub-GHz：LoRaWAN 接收窗口 RX1/RX2 | 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：LoRaWAN 接收窗口 RX1/RX2（STM32F1 ↔ STM32G4 · R05-007） |
| [r05-cross-toolchain-api-008.md](./r05-cross-toolchain-api-008.md) | API 对照 | cross-toolchain | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | 跨平台工具链命令｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：MQTT over TLS 与 8883（STM32F1 ↔ STM32L4/L4+ · R05-008） |
| [r05-cross-toolchain-api-009.md](./r05-cross-toolchain-api-009.md) | API 对照 | cross-toolchain | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32F1 ↔ RP2040 · R05-009） |
| [r05-cross-toolchain-porting-001.md](./r05-cross-toolchain-porting-001.md) | 移植/验证 | cross-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（R05-001） |
| [r05-cross-toolchain-porting-002.md](./r05-cross-toolchain-porting-002.md) | 移植/验证 | cross-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——外接 AT 网关：MQTT 断线重连与退避（R05-002） |
| [r05-cross-toolchain-porting-003.md](./r05-cross-toolchain-porting-003.md) | 移植/验证 | cross-toolchain | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接 AT 网关：DTLS 与 UDP 安全（R05-003） |
| [r05-cross-toolchain-porting-004.md](./r05-cross-toolchain-porting-004.md) | 移植/验证 | cross-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 AT 网关：LwIP 内存与 pbuf 调优（R05-004） |
| [r05-cross-toolchain-porting-005.md](./r05-cross-toolchain-porting-005.md) | 移植/验证 | cross-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | 跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（R05-005） |
| [r05-cross-toolchain-porting-006.md](./r05-cross-toolchain-porting-006.md) | 移植/验证 | cross-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（R05-006） |
| [r05-cross-toolchain-porting-007.md](./r05-cross-toolchain-porting-007.md) | 移植/验证 | cross-toolchain | 以太网/LwIP：PoE 供电与隔离 | 跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——PoE 供电与隔离（R05-007） |
| [r05-cross-wiring-pinout-001.md](./r05-cross-wiring-pinout-001.md) | 引脚映射 | cross-wiring | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：iperf3 吞吐与丢包（ESP32-S3 ↔ STM32F4 · R05-001） |
| [r05-cross-wiring-pinout-002.md](./r05-cross-wiring-pinout-002.md) | 引脚映射 | cross-wiring | Wi-Fi/802.11：Wi-Fi 共存（BLE/802.15.4） | 跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：Wi-Fi 共存（BLE/802.15.4）（ESP32-S3 ↔ STM32F1 · R05-002） |
| [r05-cross-wiring-pinout-003.md](./r05-cross-wiring-pinout-003.md) | 引脚映射 | cross-wiring | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | 跨平台模块接线｜ESP32-S3 ↔ STM32G4 引脚映射速查表：BLE Mesh/Thread 共存（ESP32-S3 ↔ STM32G4 · R05-003） |
| [r05-cross-wiring-pinout-004.md](./r05-cross-wiring-pinout-004.md) | 引脚映射 | cross-wiring | 以太网/LwIP：以太网抓包与 ARP 排错 | 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：以太网抓包与 ARP 排错（ESP32-S3 ↔ STM32L4/L4+ · R05-004） |
| [r05-cross-wiring-pinout-005.md](./r05-cross-wiring-pinout-005.md) | 引脚映射 | cross-wiring | Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR） | 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：Thread 边界路由器（OTBR）（ESP32-S3 ↔ RP2040 · R05-005） |
| [r05-cross-wiring-pinout-006.md](./r05-cross-wiring-pinout-006.md) | 引脚映射 | cross-wiring | LoRaWAN/Sub-GHz：LoRaWAN 频段与信道计划 | 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：LoRaWAN 频段与信道计划（ESP32-S3 ↔ RP2350 · R05-006） |
| [r05-cross-wiring-periph-001.md](./r05-cross-wiring-periph-001.md) | 外设/寄存器 | cross-wiring | LoRaWAN/Sub-GHz：LoRaWAN 接收窗口 RX1/RX2 | 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：LoRaWAN 接收窗口 RX1/RX2（ESP32-S3 ↔ MSP430G2 LaunchPad · R05-001） |
| [r05-cross-wiring-periph-002.md](./r05-cross-wiring-periph-002.md) | 外设/寄存器 | cross-wiring | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | 跨平台模块接线｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：MQTT over TLS 与 8883（ESP32-S3 ↔ MSP430F5529 · R05-002） |
| [r05-cross-wiring-periph-003.md](./r05-cross-wiring-periph-003.md) | 外设/寄存器 | cross-wiring | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | 跨平台模块接线｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：PSA Crypto/硬件加密加速（按型号）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R05-003） |
| [r05-cross-wiring-periph-004.md](./r05-cross-wiring-periph-004.md) | 外设/寄存器 | cross-wiring | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | 跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：网络抓包 tcpdump/Wireshark（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-004） |
| [r05-cross-wiring-periph-005.md](./r05-cross-wiring-periph-005.md) | 外设/寄存器 | cross-wiring | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | 跨平台模块接线｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：Wi-Fi 2.4 GHz 频段选择（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-005） |
| [r05-cross-wiring-periph-006.md](./r05-cross-wiring-periph-006.md) | 外设/寄存器 | cross-wiring | BLE/蓝牙低功耗：BLE OTA/DFU | 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：BLE OTA/DFU（ESP32 classic ↔ ESP32-C3 · R05-006） |
| [r05-cross-wiring-wiring-001.md](./r05-cross-wiring-wiring-001.md) | 模块接线 | cross-wiring | Wi-Fi/802.11：Wi-Fi AP 热点与 NAT | 跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：Wi-Fi AP 热点与 NAT（ESP32 classic ↔ nRF5340 · R05-001） |
| [r05-cross-wiring-wiring-002.md](./r05-cross-wiring-wiring-002.md) | 模块接线 | cross-wiring | BLE/蓝牙低功耗：BLE GATT 服务与特征值 | 跨平台模块接线｜ESP32 classic ↔ nRF54 模块接线速查表：BLE GATT 服务与特征值（ESP32 classic ↔ nRF54 · R05-002） |
| [r05-cross-wiring-wiring-003.md](./r05-cross-wiring-wiring-003.md) | 模块接线 | cross-wiring | 以太网/LwIP：LwIP netif 初始化 | 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：LwIP netif 初始化（ESP32 classic ↔ ATmega328P · R05-003） |
| [r05-cross-wiring-wiring-004.md](./r05-cross-wiring-wiring-004.md) | 模块接线 | cross-wiring | Thread/Zigbee/802.15.4：Thread UDP/CoAP 通信 | 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：Thread UDP/CoAP 通信（ESP32 classic ↔ ATtiny · R05-004） |
| [r05-cross-wiring-wiring-005.md](./r05-cross-wiring-wiring-005.md) | 模块接线 | cross-wiring | LoRaWAN/Sub-GHz：LoRaWAN 接收窗口 RX1/RX2 | 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：LoRaWAN 接收窗口 RX1/RX2（ESP32 classic ↔ 经典 8051 · R05-005） |
| [r05-cross-wiring-toolchain-001.md](./r05-cross-wiring-toolchain-001.md) | 工具链命令 | cross-wiring | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | 跨平台模块接线｜ESP32-C3 ↔ STM32G4 工具链命令速查表：iperf3 吞吐与丢包（ESP32-C3 ↔ STM32G4 · R05-001） |
| [r05-cross-wiring-toolchain-002.md](./r05-cross-wiring-toolchain-002.md) | 工具链命令 | cross-wiring | Wi-Fi/802.11：Wi-Fi 共存（BLE/802.15.4） | 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：Wi-Fi 共存（BLE/802.15.4）（ESP32-C3 ↔ STM32L4/L4+ · R05-002） |
| [r05-cross-wiring-toolchain-003.md](./r05-cross-wiring-toolchain-003.md) | 工具链命令 | cross-wiring | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：BLE Mesh/Thread 共存（ESP32-C3 ↔ RP2040 · R05-003） |
| [r05-cross-wiring-toolchain-004.md](./r05-cross-wiring-toolchain-004.md) | 工具链命令 | cross-wiring | 以太网/LwIP：以太网抓包与 ARP 排错 | 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：以太网抓包与 ARP 排错（ESP32-C3 ↔ RP2350 · R05-004） |
| [r05-cross-wiring-toolchain-005.md](./r05-cross-wiring-toolchain-005.md) | 工具链命令 | cross-wiring | Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR） | 跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：Thread 边界路由器（OTBR）（ESP32-C3 ↔ nRF52 · R05-005） |
| [r05-cross-wiring-error-001.md](./r05-cross-wiring-error-001.md) | 错误码 | cross-wiring | 以太网/LwIP：PoE 供电与隔离 | 跨平台模块接线｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：PoE 供电与隔离（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R05-001） |
| [r05-cross-wiring-error-002.md](./r05-cross-wiring-error-002.md) | 错误码 | cross-wiring | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 跨平台模块接线｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：Matter over Thread 配网（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R05-002） |
| [r05-cross-wiring-error-003.md](./r05-cross-wiring-error-003.md) | 错误码 | cross-wiring | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 跨平台模块接线｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：LoRaWAN 网关/ChirpStack 联调（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-003） |
| [r05-cross-wiring-error-004.md](./r05-cross-wiring-error-004.md) | 错误码 | cross-wiring | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：MQTT 主题设计与 QoS 选择（STM32F4 ↔ STM32F1 · R05-004） |
| [r05-cross-wiring-error-005.md](./r05-cross-wiring-error-005.md) | 错误码 | cross-wiring | TLS/DTLS/安全连接：随机数熵源与 RNG | 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：随机数熵源与 RNG（STM32F4 ↔ STM32G4 · R05-005） |
| [r05-cross-wiring-error-006.md](./r05-cross-wiring-error-006.md) | 错误码 | cross-wiring | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：弱网/丢包/延迟模拟 tc netem（STM32F4 ↔ STM32L4/L4+ · R05-006） |
| [r05-cross-wiring-api-001.md](./r05-cross-wiring-api-001.md) | API 对照 | cross-wiring | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | 跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：HTTPS OTA 签名与防回滚（STM32F4 ↔ 经典 8051 · R05-001） |
| [r05-cross-wiring-api-002.md](./r05-cross-wiring-api-002.md) | API 对照 | cross-wiring | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | 跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：iperf3 吞吐与丢包（STM32F4 ↔ STC8 · R05-002） |
| [r05-cross-wiring-api-003.md](./r05-cross-wiring-api-003.md) | API 对照 | cross-wiring | Wi-Fi/802.11：Wi-Fi 共存（BLE/802.15.4） | 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：Wi-Fi 共存（BLE/802.15.4）（STM32F4 ↔ MSP430G2 LaunchPad · R05-003） |
| [r05-cross-wiring-api-004.md](./r05-cross-wiring-api-004.md) | API 对照 | cross-wiring | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：BLE Mesh/Thread 共存（STM32F4 ↔ MSP430F5529 · R05-004） |
| [r05-cross-wiring-api-005.md](./r05-cross-wiring-api-005.md) | API 对照 | cross-wiring | 以太网/LwIP：以太网抓包与 ARP 排错 | 跨平台模块接线｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：以太网抓包与 ARP 排错（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-005） |
| [r05-cross-wiring-api-006.md](./r05-cross-wiring-api-006.md) | API 对照 | cross-wiring | Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR） | 跨平台模块接线｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：Thread 边界路由器（OTBR）（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-006） |
| [r05-cross-wiring-api-007.md](./r05-cross-wiring-api-007.md) | API 对照 | cross-wiring | LoRaWAN/Sub-GHz：LoRaWAN 频段与信道计划 | 跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：LoRaWAN 频段与信道计划（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-007） |
| [r05-cross-wiring-api-008.md](./r05-cross-wiring-api-008.md) | API 对照 | cross-wiring | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：MQTT SUBSCRIBE 与主题通配符（STM32F1 ↔ STM32G4 · R05-008） |
| [r05-cross-wiring-porting-001.md](./r05-cross-wiring-porting-001.md) | 移植/验证 | cross-wiring | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | 跨平台模块接线｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——MQTT CONNECT 与 Clean Session（R05-001） |
| [r05-cross-wiring-porting-002.md](./r05-cross-wiring-porting-002.md) | 移植/验证 | cross-wiring | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | 跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（R05-002） |
| [r05-cross-wiring-porting-003.md](./r05-cross-wiring-porting-003.md) | 移植/验证 | cross-wiring | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | 跨平台模块接线｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——外接 AT 网关：DHCP 客户端与租约（R05-003） |
| [r05-cross-wiring-porting-004.md](./r05-cross-wiring-porting-004.md) | 移植/验证 | cross-wiring | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（R05-004） |
| [r05-cross-wiring-porting-005.md](./r05-cross-wiring-porting-005.md) | 移植/验证 | cross-wiring | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | 跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 BLE 模组（UART AT）：BLE 配对与绑定（R05-005） |
| [r05-cross-wiring-porting-006.md](./r05-cross-wiring-porting-006.md) | 移植/验证 | cross-wiring | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（R05-006） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 380 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 7 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 77 |
| 中断优先级与响应（`interrupt`） | 78 |
| 时钟树与定时源（`clock`） | 77 |
| 看门狗与复位安全（`watchdog`） | 74 |
| 调度与实时性（`scheduling`） | 74 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| cross-api | 70 | 引脚映射 9、外设/寄存器 10、模块接线 8、工具链命令 9、错误码 10、API 对照 13、移植/验证 11 |
| cross-peripheral | 55 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 8、API 对照 10、移植/验证 9 |
| cross-pin | 50 | 引脚映射 7、外设/寄存器 7、模块接线 6、工具链命令 6、错误码 7、API 对照 9、移植/验证 8 |
| cross-toolchain | 47 | 引脚映射 6、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 7、API 对照 9、移植/验证 7 |
| cross-error | 56 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 9、API 对照 10、移植/验证 9 |
| cross-wiring | 42 | 引脚映射 6、外设/寄存器 6、模块接线 5、工具链命令 5、错误码 6、API 对照 8、移植/验证 6 |
| cross-porting | 60 | 引脚映射 8、外设/寄存器 9、模块接线 6、工具链命令 7、错误码 9、API 对照 11、移植/验证 10 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-cross-api-pinout-001.md](./r06-cross-api-pinout-001.md) | 引脚映射 | cross-api | 中断优先级与响应：硬件异常/故障现场定位 | 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：硬件异常/故障现场定位（ESP32-S3 ↔ RP2040 · R06-001） |
| [r06-cross-api-pinout-002.md](./r06-cross-api-pinout-002.md) | 引脚映射 | cross-api | 时钟树与定时源：外部 32.768 kHz 晶振 | 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：外部 32.768 kHz 晶振（ESP32-S3 ↔ RP2350 · R06-002） |
| [r06-cross-api-pinout-003.md](./r06-cross-api-pinout-003.md) | 引脚映射 | cross-api | 看门狗与复位安全：看门狗与 Bootloader 交接 | 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：看门狗与 Bootloader 交接（ESP32-S3 ↔ nRF52 · R06-003） |
| [r06-cross-api-pinout-004.md](./r06-cross-api-pinout-004.md) | 引脚映射 | cross-api | 调度与实时性：优先级天花板协议 | 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：优先级天花板协议（ESP32-S3 ↔ nRF5340 · R06-004） |
| [r06-cross-api-pinout-005.md](./r06-cross-api-pinout-005.md) | 引脚映射 | cross-api | RTOS 内核与并发：RTOS 中断安全 API 规则 | 跨平台 API 对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：RTOS 中断安全 API 规则（ESP32-S3 ↔ nRF54L15 · R06-005） |
| [r06-cross-api-pinout-006.md](./r06-cross-api-pinout-006.md) | 引脚映射 | cross-api | 中断优先级与响应：中断控制器优先级与抢占 | 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：中断控制器优先级与抢占（ESP32-S3 ↔ ATmega328P · R06-006） |
| [r06-cross-api-pinout-007.md](./r06-cross-api-pinout-007.md) | 引脚映射 | cross-api | 时钟树与定时源：PLL 倍频与分频配置 | 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：PLL 倍频与分频配置（ESP32-S3 ↔ ATtiny · R06-007） |
| [r06-cross-api-pinout-008.md](./r06-cross-api-pinout-008.md) | 引脚映射 | cross-api | 看门狗与复位安全：软件任务看门狗与喂狗策略 | 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：软件任务看门狗与喂狗策略（ESP32-S3 ↔ 经典 8051 · R06-008） |
| [r06-cross-api-pinout-009.md](./r06-cross-api-pinout-009.md) | 引脚映射 | cross-api | 调度与实时性：最早截止优先 EDF | 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：最早截止优先 EDF（ESP32-S3 ↔ STC8 · R06-009） |
| [r06-cross-api-periph-001.md](./r06-cross-api-periph-001.md) | 外设/寄存器 | cross-api | 时钟树与定时源：RTC 日历与闹钟唤醒 | 跨平台 API 对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：RTC 日历与闹钟唤醒（ESP32-S3 ↔ 全志 H3 · R06-001） |
| [r06-cross-api-periph-002.md](./r06-cross-api-periph-002.md) | 外设/寄存器 | cross-api | 看门狗与复位安全：看门狗控制/重载寄存器 | 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：看门狗控制/重载寄存器（ESP32 classic ↔ ESP32-C3 · R06-002） |
| [r06-cross-api-periph-003.md](./r06-cross-api-periph-003.md) | 外设/寄存器 | cross-api | 调度与实时性：栈水位与任务栈规划 | 跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：栈水位与任务栈规划（ESP32 classic ↔ STM32F4 · R06-003） |
| [r06-cross-api-periph-004.md](./r06-cross-api-periph-004.md) | 外设/寄存器 | cross-api | RTOS 内核与并发：RTOS 任务看门狗集成 | 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：RTOS 任务看门狗集成（ESP32 classic ↔ STM32F1 · R06-004） |
| [r06-cross-api-periph-005.md](./r06-cross-api-periph-005.md) | 外设/寄存器 | cross-api | 中断优先级与响应：按键中断与任务通知 | 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：按键中断与任务通知（ESP32 classic ↔ STM32G4 · R06-005） |
| [r06-cross-api-periph-006.md](./r06-cross-api-periph-006.md) | 外设/寄存器 | cross-api | 时钟树与定时源：时钟故障与复位标志 | 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：时钟故障与复位标志（ESP32 classic ↔ STM32L4/L4+ · R06-006） |
| [r06-cross-api-periph-007.md](./r06-cross-api-periph-007.md) | 外设/寄存器 | cross-api | 看门狗与复位安全：独立看门狗超时计算 | 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：独立看门狗超时计算（ESP32 classic ↔ RP2040 · R06-007） |
| [r06-cross-api-periph-008.md](./r06-cross-api-periph-008.md) | 外设/寄存器 | cross-api | 调度与实时性：优先级调度与就绪队列 | 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：优先级调度与就绪队列（ESP32 classic ↔ RP2350 · R06-008） |
| [r06-cross-api-periph-009.md](./r06-cross-api-periph-009.md) | 外设/寄存器 | cross-api | RTOS 内核与并发：任务栈大小与高水位线 | 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：任务栈大小与高水位线（ESP32 classic ↔ nRF52 · R06-009） |
| [r06-cross-api-periph-010.md](./r06-cross-api-periph-010.md) | 外设/寄存器 | cross-api | 中断优先级与响应：中断嵌套与优先级屏蔽 | 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：中断嵌套与优先级屏蔽（ESP32 classic ↔ nRF5340 · R06-010） |
| [r06-cross-api-wiring-001.md](./r06-cross-api-wiring-001.md) | 模块接线 | cross-api | 调度与实时性：最早截止优先 EDF | 跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：最早截止优先 EDF（ESP32 classic ↔ 经典 8051 · R06-001） |
| [r06-cross-api-wiring-002.md](./r06-cross-api-wiring-002.md) | 模块接线 | cross-api | RTOS 内核与并发：二值信号量与计数信号量 | 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：二值信号量与计数信号量（ESP32 classic ↔ STC8 · R06-002） |
| [r06-cross-api-wiring-003.md](./r06-cross-api-wiring-003.md) | 模块接线 | cross-api | 中断优先级与响应：向量表重定位与 Bootloader | 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：向量表重定位与 Bootloader（ESP32 classic ↔ MSP430G2 LaunchPad · R06-003） |
| [r06-cross-api-wiring-004.md](./r06-cross-api-wiring-004.md) | 模块接线 | cross-api | 时钟树与定时源：时钟失效检测与安全切换 | 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：时钟失效检测与安全切换（ESP32 classic ↔ MSP430F5529 · R06-004） |
| [r06-cross-api-wiring-005.md](./r06-cross-api-wiring-005.md) | 模块接线 | cross-api | 看门狗与复位安全：看门狗与调试冻结 | 跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：看门狗与调试冻结（ESP32 classic ↔ 树莓派 5 · R06-005） |
| [r06-cross-api-wiring-006.md](./r06-cross-api-wiring-006.md) | 模块接线 | cross-api | 调度与实时性：抖动测量与周期抖动 | 跨平台 API 对照｜ESP32 classic ↔ RK3568 模块接线速查表：抖动测量与周期抖动（ESP32 classic ↔ RK3568 · R06-006） |
| [r06-cross-api-wiring-007.md](./r06-cross-api-wiring-007.md) | 模块接线 | cross-api | RTOS 内核与并发：流缓冲区与消息缓冲区 | 跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：流缓冲区与消息缓冲区（ESP32 classic ↔ 全志 H3 · R06-007） |
| [r06-cross-api-wiring-008.md](./r06-cross-api-wiring-008.md) | 模块接线 | cross-api | 中断优先级与响应：ISR 最小化与延迟处理 | 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：ISR 最小化与延迟处理（ESP32-C3 ↔ STM32F4 · R06-008） |
| [r06-cross-api-toolchain-001.md](./r06-cross-api-toolchain-001.md) | 工具链命令 | cross-api | 中断优先级与响应：硬件异常/故障现场定位 | 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：硬件异常/故障现场定位（ESP32-C3 ↔ nRF52 · R06-001） |
| [r06-cross-api-toolchain-002.md](./r06-cross-api-toolchain-002.md) | 工具链命令 | cross-api | 时钟树与定时源：外部 32.768 kHz 晶振 | 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：外部 32.768 kHz 晶振（ESP32-C3 ↔ nRF5340 · R06-002） |
| [r06-cross-api-toolchain-003.md](./r06-cross-api-toolchain-003.md) | 工具链命令 | cross-api | 看门狗与复位安全：看门狗与 Bootloader 交接 | 跨平台 API 对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：看门狗与 Bootloader 交接（ESP32-C3 ↔ nRF54L15 · R06-003） |
| [r06-cross-api-toolchain-004.md](./r06-cross-api-toolchain-004.md) | 工具链命令 | cross-api | 调度与实时性：优先级天花板协议 | 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：优先级天花板协议（ESP32-C3 ↔ ATmega328P · R06-004） |
| [r06-cross-api-toolchain-005.md](./r06-cross-api-toolchain-005.md) | 工具链命令 | cross-api | RTOS 内核与并发：RTOS 中断安全 API 规则 | 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：RTOS 中断安全 API 规则（ESP32-C3 ↔ ATtiny · R06-005） |
| [r06-cross-api-toolchain-006.md](./r06-cross-api-toolchain-006.md) | 工具链命令 | cross-api | 中断优先级与响应：中断控制器优先级与抢占 | 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：中断控制器优先级与抢占（ESP32-C3 ↔ 经典 8051 · R06-006） |
| [r06-cross-api-toolchain-007.md](./r06-cross-api-toolchain-007.md) | 工具链命令 | cross-api | 时钟树与定时源：PLL 倍频与分频配置 | 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：PLL 倍频与分频配置（ESP32-C3 ↔ STC8 · R06-007） |
| [r06-cross-api-toolchain-008.md](./r06-cross-api-toolchain-008.md) | 工具链命令 | cross-api | 看门狗与复位安全：软件任务看门狗与喂狗策略 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：软件任务看门狗与喂狗策略（ESP32-C3 ↔ MSP430G2 LaunchPad · R06-008） |
| [r06-cross-api-toolchain-009.md](./r06-cross-api-toolchain-009.md) | 工具链命令 | cross-api | 调度与实时性：最早截止优先 EDF | 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：最早截止优先 EDF（ESP32-C3 ↔ MSP430F5529 · R06-009） |
| [r06-cross-api-error-001.md](./r06-cross-api-error-001.md) | 错误码 | cross-api | 中断优先级与响应：中断延迟测量与抖动 | 跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：中断延迟测量与抖动（STM32F4 ↔ STM32G4 · R06-001） |
| [r06-cross-api-error-002.md](./r06-cross-api-error-002.md) | 错误码 | cross-api | 时钟树与定时源：系统节拍定时器时钟与重载值 | 跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：系统节拍定时器时钟与重载值（STM32F4 ↔ STM32L4/L4+ · R06-002） |
| [r06-cross-api-error-003.md](./r06-cross-api-error-003.md) | 错误码 | cross-api | 看门狗与复位安全：RTC 看门狗与深睡 | 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：RTC 看门狗与深睡（STM32F4 ↔ RP2040 · R06-003） |
| [r06-cross-api-error-004.md](./r06-cross-api-error-004.md) | 错误码 | cross-api | 调度与实时性：上下文切换时间测量 | 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：上下文切换时间测量（STM32F4 ↔ RP2350 · R06-004） |
| [r06-cross-api-error-005.md](./r06-cross-api-error-005.md) | 错误码 | cross-api | RTOS 内核与并发：递归互斥量与临界区 | 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：递归互斥量与临界区（STM32F4 ↔ nRF52 · R06-005） |
| [r06-cross-api-error-006.md](./r06-cross-api-error-006.md) | 错误码 | cross-api | 中断优先级与响应：GPIO 中断去抖与清除 | 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：GPIO 中断去抖与清除（STM32F4 ↔ nRF5340 · R06-006） |
| [r06-cross-api-error-007.md](./r06-cross-api-error-007.md) | 错误码 | cross-api | 时钟树与定时源：低功耗定时器时钟源 | 跨平台 API 对照｜STM32F4 ↔ nRF54L15 错误码速查表：低功耗定时器时钟源（STM32F4 ↔ nRF54L15 · R06-007） |
| [r06-cross-api-error-008.md](./r06-cross-api-error-008.md) | 错误码 | cross-api | 看门狗与复位安全：外部看门狗监控芯片 | 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：外部看门狗监控芯片（STM32F4 ↔ ATmega328P · R06-008） |
| [r06-cross-api-error-009.md](./r06-cross-api-error-009.md) | 错误码 | cross-api | 调度与实时性：事件驱动任务拆分 | 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：事件驱动任务拆分（STM32F4 ↔ ATtiny · R06-009） |
| [r06-cross-api-error-010.md](./r06-cross-api-error-010.md) | 错误码 | cross-api | RTOS 内核与并发：空闲任务与空闲钩子 | 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：空闲任务与空闲钩子（STM32F4 ↔ 经典 8051 · R06-010） |
| [r06-cross-api-api-001.md](./r06-cross-api-api-001.md) | API 对照 | cross-api | RTOS 内核与并发：任务通知替代队列 | 跨平台 API 对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：任务通知替代队列（STM32F4 ↔ 树莓派 5 · R06-001） |
| [r06-cross-api-api-002.md](./r06-cross-api-api-002.md) | API 对照 | cross-api | 中断优先级与响应：中断标志清除与重复进入 | 跨平台 API 对照｜STM32F4 ↔ RK3568 API 对照速查表：中断标志清除与重复进入（STM32F4 ↔ RK3568 · R06-002） |
| [r06-cross-api-api-003.md](./r06-cross-api-api-003.md) | API 对照 | cross-api | 时钟树与定时源：定时器预分频与计数周期 | 跨平台 API 对照｜STM32F4 ↔ 全志 H3 API 对照速查表：定时器预分频与计数周期（STM32F4 ↔ 全志 H3 · R06-003） |
| [r06-cross-api-api-004.md](./r06-cross-api-api-004.md) | API 对照 | cross-api | 看门狗与复位安全：看门狗在 Tickless 下的处理 | 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：看门狗在 Tickless 下的处理（STM32F1 ↔ STM32G4 · R06-004） |
| [r06-cross-api-api-005.md](./r06-cross-api-api-005.md) | API 对照 | cross-api | 调度与实时性：SMP 负载均衡与绑核 | 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：SMP 负载均衡与绑核（STM32F1 ↔ STM32L4/L4+ · R06-005） |
| [r06-cross-api-api-006.md](./r06-cross-api-api-006.md) | API 对照 | cross-api | RTOS 内核与并发：RTOS 堆方案与内存预算 | 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：RTOS 堆方案与内存预算（STM32F1 ↔ RP2040 · R06-006） |
| [r06-cross-api-api-007.md](./r06-cross-api-api-007.md) | API 对照 | cross-api | 中断优先级与响应：外部中断控制器与向量表 | 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：外部中断控制器与向量表（STM32F1 ↔ RP2350 · R06-007） |
| [r06-cross-api-api-008.md](./r06-cross-api-api-008.md) | API 对照 | cross-api | 时钟树与定时源：时钟源与硬件定时器对照 | 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：时钟源与硬件定时器对照（STM32F1 ↔ nRF52 · R06-008） |
| [r06-cross-api-api-009.md](./r06-cross-api-api-009.md) | API 对照 | cross-api | 看门狗与复位安全：看门狗间隔定时模式 | 跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：看门狗间隔定时模式（STM32F1 ↔ nRF5340 · R06-009） |
| [r06-cross-api-api-010.md](./r06-cross-api-api-010.md) | API 对照 | cross-api | 调度与实时性：调度延迟与抖动测量方法 | 跨平台 API 对照｜STM32F1 ↔ nRF54L15 API 对照速查表：调度延迟与抖动测量方法（STM32F1 ↔ nRF54L15 · R06-010） |
| [r06-cross-api-api-011.md](./r06-cross-api-api-011.md) | API 对照 | cross-api | RTOS 内核与并发：RTOS IPC 与消息缓冲对照 | 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：RTOS IPC 与消息缓冲对照（STM32F1 ↔ ATmega328P · R06-011） |
| [r06-cross-api-api-012.md](./r06-cross-api-api-012.md) | API 对照 | cross-api | 中断优先级与响应：硬件异常/故障现场定位 | 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：硬件异常/故障现场定位（STM32F1 ↔ ATtiny · R06-012） |
| [r06-cross-api-api-013.md](./r06-cross-api-api-013.md) | API 对照 | cross-api | 时钟树与定时源：外部 32.768 kHz 晶振 | 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：外部 32.768 kHz 晶振（STM32F1 ↔ 经典 8051 · R06-013） |
| [r06-cross-api-porting-001.md](./r06-cross-api-porting-001.md) | 移植/验证 | cross-api | RTOS 内核与并发：ISR 到任务的延迟处理 | 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ISR 到任务的延迟处理（R06-001） |
| [r06-cross-api-porting-002.md](./r06-cross-api-porting-002.md) | 移植/验证 | cross-api | 中断优先级与响应：看门狗与唤醒中断 | 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——看门狗与唤醒中断（R06-002） |
| [r06-cross-api-porting-003.md](./r06-cross-api-porting-003.md) | 移植/验证 | cross-api | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | 跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——时钟精度与 RTOS tick 漂移（R06-003） |
| [r06-cross-api-porting-004.md](./r06-cross-api-porting-004.md) | 移植/验证 | cross-api | 看门狗与复位安全：看门狗重载与配置寄存器 | 跨平台 API 对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——看门狗重载与配置寄存器（R06-004） |
| [r06-cross-api-porting-005.md](./r06-cross-api-porting-005.md) | 移植/验证 | cross-api | 调度与实时性：抢占式内核/RTOS 配置对照 | 跨平台 API 对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——抢占式内核/RTOS 配置对照（R06-005） |
| [r06-cross-api-porting-006.md](./r06-cross-api-porting-006.md) | 移植/验证 | cross-api | RTOS 内核与并发：RTOS 钩子与断言配置 | 跨平台 API 对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——RTOS 钩子与断言配置（R06-006） |
| [r06-cross-api-porting-007.md](./r06-cross-api-porting-007.md) | 移植/验证 | cross-api | 中断优先级与响应：DMA 完成中断与半传输 | 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——DMA 完成中断与半传输（R06-007） |
| [r06-cross-api-porting-008.md](./r06-cross-api-porting-008.md) | 移植/验证 | cross-api | 时钟树与定时源：定时器时钟与 PWM 频率 | 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——定时器时钟与 PWM 频率（R06-008） |
| [r06-cross-api-porting-009.md](./r06-cross-api-porting-009.md) | 移植/验证 | cross-api | 看门狗与复位安全：看门狗配置选项与量产锁定 | 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——看门狗配置选项与量产锁定（R06-009） |
| [r06-cross-api-porting-010.md](./r06-cross-api-porting-010.md) | 移植/验证 | cross-api | 调度与实时性：抢占式调度与时间片 | 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——抢占式调度与时间片（R06-010） |
| [r06-cross-api-porting-011.md](./r06-cross-api-porting-011.md) | 移植/验证 | cross-api | RTOS 内核与并发：静态创建任务与内存预算 | 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——静态创建任务与内存预算（R06-011） |
| [r06-cross-error-pinout-001.md](./r06-cross-error-pinout-001.md) | 引脚映射 | cross-error | 时钟树与定时源：内部 RC 时钟校准 | 跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：内部 RC 时钟校准（ESP32-S3 ↔ STM32L4/L4+ · R06-001） |
| [r06-cross-error-pinout-002.md](./r06-cross-error-pinout-002.md) | 引脚映射 | cross-error | 看门狗与复位安全：看门狗复位后的状态恢复 | 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：看门狗复位后的状态恢复（ESP32-S3 ↔ RP2040 · R06-002） |
| [r06-cross-error-pinout-003.md](./r06-cross-error-pinout-003.md) | 引脚映射 | cross-error | 调度与实时性：调度追踪与运行统计 | 跨平台错误码对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：调度追踪与运行统计（ESP32-S3 ↔ RP2350 · R06-003） |
| [r06-cross-error-pinout-004.md](./r06-cross-error-pinout-004.md) | 引脚映射 | cross-error | RTOS 内核与并发：RTOS 任务创建与优先级 | 跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：RTOS 任务创建与优先级（ESP32-S3 ↔ nRF52 · R06-004） |
| [r06-cross-error-pinout-005.md](./r06-cross-error-pinout-005.md) | 引脚映射 | cross-error | 中断优先级与响应：抢占与子优先级配置 | 跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：抢占与子优先级配置（ESP32-S3 ↔ nRF5340 · R06-005） |
| [r06-cross-error-pinout-006.md](./r06-cross-error-pinout-006.md) | 引脚映射 | cross-error | 时钟树与定时源：总线分频与定时器时钟换算 | 跨平台错误码对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：总线分频与定时器时钟换算（ESP32-S3 ↔ nRF54L15 · R06-006） |
| [r06-cross-error-pinout-007.md](./r06-cross-error-pinout-007.md) | 引脚映射 | cross-error | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：中断看门狗与关中断检测（ESP32-S3 ↔ ATmega328P · R06-007） |
| [r06-cross-error-periph-001.md](./r06-cross-error-periph-001.md) | 外设/寄存器 | cross-error | 调度与实时性：优先级与亲和性实验方法 | 跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：优先级与亲和性实验方法（ESP32-S3 ↔ RK3568 · R06-001） |
| [r06-cross-error-periph-002.md](./r06-cross-error-periph-002.md) | 外设/寄存器 | cross-error | RTOS 内核与并发：静态并发模型与状态机对照 | 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：静态并发模型与状态机对照（ESP32-S3 ↔ 全志 H3 · R06-002） |
| [r06-cross-error-periph-003.md](./r06-cross-error-periph-003.md) | 外设/寄存器 | cross-error | 中断优先级与响应：共享中断与中断风暴 | 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：共享中断与中断风暴（ESP32 classic ↔ ESP32-C3 · R06-003） |
| [r06-cross-error-periph-004.md](./r06-cross-error-periph-004.md) | 外设/寄存器 | cross-error | 时钟树与定时源：时钟树初始化顺序与回读 | 跨平台错误码对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：时钟树初始化顺序与回读（ESP32 classic ↔ STM32F4 · R06-004） |
| [r06-cross-error-periph-005.md](./r06-cross-error-periph-005.md) | 外设/寄存器 | cross-error | 看门狗与复位安全：看门狗启动与关闭顺序 | 跨平台错误码对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：看门狗启动与关闭顺序（ESP32 classic ↔ STM32F1 · R06-005） |
| [r06-cross-error-periph-006.md](./r06-cross-error-periph-006.md) | 外设/寄存器 | cross-error | 调度与实时性：死锁与锁顺序 | 跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：死锁与锁顺序（ESP32 classic ↔ STM32G4 · R06-006） |
| [r06-cross-error-periph-007.md](./r06-cross-error-periph-007.md) | 外设/寄存器 | cross-error | RTOS 内核与并发：RTOS 运行统计与追踪 | 跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：RTOS 运行统计与追踪（ESP32 classic ↔ STM32L4/L4+ · R06-007） |
| [r06-cross-error-periph-008.md](./r06-cross-error-periph-008.md) | 外设/寄存器 | cross-error | 中断优先级与响应：中断向量命名与启动文件 | 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：中断向量命名与启动文件（ESP32 classic ↔ RP2040 · R06-008） |
| [r06-cross-error-wiring-001.md](./r06-cross-error-wiring-001.md) | 模块接线 | cross-error | 时钟树与定时源：时钟树初始化顺序与回读 | 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：时钟树初始化顺序与回读（ESP32 classic ↔ ATtiny · R06-001） |
| [r06-cross-error-wiring-002.md](./r06-cross-error-wiring-002.md) | 模块接线 | cross-error | 看门狗与复位安全：看门狗启动与关闭顺序 | 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：看门狗启动与关闭顺序（ESP32 classic ↔ 经典 8051 · R06-002） |
| [r06-cross-error-wiring-003.md](./r06-cross-error-wiring-003.md) | 模块接线 | cross-error | 调度与实时性：死锁与锁顺序 | 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：死锁与锁顺序（ESP32 classic ↔ STC8 · R06-003） |
| [r06-cross-error-wiring-004.md](./r06-cross-error-wiring-004.md) | 模块接线 | cross-error | RTOS 内核与并发：RTOS 运行统计与追踪 | 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：RTOS 运行统计与追踪（ESP32 classic ↔ MSP430G2 LaunchPad · R06-004） |
| [r06-cross-error-wiring-005.md](./r06-cross-error-wiring-005.md) | 模块接线 | cross-error | 中断优先级与响应：中断向量命名与启动文件 | 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：中断向量命名与启动文件（ESP32 classic ↔ MSP430F5529 · R06-005） |
| [r06-cross-error-wiring-006.md](./r06-cross-error-wiring-006.md) | 模块接线 | cross-error | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | 跨平台错误码对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ 树莓派 5 · R06-006） |
| [r06-cross-error-toolchain-001.md](./r06-cross-error-toolchain-001.md) | 工具链命令 | cross-error | 中断优先级与响应：抢占与子优先级配置 | 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：抢占与子优先级配置（ESP32-C3 ↔ RP2350 · R06-001） |
| [r06-cross-error-toolchain-002.md](./r06-cross-error-toolchain-002.md) | 工具链命令 | cross-error | 时钟树与定时源：总线分频与定时器时钟换算 | 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：总线分频与定时器时钟换算（ESP32-C3 ↔ nRF52 · R06-002） |
| [r06-cross-error-toolchain-003.md](./r06-cross-error-toolchain-003.md) | 工具链命令 | cross-error | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：中断看门狗与关中断检测（ESP32-C3 ↔ nRF5340 · R06-003） |
| [r06-cross-error-toolchain-004.md](./r06-cross-error-toolchain-004.md) | 工具链命令 | cross-error | 调度与实时性：优先级反转与继承 | 跨平台错误码对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：优先级反转与继承（ESP32-C3 ↔ nRF54L15 · R06-004） |
| [r06-cross-error-toolchain-005.md](./r06-cross-error-toolchain-005.md) | 工具链命令 | cross-error | RTOS 内核与并发：互斥量与优先级继承 | 跨平台错误码对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：互斥量与优先级继承（ESP32-C3 ↔ ATmega328P · R06-005） |
| [r06-cross-error-toolchain-006.md](./r06-cross-error-toolchain-006.md) | 工具链命令 | cross-error | 中断优先级与响应：外部中断映射与触发沿 | 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：外部中断映射与触发沿（ESP32-C3 ↔ ATtiny · R06-006） |
| [r06-cross-error-toolchain-007.md](./r06-cross-error-toolchain-007.md) | 工具链命令 | cross-error | 时钟树与定时源：时钟输出引脚与频率测量 | 跨平台错误码对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：时钟输出引脚与频率测量（ESP32-C3 ↔ 经典 8051 · R06-007） |
| [r06-cross-error-error-001.md](./r06-cross-error-error-001.md) | 错误码 | cross-error | RTOS 内核与并发：RTOS 堆方案与内存预算 | 跨平台错误码对照｜STM32F4 ↔ STM32F1 错误码速查表：RTOS 堆方案与内存预算（STM32F4 ↔ STM32F1 · R06-001） |
| [r06-cross-error-error-002.md](./r06-cross-error-error-002.md) | 错误码 | cross-error | 中断优先级与响应：外部中断控制器与向量表 | 跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：外部中断控制器与向量表（STM32F4 ↔ STM32G4 · R06-002） |
| [r06-cross-error-error-003.md](./r06-cross-error-error-003.md) | 错误码 | cross-error | 时钟树与定时源：时钟源与硬件定时器对照 | 跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：时钟源与硬件定时器对照（STM32F4 ↔ STM32L4/L4+ · R06-003） |
| [r06-cross-error-error-004.md](./r06-cross-error-error-004.md) | 错误码 | cross-error | 看门狗与复位安全：看门狗间隔定时模式 | 跨平台错误码对照｜STM32F4 ↔ RP2040 错误码速查表：看门狗间隔定时模式（STM32F4 ↔ RP2040 · R06-004） |
| [r06-cross-error-error-005.md](./r06-cross-error-error-005.md) | 错误码 | cross-error | 调度与实时性：调度延迟与抖动测量方法 | 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：调度延迟与抖动测量方法（STM32F4 ↔ RP2350 · R06-005） |
| [r06-cross-error-error-006.md](./r06-cross-error-error-006.md) | 错误码 | cross-error | RTOS 内核与并发：RTOS IPC 与消息缓冲对照 | 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：RTOS IPC 与消息缓冲对照（STM32F4 ↔ nRF52 · R06-006） |
| [r06-cross-error-error-007.md](./r06-cross-error-error-007.md) | 错误码 | cross-error | 中断优先级与响应：硬件异常/故障现场定位 | 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：硬件异常/故障现场定位（STM32F4 ↔ nRF5340 · R06-007） |
| [r06-cross-error-error-008.md](./r06-cross-error-error-008.md) | 错误码 | cross-error | 时钟树与定时源：外部 32.768 kHz 晶振 | 跨平台错误码对照｜STM32F4 ↔ nRF54L15 错误码速查表：外部 32.768 kHz 晶振（STM32F4 ↔ nRF54L15 · R06-008） |
| [r06-cross-error-error-009.md](./r06-cross-error-error-009.md) | 错误码 | cross-error | 看门狗与复位安全：看门狗与 Bootloader 交接 | 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：看门狗与 Bootloader 交接（STM32F4 ↔ ATmega328P · R06-009） |
| [r06-cross-error-api-001.md](./r06-cross-error-api-001.md) | API 对照 | cross-error | 看门狗与复位安全：看门狗复位后的状态恢复 | 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗复位后的状态恢复（STM32F4 ↔ MSP430F5529 · R06-001） |
| [r06-cross-error-api-002.md](./r06-cross-error-api-002.md) | API 对照 | cross-error | 调度与实时性：调度追踪与运行统计 | 跨平台错误码对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：调度追踪与运行统计（STM32F4 ↔ 树莓派 5 · R06-002） |
| [r06-cross-error-api-003.md](./r06-cross-error-api-003.md) | API 对照 | cross-error | RTOS 内核与并发：RTOS 任务创建与优先级 | 跨平台错误码对照｜STM32F4 ↔ RK3568 API 对照速查表：RTOS 任务创建与优先级（STM32F4 ↔ RK3568 · R06-003） |
| [r06-cross-error-api-004.md](./r06-cross-error-api-004.md) | API 对照 | cross-error | 中断优先级与响应：抢占与子优先级配置 | 跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：抢占与子优先级配置（STM32F4 ↔ 全志 H3 · R06-004） |
| [r06-cross-error-api-005.md](./r06-cross-error-api-005.md) | API 对照 | cross-error | 时钟树与定时源：总线分频与定时器时钟换算 | 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：总线分频与定时器时钟换算（STM32F1 ↔ STM32G4 · R06-005） |
| [r06-cross-error-api-006.md](./r06-cross-error-api-006.md) | API 对照 | cross-error | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台错误码对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：中断看门狗与关中断检测（STM32F1 ↔ STM32L4/L4+ · R06-006） |
| [r06-cross-error-api-007.md](./r06-cross-error-api-007.md) | API 对照 | cross-error | 调度与实时性：优先级反转与继承 | 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：优先级反转与继承（STM32F1 ↔ RP2040 · R06-007） |
| [r06-cross-error-api-008.md](./r06-cross-error-api-008.md) | API 对照 | cross-error | RTOS 内核与并发：互斥量与优先级继承 | 跨平台错误码对照｜STM32F1 ↔ RP2350 API 对照速查表：互斥量与优先级继承（STM32F1 ↔ RP2350 · R06-008） |
| [r06-cross-error-api-009.md](./r06-cross-error-api-009.md) | API 对照 | cross-error | 中断优先级与响应：外部中断映射与触发沿 | 跨平台错误码对照｜STM32F1 ↔ nRF52 API 对照速查表：外部中断映射与触发沿（STM32F1 ↔ nRF52 · R06-009） |
| [r06-cross-error-api-010.md](./r06-cross-error-api-010.md) | API 对照 | cross-error | 时钟树与定时源：时钟输出引脚与频率测量 | 跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：时钟输出引脚与频率测量（STM32F1 ↔ nRF5340 · R06-010） |
| [r06-cross-error-porting-001.md](./r06-cross-error-porting-001.md) | 移植/验证 | cross-error | RTOS 内核与并发：RTOS 堆方案与内存预算 | 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——RTOS 堆方案与内存预算（R06-001） |
| [r06-cross-error-porting-002.md](./r06-cross-error-porting-002.md) | 移植/验证 | cross-error | 中断优先级与响应：外部中断控制器与向量表 | 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外部中断控制器与向量表（R06-002） |
| [r06-cross-error-porting-003.md](./r06-cross-error-porting-003.md) | 移植/验证 | cross-error | 时钟树与定时源：时钟源与硬件定时器对照 | 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——时钟源与硬件定时器对照（R06-003） |
| [r06-cross-error-porting-004.md](./r06-cross-error-porting-004.md) | 移植/验证 | cross-error | 看门狗与复位安全：看门狗间隔定时模式 | 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——看门狗间隔定时模式（R06-004） |
| [r06-cross-error-porting-005.md](./r06-cross-error-porting-005.md) | 移植/验证 | cross-error | 调度与实时性：调度延迟与抖动测量方法 | 跨平台错误码对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——调度延迟与抖动测量方法（R06-005） |
| [r06-cross-error-porting-006.md](./r06-cross-error-porting-006.md) | 移植/验证 | cross-error | RTOS 内核与并发：RTOS IPC 与消息缓冲对照 | 跨平台错误码对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——RTOS IPC 与消息缓冲对照（R06-006） |
| [r06-cross-error-porting-007.md](./r06-cross-error-porting-007.md) | 移植/验证 | cross-error | 中断优先级与响应：硬件异常/故障现场定位 | 跨平台错误码对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——硬件异常/故障现场定位（R06-007） |
| [r06-cross-error-porting-008.md](./r06-cross-error-porting-008.md) | 移植/验证 | cross-error | 时钟树与定时源：外部 32.768 kHz 晶振 | 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外部 32.768 kHz 晶振（R06-008） |
| [r06-cross-error-porting-009.md](./r06-cross-error-porting-009.md) | 移植/验证 | cross-error | 看门狗与复位安全：看门狗与 Bootloader 交接 | 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——看门狗与 Bootloader 交接（R06-009） |
| [r06-cross-peripheral-pinout-001.md](./r06-cross-peripheral-pinout-001.md) | 引脚映射 | cross-peripheral | RTOS 内核与并发：RTOS 钩子与断言配置 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：RTOS 钩子与断言配置（ESP32-S3 ↔ ESP32-C3 · R06-001） |
| [r06-cross-peripheral-pinout-002.md](./r06-cross-peripheral-pinout-002.md) | 引脚映射 | cross-peripheral | 中断优先级与响应：DMA 完成中断与半传输 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：DMA 完成中断与半传输（ESP32-S3 ↔ STM32F4 · R06-002） |
| [r06-cross-peripheral-pinout-003.md](./r06-cross-peripheral-pinout-003.md) | 引脚映射 | cross-peripheral | 时钟树与定时源：定时器时钟与 PWM 频率 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：定时器时钟与 PWM 频率（ESP32-S3 ↔ STM32F1 · R06-003） |
| [r06-cross-peripheral-pinout-004.md](./r06-cross-peripheral-pinout-004.md) | 引脚映射 | cross-peripheral | 看门狗与复位安全：看门狗配置选项与量产锁定 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：看门狗配置选项与量产锁定（ESP32-S3 ↔ STM32G4 · R06-004） |
| [r06-cross-peripheral-pinout-005.md](./r06-cross-peripheral-pinout-005.md) | 引脚映射 | cross-peripheral | 调度与实时性：抢占式调度与时间片 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：抢占式调度与时间片（ESP32-S3 ↔ STM32L4/L4+ · R06-005） |
| [r06-cross-peripheral-pinout-006.md](./r06-cross-peripheral-pinout-006.md) | 引脚映射 | cross-peripheral | RTOS 内核与并发：静态创建任务与内存预算 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：静态创建任务与内存预算（ESP32-S3 ↔ RP2040 · R06-006） |
| [r06-cross-peripheral-pinout-007.md](./r06-cross-peripheral-pinout-007.md) | 引脚映射 | cross-peripheral | 中断优先级与响应：中断延迟测量与抖动 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：中断延迟测量与抖动（ESP32-S3 ↔ RP2350 · R06-007） |
| [r06-cross-peripheral-periph-001.md](./r06-cross-peripheral-periph-001.md) | 外设/寄存器 | cross-peripheral | 时钟树与定时源：PLL 倍频与分频配置 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STC8 外设/寄存器速查表：PLL 倍频与分频配置（ESP32-S3 ↔ STC8 · R06-001） |
| [r06-cross-peripheral-periph-002.md](./r06-cross-peripheral-periph-002.md) | 外设/寄存器 | cross-peripheral | 看门狗与复位安全：软件任务看门狗与喂狗策略 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：软件任务看门狗与喂狗策略（ESP32-S3 ↔ MSP430G2 LaunchPad · R06-002） |
| [r06-cross-peripheral-periph-003.md](./r06-cross-peripheral-periph-003.md) | 外设/寄存器 | cross-peripheral | 调度与实时性：最早截止优先 EDF | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：最早截止优先 EDF（ESP32-S3 ↔ MSP430F5529 · R06-003） |
| [r06-cross-peripheral-periph-004.md](./r06-cross-peripheral-periph-004.md) | 外设/寄存器 | cross-peripheral | RTOS 内核与并发：二值信号量与计数信号量 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：二值信号量与计数信号量（ESP32-S3 ↔ 树莓派 5 · R06-004） |
| [r06-cross-peripheral-periph-005.md](./r06-cross-peripheral-periph-005.md) | 外设/寄存器 | cross-peripheral | 中断优先级与响应：向量表重定位与 Bootloader | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：向量表重定位与 Bootloader（ESP32-S3 ↔ RK3568 · R06-005） |
| [r06-cross-peripheral-periph-006.md](./r06-cross-peripheral-periph-006.md) | 外设/寄存器 | cross-peripheral | 时钟树与定时源：时钟失效检测与安全切换 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：时钟失效检测与安全切换（ESP32-S3 ↔ 全志 H3 · R06-006） |
| [r06-cross-peripheral-periph-007.md](./r06-cross-peripheral-periph-007.md) | 外设/寄存器 | cross-peripheral | 看门狗与复位安全：看门狗与调试冻结 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：看门狗与调试冻结（ESP32 classic ↔ ESP32-C3 · R06-007） |
| [r06-cross-peripheral-periph-008.md](./r06-cross-peripheral-periph-008.md) | 外设/寄存器 | cross-peripheral | 调度与实时性：抖动测量与周期抖动 | 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：抖动测量与周期抖动（ESP32 classic ↔ STM32F4 · R06-008） |
| [r06-cross-peripheral-wiring-001.md](./r06-cross-peripheral-wiring-001.md) | 模块接线 | cross-peripheral | 时钟树与定时源：多速内部时钟源（按型号） | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：多速内部时钟源（按型号）（ESP32 classic ↔ nRF52 · R06-001） |
| [r06-cross-peripheral-wiring-002.md](./r06-cross-peripheral-wiring-002.md) | 模块接线 | cross-peripheral | 看门狗与复位安全：看门狗预警与早期唤醒中断 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：看门狗预警与早期唤醒中断（ESP32 classic ↔ nRF5340 · R06-002） |
| [r06-cross-peripheral-wiring-003.md](./r06-cross-peripheral-wiring-003.md) | 模块接线 | cross-peripheral | 调度与实时性：任务周期与截止时间 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54L15 模块接线速查表：任务周期与截止时间（ESP32 classic ↔ nRF54L15 · R06-003） |
| [r06-cross-peripheral-wiring-004.md](./r06-cross-peripheral-wiring-004.md) | 模块接线 | cross-peripheral | RTOS 内核与并发：任务通知替代队列 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：任务通知替代队列（ESP32 classic ↔ ATmega328P · R06-004） |
| [r06-cross-peripheral-wiring-005.md](./r06-cross-peripheral-wiring-005.md) | 模块接线 | cross-peripheral | 中断优先级与响应：中断标志清除与重复进入 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：中断标志清除与重复进入（ESP32 classic ↔ ATtiny · R06-005） |
| [r06-cross-peripheral-wiring-006.md](./r06-cross-peripheral-wiring-006.md) | 模块接线 | cross-peripheral | 时钟树与定时源：定时器预分频与计数周期 | 跨平台外设/寄存器对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：定时器预分频与计数周期（ESP32 classic ↔ 经典 8051 · R06-006） |
| [r06-cross-peripheral-toolchain-001.md](./r06-cross-peripheral-toolchain-001.md) | 工具链命令 | cross-peripheral | 中断优先级与响应：中断延迟测量与抖动 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：中断延迟测量与抖动（ESP32-C3 ↔ STM32F1 · R06-001） |
| [r06-cross-peripheral-toolchain-002.md](./r06-cross-peripheral-toolchain-002.md) | 工具链命令 | cross-peripheral | 时钟树与定时源：系统节拍定时器时钟与重载值 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：系统节拍定时器时钟与重载值（ESP32-C3 ↔ STM32G4 · R06-002） |
| [r06-cross-peripheral-toolchain-003.md](./r06-cross-peripheral-toolchain-003.md) | 工具链命令 | cross-peripheral | 看门狗与复位安全：RTC 看门狗与深睡 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：RTC 看门狗与深睡（ESP32-C3 ↔ STM32L4/L4+ · R06-003） |
| [r06-cross-peripheral-toolchain-004.md](./r06-cross-peripheral-toolchain-004.md) | 工具链命令 | cross-peripheral | 调度与实时性：上下文切换时间测量 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：上下文切换时间测量（ESP32-C3 ↔ RP2040 · R06-004） |
| [r06-cross-peripheral-toolchain-005.md](./r06-cross-peripheral-toolchain-005.md) | 工具链命令 | cross-peripheral | RTOS 内核与并发：递归互斥量与临界区 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：递归互斥量与临界区（ESP32-C3 ↔ RP2350 · R06-005） |
| [r06-cross-peripheral-toolchain-006.md](./r06-cross-peripheral-toolchain-006.md) | 工具链命令 | cross-peripheral | 中断优先级与响应：GPIO 中断去抖与清除 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：GPIO 中断去抖与清除（ESP32-C3 ↔ nRF52 · R06-006） |
| [r06-cross-peripheral-toolchain-007.md](./r06-cross-peripheral-toolchain-007.md) | 工具链命令 | cross-peripheral | 时钟树与定时源：低功耗定时器时钟源 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：低功耗定时器时钟源（ESP32-C3 ↔ nRF5340 · R06-007） |
| [r06-cross-peripheral-error-001.md](./r06-cross-peripheral-error-001.md) | 错误码 | cross-peripheral | 中断优先级与响应：定时器更新与比较中断 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：定时器更新与比较中断（ESP32-C3 ↔ MSP430F5529 · R06-001） |
| [r06-cross-peripheral-error-002.md](./r06-cross-peripheral-error-002.md) | 错误码 | cross-peripheral | 时钟树与定时源：看门狗独立时钟偏差 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 5 错误码速查表：看门狗独立时钟偏差（ESP32-C3 ↔ 树莓派 5 · R06-002） |
| [r06-cross-peripheral-error-003.md](./r06-cross-peripheral-error-003.md) | 错误码 | cross-peripheral | 看门狗与复位安全：看门狗超时与低频时钟公差 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568 错误码速查表：看门狗超时与低频时钟公差（ESP32-C3 ↔ RK3568 · R06-003） |
| [r06-cross-peripheral-error-004.md](./r06-cross-peripheral-error-004.md) | 错误码 | cross-peripheral | 调度与实时性：看门狗与调度健康监控 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：看门狗与调度健康监控（ESP32-C3 ↔ 全志 H3 · R06-004） |
| [r06-cross-peripheral-error-005.md](./r06-cross-peripheral-error-005.md) | 错误码 | cross-peripheral | RTOS 内核与并发：Tickless Idle 低功耗节拍 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：Tickless Idle 低功耗节拍（STM32F4 ↔ STM32F1 · R06-005） |
| [r06-cross-peripheral-error-006.md](./r06-cross-peripheral-error-006.md) | 错误码 | cross-peripheral | 中断优先级与响应：中断优先级与任务唤醒分发 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：中断优先级与任务唤醒分发（STM32F4 ↔ STM32G4 · R06-006） |
| [r06-cross-peripheral-error-007.md](./r06-cross-peripheral-error-007.md) | 错误码 | cross-peripheral | 时钟树与定时源：时钟门控与外设使能 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：时钟门控与外设使能（STM32F4 ↔ STM32L4/L4+ · R06-007） |
| [r06-cross-peripheral-error-008.md](./r06-cross-peripheral-error-008.md) | 错误码 | cross-peripheral | 看门狗与复位安全：看门狗超时与睡眠唤醒 | 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：看门狗超时与睡眠唤醒（STM32F4 ↔ RP2040 · R06-008） |
| [r06-cross-peripheral-api-001.md](./r06-cross-peripheral-api-001.md) | API 对照 | cross-peripheral | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：中断看门狗与关中断检测（STM32F4 ↔ ATtiny · R06-001） |
| [r06-cross-peripheral-api-002.md](./r06-cross-peripheral-api-002.md) | API 对照 | cross-peripheral | 调度与实时性：优先级反转与继承 | 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：优先级反转与继承（STM32F4 ↔ 经典 8051 · R06-002） |
| [r06-cross-peripheral-api-003.md](./r06-cross-peripheral-api-003.md) | API 对照 | cross-peripheral | RTOS 内核与并发：互斥量与优先级继承 | 跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：互斥量与优先级继承（STM32F4 ↔ STC8 · R06-003） |
| [r06-cross-peripheral-api-004.md](./r06-cross-peripheral-api-004.md) | API 对照 | cross-peripheral | 中断优先级与响应：外部中断映射与触发沿 | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：外部中断映射与触发沿（STM32F4 ↔ MSP430G2 LaunchPad · R06-004） |
| [r06-cross-peripheral-api-005.md](./r06-cross-peripheral-api-005.md) | API 对照 | cross-peripheral | 时钟树与定时源：时钟输出引脚与频率测量 | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：时钟输出引脚与频率测量（STM32F4 ↔ MSP430F5529 · R06-005） |
| [r06-cross-peripheral-api-006.md](./r06-cross-peripheral-api-006.md) | API 对照 | cross-peripheral | 看门狗与复位安全：低优先级任务喂狗风险 | 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：低优先级任务喂狗风险（STM32F4 ↔ 树莓派 5 · R06-006） |
| [r06-cross-peripheral-api-007.md](./r06-cross-peripheral-api-007.md) | API 对照 | cross-peripheral | 调度与实时性：协同式调度与状态机 | 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568 API 对照速查表：协同式调度与状态机（STM32F4 ↔ RK3568 · R06-007） |
| [r06-cross-peripheral-api-008.md](./r06-cross-peripheral-api-008.md) | API 对照 | cross-peripheral | RTOS 内核与并发：软件定时器与定时器服务任务 | 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：软件定时器与定时器服务任务（STM32F4 ↔ 全志 H3 · R06-008） |
| [r06-cross-peripheral-api-009.md](./r06-cross-peripheral-api-009.md) | API 对照 | cross-peripheral | 中断优先级与响应：RTOS 中断优先级上限 | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32G4 API 对照速查表：RTOS 中断优先级上限（STM32F1 ↔ STM32G4 · R06-009） |
| [r06-cross-peripheral-api-010.md](./r06-cross-peripheral-api-010.md) | API 对照 | cross-peripheral | 时钟树与定时源：低功耗模式时钟切换 | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：低功耗模式时钟切换（STM32F1 ↔ STM32L4/L4+ · R06-010） |
| [r06-cross-peripheral-porting-001.md](./r06-cross-peripheral-porting-001.md) | 移植/验证 | cross-peripheral | 时钟树与定时源：时钟源与硬件定时器对照 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——时钟源与硬件定时器对照（R06-001） |
| [r06-cross-peripheral-porting-002.md](./r06-cross-peripheral-porting-002.md) | 移植/验证 | cross-peripheral | 看门狗与复位安全：看门狗间隔定时模式 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——看门狗间隔定时模式（R06-002） |
| [r06-cross-peripheral-porting-003.md](./r06-cross-peripheral-porting-003.md) | 移植/验证 | cross-peripheral | 调度与实时性：调度延迟与抖动测量方法 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——调度延迟与抖动测量方法（R06-003） |
| [r06-cross-peripheral-porting-004.md](./r06-cross-peripheral-porting-004.md) | 移植/验证 | cross-peripheral | RTOS 内核与并发：RTOS IPC 与消息缓冲对照 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——RTOS IPC 与消息缓冲对照（R06-004） |
| [r06-cross-peripheral-porting-005.md](./r06-cross-peripheral-porting-005.md) | 移植/验证 | cross-peripheral | 中断优先级与响应：硬件异常/故障现场定位 | 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——硬件异常/故障现场定位（R06-005） |
| [r06-cross-peripheral-porting-006.md](./r06-cross-peripheral-porting-006.md) | 移植/验证 | cross-peripheral | 时钟树与定时源：外部 32.768 kHz 晶振 | 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外部 32.768 kHz 晶振（R06-006） |
| [r06-cross-peripheral-porting-007.md](./r06-cross-peripheral-porting-007.md) | 移植/验证 | cross-peripheral | 看门狗与复位安全：看门狗与 Bootloader 交接 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——看门狗与 Bootloader 交接（R06-007） |
| [r06-cross-peripheral-porting-008.md](./r06-cross-peripheral-porting-008.md) | 移植/验证 | cross-peripheral | 调度与实时性：优先级天花板协议 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——优先级天花板协议（R06-008） |
| [r06-cross-peripheral-porting-009.md](./r06-cross-peripheral-porting-009.md) | 移植/验证 | cross-peripheral | RTOS 内核与并发：RTOS 中断安全 API 规则 | 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——RTOS 中断安全 API 规则（R06-009） |
| [r06-cross-pin-pinout-001.md](./r06-cross-pin-pinout-001.md) | 引脚映射 | cross-pin | 看门狗与复位安全：看门狗状态查询与复位原因 | 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：看门狗状态查询与复位原因（ESP32-S3 ↔ ESP32-C3 · R06-001） |
| [r06-cross-pin-pinout-002.md](./r06-cross-pin-pinout-002.md) | 引脚映射 | cross-pin | 调度与实时性：CPU 隔离与中断亲和 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：CPU 隔离与中断亲和（ESP32-S3 ↔ STM32F4 · R06-002） |
| [r06-cross-pin-pinout-003.md](./r06-cross-pin-pinout-003.md) | 引脚映射 | cross-pin | RTOS 内核与并发：RTOS 线程与信号量对照 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：RTOS 线程与信号量对照（ESP32-S3 ↔ STM32F1 · R06-003） |
| [r06-cross-pin-pinout-004.md](./r06-cross-pin-pinout-004.md) | 引脚映射 | cross-pin | 中断优先级与响应：中断优先级反转与屏蔽 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：中断优先级反转与屏蔽（ESP32-S3 ↔ STM32G4 · R06-004） |
| [r06-cross-pin-pinout-005.md](./r06-cross-pin-pinout-005.md) | 引脚映射 | cross-pin | 时钟树与定时源：RTC 日历与闹钟唤醒 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：RTC 日历与闹钟唤醒（ESP32-S3 ↔ STM32L4/L4+ · R06-005） |
| [r06-cross-pin-pinout-006.md](./r06-cross-pin-pinout-006.md) | 引脚映射 | cross-pin | 看门狗与复位安全：看门狗控制/重载寄存器 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：看门狗控制/重载寄存器（ESP32-S3 ↔ RP2040 · R06-006） |
| [r06-cross-pin-pinout-007.md](./r06-cross-pin-pinout-007.md) | 引脚映射 | cross-pin | 调度与实时性：栈水位与任务栈规划 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：栈水位与任务栈规划（ESP32-S3 ↔ RP2350 · R06-007） |
| [r06-cross-pin-periph-001.md](./r06-cross-pin-periph-001.md) | 外设/寄存器 | cross-pin | 看门狗与复位安全：看门狗控制/重载寄存器 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：看门狗控制/重载寄存器（ESP32-S3 ↔ STC8 · R06-001） |
| [r06-cross-pin-periph-002.md](./r06-cross-pin-periph-002.md) | 外设/寄存器 | cross-pin | 调度与实时性：栈水位与任务栈规划 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：栈水位与任务栈规划（ESP32-S3 ↔ MSP430G2 LaunchPad · R06-002） |
| [r06-cross-pin-periph-003.md](./r06-cross-pin-periph-003.md) | 外设/寄存器 | cross-pin | RTOS 内核与并发：RTOS 任务看门狗集成 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：RTOS 任务看门狗集成（ESP32-S3 ↔ MSP430F5529 · R06-003） |
| [r06-cross-pin-periph-004.md](./r06-cross-pin-periph-004.md) | 外设/寄存器 | cross-pin | 中断优先级与响应：按键中断与任务通知 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：按键中断与任务通知（ESP32-S3 ↔ 树莓派 5 · R06-004） |
| [r06-cross-pin-periph-005.md](./r06-cross-pin-periph-005.md) | 外设/寄存器 | cross-pin | 时钟树与定时源：时钟故障与复位标志 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：时钟故障与复位标志（ESP32-S3 ↔ RK3568 · R06-005） |
| [r06-cross-pin-periph-006.md](./r06-cross-pin-periph-006.md) | 外设/寄存器 | cross-pin | 看门狗与复位安全：独立看门狗超时计算 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：独立看门狗超时计算（ESP32-S3 ↔ 全志 H3 · R06-006） |
| [r06-cross-pin-periph-007.md](./r06-cross-pin-periph-007.md) | 外设/寄存器 | cross-pin | 调度与实时性：优先级调度与就绪队列 | 跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：优先级调度与就绪队列（ESP32 classic ↔ ESP32-C3 · R06-007） |
| [r06-cross-pin-wiring-001.md](./r06-cross-pin-wiring-001.md) | 模块接线 | cross-pin | 调度与实时性：死锁与锁顺序 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：死锁与锁顺序（ESP32 classic ↔ nRF52 · R06-001） |
| [r06-cross-pin-wiring-002.md](./r06-cross-pin-wiring-002.md) | 模块接线 | cross-pin | RTOS 内核与并发：RTOS 运行统计与追踪 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：RTOS 运行统计与追踪（ESP32 classic ↔ nRF5340 · R06-002） |
| [r06-cross-pin-wiring-003.md](./r06-cross-pin-wiring-003.md) | 模块接线 | cross-pin | 中断优先级与响应：中断向量命名与启动文件 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54L15 模块接线速查表：中断向量命名与启动文件（ESP32 classic ↔ nRF54L15 · R06-003） |
| [r06-cross-pin-wiring-004.md](./r06-cross-pin-wiring-004.md) | 模块接线 | cross-pin | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ ATmega328P · R06-004） |
| [r06-cross-pin-wiring-005.md](./r06-cross-pin-wiring-005.md) | 模块接线 | cross-pin | 看门狗与复位安全：窗口看门狗与刷新窗口 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：窗口看门狗与刷新窗口（ESP32 classic ↔ ATtiny · R06-005） |
| [r06-cross-pin-wiring-006.md](./r06-cross-pin-wiring-006.md) | 模块接线 | cross-pin | 调度与实时性：速率单调调度 RMS | 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：速率单调调度 RMS（ESP32 classic ↔ 经典 8051 · R06-006） |
| [r06-cross-pin-toolchain-001.md](./r06-cross-pin-toolchain-001.md) | 工具链命令 | cross-pin | RTOS 内核与并发：任务栈大小与高水位线 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：任务栈大小与高水位线（ESP32-C3 ↔ STM32F1 · R06-001） |
| [r06-cross-pin-toolchain-002.md](./r06-cross-pin-toolchain-002.md) | 工具链命令 | cross-pin | 中断优先级与响应：中断嵌套与优先级屏蔽 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：中断嵌套与优先级屏蔽（ESP32-C3 ↔ STM32G4 · R06-002） |
| [r06-cross-pin-toolchain-003.md](./r06-cross-pin-toolchain-003.md) | 工具链命令 | cross-pin | 时钟树与定时源：RTC 时钟源与低频时钟校准 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：RTC 时钟源与低频时钟校准（ESP32-C3 ↔ STM32L4/L4+ · R06-003） |
| [r06-cross-pin-toolchain-004.md](./r06-cross-pin-toolchain-004.md) | 工具链命令 | cross-pin | 看门狗与复位安全：看门狗复位标志与原因 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：看门狗复位标志与原因（ESP32-C3 ↔ RP2040 · R06-004） |
| [r06-cross-pin-toolchain-005.md](./r06-cross-pin-toolchain-005.md) | 工具链命令 | cross-pin | 调度与实时性：CPU 负载与空闲任务统计 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：CPU 负载与空闲任务统计（ESP32-C3 ↔ RP2350 · R06-005） |
| [r06-cross-pin-toolchain-006.md](./r06-cross-pin-toolchain-006.md) | 工具链命令 | cross-pin | RTOS 内核与并发：事件组与多任务同步 | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：事件组与多任务同步（ESP32-C3 ↔ nRF52 · R06-006） |
| [r06-cross-pin-error-001.md](./r06-cross-pin-error-001.md) | 错误码 | cross-pin | 中断优先级与响应：GPIO 中断去抖与清除 | 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：GPIO 中断去抖与清除（ESP32-C3 ↔ MSP430F5529 · R06-001） |
| [r06-cross-pin-error-002.md](./r06-cross-pin-error-002.md) | 错误码 | cross-pin | 时钟树与定时源：低功耗定时器时钟源 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 5 错误码速查表：低功耗定时器时钟源（ESP32-C3 ↔ 树莓派 5 · R06-002） |
| [r06-cross-pin-error-003.md](./r06-cross-pin-error-003.md) | 错误码 | cross-pin | 看门狗与复位安全：外部看门狗监控芯片 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568 错误码速查表：外部看门狗监控芯片（ESP32-C3 ↔ RK3568 · R06-003） |
| [r06-cross-pin-error-004.md](./r06-cross-pin-error-004.md) | 错误码 | cross-pin | 调度与实时性：事件驱动任务拆分 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3 错误码速查表：事件驱动任务拆分（ESP32-C3 ↔ 全志 H3 · R06-004） |
| [r06-cross-pin-error-005.md](./r06-cross-pin-error-005.md) | 错误码 | cross-pin | RTOS 内核与并发：空闲任务与空闲钩子 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：空闲任务与空闲钩子（STM32F4 ↔ STM32F1 · R06-005） |
| [r06-cross-pin-error-006.md](./r06-cross-pin-error-006.md) | 错误码 | cross-pin | 中断优先级与响应：软件中断/异常与上下文切换机制 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32G4 错误码速查表：软件中断/异常与上下文切换机制（STM32F4 ↔ STM32G4 · R06-006） |
| [r06-cross-pin-error-007.md](./r06-cross-pin-error-007.md) | 错误码 | cross-pin | 时钟树与定时源：双核时钟域与门控 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：双核时钟域与门控（STM32F4 ↔ STM32L4/L4+ · R06-007） |
| [r06-cross-pin-api-001.md](./r06-cross-pin-api-001.md) | API 对照 | cross-pin | RTOS 内核与并发：任务通知替代队列 | 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：任务通知替代队列（STM32F4 ↔ ATtiny · R06-001） |
| [r06-cross-pin-api-002.md](./r06-cross-pin-api-002.md) | API 对照 | cross-pin | 中断优先级与响应：中断标志清除与重复进入 | 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：中断标志清除与重复进入（STM32F4 ↔ 经典 8051 · R06-002） |
| [r06-cross-pin-api-003.md](./r06-cross-pin-api-003.md) | API 对照 | cross-pin | 时钟树与定时源：定时器预分频与计数周期 | 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：定时器预分频与计数周期（STM32F4 ↔ STC8 · R06-003） |
| [r06-cross-pin-api-004.md](./r06-cross-pin-api-004.md) | API 对照 | cross-pin | 看门狗与复位安全：看门狗在 Tickless 下的处理 | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：看门狗在 Tickless 下的处理（STM32F4 ↔ MSP430G2 LaunchPad · R06-004） |
| [r06-cross-pin-api-005.md](./r06-cross-pin-api-005.md) | API 对照 | cross-pin | 调度与实时性：SMP 负载均衡与绑核 | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：SMP 负载均衡与绑核（STM32F4 ↔ MSP430F5529 · R06-005） |
| [r06-cross-pin-api-006.md](./r06-cross-pin-api-006.md) | API 对照 | cross-pin | RTOS 内核与并发：RTOS 堆方案与内存预算 | 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 5 API 对照速查表：RTOS 堆方案与内存预算（STM32F4 ↔ 树莓派 5 · R06-006） |
| [r06-cross-pin-api-007.md](./r06-cross-pin-api-007.md) | API 对照 | cross-pin | 中断优先级与响应：外部中断控制器与向量表 | 跨平台引脚复用与电气｜STM32F4 ↔ RK3568 API 对照速查表：外部中断控制器与向量表（STM32F4 ↔ RK3568 · R06-007） |
| [r06-cross-pin-api-008.md](./r06-cross-pin-api-008.md) | API 对照 | cross-pin | 时钟树与定时源：时钟源与硬件定时器对照 | 跨平台引脚复用与电气｜STM32F4 ↔ 全志 H3 API 对照速查表：时钟源与硬件定时器对照（STM32F4 ↔ 全志 H3 · R06-008） |
| [r06-cross-pin-api-009.md](./r06-cross-pin-api-009.md) | API 对照 | cross-pin | 看门狗与复位安全：看门狗间隔定时模式 | 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：看门狗间隔定时模式（STM32F1 ↔ STM32G4 · R06-009） |
| [r06-cross-pin-porting-001.md](./r06-cross-pin-porting-001.md) | 移植/验证 | cross-pin | 时钟树与定时源：RTC 日历与闹钟唤醒 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——RTC 日历与闹钟唤醒（R06-001） |
| [r06-cross-pin-porting-002.md](./r06-cross-pin-porting-002.md) | 移植/验证 | cross-pin | 看门狗与复位安全：看门狗控制/重载寄存器 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——看门狗控制/重载寄存器（R06-002） |
| [r06-cross-pin-porting-003.md](./r06-cross-pin-porting-003.md) | 移植/验证 | cross-pin | 调度与实时性：栈水位与任务栈规划 | 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——栈水位与任务栈规划（R06-003） |
| [r06-cross-pin-porting-004.md](./r06-cross-pin-porting-004.md) | 移植/验证 | cross-pin | RTOS 内核与并发：RTOS 任务看门狗集成 | 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——RTOS 任务看门狗集成（R06-004） |
| [r06-cross-pin-porting-005.md](./r06-cross-pin-porting-005.md) | 移植/验证 | cross-pin | 中断优先级与响应：按键中断与任务通知 | 跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——按键中断与任务通知（R06-005） |
| [r06-cross-pin-porting-006.md](./r06-cross-pin-porting-006.md) | 移植/验证 | cross-pin | 时钟树与定时源：时钟故障与复位标志 | 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——时钟故障与复位标志（R06-006） |
| [r06-cross-pin-porting-007.md](./r06-cross-pin-porting-007.md) | 移植/验证 | cross-pin | 看门狗与复位安全：独立看门狗超时计算 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——独立看门狗超时计算（R06-007） |
| [r06-cross-pin-porting-008.md](./r06-cross-pin-porting-008.md) | 移植/验证 | cross-pin | 调度与实时性：优先级调度与就绪队列 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——优先级调度与就绪队列（R06-008） |
| [r06-cross-porting-pinout-001.md](./r06-cross-porting-pinout-001.md) | 引脚映射 | cross-porting | 时钟树与定时源：RTC 时钟源与低频时钟校准 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32F1 引脚映射速查表：RTC 时钟源与低频时钟校准（ESP32-S3 ↔ STM32F1 · R06-001） |
| [r06-cross-porting-pinout-002.md](./r06-cross-porting-pinout-002.md) | 引脚映射 | cross-porting | 看门狗与复位安全：看门狗复位标志与原因 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：看门狗复位标志与原因（ESP32-S3 ↔ STM32G4 · R06-002） |
| [r06-cross-porting-pinout-003.md](./r06-cross-porting-pinout-003.md) | 引脚映射 | cross-porting | 调度与实时性：CPU 负载与空闲任务统计 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CPU 负载与空闲任务统计（ESP32-S3 ↔ STM32L4/L4+ · R06-003） |
| [r06-cross-porting-pinout-004.md](./r06-cross-porting-pinout-004.md) | 引脚映射 | cross-porting | RTOS 内核与并发：事件组与多任务同步 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：事件组与多任务同步（ESP32-S3 ↔ RP2040 · R06-004） |
| [r06-cross-porting-pinout-005.md](./r06-cross-porting-pinout-005.md) | 引脚映射 | cross-porting | 中断优先级与响应：定时器更新与比较中断 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：定时器更新与比较中断（ESP32-S3 ↔ RP2350 · R06-005） |
| [r06-cross-porting-pinout-006.md](./r06-cross-porting-pinout-006.md) | 引脚映射 | cross-porting | 时钟树与定时源：看门狗独立时钟偏差 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：看门狗独立时钟偏差（ESP32-S3 ↔ nRF52 · R06-006） |
| [r06-cross-porting-pinout-007.md](./r06-cross-porting-pinout-007.md) | 引脚映射 | cross-porting | 看门狗与复位安全：看门狗超时与低频时钟公差 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：看门狗超时与低频时钟公差（ESP32-S3 ↔ nRF5340 · R06-007） |
| [r06-cross-porting-pinout-008.md](./r06-cross-porting-pinout-008.md) | 引脚映射 | cross-porting | 调度与实时性：看门狗与调度健康监控 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：看门狗与调度健康监控（ESP32-S3 ↔ nRF54L15 · R06-008） |
| [r06-cross-porting-periph-001.md](./r06-cross-porting-periph-001.md) | 外设/寄存器 | cross-porting | 调度与实时性：栈水位与任务栈规划 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：栈水位与任务栈规划（ESP32-S3 ↔ MSP430F5529 · R06-001） |
| [r06-cross-porting-periph-002.md](./r06-cross-porting-periph-002.md) | 外设/寄存器 | cross-porting | RTOS 内核与并发：RTOS 任务看门狗集成 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：RTOS 任务看门狗集成（ESP32-S3 ↔ 树莓派 5 · R06-002） |
| [r06-cross-porting-periph-003.md](./r06-cross-porting-periph-003.md) | 外设/寄存器 | cross-porting | 中断优先级与响应：按键中断与任务通知 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：按键中断与任务通知（ESP32-S3 ↔ RK3568 · R06-003） |
| [r06-cross-porting-periph-004.md](./r06-cross-porting-periph-004.md) | 外设/寄存器 | cross-porting | 时钟树与定时源：时钟故障与复位标志 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：时钟故障与复位标志（ESP32-S3 ↔ 全志 H3 · R06-004） |
| [r06-cross-porting-periph-005.md](./r06-cross-porting-periph-005.md) | 外设/寄存器 | cross-porting | 看门狗与复位安全：独立看门狗超时计算 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：独立看门狗超时计算（ESP32 classic ↔ ESP32-C3 · R06-005） |
| [r06-cross-porting-periph-006.md](./r06-cross-porting-periph-006.md) | 外设/寄存器 | cross-porting | 调度与实时性：优先级调度与就绪队列 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：优先级调度与就绪队列（ESP32 classic ↔ STM32F4 · R06-006） |
| [r06-cross-porting-periph-007.md](./r06-cross-porting-periph-007.md) | 外设/寄存器 | cross-porting | RTOS 内核与并发：任务栈大小与高水位线 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：任务栈大小与高水位线（ESP32 classic ↔ STM32F1 · R06-007） |
| [r06-cross-porting-periph-008.md](./r06-cross-porting-periph-008.md) | 外设/寄存器 | cross-porting | 中断优先级与响应：中断嵌套与优先级屏蔽 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：中断嵌套与优先级屏蔽（ESP32 classic ↔ STM32G4 · R06-008） |
| [r06-cross-porting-periph-009.md](./r06-cross-porting-periph-009.md) | 外设/寄存器 | cross-porting | 时钟树与定时源：RTC 时钟源与低频时钟校准 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：RTC 时钟源与低频时钟校准（ESP32 classic ↔ STM32L4/L4+ · R06-009） |
| [r06-cross-porting-wiring-001.md](./r06-cross-porting-wiring-001.md) | 模块接线 | cross-porting | 调度与实时性：调度延迟与抖动测量方法 | 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：调度延迟与抖动测量方法（ESP32 classic ↔ nRF54L15 · R06-001） |
| [r06-cross-porting-wiring-002.md](./r06-cross-porting-wiring-002.md) | 模块接线 | cross-porting | RTOS 内核与并发：RTOS IPC 与消息缓冲对照 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：RTOS IPC 与消息缓冲对照（ESP32 classic ↔ ATmega328P · R06-002） |
| [r06-cross-porting-wiring-003.md](./r06-cross-porting-wiring-003.md) | 模块接线 | cross-porting | 中断优先级与响应：硬件异常/故障现场定位 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：硬件异常/故障现场定位（ESP32 classic ↔ ATtiny · R06-003） |
| [r06-cross-porting-wiring-004.md](./r06-cross-porting-wiring-004.md) | 模块接线 | cross-porting | 时钟树与定时源：外部 32.768 kHz 晶振 | 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：外部 32.768 kHz 晶振（ESP32 classic ↔ 经典 8051 · R06-004） |
| [r06-cross-porting-wiring-005.md](./r06-cross-porting-wiring-005.md) | 模块接线 | cross-porting | 看门狗与复位安全：看门狗与 Bootloader 交接 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：看门狗与 Bootloader 交接（ESP32 classic ↔ STC8 · R06-005） |
| [r06-cross-porting-wiring-006.md](./r06-cross-porting-wiring-006.md) | 模块接线 | cross-porting | 调度与实时性：优先级天花板协议 | 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：优先级天花板协议（ESP32 classic ↔ MSP430G2 LaunchPad · R06-006） |
| [r06-cross-porting-toolchain-001.md](./r06-cross-porting-toolchain-001.md) | 工具链命令 | cross-porting | RTOS 内核与并发：静态创建任务与内存预算 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：静态创建任务与内存预算（ESP32-C3 ↔ STM32L4/L4+ · R06-001） |
| [r06-cross-porting-toolchain-002.md](./r06-cross-porting-toolchain-002.md) | 工具链命令 | cross-porting | 中断优先级与响应：中断延迟测量与抖动 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2040 工具链命令速查表：中断延迟测量与抖动（ESP32-C3 ↔ RP2040 · R06-002） |
| [r06-cross-porting-toolchain-003.md](./r06-cross-porting-toolchain-003.md) | 工具链命令 | cross-porting | 时钟树与定时源：系统节拍定时器时钟与重载值 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：系统节拍定时器时钟与重载值（ESP32-C3 ↔ RP2350 · R06-003） |
| [r06-cross-porting-toolchain-004.md](./r06-cross-porting-toolchain-004.md) | 工具链命令 | cross-porting | 看门狗与复位安全：RTC 看门狗与深睡 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：RTC 看门狗与深睡（ESP32-C3 ↔ nRF52 · R06-004） |
| [r06-cross-porting-toolchain-005.md](./r06-cross-porting-toolchain-005.md) | 工具链命令 | cross-porting | 调度与实时性：上下文切换时间测量 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：上下文切换时间测量（ESP32-C3 ↔ nRF5340 · R06-005） |
| [r06-cross-porting-toolchain-006.md](./r06-cross-porting-toolchain-006.md) | 工具链命令 | cross-porting | RTOS 内核与并发：递归互斥量与临界区 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：递归互斥量与临界区（ESP32-C3 ↔ nRF54L15 · R06-006） |
| [r06-cross-porting-toolchain-007.md](./r06-cross-porting-toolchain-007.md) | 工具链命令 | cross-porting | 中断优先级与响应：GPIO 中断去抖与清除 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：GPIO 中断去抖与清除（ESP32-C3 ↔ ATmega328P · R06-007） |
| [r06-cross-porting-error-001.md](./r06-cross-porting-error-001.md) | 错误码 | cross-porting | RTOS 内核与并发：流缓冲区与消息缓冲区 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568 错误码速查表：流缓冲区与消息缓冲区（ESP32-C3 ↔ RK3568 · R06-001） |
| [r06-cross-porting-error-002.md](./r06-cross-porting-error-002.md) | 错误码 | cross-porting | 中断优先级与响应：ISR 最小化与延迟处理 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3 错误码速查表：ISR 最小化与延迟处理（ESP32-C3 ↔ 全志 H3 · R06-002） |
| [r06-cross-porting-error-003.md](./r06-cross-porting-error-003.md) | 错误码 | cross-porting | 时钟树与定时源：晶振频偏与负载电容 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：晶振频偏与负载电容（STM32F4 ↔ STM32F1 · R06-003） |
| [r06-cross-porting-error-004.md](./r06-cross-porting-error-004.md) | 错误码 | cross-porting | 看门狗与复位安全：硬件看门狗设备与喂狗 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：硬件看门狗设备与喂狗（STM32F4 ↔ STM32G4 · R06-004） |
| [r06-cross-porting-error-005.md](./r06-cross-porting-error-005.md) | 错误码 | cross-porting | 调度与实时性：固定优先级抢占调度与时间片 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：固定优先级抢占调度与时间片（STM32F4 ↔ STM32L4/L4+ · R06-005） |
| [r06-cross-porting-error-006.md](./r06-cross-porting-error-006.md) | 错误码 | cross-porting | RTOS 内核与并发：SMP 双核任务绑核 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：SMP 双核任务绑核（STM32F4 ↔ RP2040 · R06-006） |
| [r06-cross-porting-error-007.md](./r06-cross-porting-error-007.md) | 错误码 | cross-porting | 中断优先级与响应：多核中断分发与亲和 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：多核中断分发与亲和（STM32F4 ↔ RP2350 · R06-007） |
| [r06-cross-porting-error-008.md](./r06-cross-porting-error-008.md) | 错误码 | cross-porting | 时钟树与定时源：动态频率与睡眠模式功耗权衡 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：动态频率与睡眠模式功耗权衡（STM32F4 ↔ nRF52 · R06-008） |
| [r06-cross-porting-error-009.md](./r06-cross-porting-error-009.md) | 错误码 | cross-porting | 看门狗与复位安全：看门狗控制寄存器喂狗 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：看门狗控制寄存器喂狗（STM32F4 ↔ nRF5340 · R06-009） |
| [r06-cross-porting-api-001.md](./r06-cross-porting-api-001.md) | API 对照 | cross-porting | 调度与实时性：调度追踪与运行统计 | 跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：调度追踪与运行统计（STM32F4 ↔ STC8 · R06-001） |
| [r06-cross-porting-api-002.md](./r06-cross-porting-api-002.md) | API 对照 | cross-porting | RTOS 内核与并发：RTOS 任务创建与优先级 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：RTOS 任务创建与优先级（STM32F4 ↔ MSP430G2 LaunchPad · R06-002） |
| [r06-cross-porting-api-003.md](./r06-cross-porting-api-003.md) | API 对照 | cross-porting | 中断优先级与响应：抢占与子优先级配置 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：抢占与子优先级配置（STM32F4 ↔ MSP430F5529 · R06-003） |
| [r06-cross-porting-api-004.md](./r06-cross-porting-api-004.md) | API 对照 | cross-porting | 时钟树与定时源：总线分频与定时器时钟换算 | 跨平台移植指南+验证清单｜STM32F4 ↔ 树莓派 5 API 对照速查表：总线分频与定时器时钟换算（STM32F4 ↔ 树莓派 5 · R06-004） |
| [r06-cross-porting-api-005.md](./r06-cross-porting-api-005.md) | API 对照 | cross-porting | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台移植指南+验证清单｜STM32F4 ↔ RK3568 API 对照速查表：中断看门狗与关中断检测（STM32F4 ↔ RK3568 · R06-005） |
| [r06-cross-porting-api-006.md](./r06-cross-porting-api-006.md) | API 对照 | cross-porting | 调度与实时性：优先级反转与继承 | 跨平台移植指南+验证清单｜STM32F4 ↔ 全志 H3 API 对照速查表：优先级反转与继承（STM32F4 ↔ 全志 H3 · R06-006） |
| [r06-cross-porting-api-007.md](./r06-cross-porting-api-007.md) | API 对照 | cross-porting | RTOS 内核与并发：互斥量与优先级继承 | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：互斥量与优先级继承（STM32F1 ↔ STM32G4 · R06-007） |
| [r06-cross-porting-api-008.md](./r06-cross-porting-api-008.md) | API 对照 | cross-porting | 中断优先级与响应：外部中断映射与触发沿 | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：外部中断映射与触发沿（STM32F1 ↔ STM32L4/L4+ · R06-008） |
| [r06-cross-porting-api-009.md](./r06-cross-porting-api-009.md) | API 对照 | cross-porting | 时钟树与定时源：时钟输出引脚与频率测量 | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：时钟输出引脚与频率测量（STM32F1 ↔ RP2040 · R06-009） |
| [r06-cross-porting-api-010.md](./r06-cross-porting-api-010.md) | API 对照 | cross-porting | 看门狗与复位安全：低优先级任务喂狗风险 | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：低优先级任务喂狗风险（STM32F1 ↔ RP2350 · R06-010） |
| [r06-cross-porting-api-011.md](./r06-cross-porting-api-011.md) | API 对照 | cross-porting | 调度与实时性：协同式调度与状态机 | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：协同式调度与状态机（STM32F1 ↔ nRF52 · R06-011） |
| [r06-cross-porting-porting-001.md](./r06-cross-porting-porting-001.md) | 移植/验证 | cross-porting | 时钟树与定时源：总线分频与定时器时钟换算 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——总线分频与定时器时钟换算（R06-001） |
| [r06-cross-porting-porting-002.md](./r06-cross-porting-porting-002.md) | 移植/验证 | cross-porting | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——中断看门狗与关中断检测（R06-002） |
| [r06-cross-porting-porting-003.md](./r06-cross-porting-porting-003.md) | 移植/验证 | cross-porting | 调度与实时性：优先级反转与继承 | 跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——优先级反转与继承（R06-003） |
| [r06-cross-porting-porting-004.md](./r06-cross-porting-porting-004.md) | 移植/验证 | cross-porting | RTOS 内核与并发：互斥量与优先级继承 | 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——互斥量与优先级继承（R06-004） |
| [r06-cross-porting-porting-005.md](./r06-cross-porting-porting-005.md) | 移植/验证 | cross-porting | 中断优先级与响应：外部中断映射与触发沿 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外部中断映射与触发沿（R06-005） |
| [r06-cross-porting-porting-006.md](./r06-cross-porting-porting-006.md) | 移植/验证 | cross-porting | 时钟树与定时源：时钟输出引脚与频率测量 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——时钟输出引脚与频率测量（R06-006） |
| [r06-cross-porting-porting-007.md](./r06-cross-porting-porting-007.md) | 移植/验证 | cross-porting | 看门狗与复位安全：低优先级任务喂狗风险 | 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——低优先级任务喂狗风险（R06-007） |
| [r06-cross-porting-porting-008.md](./r06-cross-porting-porting-008.md) | 移植/验证 | cross-porting | 调度与实时性：协同式调度与状态机 | 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——协同式调度与状态机（R06-008） |
| [r06-cross-porting-porting-009.md](./r06-cross-porting-porting-009.md) | 移植/验证 | cross-porting | RTOS 内核与并发：软件定时器与定时器服务任务 | 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——软件定时器与定时器服务任务（R06-009） |
| [r06-cross-porting-porting-010.md](./r06-cross-porting-porting-010.md) | 移植/验证 | cross-porting | 中断优先级与响应：RTOS 中断优先级上限 | 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——RTOS 中断优先级上限（R06-010） |
| [r06-cross-toolchain-pinout-001.md](./r06-cross-toolchain-pinout-001.md) | 引脚映射 | cross-toolchain | 看门狗与复位安全：窗口看门狗与刷新窗口 | 跨平台工具链命令｜ESP32-S3 ↔ STM32F1 引脚映射速查表：窗口看门狗与刷新窗口（ESP32-S3 ↔ STM32F1 · R06-001） |
| [r06-cross-toolchain-pinout-002.md](./r06-cross-toolchain-pinout-002.md) | 引脚映射 | cross-toolchain | 调度与实时性：速率单调调度 RMS | 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：速率单调调度 RMS（ESP32-S3 ↔ STM32G4 · R06-002） |
| [r06-cross-toolchain-pinout-003.md](./r06-cross-toolchain-pinout-003.md) | 引脚映射 | cross-toolchain | RTOS 内核与并发：队列长度与阻塞超时 | 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：队列长度与阻塞超时（ESP32-S3 ↔ STM32L4/L4+ · R06-003） |
| [r06-cross-toolchain-pinout-004.md](./r06-cross-toolchain-pinout-004.md) | 引脚映射 | cross-toolchain | 中断优先级与响应：全局中断屏蔽与临界区保护 | 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：全局中断屏蔽与临界区保护（ESP32-S3 ↔ RP2040 · R06-004） |
| [r06-cross-toolchain-pinout-005.md](./r06-cross-toolchain-pinout-005.md) | 引脚映射 | cross-toolchain | 时钟树与定时源：多速内部时钟源（按型号） | 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：多速内部时钟源（按型号）（ESP32-S3 ↔ RP2350 · R06-005） |
| [r06-cross-toolchain-pinout-006.md](./r06-cross-toolchain-pinout-006.md) | 引脚映射 | cross-toolchain | 看门狗与复位安全：看门狗预警与早期唤醒中断 | 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：看门狗预警与早期唤醒中断（ESP32-S3 ↔ nRF52 · R06-006） |
| [r06-cross-toolchain-periph-001.md](./r06-cross-toolchain-periph-001.md) | 外设/寄存器 | cross-toolchain | RTOS 内核与并发：静态创建任务与内存预算 | 跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：静态创建任务与内存预算（ESP32-S3 ↔ MSP430F5529 · R06-001） |
| [r06-cross-toolchain-periph-002.md](./r06-cross-toolchain-periph-002.md) | 外设/寄存器 | cross-toolchain | 中断优先级与响应：中断延迟测量与抖动 | 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：中断延迟测量与抖动（ESP32-S3 ↔ 树莓派 5 · R06-002） |
| [r06-cross-toolchain-periph-003.md](./r06-cross-toolchain-periph-003.md) | 外设/寄存器 | cross-toolchain | 时钟树与定时源：系统节拍定时器时钟与重载值 | 跨平台工具链命令｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：系统节拍定时器时钟与重载值（ESP32-S3 ↔ RK3568 · R06-003） |
| [r06-cross-toolchain-periph-004.md](./r06-cross-toolchain-periph-004.md) | 外设/寄存器 | cross-toolchain | 看门狗与复位安全：RTC 看门狗与深睡 | 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：RTC 看门狗与深睡（ESP32-S3 ↔ 全志 H3 · R06-004） |
| [r06-cross-toolchain-periph-005.md](./r06-cross-toolchain-periph-005.md) | 外设/寄存器 | cross-toolchain | 调度与实时性：上下文切换时间测量 | 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：上下文切换时间测量（ESP32 classic ↔ ESP32-C3 · R06-005） |
| [r06-cross-toolchain-periph-006.md](./r06-cross-toolchain-periph-006.md) | 外设/寄存器 | cross-toolchain | RTOS 内核与并发：递归互斥量与临界区 | 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：递归互斥量与临界区（ESP32 classic ↔ STM32F4 · R06-006） |
| [r06-cross-toolchain-periph-007.md](./r06-cross-toolchain-periph-007.md) | 外设/寄存器 | cross-toolchain | 中断优先级与响应：GPIO 中断去抖与清除 | 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：GPIO 中断去抖与清除（ESP32 classic ↔ STM32F1 · R06-007） |
| [r06-cross-toolchain-wiring-001.md](./r06-cross-toolchain-wiring-001.md) | 模块接线 | cross-toolchain | 看门狗与复位安全：看门狗复位后的状态恢复 | 跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：看门狗复位后的状态恢复（ESP32 classic ↔ nRF54L15 · R06-001） |
| [r06-cross-toolchain-wiring-002.md](./r06-cross-toolchain-wiring-002.md) | 模块接线 | cross-toolchain | 调度与实时性：调度追踪与运行统计 | 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：调度追踪与运行统计（ESP32 classic ↔ ATmega328P · R06-002） |
| [r06-cross-toolchain-wiring-003.md](./r06-cross-toolchain-wiring-003.md) | 模块接线 | cross-toolchain | RTOS 内核与并发：RTOS 任务创建与优先级 | 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：RTOS 任务创建与优先级（ESP32 classic ↔ ATtiny · R06-003） |
| [r06-cross-toolchain-wiring-004.md](./r06-cross-toolchain-wiring-004.md) | 模块接线 | cross-toolchain | 中断优先级与响应：抢占与子优先级配置 | 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：抢占与子优先级配置（ESP32 classic ↔ 经典 8051 · R06-004） |
| [r06-cross-toolchain-wiring-005.md](./r06-cross-toolchain-wiring-005.md) | 模块接线 | cross-toolchain | 时钟树与定时源：总线分频与定时器时钟换算 | 跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：总线分频与定时器时钟换算（ESP32 classic ↔ STC8 · R06-005） |
| [r06-cross-toolchain-toolchain-001.md](./r06-cross-toolchain-toolchain-001.md) | 工具链命令 | cross-toolchain | 中断优先级与响应：外部中断控制器与向量表 | 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：外部中断控制器与向量表（ESP32-C3 ↔ STM32L4/L4+ · R06-001） |
| [r06-cross-toolchain-toolchain-002.md](./r06-cross-toolchain-toolchain-002.md) | 工具链命令 | cross-toolchain | 时钟树与定时源：时钟源与硬件定时器对照 | 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：时钟源与硬件定时器对照（ESP32-C3 ↔ RP2040 · R06-002） |
| [r06-cross-toolchain-toolchain-003.md](./r06-cross-toolchain-toolchain-003.md) | 工具链命令 | cross-toolchain | 看门狗与复位安全：看门狗间隔定时模式 | 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：看门狗间隔定时模式（ESP32-C3 ↔ RP2350 · R06-003） |
| [r06-cross-toolchain-toolchain-004.md](./r06-cross-toolchain-toolchain-004.md) | 工具链命令 | cross-toolchain | 调度与实时性：调度延迟与抖动测量方法 | 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：调度延迟与抖动测量方法（ESP32-C3 ↔ nRF52 · R06-004） |
| [r06-cross-toolchain-toolchain-005.md](./r06-cross-toolchain-toolchain-005.md) | 工具链命令 | cross-toolchain | RTOS 内核与并发：RTOS IPC 与消息缓冲对照 | 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：RTOS IPC 与消息缓冲对照（ESP32-C3 ↔ nRF5340 · R06-005） |
| [r06-cross-toolchain-toolchain-006.md](./r06-cross-toolchain-toolchain-006.md) | 工具链命令 | cross-toolchain | 中断优先级与响应：硬件异常/故障现场定位 | 跨平台工具链命令｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：硬件异常/故障现场定位（ESP32-C3 ↔ nRF54L15 · R06-006） |
| [r06-cross-toolchain-error-001.md](./r06-cross-toolchain-error-001.md) | 错误码 | cross-toolchain | 调度与实时性：看门狗与调度健康监控 | 跨平台工具链命令｜ESP32-C3 ↔ RK3568 错误码速查表：看门狗与调度健康监控（ESP32-C3 ↔ RK3568 · R06-001） |
| [r06-cross-toolchain-error-002.md](./r06-cross-toolchain-error-002.md) | 错误码 | cross-toolchain | RTOS 内核与并发：Tickless Idle 低功耗节拍 | 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3 错误码速查表：Tickless Idle 低功耗节拍（ESP32-C3 ↔ 全志 H3 · R06-002） |
| [r06-cross-toolchain-error-003.md](./r06-cross-toolchain-error-003.md) | 错误码 | cross-toolchain | 中断优先级与响应：中断优先级与任务唤醒分发 | 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：中断优先级与任务唤醒分发（STM32F4 ↔ STM32F1 · R06-003） |
| [r06-cross-toolchain-error-004.md](./r06-cross-toolchain-error-004.md) | 错误码 | cross-toolchain | 时钟树与定时源：时钟门控与外设使能 | 跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：时钟门控与外设使能（STM32F4 ↔ STM32G4 · R06-004） |
| [r06-cross-toolchain-error-005.md](./r06-cross-toolchain-error-005.md) | 错误码 | cross-toolchain | 看门狗与复位安全：看门狗超时与睡眠唤醒 | 跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：看门狗超时与睡眠唤醒（STM32F4 ↔ STM32L4/L4+ · R06-005） |
| [r06-cross-toolchain-error-006.md](./r06-cross-toolchain-error-006.md) | 错误码 | cross-toolchain | 调度与实时性：优先级与亲和性实验方法 | 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：优先级与亲和性实验方法（STM32F4 ↔ RP2040 · R06-006） |
| [r06-cross-toolchain-error-007.md](./r06-cross-toolchain-error-007.md) | 错误码 | cross-toolchain | RTOS 内核与并发：静态并发模型与状态机对照 | 跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：静态并发模型与状态机对照（STM32F4 ↔ RP2350 · R06-007） |
| [r06-cross-toolchain-api-001.md](./r06-cross-toolchain-api-001.md) | API 对照 | cross-toolchain | RTOS 内核与并发：任务栈大小与高水位线 | 跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：任务栈大小与高水位线（STM32F4 ↔ STC8 · R06-001） |
| [r06-cross-toolchain-api-002.md](./r06-cross-toolchain-api-002.md) | API 对照 | cross-toolchain | 中断优先级与响应：中断嵌套与优先级屏蔽 | 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：中断嵌套与优先级屏蔽（STM32F4 ↔ MSP430G2 LaunchPad · R06-002） |
| [r06-cross-toolchain-api-003.md](./r06-cross-toolchain-api-003.md) | API 对照 | cross-toolchain | 时钟树与定时源：RTC 时钟源与低频时钟校准 | 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：RTC 时钟源与低频时钟校准（STM32F4 ↔ MSP430F5529 · R06-003） |
| [r06-cross-toolchain-api-004.md](./r06-cross-toolchain-api-004.md) | API 对照 | cross-toolchain | 看门狗与复位安全：看门狗复位标志与原因 | 跨平台工具链命令｜STM32F4 ↔ 树莓派 5 API 对照速查表：看门狗复位标志与原因（STM32F4 ↔ 树莓派 5 · R06-004） |
| [r06-cross-toolchain-api-005.md](./r06-cross-toolchain-api-005.md) | API 对照 | cross-toolchain | 调度与实时性：CPU 负载与空闲任务统计 | 跨平台工具链命令｜STM32F4 ↔ RK3568 API 对照速查表：CPU 负载与空闲任务统计（STM32F4 ↔ RK3568 · R06-005） |
| [r06-cross-toolchain-api-006.md](./r06-cross-toolchain-api-006.md) | API 对照 | cross-toolchain | RTOS 内核与并发：事件组与多任务同步 | 跨平台工具链命令｜STM32F4 ↔ 全志 H3 API 对照速查表：事件组与多任务同步（STM32F4 ↔ 全志 H3 · R06-006） |
| [r06-cross-toolchain-api-007.md](./r06-cross-toolchain-api-007.md) | API 对照 | cross-toolchain | 中断优先级与响应：定时器更新与比较中断 | 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：定时器更新与比较中断（STM32F1 ↔ STM32G4 · R06-007） |
| [r06-cross-toolchain-api-008.md](./r06-cross-toolchain-api-008.md) | API 对照 | cross-toolchain | 时钟树与定时源：看门狗独立时钟偏差 | 跨平台工具链命令｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：看门狗独立时钟偏差（STM32F1 ↔ STM32L4/L4+ · R06-008） |
| [r06-cross-toolchain-api-009.md](./r06-cross-toolchain-api-009.md) | API 对照 | cross-toolchain | 看门狗与复位安全：看门狗超时与低频时钟公差 | 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：看门狗超时与低频时钟公差（STM32F1 ↔ RP2040 · R06-009） |
| [r06-cross-toolchain-porting-001.md](./r06-cross-toolchain-porting-001.md) | 移植/验证 | cross-toolchain | RTOS 内核与并发：静态并发模型与状态机对照 | 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——静态并发模型与状态机对照（R06-001） |
| [r06-cross-toolchain-porting-002.md](./r06-cross-toolchain-porting-002.md) | 移植/验证 | cross-toolchain | 中断优先级与响应：共享中断与中断风暴 | 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——共享中断与中断风暴（R06-002） |
| [r06-cross-toolchain-porting-003.md](./r06-cross-toolchain-porting-003.md) | 移植/验证 | cross-toolchain | 时钟树与定时源：时钟树初始化顺序与回读 | 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——时钟树初始化顺序与回读（R06-003） |
| [r06-cross-toolchain-porting-004.md](./r06-cross-toolchain-porting-004.md) | 移植/验证 | cross-toolchain | 看门狗与复位安全：看门狗启动与关闭顺序 | 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——看门狗启动与关闭顺序（R06-004） |
| [r06-cross-toolchain-porting-005.md](./r06-cross-toolchain-porting-005.md) | 移植/验证 | cross-toolchain | 调度与实时性：死锁与锁顺序 | 跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——死锁与锁顺序（R06-005） |
| [r06-cross-toolchain-porting-006.md](./r06-cross-toolchain-porting-006.md) | 移植/验证 | cross-toolchain | RTOS 内核与并发：RTOS 运行统计与追踪 | 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——RTOS 运行统计与追踪（R06-006） |
| [r06-cross-toolchain-porting-007.md](./r06-cross-toolchain-porting-007.md) | 移植/验证 | cross-toolchain | 中断优先级与响应：中断向量命名与启动文件 | 跨平台工具链命令｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——中断向量命名与启动文件（R06-007） |
| [r06-cross-wiring-pinout-001.md](./r06-cross-wiring-pinout-001.md) | 引脚映射 | cross-wiring | RTOS 内核与并发：RTOS 任务创建与优先级 | 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：RTOS 任务创建与优先级（ESP32-S3 ↔ STM32F4 · R06-001） |
| [r06-cross-wiring-pinout-002.md](./r06-cross-wiring-pinout-002.md) | 引脚映射 | cross-wiring | 中断优先级与响应：抢占与子优先级配置 | 跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：抢占与子优先级配置（ESP32-S3 ↔ STM32F1 · R06-002） |
| [r06-cross-wiring-pinout-003.md](./r06-cross-wiring-pinout-003.md) | 引脚映射 | cross-wiring | 时钟树与定时源：总线分频与定时器时钟换算 | 跨平台模块接线｜ESP32-S3 ↔ STM32G4 引脚映射速查表：总线分频与定时器时钟换算（ESP32-S3 ↔ STM32G4 · R06-003） |
| [r06-cross-wiring-pinout-004.md](./r06-cross-wiring-pinout-004.md) | 引脚映射 | cross-wiring | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：中断看门狗与关中断检测（ESP32-S3 ↔ STM32L4/L4+ · R06-004） |
| [r06-cross-wiring-pinout-005.md](./r06-cross-wiring-pinout-005.md) | 引脚映射 | cross-wiring | 调度与实时性：优先级反转与继承 | 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：优先级反转与继承（ESP32-S3 ↔ RP2040 · R06-005） |
| [r06-cross-wiring-pinout-006.md](./r06-cross-wiring-pinout-006.md) | 引脚映射 | cross-wiring | RTOS 内核与并发：互斥量与优先级继承 | 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：互斥量与优先级继承（ESP32-S3 ↔ RP2350 · R06-006） |
| [r06-cross-wiring-periph-001.md](./r06-cross-wiring-periph-001.md) | 外设/寄存器 | cross-wiring | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：中断看门狗与关中断检测（ESP32-S3 ↔ MSP430G2 LaunchPad · R06-001） |
| [r06-cross-wiring-periph-002.md](./r06-cross-wiring-periph-002.md) | 外设/寄存器 | cross-wiring | 调度与实时性：优先级反转与继承 | 跨平台模块接线｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：优先级反转与继承（ESP32-S3 ↔ MSP430F5529 · R06-002） |
| [r06-cross-wiring-periph-003.md](./r06-cross-wiring-periph-003.md) | 外设/寄存器 | cross-wiring | RTOS 内核与并发：互斥量与优先级继承 | 跨平台模块接线｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：互斥量与优先级继承（ESP32-S3 ↔ 树莓派 5 · R06-003） |
| [r06-cross-wiring-periph-004.md](./r06-cross-wiring-periph-004.md) | 外设/寄存器 | cross-wiring | 中断优先级与响应：外部中断映射与触发沿 | 跨平台模块接线｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：外部中断映射与触发沿（ESP32-S3 ↔ RK3568 · R06-004） |
| [r06-cross-wiring-periph-005.md](./r06-cross-wiring-periph-005.md) | 外设/寄存器 | cross-wiring | 时钟树与定时源：时钟输出引脚与频率测量 | 跨平台模块接线｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：时钟输出引脚与频率测量（ESP32-S3 ↔ 全志 H3 · R06-005） |
| [r06-cross-wiring-periph-006.md](./r06-cross-wiring-periph-006.md) | 外设/寄存器 | cross-wiring | 看门狗与复位安全：低优先级任务喂狗风险 | 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：低优先级任务喂狗风险（ESP32 classic ↔ ESP32-C3 · R06-006） |
| [r06-cross-wiring-wiring-001.md](./r06-cross-wiring-wiring-001.md) | 模块接线 | cross-wiring | RTOS 内核与并发：Tickless Idle 低功耗节拍 | 跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：Tickless Idle 低功耗节拍（ESP32 classic ↔ nRF5340 · R06-001） |
| [r06-cross-wiring-wiring-002.md](./r06-cross-wiring-wiring-002.md) | 模块接线 | cross-wiring | 中断优先级与响应：中断优先级与任务唤醒分发 | 跨平台模块接线｜ESP32 classic ↔ nRF54L15 模块接线速查表：中断优先级与任务唤醒分发（ESP32 classic ↔ nRF54L15 · R06-002） |
| [r06-cross-wiring-wiring-003.md](./r06-cross-wiring-wiring-003.md) | 模块接线 | cross-wiring | 时钟树与定时源：时钟门控与外设使能 | 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：时钟门控与外设使能（ESP32 classic ↔ ATmega328P · R06-003） |
| [r06-cross-wiring-wiring-004.md](./r06-cross-wiring-wiring-004.md) | 模块接线 | cross-wiring | 看门狗与复位安全：看门狗超时与睡眠唤醒 | 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：看门狗超时与睡眠唤醒（ESP32 classic ↔ ATtiny · R06-004） |
| [r06-cross-wiring-wiring-005.md](./r06-cross-wiring-wiring-005.md) | 模块接线 | cross-wiring | 调度与实时性：优先级与亲和性实验方法 | 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：优先级与亲和性实验方法（ESP32 classic ↔ 经典 8051 · R06-005） |
| [r06-cross-wiring-toolchain-001.md](./r06-cross-wiring-toolchain-001.md) | 工具链命令 | cross-wiring | 中断优先级与响应：抢占与子优先级配置 | 跨平台模块接线｜ESP32-C3 ↔ STM32G4 工具链命令速查表：抢占与子优先级配置（ESP32-C3 ↔ STM32G4 · R06-001） |
| [r06-cross-wiring-toolchain-002.md](./r06-cross-wiring-toolchain-002.md) | 工具链命令 | cross-wiring | 时钟树与定时源：总线分频与定时器时钟换算 | 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：总线分频与定时器时钟换算（ESP32-C3 ↔ STM32L4/L4+ · R06-002） |
| [r06-cross-wiring-toolchain-003.md](./r06-cross-wiring-toolchain-003.md) | 工具链命令 | cross-wiring | 看门狗与复位安全：中断看门狗与关中断检测 | 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：中断看门狗与关中断检测（ESP32-C3 ↔ RP2040 · R06-003） |
| [r06-cross-wiring-toolchain-004.md](./r06-cross-wiring-toolchain-004.md) | 工具链命令 | cross-wiring | 调度与实时性：优先级反转与继承 | 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：优先级反转与继承（ESP32-C3 ↔ RP2350 · R06-004） |
| [r06-cross-wiring-toolchain-005.md](./r06-cross-wiring-toolchain-005.md) | 工具链命令 | cross-wiring | RTOS 内核与并发：互斥量与优先级继承 | 跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：互斥量与优先级继承（ESP32-C3 ↔ nRF52 · R06-005） |
| [r06-cross-wiring-error-001.md](./r06-cross-wiring-error-001.md) | 错误码 | cross-wiring | RTOS 内核与并发：空闲任务与空闲钩子 | 跨平台模块接线｜ESP32-C3 ↔ 树莓派 5 错误码速查表：空闲任务与空闲钩子（ESP32-C3 ↔ 树莓派 5 · R06-001） |
| [r06-cross-wiring-error-002.md](./r06-cross-wiring-error-002.md) | 错误码 | cross-wiring | 中断优先级与响应：软件中断/异常与上下文切换机制 | 跨平台模块接线｜ESP32-C3 ↔ RK3568 错误码速查表：软件中断/异常与上下文切换机制（ESP32-C3 ↔ RK3568 · R06-002） |
| [r06-cross-wiring-error-003.md](./r06-cross-wiring-error-003.md) | 错误码 | cross-wiring | 时钟树与定时源：双核时钟域与门控 | 跨平台模块接线｜ESP32-C3 ↔ 全志 H3 错误码速查表：双核时钟域与门控（ESP32-C3 ↔ 全志 H3 · R06-003） |
| [r06-cross-wiring-error-004.md](./r06-cross-wiring-error-004.md) | 错误码 | cross-wiring | 看门狗与复位安全：看门狗状态查询与复位原因 | 跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：看门狗状态查询与复位原因（STM32F4 ↔ STM32F1 · R06-004） |
| [r06-cross-wiring-error-005.md](./r06-cross-wiring-error-005.md) | 错误码 | cross-wiring | 调度与实时性：CPU 隔离与中断亲和 | 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：CPU 隔离与中断亲和（STM32F4 ↔ STM32G4 · R06-005） |
| [r06-cross-wiring-error-006.md](./r06-cross-wiring-error-006.md) | 错误码 | cross-wiring | RTOS 内核与并发：RTOS 线程与信号量对照 | 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：RTOS 线程与信号量对照（STM32F4 ↔ STM32L4/L4+ · R06-006） |
| [r06-cross-wiring-api-001.md](./r06-cross-wiring-api-001.md) | API 对照 | cross-wiring | 调度与实时性：看门狗与调度健康监控 | 跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：看门狗与调度健康监控（STM32F4 ↔ 经典 8051 · R06-001） |
| [r06-cross-wiring-api-002.md](./r06-cross-wiring-api-002.md) | API 对照 | cross-wiring | RTOS 内核与并发：Tickless Idle 低功耗节拍 | 跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：Tickless Idle 低功耗节拍（STM32F4 ↔ STC8 · R06-002） |
| [r06-cross-wiring-api-003.md](./r06-cross-wiring-api-003.md) | API 对照 | cross-wiring | 中断优先级与响应：中断优先级与任务唤醒分发 | 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：中断优先级与任务唤醒分发（STM32F4 ↔ MSP430G2 LaunchPad · R06-003） |
| [r06-cross-wiring-api-004.md](./r06-cross-wiring-api-004.md) | API 对照 | cross-wiring | 时钟树与定时源：时钟门控与外设使能 | 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：时钟门控与外设使能（STM32F4 ↔ MSP430F5529 · R06-004） |
| [r06-cross-wiring-api-005.md](./r06-cross-wiring-api-005.md) | API 对照 | cross-wiring | 看门狗与复位安全：看门狗超时与睡眠唤醒 | 跨平台模块接线｜STM32F4 ↔ 树莓派 5 API 对照速查表：看门狗超时与睡眠唤醒（STM32F4 ↔ 树莓派 5 · R06-005） |
| [r06-cross-wiring-api-006.md](./r06-cross-wiring-api-006.md) | API 对照 | cross-wiring | 调度与实时性：优先级与亲和性实验方法 | 跨平台模块接线｜STM32F4 ↔ RK3568 API 对照速查表：优先级与亲和性实验方法（STM32F4 ↔ RK3568 · R06-006） |
| [r06-cross-wiring-api-007.md](./r06-cross-wiring-api-007.md) | API 对照 | cross-wiring | RTOS 内核与并发：静态并发模型与状态机对照 | 跨平台模块接线｜STM32F4 ↔ 全志 H3 API 对照速查表：静态并发模型与状态机对照（STM32F4 ↔ 全志 H3 · R06-007） |
| [r06-cross-wiring-api-008.md](./r06-cross-wiring-api-008.md) | API 对照 | cross-wiring | 中断优先级与响应：共享中断与中断风暴 | 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：共享中断与中断风暴（STM32F1 ↔ STM32G4 · R06-008） |
| [r06-cross-wiring-porting-001.md](./r06-cross-wiring-porting-001.md) | 移植/验证 | cross-wiring | 调度与实时性：速率单调调度 RMS | 跨平台模块接线｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——速率单调调度 RMS（R06-001） |
| [r06-cross-wiring-porting-002.md](./r06-cross-wiring-porting-002.md) | 移植/验证 | cross-wiring | RTOS 内核与并发：队列长度与阻塞超时 | 跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——队列长度与阻塞超时（R06-002） |
| [r06-cross-wiring-porting-003.md](./r06-cross-wiring-porting-003.md) | 移植/验证 | cross-wiring | 中断优先级与响应：全局中断屏蔽与临界区保护 | 跨平台模块接线｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——全局中断屏蔽与临界区保护（R06-003） |
| [r06-cross-wiring-porting-004.md](./r06-cross-wiring-porting-004.md) | 移植/验证 | cross-wiring | 时钟树与定时源：多速内部时钟源（按型号） | 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——多速内部时钟源（按型号）（R06-004） |
| [r06-cross-wiring-porting-005.md](./r06-cross-wiring-porting-005.md) | 移植/验证 | cross-wiring | 看门狗与复位安全：看门狗预警与早期唤醒中断 | 跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——看门狗预警与早期唤醒中断（R06-005） |
| [r06-cross-wiring-porting-006.md](./r06-cross-wiring-porting-006.md) | 移植/验证 | cross-wiring | 调度与实时性：任务周期与截止时间 | 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——任务周期与截止时间（R06-006） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 380 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 7 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 76 |
| EEPROM/NVS 配置存储（`eeprom`） | 75 |
| OTA/DFU/IAP 固件升级（`ota`） | 79 |
| 分区表与启动布局（`partition`） | 76 |
| 文件系统与掉电一致性（`filesystem`） | 74 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| cross-api | 70 | 引脚映射 9、外设/寄存器 10、模块接线 8、工具链命令 9、错误码 10、API 对照 13、移植/验证 11 |
| cross-peripheral | 55 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 8、API 对照 10、移植/验证 9 |
| cross-pin | 50 | 引脚映射 7、外设/寄存器 7、模块接线 6、工具链命令 6、错误码 7、API 对照 9、移植/验证 8 |
| cross-toolchain | 47 | 引脚映射 6、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 7、API 对照 9、移植/验证 7 |
| cross-error | 56 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 9、API 对照 10、移植/验证 9 |
| cross-wiring | 42 | 引脚映射 6、外设/寄存器 6、模块接线 5、工具链命令 5、错误码 6、API 对照 8、移植/验证 6 |
| cross-porting | 60 | 引脚映射 8、外设/寄存器 9、模块接线 6、工具链命令 7、错误码 9、API 对照 11、移植/验证 10 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-cross-api-pinout-001.md](./r07-cross-api-pinout-001.md) | 引脚映射 | cross-api | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ RP2040 · R07-001） |
| [r07-cross-api-pinout-002.md](./r07-cross-api-pinout-002.md) | 引脚映射 | cross-api | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ RP2350 · R07-002） |
| [r07-cross-api-pinout-003.md](./r07-cross-api-pinout-003.md) | 引脚映射 | cross-api | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ nRF52 · R07-003） |
| [r07-cross-api-pinout-004.md](./r07-cross-api-pinout-004.md) | 引脚映射 | cross-api | 分区表与启动布局：分区表偏移与页对齐 | 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ nRF5340 · R07-004） |
| [r07-cross-api-pinout-005.md](./r07-cross-api-pinout-005.md) | 引脚映射 | cross-api | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 跨平台 API 对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ nRF54L15 · R07-005） |
| [r07-cross-api-pinout-006.md](./r07-cross-api-pinout-006.md) | 引脚映射 | cross-api | Flash 读写与擦除：多线 SPI 模式对照 | 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ ATmega328P · R07-006） |
| [r07-cross-api-pinout-007.md](./r07-cross-api-pinout-007.md) | 引脚映射 | cross-api | EEPROM/NVS 配置存储：ACK 轮询与超时 | 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ ATtiny · R07-007） |
| [r07-cross-api-pinout-008.md](./r07-cross-api-pinout-008.md) | 引脚映射 | cross-api | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3 ↔ 经典 8051 · R07-008） |
| [r07-cross-api-pinout-009.md](./r07-cross-api-pinout-009.md) | 引脚映射 | cross-api | 分区表与启动布局：配置分区布局 | 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：配置分区布局（ESP32-S3 ↔ STC8 · R07-009） |
| [r07-cross-api-periph-001.md](./r07-cross-api-periph-001.md) | 外设/寄存器 | cross-api | OTA/DFU/IAP 固件升级：USB DFU 升级 | 跨平台 API 对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ 全志 H3 · R07-001） |
| [r07-cross-api-periph-002.md](./r07-cross-api-periph-002.md) | 外设/寄存器 | cross-api | 分区表与启动布局：启动槽与 otadata 对照 | 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：启动槽与 otadata 对照（ESP32 classic ↔ ESP32-C3 · R07-002） |
| [r07-cross-api-periph-003.md](./r07-cross-api-periph-003.md) | 外设/寄存器 | cross-api | 文件系统与掉电一致性：根文件系统与只读分区 | 跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：根文件系统与只读分区（ESP32 classic ↔ STM32F4 · R07-003） |
| [r07-cross-api-periph-004.md](./r07-cross-api-periph-004.md) | 外设/寄存器 | cross-api | Flash 读写与擦除：写保护与状态寄存器 | 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：写保护与状态寄存器（ESP32 classic ↔ STM32F1 · R07-004） |
| [r07-cross-api-periph-005.md](./r07-cross-api-periph-005.md) | 外设/寄存器 | cross-api | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32 classic ↔ STM32G4 · R07-005） |
| [r07-cross-api-periph-006.md](./r07-cross-api-periph-006.md) | 外设/寄存器 | cross-api | OTA/DFU/IAP 固件升级：UART IAP 升级 | 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ STM32L4/L4+ · R07-006） |
| [r07-cross-api-periph-007.md](./r07-cross-api-periph-007.md) | 外设/寄存器 | cross-api | 分区表与启动布局：A/B 应用分区 | 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ RP2040 · R07-007） |
| [r07-cross-api-periph-008.md](./r07-cross-api-periph-008.md) | 外设/寄存器 | cross-api | 文件系统与掉电一致性：UBI/UBIFS 与块管理 | 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ RP2350 · R07-008） |
| [r07-cross-api-periph-009.md](./r07-cross-api-periph-009.md) | 外设/寄存器 | cross-api | Flash 读写与擦除：XIP 与内存映射 | 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：XIP 与内存映射（ESP32 classic ↔ nRF52 · R07-009） |
| [r07-cross-api-periph-010.md](./r07-cross-api-periph-010.md) | 外设/寄存器 | cross-api | EEPROM/NVS 配置存储：非易失配置键值与命名空间 | 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：非易失配置键值与命名空间（ESP32 classic ↔ nRF5340 · R07-010） |
| [r07-cross-api-wiring-001.md](./r07-cross-api-wiring-001.md) | 模块接线 | cross-api | 文件系统与掉电一致性：临时文件写后替换 | 跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：临时文件写后替换（ESP32 classic ↔ 经典 8051 · R07-001） |
| [r07-cross-api-wiring-002.md](./r07-cross-api-wiring-002.md) | 模块接线 | cross-api | Flash 读写与擦除：双 Bank 交换与回滚 | 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ STC8 · R07-002） |
| [r07-cross-api-wiring-003.md](./r07-cross-api-wiring-003.md) | 模块接线 | cross-api | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ MSP430G2 LaunchPad · R07-003） |
| [r07-cross-api-wiring-004.md](./r07-cross-api-wiring-004.md) | 模块接线 | cross-api | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ MSP430F5529 · R07-004） |
| [r07-cross-api-wiring-005.md](./r07-cross-api-wiring-005.md) | 模块接线 | cross-api | 分区表与启动布局：链接脚本与 Flash 偏移 | 跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ 树莓派 5 · R07-005） |
| [r07-cross-api-wiring-006.md](./r07-cross-api-wiring-006.md) | 模块接线 | cross-api | 文件系统与掉电一致性：目录项与掉电恢复 | 跨平台 API 对照｜ESP32 classic ↔ RK3568 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ RK3568 · R07-006） |
| [r07-cross-api-wiring-007.md](./r07-cross-api-wiring-007.md) | 模块接线 | cross-api | Flash 读写与擦除：坏块与寿命管理 | 跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：坏块与寿命管理（ESP32 classic ↔ 全志 H3 · R07-007） |
| [r07-cross-api-wiring-008.md](./r07-cross-api-wiring-008.md) | 模块接线 | cross-api | EEPROM/NVS 配置存储：配置存储后端对照 | 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：配置存储后端对照（ESP32-C3 ↔ STM32F4 · R07-008） |
| [r07-cross-api-toolchain-001.md](./r07-cross-api-toolchain-001.md) | 工具链命令 | cross-api | EEPROM/NVS 配置存储：无擦除配置写入 | 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ nRF52 · R07-001） |
| [r07-cross-api-toolchain-002.md](./r07-cross-api-toolchain-002.md) | 工具链命令 | cross-api | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ nRF5340 · R07-002） |
| [r07-cross-api-toolchain-003.md](./r07-cross-api-toolchain-003.md) | 工具链命令 | cross-api | 分区表与启动布局：参数页双备份 | 跨平台 API 对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：参数页双备份（ESP32-C3 ↔ nRF54L15 · R07-003） |
| [r07-cross-api-toolchain-004.md](./r07-cross-api-toolchain-004.md) | 工具链命令 | cross-api | 文件系统与掉电一致性：挂载失败排查 | 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ ATmega328P · R07-004） |
| [r07-cross-api-toolchain-005.md](./r07-cross-api-toolchain-005.md) | 工具链命令 | cross-api | Flash 读写与擦除：SPI 时序与上拉 | 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ ATtiny · R07-005） |
| [r07-cross-api-toolchain-006.md](./r07-cross-api-toolchain-006.md) | 工具链命令 | cross-api | EEPROM/NVS 配置存储：掉电配置原子写 | 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ 经典 8051 · R07-006） |
| [r07-cross-api-toolchain-007.md](./r07-cross-api-toolchain-007.md) | 工具链命令 | cross-api | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：升级状态机与断电恢复（ESP32-C3 ↔ STC8 · R07-007） |
| [r07-cross-api-toolchain-008.md](./r07-cross-api-toolchain-008.md) | 工具链命令 | cross-api | 分区表与启动布局：扇区与分区边界对齐 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：扇区与分区边界对齐（ESP32-C3 ↔ MSP430G2 LaunchPad · R07-008） |
| [r07-cross-api-toolchain-009.md](./r07-cross-api-toolchain-009.md) | 工具链命令 | cross-api | 文件系统与掉电一致性：空间不足与扩容 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：空间不足与扩容（ESP32-C3 ↔ MSP430F5529 · R07-009） |
| [r07-cross-api-error-001.md](./r07-cross-api-error-001.md) | 错误码 | cross-api | 分区表与启动布局：分区标签命名 | 跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：分区标签命名（STM32F4 ↔ STM32G4 · R07-001） |
| [r07-cross-api-error-002.md](./r07-cross-api-error-002.md) | 错误码 | cross-api | 文件系统与掉电一致性：磨损均衡与块分配 | 跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：磨损均衡与块分配（STM32F4 ↔ STM32L4/L4+ · R07-002） |
| [r07-cross-api-error-003.md](./r07-cross-api-error-003.md) | 错误码 | cross-api | Flash 读写与擦除：容量识别与 0x9F 命令 | 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ RP2040 · R07-003） |
| [r07-cross-api-error-004.md](./r07-cross-api-error-004.md) | 错误码 | cross-api | EEPROM/NVS 配置存储：配置版本迁移 | 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：配置版本迁移（STM32F4 ↔ RP2350 · R07-004） |
| [r07-cross-api-error-005.md](./r07-cross-api-error-005.md) | 错误码 | cross-api | OTA/DFU/IAP 固件升级：升级前后配置保留 | 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：升级前后配置保留（STM32F4 ↔ nRF52 · R07-005） |
| [r07-cross-api-error-006.md](./r07-cross-api-error-006.md) | 错误码 | cross-api | 分区表与启动布局：分区容量计算 | 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：分区容量计算（STM32F4 ↔ nRF5340 · R07-006） |
| [r07-cross-api-error-007.md](./r07-cross-api-error-007.md) | 错误码 | cross-api | 文件系统与掉电一致性：文件系统块大小 | 跨平台 API 对照｜STM32F4 ↔ nRF54L15 错误码速查表：文件系统块大小（STM32F4 ↔ nRF54L15 · R07-007） |
| [r07-cross-api-error-008.md](./r07-cross-api-error-008.md) | 错误码 | cross-api | Flash 读写与擦除：页编程对齐边界 | 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：页编程对齐边界（STM32F4 ↔ ATmega328P · R07-008） |
| [r07-cross-api-error-009.md](./r07-cross-api-error-009.md) | 错误码 | cross-api | EEPROM/NVS 配置存储：写次数寿命预算 | 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：写次数寿命预算（STM32F4 ↔ ATtiny · R07-009） |
| [r07-cross-api-error-010.md](./r07-cross-api-error-010.md) | 错误码 | cross-api | OTA/DFU/IAP 固件升级：双 Bank 交换 | 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：双 Bank 交换（STM32F4 ↔ 经典 8051 · R07-010） |
| [r07-cross-api-api-001.md](./r07-cross-api-api-001.md) | API 对照 | cross-api | Flash 读写与擦除：Flash 寿命与数据保持 | 跨平台 API 对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ 树莓派 5 · R07-001） |
| [r07-cross-api-api-002.md](./r07-cross-api-api-002.md) | API 对照 | cross-api | EEPROM/NVS 配置存储：配置区对齐与填充 | 跨平台 API 对照｜STM32F4 ↔ RK3568 API 对照速查表：配置区对齐与填充（STM32F4 ↔ RK3568 · R07-002） |
| [r07-cross-api-api-003.md](./r07-cross-api-api-003.md) | API 对照 | cross-api | OTA/DFU/IAP 固件升级：升级日志与上报 | 跨平台 API 对照｜STM32F4 ↔ 全志 H3 API 对照速查表：升级日志与上报（STM32F4 ↔ 全志 H3 · R07-003） |
| [r07-cross-api-api-004.md](./r07-cross-api-api-004.md) | API 对照 | cross-api | 分区表与启动布局：FATFS 分区对齐 | 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：FATFS 分区对齐（STM32F1 ↔ STM32G4 · R07-004） |
| [r07-cross-api-api-005.md](./r07-cross-api-api-005.md) | API 对照 | cross-api | 文件系统与掉电一致性：文件系统日志模式 | 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：文件系统日志模式（STM32F1 ↔ STM32L4/L4+ · R07-005） |
| [r07-cross-api-api-006.md](./r07-cross-api-api-006.md) | API 对照 | cross-api | Flash 读写与擦除：外部 Flash 供电与去耦 | 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：外部 Flash 供电与去耦（STM32F1 ↔ RP2040 · R07-006） |
| [r07-cross-api-api-007.md](./r07-cross-api-api-007.md) | API 对照 | cross-api | EEPROM/NVS 配置存储：OTP/配置位存储 | 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：OTP/配置位存储（STM32F1 ↔ RP2350 · R07-007） |
| [r07-cross-api-api-008.md](./r07-cross-api-api-008.md) | API 对照 | cross-api | OTA/DFU/IAP 固件升级：分区表匹配校验 | 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：分区表匹配校验（STM32F1 ↔ nRF52 · R07-008） |
| [r07-cross-api-api-009.md](./r07-cross-api-api-009.md) | API 对照 | cross-api | 分区表与启动布局：LittleFS 分区起点 | 跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ nRF5340 · R07-009） |
| [r07-cross-api-api-010.md](./r07-cross-api-api-010.md) | API 对照 | cross-api | 文件系统与掉电一致性：镜像制作与烧录 | 跨平台 API 对照｜STM32F1 ↔ nRF54L15 API 对照速查表：镜像制作与烧录（STM32F1 ↔ nRF54L15 · R07-010） |
| [r07-cross-api-api-011.md](./r07-cross-api-api-011.md) | API 对照 | cross-api | Flash 读写与擦除：SPI 模式 0/3 核对 | 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：SPI 模式 0/3 核对（STM32F1 ↔ ATmega328P · R07-011） |
| [r07-cross-api-api-012.md](./r07-cross-api-api-012.md) | API 对照 | cross-api | EEPROM/NVS 配置存储：RTC 备份寄存器 | 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：RTC 备份寄存器（STM32F1 ↔ ATtiny · R07-012） |
| [r07-cross-api-api-013.md](./r07-cross-api-api-013.md) | API 对照 | cross-api | OTA/DFU/IAP 固件升级：固件校验和与 SHA-256 | 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：固件校验和与 SHA-256（STM32F1 ↔ 经典 8051 · R07-013） |
| [r07-cross-api-porting-001.md](./r07-cross-api-porting-001.md) | 移植/验证 | cross-api | OTA/DFU/IAP 固件升级：密文固件与解密 | 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——密文固件与解密（R07-001） |
| [r07-cross-api-porting-002.md](./r07-cross-api-porting-002.md) | 移植/验证 | cross-api | 分区表与启动布局：分区表文本与镜像匹配 | 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——分区表文本与镜像匹配（R07-002） |
| [r07-cross-api-porting-003.md](./r07-cross-api-porting-003.md) | 移植/验证 | cross-api | 文件系统与掉电一致性：分区格式化 | 跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——分区格式化（R07-003） |
| [r07-cross-api-porting-004.md](./r07-cross-api-porting-004.md) | 移植/验证 | cross-api | Flash 读写与擦除：量产烧录与校验 | 跨平台 API 对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——量产烧录与校验（R07-004） |
| [r07-cross-api-porting-005.md](./r07-cross-api-porting-005.md) | 移植/验证 | cross-api | EEPROM/NVS 配置存储：配置回滚与默认值 | 跨平台 API 对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——配置回滚与默认值（R07-005） |
| [r07-cross-api-porting-006.md](./r07-cross-api-porting-006.md) | 移植/验证 | cross-api | OTA/DFU/IAP 固件升级：升级失败自动回退 | 跨平台 API 对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——升级失败自动回退（R07-006） |
| [r07-cross-api-porting-007.md](./r07-cross-api-porting-007.md) | 移植/验证 | cross-api | 分区表与启动布局：MTD/设备树分区 | 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——MTD/设备树分区（R07-007） |
| [r07-cross-api-porting-008.md](./r07-cross-api-porting-008.md) | 移植/验证 | cross-api | 文件系统与掉电一致性：挂载点与 fstab | 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——挂载点与 fstab（R07-008） |
| [r07-cross-api-porting-009.md](./r07-cross-api-porting-009.md) | 移植/验证 | cross-api | Flash 读写与擦除：读保护与写保护 | 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——读保护与写保护（R07-009） |
| [r07-cross-api-porting-010.md](./r07-cross-api-porting-010.md) | 移植/验证 | cross-api | EEPROM/NVS 配置存储：只读配置与校准表 | 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——只读配置与校准表（R07-010） |
| [r07-cross-api-porting-011.md](./r07-cross-api-porting-011.md) | 移植/验证 | cross-api | OTA/DFU/IAP 固件升级：出厂恢复分区 | 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——出厂恢复分区（R07-011） |
| [r07-cross-error-pinout-001.md](./r07-cross-error-pinout-001.md) | 引脚映射 | cross-error | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ STM32L4/L4+ · R07-001） |
| [r07-cross-error-pinout-002.md](./r07-cross-error-pinout-002.md) | 引脚映射 | cross-error | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ RP2040 · R07-002） |
| [r07-cross-error-pinout-003.md](./r07-cross-error-pinout-003.md) | 引脚映射 | cross-error | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 跨平台错误码对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ RP2350 · R07-003） |
| [r07-cross-error-pinout-004.md](./r07-cross-error-pinout-004.md) | 引脚映射 | cross-error | 分区表与启动布局：分区表偏移与页对齐 | 跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ nRF52 · R07-004） |
| [r07-cross-error-pinout-005.md](./r07-cross-error-pinout-005.md) | 引脚映射 | cross-error | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ nRF5340 · R07-005） |
| [r07-cross-error-pinout-006.md](./r07-cross-error-pinout-006.md) | 引脚映射 | cross-error | Flash 读写与擦除：多线 SPI 模式对照 | 跨平台错误码对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ nRF54L15 · R07-006） |
| [r07-cross-error-pinout-007.md](./r07-cross-error-pinout-007.md) | 引脚映射 | cross-error | EEPROM/NVS 配置存储：ACK 轮询与超时 | 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ ATmega328P · R07-007） |
| [r07-cross-error-periph-001.md](./r07-cross-error-periph-001.md) | 外设/寄存器 | cross-error | OTA/DFU/IAP 固件升级：USB DFU 升级 | 跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ RK3568 · R07-001） |
| [r07-cross-error-periph-002.md](./r07-cross-error-periph-002.md) | 外设/寄存器 | cross-error | 分区表与启动布局：启动槽与 otadata 对照 | 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ 全志 H3 · R07-002） |
| [r07-cross-error-periph-003.md](./r07-cross-error-periph-003.md) | 外设/寄存器 | cross-error | 文件系统与掉电一致性：根文件系统与只读分区 | 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：根文件系统与只读分区（ESP32 classic ↔ ESP32-C3 · R07-003） |
| [r07-cross-error-periph-004.md](./r07-cross-error-periph-004.md) | 外设/寄存器 | cross-error | Flash 读写与擦除：写保护与状态寄存器 | 跨平台错误码对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：写保护与状态寄存器（ESP32 classic ↔ STM32F4 · R07-004） |
| [r07-cross-error-periph-005.md](./r07-cross-error-periph-005.md) | 外设/寄存器 | cross-error | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 跨平台错误码对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32 classic ↔ STM32F1 · R07-005） |
| [r07-cross-error-periph-006.md](./r07-cross-error-periph-006.md) | 外设/寄存器 | cross-error | OTA/DFU/IAP 固件升级：UART IAP 升级 | 跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ STM32G4 · R07-006） |
| [r07-cross-error-periph-007.md](./r07-cross-error-periph-007.md) | 外设/寄存器 | cross-error | 分区表与启动布局：A/B 应用分区 | 跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ STM32L4/L4+ · R07-007） |
| [r07-cross-error-periph-008.md](./r07-cross-error-periph-008.md) | 外设/寄存器 | cross-error | 文件系统与掉电一致性：UBI/UBIFS 与块管理 | 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ RP2040 · R07-008） |
| [r07-cross-error-wiring-001.md](./r07-cross-error-wiring-001.md) | 模块接线 | cross-error | 文件系统与掉电一致性：临时文件写后替换 | 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：临时文件写后替换（ESP32 classic ↔ ATtiny · R07-001） |
| [r07-cross-error-wiring-002.md](./r07-cross-error-wiring-002.md) | 模块接线 | cross-error | Flash 读写与擦除：双 Bank 交换与回滚 | 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ 经典 8051 · R07-002） |
| [r07-cross-error-wiring-003.md](./r07-cross-error-wiring-003.md) | 模块接线 | cross-error | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ STC8 · R07-003） |
| [r07-cross-error-wiring-004.md](./r07-cross-error-wiring-004.md) | 模块接线 | cross-error | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ MSP430G2 LaunchPad · R07-004） |
| [r07-cross-error-wiring-005.md](./r07-cross-error-wiring-005.md) | 模块接线 | cross-error | 分区表与启动布局：链接脚本与 Flash 偏移 | 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ MSP430F5529 · R07-005） |
| [r07-cross-error-wiring-006.md](./r07-cross-error-wiring-006.md) | 模块接线 | cross-error | 文件系统与掉电一致性：目录项与掉电恢复 | 跨平台错误码对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ 树莓派 5 · R07-006） |
| [r07-cross-error-toolchain-001.md](./r07-cross-error-toolchain-001.md) | 工具链命令 | cross-error | EEPROM/NVS 配置存储：无擦除配置写入 | 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ RP2350 · R07-001） |
| [r07-cross-error-toolchain-002.md](./r07-cross-error-toolchain-002.md) | 工具链命令 | cross-error | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ nRF52 · R07-002） |
| [r07-cross-error-toolchain-003.md](./r07-cross-error-toolchain-003.md) | 工具链命令 | cross-error | 分区表与启动布局：参数页双备份 | 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：参数页双备份（ESP32-C3 ↔ nRF5340 · R07-003） |
| [r07-cross-error-toolchain-004.md](./r07-cross-error-toolchain-004.md) | 工具链命令 | cross-error | 文件系统与掉电一致性：挂载失败排查 | 跨平台错误码对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ nRF54L15 · R07-004） |
| [r07-cross-error-toolchain-005.md](./r07-cross-error-toolchain-005.md) | 工具链命令 | cross-error | Flash 读写与擦除：SPI 时序与上拉 | 跨平台错误码对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ ATmega328P · R07-005） |
| [r07-cross-error-toolchain-006.md](./r07-cross-error-toolchain-006.md) | 工具链命令 | cross-error | EEPROM/NVS 配置存储：掉电配置原子写 | 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ ATtiny · R07-006） |
| [r07-cross-error-toolchain-007.md](./r07-cross-error-toolchain-007.md) | 工具链命令 | cross-error | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 跨平台错误码对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：升级状态机与断电恢复（ESP32-C3 ↔ 经典 8051 · R07-007） |
| [r07-cross-error-error-001.md](./r07-cross-error-error-001.md) | 错误码 | cross-error | 分区表与启动布局：分区标签命名 | 跨平台错误码对照｜STM32F4 ↔ STM32F1 错误码速查表：分区标签命名（STM32F4 ↔ STM32F1 · R07-001） |
| [r07-cross-error-error-002.md](./r07-cross-error-error-002.md) | 错误码 | cross-error | 文件系统与掉电一致性：磨损均衡与块分配 | 跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：磨损均衡与块分配（STM32F4 ↔ STM32G4 · R07-002） |
| [r07-cross-error-error-003.md](./r07-cross-error-error-003.md) | 错误码 | cross-error | Flash 读写与擦除：容量识别与 0x9F 命令 | 跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ STM32L4/L4+ · R07-003） |
| [r07-cross-error-error-004.md](./r07-cross-error-error-004.md) | 错误码 | cross-error | EEPROM/NVS 配置存储：配置版本迁移 | 跨平台错误码对照｜STM32F4 ↔ RP2040 错误码速查表：配置版本迁移（STM32F4 ↔ RP2040 · R07-004） |
| [r07-cross-error-error-005.md](./r07-cross-error-error-005.md) | 错误码 | cross-error | OTA/DFU/IAP 固件升级：升级前后配置保留 | 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：升级前后配置保留（STM32F4 ↔ RP2350 · R07-005） |
| [r07-cross-error-error-006.md](./r07-cross-error-error-006.md) | 错误码 | cross-error | 分区表与启动布局：分区容量计算 | 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：分区容量计算（STM32F4 ↔ nRF52 · R07-006） |
| [r07-cross-error-error-007.md](./r07-cross-error-error-007.md) | 错误码 | cross-error | 文件系统与掉电一致性：文件系统块大小 | 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：文件系统块大小（STM32F4 ↔ nRF5340 · R07-007） |
| [r07-cross-error-error-008.md](./r07-cross-error-error-008.md) | 错误码 | cross-error | Flash 读写与擦除：页编程对齐边界 | 跨平台错误码对照｜STM32F4 ↔ nRF54L15 错误码速查表：页编程对齐边界（STM32F4 ↔ nRF54L15 · R07-008） |
| [r07-cross-error-error-009.md](./r07-cross-error-error-009.md) | 错误码 | cross-error | EEPROM/NVS 配置存储：写次数寿命预算 | 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：写次数寿命预算（STM32F4 ↔ ATmega328P · R07-009） |
| [r07-cross-error-api-001.md](./r07-cross-error-api-001.md) | API 对照 | cross-error | Flash 读写与擦除：Flash 寿命与数据保持 | 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ MSP430F5529 · R07-001） |
| [r07-cross-error-api-002.md](./r07-cross-error-api-002.md) | API 对照 | cross-error | EEPROM/NVS 配置存储：配置区对齐与填充 | 跨平台错误码对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：配置区对齐与填充（STM32F4 ↔ 树莓派 5 · R07-002） |
| [r07-cross-error-api-003.md](./r07-cross-error-api-003.md) | API 对照 | cross-error | OTA/DFU/IAP 固件升级：升级日志与上报 | 跨平台错误码对照｜STM32F4 ↔ RK3568 API 对照速查表：升级日志与上报（STM32F4 ↔ RK3568 · R07-003） |
| [r07-cross-error-api-004.md](./r07-cross-error-api-004.md) | API 对照 | cross-error | 分区表与启动布局：FATFS 分区对齐 | 跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：FATFS 分区对齐（STM32F4 ↔ 全志 H3 · R07-004） |
| [r07-cross-error-api-005.md](./r07-cross-error-api-005.md) | API 对照 | cross-error | 文件系统与掉电一致性：文件系统日志模式 | 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：文件系统日志模式（STM32F1 ↔ STM32G4 · R07-005） |
| [r07-cross-error-api-006.md](./r07-cross-error-api-006.md) | API 对照 | cross-error | Flash 读写与擦除：外部 Flash 供电与去耦 | 跨平台错误码对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：外部 Flash 供电与去耦（STM32F1 ↔ STM32L4/L4+ · R07-006） |
| [r07-cross-error-api-007.md](./r07-cross-error-api-007.md) | API 对照 | cross-error | EEPROM/NVS 配置存储：OTP/配置位存储 | 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：OTP/配置位存储（STM32F1 ↔ RP2040 · R07-007） |
| [r07-cross-error-api-008.md](./r07-cross-error-api-008.md) | API 对照 | cross-error | OTA/DFU/IAP 固件升级：分区表匹配校验 | 跨平台错误码对照｜STM32F1 ↔ RP2350 API 对照速查表：分区表匹配校验（STM32F1 ↔ RP2350 · R07-008） |
| [r07-cross-error-api-009.md](./r07-cross-error-api-009.md) | API 对照 | cross-error | 分区表与启动布局：LittleFS 分区起点 | 跨平台错误码对照｜STM32F1 ↔ nRF52 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ nRF52 · R07-009） |
| [r07-cross-error-api-010.md](./r07-cross-error-api-010.md) | API 对照 | cross-error | 文件系统与掉电一致性：镜像制作与烧录 | 跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：镜像制作与烧录（STM32F1 ↔ nRF5340 · R07-010） |
| [r07-cross-error-porting-001.md](./r07-cross-error-porting-001.md) | 移植/验证 | cross-error | OTA/DFU/IAP 固件升级：密文固件与解密 | 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——密文固件与解密（R07-001） |
| [r07-cross-error-porting-002.md](./r07-cross-error-porting-002.md) | 移植/验证 | cross-error | 分区表与启动布局：分区表文本与镜像匹配 | 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——分区表文本与镜像匹配（R07-002） |
| [r07-cross-error-porting-003.md](./r07-cross-error-porting-003.md) | 移植/验证 | cross-error | 文件系统与掉电一致性：分区格式化 | 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——分区格式化（R07-003） |
| [r07-cross-error-porting-004.md](./r07-cross-error-porting-004.md) | 移植/验证 | cross-error | Flash 读写与擦除：量产烧录与校验 | 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——量产烧录与校验（R07-004） |
| [r07-cross-error-porting-005.md](./r07-cross-error-porting-005.md) | 移植/验证 | cross-error | EEPROM/NVS 配置存储：配置回滚与默认值 | 跨平台错误码对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——配置回滚与默认值（R07-005） |
| [r07-cross-error-porting-006.md](./r07-cross-error-porting-006.md) | 移植/验证 | cross-error | OTA/DFU/IAP 固件升级：升级失败自动回退 | 跨平台错误码对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——升级失败自动回退（R07-006） |
| [r07-cross-error-porting-007.md](./r07-cross-error-porting-007.md) | 移植/验证 | cross-error | 分区表与启动布局：MTD/设备树分区 | 跨平台错误码对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——MTD/设备树分区（R07-007） |
| [r07-cross-error-porting-008.md](./r07-cross-error-porting-008.md) | 移植/验证 | cross-error | 文件系统与掉电一致性：挂载点与 fstab | 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——挂载点与 fstab（R07-008） |
| [r07-cross-error-porting-009.md](./r07-cross-error-porting-009.md) | 移植/验证 | cross-error | Flash 读写与擦除：读保护与写保护 | 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——读保护与写保护（R07-009） |
| [r07-cross-peripheral-pinout-001.md](./r07-cross-peripheral-pinout-001.md) | 引脚映射 | cross-peripheral | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ ESP32-C3 · R07-001） |
| [r07-cross-peripheral-pinout-002.md](./r07-cross-peripheral-pinout-002.md) | 引脚映射 | cross-peripheral | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32F4 · R07-002） |
| [r07-cross-peripheral-pinout-003.md](./r07-cross-peripheral-pinout-003.md) | 引脚映射 | cross-peripheral | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ STM32F1 · R07-003） |
| [r07-cross-peripheral-pinout-004.md](./r07-cross-peripheral-pinout-004.md) | 引脚映射 | cross-peripheral | 分区表与启动布局：分区表偏移与页对齐 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ STM32G4 · R07-004） |
| [r07-cross-peripheral-pinout-005.md](./r07-cross-peripheral-pinout-005.md) | 引脚映射 | cross-peripheral | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ STM32L4/L4+ · R07-005） |
| [r07-cross-peripheral-pinout-006.md](./r07-cross-peripheral-pinout-006.md) | 引脚映射 | cross-peripheral | Flash 读写与擦除：多线 SPI 模式对照 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ RP2040 · R07-006） |
| [r07-cross-peripheral-pinout-007.md](./r07-cross-peripheral-pinout-007.md) | 引脚映射 | cross-peripheral | EEPROM/NVS 配置存储：ACK 轮询与超时 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ RP2350 · R07-007） |
| [r07-cross-peripheral-periph-001.md](./r07-cross-peripheral-periph-001.md) | 外设/寄存器 | cross-peripheral | OTA/DFU/IAP 固件升级：USB DFU 升级 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STC8 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ STC8 · R07-001） |
| [r07-cross-peripheral-periph-002.md](./r07-cross-peripheral-periph-002.md) | 外设/寄存器 | cross-peripheral | 分区表与启动布局：启动槽与 otadata 对照 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ MSP430G2 LaunchPad · R07-002） |
| [r07-cross-peripheral-periph-003.md](./r07-cross-peripheral-periph-003.md) | 外设/寄存器 | cross-peripheral | 文件系统与掉电一致性：根文件系统与只读分区 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ MSP430F5529 · R07-003） |
| [r07-cross-peripheral-periph-004.md](./r07-cross-peripheral-periph-004.md) | 外设/寄存器 | cross-peripheral | Flash 读写与擦除：写保护与状态寄存器 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ 树莓派 5 · R07-004） |
| [r07-cross-peripheral-periph-005.md](./r07-cross-peripheral-periph-005.md) | 外设/寄存器 | cross-peripheral | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S3 ↔ RK3568 · R07-005） |
| [r07-cross-peripheral-periph-006.md](./r07-cross-peripheral-periph-006.md) | 外设/寄存器 | cross-peripheral | OTA/DFU/IAP 固件升级：UART IAP 升级 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：UART IAP 升级（ESP32-S3 ↔ 全志 H3 · R07-006） |
| [r07-cross-peripheral-periph-007.md](./r07-cross-peripheral-periph-007.md) | 外设/寄存器 | cross-peripheral | 分区表与启动布局：A/B 应用分区 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ ESP32-C3 · R07-007） |
| [r07-cross-peripheral-periph-008.md](./r07-cross-peripheral-periph-008.md) | 外设/寄存器 | cross-peripheral | 文件系统与掉电一致性：UBI/UBIFS 与块管理 | 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ STM32F4 · R07-008） |
| [r07-cross-peripheral-wiring-001.md](./r07-cross-peripheral-wiring-001.md) | 模块接线 | cross-peripheral | 文件系统与掉电一致性：临时文件写后替换 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF52 · R07-001） |
| [r07-cross-peripheral-wiring-002.md](./r07-cross-peripheral-wiring-002.md) | 模块接线 | cross-peripheral | Flash 读写与擦除：双 Bank 交换与回滚 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ nRF5340 · R07-002） |
| [r07-cross-peripheral-wiring-003.md](./r07-cross-peripheral-wiring-003.md) | 模块接线 | cross-peripheral | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54L15 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ nRF54L15 · R07-003） |
| [r07-cross-peripheral-wiring-004.md](./r07-cross-peripheral-wiring-004.md) | 模块接线 | cross-peripheral | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ ATmega328P · R07-004） |
| [r07-cross-peripheral-wiring-005.md](./r07-cross-peripheral-wiring-005.md) | 模块接线 | cross-peripheral | 分区表与启动布局：链接脚本与 Flash 偏移 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ ATtiny · R07-005） |
| [r07-cross-peripheral-wiring-006.md](./r07-cross-peripheral-wiring-006.md) | 模块接线 | cross-peripheral | 文件系统与掉电一致性：目录项与掉电恢复 | 跨平台外设/寄存器对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ 经典 8051 · R07-006） |
| [r07-cross-peripheral-toolchain-001.md](./r07-cross-peripheral-toolchain-001.md) | 工具链命令 | cross-peripheral | EEPROM/NVS 配置存储：无擦除配置写入 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32F1 · R07-001） |
| [r07-cross-peripheral-toolchain-002.md](./r07-cross-peripheral-toolchain-002.md) | 工具链命令 | cross-peripheral | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ STM32G4 · R07-002） |
| [r07-cross-peripheral-toolchain-003.md](./r07-cross-peripheral-toolchain-003.md) | 工具链命令 | cross-peripheral | 分区表与启动布局：参数页双备份 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：参数页双备份（ESP32-C3 ↔ STM32L4/L4+ · R07-003） |
| [r07-cross-peripheral-toolchain-004.md](./r07-cross-peripheral-toolchain-004.md) | 工具链命令 | cross-peripheral | 文件系统与掉电一致性：挂载失败排查 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ RP2040 · R07-004） |
| [r07-cross-peripheral-toolchain-005.md](./r07-cross-peripheral-toolchain-005.md) | 工具链命令 | cross-peripheral | Flash 读写与擦除：SPI 时序与上拉 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ RP2350 · R07-005） |
| [r07-cross-peripheral-toolchain-006.md](./r07-cross-peripheral-toolchain-006.md) | 工具链命令 | cross-peripheral | EEPROM/NVS 配置存储：掉电配置原子写 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ nRF52 · R07-006） |
| [r07-cross-peripheral-toolchain-007.md](./r07-cross-peripheral-toolchain-007.md) | 工具链命令 | cross-peripheral | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：升级状态机与断电恢复（ESP32-C3 ↔ nRF5340 · R07-007） |
| [r07-cross-peripheral-error-001.md](./r07-cross-peripheral-error-001.md) | 错误码 | cross-peripheral | 分区表与启动布局：分区标签命名 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：分区标签命名（ESP32-C3 ↔ MSP430F5529 · R07-001） |
| [r07-cross-peripheral-error-002.md](./r07-cross-peripheral-error-002.md) | 错误码 | cross-peripheral | 文件系统与掉电一致性：磨损均衡与块分配 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 5 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ 树莓派 5 · R07-002） |
| [r07-cross-peripheral-error-003.md](./r07-cross-peripheral-error-003.md) | 错误码 | cross-peripheral | Flash 读写与擦除：容量识别与 0x9F 命令 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568 错误码速查表：容量识别与 0x9F 命令（ESP32-C3 ↔ RK3568 · R07-003） |
| [r07-cross-peripheral-error-004.md](./r07-cross-peripheral-error-004.md) | 错误码 | cross-peripheral | EEPROM/NVS 配置存储：配置版本迁移 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：配置版本迁移（ESP32-C3 ↔ 全志 H3 · R07-004） |
| [r07-cross-peripheral-error-005.md](./r07-cross-peripheral-error-005.md) | 错误码 | cross-peripheral | OTA/DFU/IAP 固件升级：升级前后配置保留 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：升级前后配置保留（STM32F4 ↔ STM32F1 · R07-005） |
| [r07-cross-peripheral-error-006.md](./r07-cross-peripheral-error-006.md) | 错误码 | cross-peripheral | 分区表与启动布局：分区容量计算 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：分区容量计算（STM32F4 ↔ STM32G4 · R07-006） |
| [r07-cross-peripheral-error-007.md](./r07-cross-peripheral-error-007.md) | 错误码 | cross-peripheral | 文件系统与掉电一致性：文件系统块大小 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：文件系统块大小（STM32F4 ↔ STM32L4/L4+ · R07-007） |
| [r07-cross-peripheral-error-008.md](./r07-cross-peripheral-error-008.md) | 错误码 | cross-peripheral | Flash 读写与擦除：页编程对齐边界 | 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：页编程对齐边界（STM32F4 ↔ RP2040 · R07-008） |
| [r07-cross-peripheral-api-001.md](./r07-cross-peripheral-api-001.md) | API 对照 | cross-peripheral | Flash 读写与擦除：Flash 寿命与数据保持 | 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ ATtiny · R07-001） |
| [r07-cross-peripheral-api-002.md](./r07-cross-peripheral-api-002.md) | API 对照 | cross-peripheral | EEPROM/NVS 配置存储：配置区对齐与填充 | 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：配置区对齐与填充（STM32F4 ↔ 经典 8051 · R07-002） |
| [r07-cross-peripheral-api-003.md](./r07-cross-peripheral-api-003.md) | API 对照 | cross-peripheral | OTA/DFU/IAP 固件升级：升级日志与上报 | 跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：升级日志与上报（STM32F4 ↔ STC8 · R07-003） |
| [r07-cross-peripheral-api-004.md](./r07-cross-peripheral-api-004.md) | API 对照 | cross-peripheral | 分区表与启动布局：FATFS 分区对齐 | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：FATFS 分区对齐（STM32F4 ↔ MSP430G2 LaunchPad · R07-004） |
| [r07-cross-peripheral-api-005.md](./r07-cross-peripheral-api-005.md) | API 对照 | cross-peripheral | 文件系统与掉电一致性：文件系统日志模式 | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：文件系统日志模式（STM32F4 ↔ MSP430F5529 · R07-005） |
| [r07-cross-peripheral-api-006.md](./r07-cross-peripheral-api-006.md) | API 对照 | cross-peripheral | Flash 读写与擦除：外部 Flash 供电与去耦 | 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ 树莓派 5 · R07-006） |
| [r07-cross-peripheral-api-007.md](./r07-cross-peripheral-api-007.md) | API 对照 | cross-peripheral | EEPROM/NVS 配置存储：OTP/配置位存储 | 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568 API 对照速查表：OTP/配置位存储（STM32F4 ↔ RK3568 · R07-007） |
| [r07-cross-peripheral-api-008.md](./r07-cross-peripheral-api-008.md) | API 对照 | cross-peripheral | OTA/DFU/IAP 固件升级：分区表匹配校验 | 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：分区表匹配校验（STM32F4 ↔ 全志 H3 · R07-008） |
| [r07-cross-peripheral-api-009.md](./r07-cross-peripheral-api-009.md) | API 对照 | cross-peripheral | 分区表与启动布局：LittleFS 分区起点 | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32G4 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ STM32G4 · R07-009） |
| [r07-cross-peripheral-api-010.md](./r07-cross-peripheral-api-010.md) | API 对照 | cross-peripheral | 文件系统与掉电一致性：镜像制作与烧录 | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：镜像制作与烧录（STM32F1 ↔ STM32L4/L4+ · R07-010） |
| [r07-cross-peripheral-porting-001.md](./r07-cross-peripheral-porting-001.md) | 移植/验证 | cross-peripheral | OTA/DFU/IAP 固件升级：密文固件与解密 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——密文固件与解密（R07-001） |
| [r07-cross-peripheral-porting-002.md](./r07-cross-peripheral-porting-002.md) | 移植/验证 | cross-peripheral | 分区表与启动布局：分区表文本与镜像匹配 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——分区表文本与镜像匹配（R07-002） |
| [r07-cross-peripheral-porting-003.md](./r07-cross-peripheral-porting-003.md) | 移植/验证 | cross-peripheral | 文件系统与掉电一致性：分区格式化 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区格式化（R07-003） |
| [r07-cross-peripheral-porting-004.md](./r07-cross-peripheral-porting-004.md) | 移植/验证 | cross-peripheral | Flash 读写与擦除：量产烧录与校验 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——量产烧录与校验（R07-004） |
| [r07-cross-peripheral-porting-005.md](./r07-cross-peripheral-porting-005.md) | 移植/验证 | cross-peripheral | EEPROM/NVS 配置存储：配置回滚与默认值 | 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——配置回滚与默认值（R07-005） |
| [r07-cross-peripheral-porting-006.md](./r07-cross-peripheral-porting-006.md) | 移植/验证 | cross-peripheral | OTA/DFU/IAP 固件升级：升级失败自动回退 | 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——升级失败自动回退（R07-006） |
| [r07-cross-peripheral-porting-007.md](./r07-cross-peripheral-porting-007.md) | 移植/验证 | cross-peripheral | 分区表与启动布局：MTD/设备树分区 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——MTD/设备树分区（R07-007） |
| [r07-cross-peripheral-porting-008.md](./r07-cross-peripheral-porting-008.md) | 移植/验证 | cross-peripheral | 文件系统与掉电一致性：挂载点与 fstab | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——挂载点与 fstab（R07-008） |
| [r07-cross-peripheral-porting-009.md](./r07-cross-peripheral-porting-009.md) | 移植/验证 | cross-peripheral | Flash 读写与擦除：读保护与写保护 | 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——读保护与写保护（R07-009） |
| [r07-cross-pin-pinout-001.md](./r07-cross-pin-pinout-001.md) | 引脚映射 | cross-pin | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ ESP32-C3 · R07-001） |
| [r07-cross-pin-pinout-002.md](./r07-cross-pin-pinout-002.md) | 引脚映射 | cross-pin | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32F4 · R07-002） |
| [r07-cross-pin-pinout-003.md](./r07-cross-pin-pinout-003.md) | 引脚映射 | cross-pin | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ STM32F1 · R07-003） |
| [r07-cross-pin-pinout-004.md](./r07-cross-pin-pinout-004.md) | 引脚映射 | cross-pin | 分区表与启动布局：分区表偏移与页对齐 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ STM32G4 · R07-004） |
| [r07-cross-pin-pinout-005.md](./r07-cross-pin-pinout-005.md) | 引脚映射 | cross-pin | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ STM32L4/L4+ · R07-005） |
| [r07-cross-pin-pinout-006.md](./r07-cross-pin-pinout-006.md) | 引脚映射 | cross-pin | Flash 读写与擦除：多线 SPI 模式对照 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ RP2040 · R07-006） |
| [r07-cross-pin-pinout-007.md](./r07-cross-pin-pinout-007.md) | 引脚映射 | cross-pin | EEPROM/NVS 配置存储：ACK 轮询与超时 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ RP2350 · R07-007） |
| [r07-cross-pin-periph-001.md](./r07-cross-pin-periph-001.md) | 外设/寄存器 | cross-pin | OTA/DFU/IAP 固件升级：USB DFU 升级 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ STC8 · R07-001） |
| [r07-cross-pin-periph-002.md](./r07-cross-pin-periph-002.md) | 外设/寄存器 | cross-pin | 分区表与启动布局：启动槽与 otadata 对照 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ MSP430G2 LaunchPad · R07-002） |
| [r07-cross-pin-periph-003.md](./r07-cross-pin-periph-003.md) | 外设/寄存器 | cross-pin | 文件系统与掉电一致性：根文件系统与只读分区 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ MSP430F5529 · R07-003） |
| [r07-cross-pin-periph-004.md](./r07-cross-pin-periph-004.md) | 外设/寄存器 | cross-pin | Flash 读写与擦除：写保护与状态寄存器 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ 树莓派 5 · R07-004） |
| [r07-cross-pin-periph-005.md](./r07-cross-pin-periph-005.md) | 外设/寄存器 | cross-pin | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S3 ↔ RK3568 · R07-005） |
| [r07-cross-pin-periph-006.md](./r07-cross-pin-periph-006.md) | 外设/寄存器 | cross-pin | OTA/DFU/IAP 固件升级：UART IAP 升级 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：UART IAP 升级（ESP32-S3 ↔ 全志 H3 · R07-006） |
| [r07-cross-pin-periph-007.md](./r07-cross-pin-periph-007.md) | 外设/寄存器 | cross-pin | 分区表与启动布局：A/B 应用分区 | 跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ ESP32-C3 · R07-007） |
| [r07-cross-pin-wiring-001.md](./r07-cross-pin-wiring-001.md) | 模块接线 | cross-pin | 文件系统与掉电一致性：临时文件写后替换 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF52 · R07-001） |
| [r07-cross-pin-wiring-002.md](./r07-cross-pin-wiring-002.md) | 模块接线 | cross-pin | Flash 读写与擦除：双 Bank 交换与回滚 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ nRF5340 · R07-002） |
| [r07-cross-pin-wiring-003.md](./r07-cross-pin-wiring-003.md) | 模块接线 | cross-pin | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54L15 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ nRF54L15 · R07-003） |
| [r07-cross-pin-wiring-004.md](./r07-cross-pin-wiring-004.md) | 模块接线 | cross-pin | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ ATmega328P · R07-004） |
| [r07-cross-pin-wiring-005.md](./r07-cross-pin-wiring-005.md) | 模块接线 | cross-pin | 分区表与启动布局：链接脚本与 Flash 偏移 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ ATtiny · R07-005） |
| [r07-cross-pin-wiring-006.md](./r07-cross-pin-wiring-006.md) | 模块接线 | cross-pin | 文件系统与掉电一致性：目录项与掉电恢复 | 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ 经典 8051 · R07-006） |
| [r07-cross-pin-toolchain-001.md](./r07-cross-pin-toolchain-001.md) | 工具链命令 | cross-pin | EEPROM/NVS 配置存储：无擦除配置写入 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32F1 · R07-001） |
| [r07-cross-pin-toolchain-002.md](./r07-cross-pin-toolchain-002.md) | 工具链命令 | cross-pin | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ STM32G4 · R07-002） |
| [r07-cross-pin-toolchain-003.md](./r07-cross-pin-toolchain-003.md) | 工具链命令 | cross-pin | 分区表与启动布局：参数页双备份 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：参数页双备份（ESP32-C3 ↔ STM32L4/L4+ · R07-003） |
| [r07-cross-pin-toolchain-004.md](./r07-cross-pin-toolchain-004.md) | 工具链命令 | cross-pin | 文件系统与掉电一致性：挂载失败排查 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ RP2040 · R07-004） |
| [r07-cross-pin-toolchain-005.md](./r07-cross-pin-toolchain-005.md) | 工具链命令 | cross-pin | Flash 读写与擦除：SPI 时序与上拉 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ RP2350 · R07-005） |
| [r07-cross-pin-toolchain-006.md](./r07-cross-pin-toolchain-006.md) | 工具链命令 | cross-pin | EEPROM/NVS 配置存储：掉电配置原子写 | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ nRF52 · R07-006） |
| [r07-cross-pin-error-001.md](./r07-cross-pin-error-001.md) | 错误码 | cross-pin | 分区表与启动布局：分区标签命名 | 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：分区标签命名（ESP32-C3 ↔ MSP430F5529 · R07-001） |
| [r07-cross-pin-error-002.md](./r07-cross-pin-error-002.md) | 错误码 | cross-pin | 文件系统与掉电一致性：磨损均衡与块分配 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 5 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ 树莓派 5 · R07-002） |
| [r07-cross-pin-error-003.md](./r07-cross-pin-error-003.md) | 错误码 | cross-pin | Flash 读写与擦除：容量识别与 0x9F 命令 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568 错误码速查表：容量识别与 0x9F 命令（ESP32-C3 ↔ RK3568 · R07-003） |
| [r07-cross-pin-error-004.md](./r07-cross-pin-error-004.md) | 错误码 | cross-pin | EEPROM/NVS 配置存储：配置版本迁移 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3 错误码速查表：配置版本迁移（ESP32-C3 ↔ 全志 H3 · R07-004） |
| [r07-cross-pin-error-005.md](./r07-cross-pin-error-005.md) | 错误码 | cross-pin | OTA/DFU/IAP 固件升级：升级前后配置保留 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：升级前后配置保留（STM32F4 ↔ STM32F1 · R07-005） |
| [r07-cross-pin-error-006.md](./r07-cross-pin-error-006.md) | 错误码 | cross-pin | 分区表与启动布局：分区容量计算 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32G4 错误码速查表：分区容量计算（STM32F4 ↔ STM32G4 · R07-006） |
| [r07-cross-pin-error-007.md](./r07-cross-pin-error-007.md) | 错误码 | cross-pin | 文件系统与掉电一致性：文件系统块大小 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：文件系统块大小（STM32F4 ↔ STM32L4/L4+ · R07-007） |
| [r07-cross-pin-api-001.md](./r07-cross-pin-api-001.md) | API 对照 | cross-pin | Flash 读写与擦除：Flash 寿命与数据保持 | 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ ATtiny · R07-001） |
| [r07-cross-pin-api-002.md](./r07-cross-pin-api-002.md) | API 对照 | cross-pin | EEPROM/NVS 配置存储：配置区对齐与填充 | 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：配置区对齐与填充（STM32F4 ↔ 经典 8051 · R07-002） |
| [r07-cross-pin-api-003.md](./r07-cross-pin-api-003.md) | API 对照 | cross-pin | OTA/DFU/IAP 固件升级：升级日志与上报 | 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：升级日志与上报（STM32F4 ↔ STC8 · R07-003） |
| [r07-cross-pin-api-004.md](./r07-cross-pin-api-004.md) | API 对照 | cross-pin | 分区表与启动布局：FATFS 分区对齐 | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：FATFS 分区对齐（STM32F4 ↔ MSP430G2 LaunchPad · R07-004） |
| [r07-cross-pin-api-005.md](./r07-cross-pin-api-005.md) | API 对照 | cross-pin | 文件系统与掉电一致性：文件系统日志模式 | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：文件系统日志模式（STM32F4 ↔ MSP430F5529 · R07-005） |
| [r07-cross-pin-api-006.md](./r07-cross-pin-api-006.md) | API 对照 | cross-pin | Flash 读写与擦除：外部 Flash 供电与去耦 | 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 5 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ 树莓派 5 · R07-006） |
| [r07-cross-pin-api-007.md](./r07-cross-pin-api-007.md) | API 对照 | cross-pin | EEPROM/NVS 配置存储：OTP/配置位存储 | 跨平台引脚复用与电气｜STM32F4 ↔ RK3568 API 对照速查表：OTP/配置位存储（STM32F4 ↔ RK3568 · R07-007） |
| [r07-cross-pin-api-008.md](./r07-cross-pin-api-008.md) | API 对照 | cross-pin | OTA/DFU/IAP 固件升级：分区表匹配校验 | 跨平台引脚复用与电气｜STM32F4 ↔ 全志 H3 API 对照速查表：分区表匹配校验（STM32F4 ↔ 全志 H3 · R07-008） |
| [r07-cross-pin-api-009.md](./r07-cross-pin-api-009.md) | API 对照 | cross-pin | 分区表与启动布局：LittleFS 分区起点 | 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ STM32G4 · R07-009） |
| [r07-cross-pin-porting-001.md](./r07-cross-pin-porting-001.md) | 移植/验证 | cross-pin | OTA/DFU/IAP 固件升级：密文固件与解密 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——密文固件与解密（R07-001） |
| [r07-cross-pin-porting-002.md](./r07-cross-pin-porting-002.md) | 移植/验证 | cross-pin | 分区表与启动布局：分区表文本与镜像匹配 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——分区表文本与镜像匹配（R07-002） |
| [r07-cross-pin-porting-003.md](./r07-cross-pin-porting-003.md) | 移植/验证 | cross-pin | 文件系统与掉电一致性：分区格式化 | 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区格式化（R07-003） |
| [r07-cross-pin-porting-004.md](./r07-cross-pin-porting-004.md) | 移植/验证 | cross-pin | Flash 读写与擦除：量产烧录与校验 | 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——量产烧录与校验（R07-004） |
| [r07-cross-pin-porting-005.md](./r07-cross-pin-porting-005.md) | 移植/验证 | cross-pin | EEPROM/NVS 配置存储：配置回滚与默认值 | 跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——配置回滚与默认值（R07-005） |
| [r07-cross-pin-porting-006.md](./r07-cross-pin-porting-006.md) | 移植/验证 | cross-pin | OTA/DFU/IAP 固件升级：升级失败自动回退 | 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——升级失败自动回退（R07-006） |
| [r07-cross-pin-porting-007.md](./r07-cross-pin-porting-007.md) | 移植/验证 | cross-pin | 分区表与启动布局：MTD/设备树分区 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——MTD/设备树分区（R07-007） |
| [r07-cross-pin-porting-008.md](./r07-cross-pin-porting-008.md) | 移植/验证 | cross-pin | 文件系统与掉电一致性：挂载点与 fstab | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——挂载点与 fstab（R07-008） |
| [r07-cross-porting-pinout-001.md](./r07-cross-porting-pinout-001.md) | 引脚映射 | cross-porting | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32F1 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ STM32F1 · R07-001） |
| [r07-cross-porting-pinout-002.md](./r07-cross-porting-pinout-002.md) | 引脚映射 | cross-porting | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32G4 · R07-002） |
| [r07-cross-porting-pinout-003.md](./r07-cross-porting-pinout-003.md) | 引脚映射 | cross-porting | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ STM32L4/L4+ · R07-003） |
| [r07-cross-porting-pinout-004.md](./r07-cross-porting-pinout-004.md) | 引脚映射 | cross-porting | 分区表与启动布局：分区表偏移与页对齐 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ RP2040 · R07-004） |
| [r07-cross-porting-pinout-005.md](./r07-cross-porting-pinout-005.md) | 引脚映射 | cross-porting | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ RP2350 · R07-005） |
| [r07-cross-porting-pinout-006.md](./r07-cross-porting-pinout-006.md) | 引脚映射 | cross-porting | Flash 读写与擦除：多线 SPI 模式对照 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ nRF52 · R07-006） |
| [r07-cross-porting-pinout-007.md](./r07-cross-porting-pinout-007.md) | 引脚映射 | cross-porting | EEPROM/NVS 配置存储：ACK 轮询与超时 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ nRF5340 · R07-007） |
| [r07-cross-porting-pinout-008.md](./r07-cross-porting-pinout-008.md) | 引脚映射 | cross-porting | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3 ↔ nRF54L15 · R07-008） |
| [r07-cross-porting-periph-001.md](./r07-cross-porting-periph-001.md) | 外设/寄存器 | cross-porting | OTA/DFU/IAP 固件升级：USB DFU 升级 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ MSP430F5529 · R07-001） |
| [r07-cross-porting-periph-002.md](./r07-cross-porting-periph-002.md) | 外设/寄存器 | cross-porting | 分区表与启动布局：启动槽与 otadata 对照 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ 树莓派 5 · R07-002） |
| [r07-cross-porting-periph-003.md](./r07-cross-porting-periph-003.md) | 外设/寄存器 | cross-porting | 文件系统与掉电一致性：根文件系统与只读分区 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ RK3568 · R07-003） |
| [r07-cross-porting-periph-004.md](./r07-cross-porting-periph-004.md) | 外设/寄存器 | cross-porting | Flash 读写与擦除：写保护与状态寄存器 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ 全志 H3 · R07-004） |
| [r07-cross-porting-periph-005.md](./r07-cross-porting-periph-005.md) | 外设/寄存器 | cross-porting | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32 classic ↔ ESP32-C3 · R07-005） |
| [r07-cross-porting-periph-006.md](./r07-cross-porting-periph-006.md) | 外设/寄存器 | cross-porting | OTA/DFU/IAP 固件升级：UART IAP 升级 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ STM32F4 · R07-006） |
| [r07-cross-porting-periph-007.md](./r07-cross-porting-periph-007.md) | 外设/寄存器 | cross-porting | 分区表与启动布局：A/B 应用分区 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ STM32F1 · R07-007） |
| [r07-cross-porting-periph-008.md](./r07-cross-porting-periph-008.md) | 外设/寄存器 | cross-porting | 文件系统与掉电一致性：UBI/UBIFS 与块管理 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ STM32G4 · R07-008） |
| [r07-cross-porting-periph-009.md](./r07-cross-porting-periph-009.md) | 外设/寄存器 | cross-porting | Flash 读写与擦除：XIP 与内存映射 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：XIP 与内存映射（ESP32 classic ↔ STM32L4/L4+ · R07-009） |
| [r07-cross-porting-wiring-001.md](./r07-cross-porting-wiring-001.md) | 模块接线 | cross-porting | 文件系统与掉电一致性：临时文件写后替换 | 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF54L15 · R07-001） |
| [r07-cross-porting-wiring-002.md](./r07-cross-porting-wiring-002.md) | 模块接线 | cross-porting | Flash 读写与擦除：双 Bank 交换与回滚 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ ATmega328P · R07-002） |
| [r07-cross-porting-wiring-003.md](./r07-cross-porting-wiring-003.md) | 模块接线 | cross-porting | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ ATtiny · R07-003） |
| [r07-cross-porting-wiring-004.md](./r07-cross-porting-wiring-004.md) | 模块接线 | cross-porting | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ 经典 8051 · R07-004） |
| [r07-cross-porting-wiring-005.md](./r07-cross-porting-wiring-005.md) | 模块接线 | cross-porting | 分区表与启动布局：链接脚本与 Flash 偏移 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ STC8 · R07-005） |
| [r07-cross-porting-wiring-006.md](./r07-cross-porting-wiring-006.md) | 模块接线 | cross-porting | 文件系统与掉电一致性：目录项与掉电恢复 | 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ MSP430G2 LaunchPad · R07-006） |
| [r07-cross-porting-toolchain-001.md](./r07-cross-porting-toolchain-001.md) | 工具链命令 | cross-porting | EEPROM/NVS 配置存储：无擦除配置写入 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32L4/L4+ · R07-001） |
| [r07-cross-porting-toolchain-002.md](./r07-cross-porting-toolchain-002.md) | 工具链命令 | cross-porting | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2040 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ RP2040 · R07-002） |
| [r07-cross-porting-toolchain-003.md](./r07-cross-porting-toolchain-003.md) | 工具链命令 | cross-porting | 分区表与启动布局：参数页双备份 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：参数页双备份（ESP32-C3 ↔ RP2350 · R07-003） |
| [r07-cross-porting-toolchain-004.md](./r07-cross-porting-toolchain-004.md) | 工具链命令 | cross-porting | 文件系统与掉电一致性：挂载失败排查 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ nRF52 · R07-004） |
| [r07-cross-porting-toolchain-005.md](./r07-cross-porting-toolchain-005.md) | 工具链命令 | cross-porting | Flash 读写与擦除：SPI 时序与上拉 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ nRF5340 · R07-005） |
| [r07-cross-porting-toolchain-006.md](./r07-cross-porting-toolchain-006.md) | 工具链命令 | cross-porting | EEPROM/NVS 配置存储：掉电配置原子写 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ nRF54L15 · R07-006） |
| [r07-cross-porting-toolchain-007.md](./r07-cross-porting-toolchain-007.md) | 工具链命令 | cross-porting | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：升级状态机与断电恢复（ESP32-C3 ↔ ATmega328P · R07-007） |
| [r07-cross-porting-error-001.md](./r07-cross-porting-error-001.md) | 错误码 | cross-porting | 分区表与启动布局：分区标签命名 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568 错误码速查表：分区标签命名（ESP32-C3 ↔ RK3568 · R07-001） |
| [r07-cross-porting-error-002.md](./r07-cross-porting-error-002.md) | 错误码 | cross-porting | 文件系统与掉电一致性：磨损均衡与块分配 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ 全志 H3 · R07-002） |
| [r07-cross-porting-error-003.md](./r07-cross-porting-error-003.md) | 错误码 | cross-porting | Flash 读写与擦除：容量识别与 0x9F 命令 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ STM32F1 · R07-003） |
| [r07-cross-porting-error-004.md](./r07-cross-porting-error-004.md) | 错误码 | cross-porting | EEPROM/NVS 配置存储：配置版本迁移 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：配置版本迁移（STM32F4 ↔ STM32G4 · R07-004） |
| [r07-cross-porting-error-005.md](./r07-cross-porting-error-005.md) | 错误码 | cross-porting | OTA/DFU/IAP 固件升级：升级前后配置保留 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：升级前后配置保留（STM32F4 ↔ STM32L4/L4+ · R07-005） |
| [r07-cross-porting-error-006.md](./r07-cross-porting-error-006.md) | 错误码 | cross-porting | 分区表与启动布局：分区容量计算 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：分区容量计算（STM32F4 ↔ RP2040 · R07-006） |
| [r07-cross-porting-error-007.md](./r07-cross-porting-error-007.md) | 错误码 | cross-porting | 文件系统与掉电一致性：文件系统块大小 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：文件系统块大小（STM32F4 ↔ RP2350 · R07-007） |
| [r07-cross-porting-error-008.md](./r07-cross-porting-error-008.md) | 错误码 | cross-porting | Flash 读写与擦除：页编程对齐边界 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：页编程对齐边界（STM32F4 ↔ nRF52 · R07-008） |
| [r07-cross-porting-error-009.md](./r07-cross-porting-error-009.md) | 错误码 | cross-porting | EEPROM/NVS 配置存储：写次数寿命预算 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：写次数寿命预算（STM32F4 ↔ nRF5340 · R07-009） |
| [r07-cross-porting-api-001.md](./r07-cross-porting-api-001.md) | API 对照 | cross-porting | Flash 读写与擦除：Flash 寿命与数据保持 | 跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ STC8 · R07-001） |
| [r07-cross-porting-api-002.md](./r07-cross-porting-api-002.md) | API 对照 | cross-porting | EEPROM/NVS 配置存储：配置区对齐与填充 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：配置区对齐与填充（STM32F4 ↔ MSP430G2 LaunchPad · R07-002） |
| [r07-cross-porting-api-003.md](./r07-cross-porting-api-003.md) | API 对照 | cross-porting | OTA/DFU/IAP 固件升级：升级日志与上报 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：升级日志与上报（STM32F4 ↔ MSP430F5529 · R07-003） |
| [r07-cross-porting-api-004.md](./r07-cross-porting-api-004.md) | API 对照 | cross-porting | 分区表与启动布局：FATFS 分区对齐 | 跨平台移植指南+验证清单｜STM32F4 ↔ 树莓派 5 API 对照速查表：FATFS 分区对齐（STM32F4 ↔ 树莓派 5 · R07-004） |
| [r07-cross-porting-api-005.md](./r07-cross-porting-api-005.md) | API 对照 | cross-porting | 文件系统与掉电一致性：文件系统日志模式 | 跨平台移植指南+验证清单｜STM32F4 ↔ RK3568 API 对照速查表：文件系统日志模式（STM32F4 ↔ RK3568 · R07-005） |
| [r07-cross-porting-api-006.md](./r07-cross-porting-api-006.md) | API 对照 | cross-porting | Flash 读写与擦除：外部 Flash 供电与去耦 | 跨平台移植指南+验证清单｜STM32F4 ↔ 全志 H3 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ 全志 H3 · R07-006） |
| [r07-cross-porting-api-007.md](./r07-cross-porting-api-007.md) | API 对照 | cross-porting | EEPROM/NVS 配置存储：OTP/配置位存储 | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：OTP/配置位存储（STM32F1 ↔ STM32G4 · R07-007） |
| [r07-cross-porting-api-008.md](./r07-cross-porting-api-008.md) | API 对照 | cross-porting | OTA/DFU/IAP 固件升级：分区表匹配校验 | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：分区表匹配校验（STM32F1 ↔ STM32L4/L4+ · R07-008） |
| [r07-cross-porting-api-009.md](./r07-cross-porting-api-009.md) | API 对照 | cross-porting | 分区表与启动布局：LittleFS 分区起点 | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ RP2040 · R07-009） |
| [r07-cross-porting-api-010.md](./r07-cross-porting-api-010.md) | API 对照 | cross-porting | 文件系统与掉电一致性：镜像制作与烧录 | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：镜像制作与烧录（STM32F1 ↔ RP2350 · R07-010） |
| [r07-cross-porting-api-011.md](./r07-cross-porting-api-011.md) | API 对照 | cross-porting | Flash 读写与擦除：SPI 模式 0/3 核对 | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：SPI 模式 0/3 核对（STM32F1 ↔ nRF52 · R07-011） |
| [r07-cross-porting-porting-001.md](./r07-cross-porting-porting-001.md) | 移植/验证 | cross-porting | OTA/DFU/IAP 固件升级：密文固件与解密 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——密文固件与解密（R07-001） |
| [r07-cross-porting-porting-002.md](./r07-cross-porting-porting-002.md) | 移植/验证 | cross-porting | 分区表与启动布局：分区表文本与镜像匹配 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——分区表文本与镜像匹配（R07-002） |
| [r07-cross-porting-porting-003.md](./r07-cross-porting-porting-003.md) | 移植/验证 | cross-porting | 文件系统与掉电一致性：分区格式化 | 跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——分区格式化（R07-003） |
| [r07-cross-porting-porting-004.md](./r07-cross-porting-porting-004.md) | 移植/验证 | cross-porting | Flash 读写与擦除：量产烧录与校验 | 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——量产烧录与校验（R07-004） |
| [r07-cross-porting-porting-005.md](./r07-cross-porting-porting-005.md) | 移植/验证 | cross-porting | EEPROM/NVS 配置存储：配置回滚与默认值 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——配置回滚与默认值（R07-005） |
| [r07-cross-porting-porting-006.md](./r07-cross-porting-porting-006.md) | 移植/验证 | cross-porting | OTA/DFU/IAP 固件升级：升级失败自动回退 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——升级失败自动回退（R07-006） |
| [r07-cross-porting-porting-007.md](./r07-cross-porting-porting-007.md) | 移植/验证 | cross-porting | 分区表与启动布局：MTD/设备树分区 | 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——MTD/设备树分区（R07-007） |
| [r07-cross-porting-porting-008.md](./r07-cross-porting-porting-008.md) | 移植/验证 | cross-porting | 文件系统与掉电一致性：挂载点与 fstab | 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——挂载点与 fstab（R07-008） |
| [r07-cross-porting-porting-009.md](./r07-cross-porting-porting-009.md) | 移植/验证 | cross-porting | Flash 读写与擦除：读保护与写保护 | 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——读保护与写保护（R07-009） |
| [r07-cross-porting-porting-010.md](./r07-cross-porting-porting-010.md) | 移植/验证 | cross-porting | EEPROM/NVS 配置存储：只读配置与校准表 | 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——只读配置与校准表（R07-010） |
| [r07-cross-toolchain-pinout-001.md](./r07-cross-toolchain-pinout-001.md) | 引脚映射 | cross-toolchain | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 跨平台工具链命令｜ESP32-S3 ↔ STM32F1 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ STM32F1 · R07-001） |
| [r07-cross-toolchain-pinout-002.md](./r07-cross-toolchain-pinout-002.md) | 引脚映射 | cross-toolchain | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32G4 · R07-002） |
| [r07-cross-toolchain-pinout-003.md](./r07-cross-toolchain-pinout-003.md) | 引脚映射 | cross-toolchain | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ STM32L4/L4+ · R07-003） |
| [r07-cross-toolchain-pinout-004.md](./r07-cross-toolchain-pinout-004.md) | 引脚映射 | cross-toolchain | 分区表与启动布局：分区表偏移与页对齐 | 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ RP2040 · R07-004） |
| [r07-cross-toolchain-pinout-005.md](./r07-cross-toolchain-pinout-005.md) | 引脚映射 | cross-toolchain | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ RP2350 · R07-005） |
| [r07-cross-toolchain-pinout-006.md](./r07-cross-toolchain-pinout-006.md) | 引脚映射 | cross-toolchain | Flash 读写与擦除：多线 SPI 模式对照 | 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ nRF52 · R07-006） |
| [r07-cross-toolchain-periph-001.md](./r07-cross-toolchain-periph-001.md) | 外设/寄存器 | cross-toolchain | OTA/DFU/IAP 固件升级：USB DFU 升级 | 跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ MSP430F5529 · R07-001） |
| [r07-cross-toolchain-periph-002.md](./r07-cross-toolchain-periph-002.md) | 外设/寄存器 | cross-toolchain | 分区表与启动布局：启动槽与 otadata 对照 | 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ 树莓派 5 · R07-002） |
| [r07-cross-toolchain-periph-003.md](./r07-cross-toolchain-periph-003.md) | 外设/寄存器 | cross-toolchain | 文件系统与掉电一致性：根文件系统与只读分区 | 跨平台工具链命令｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ RK3568 · R07-003） |
| [r07-cross-toolchain-periph-004.md](./r07-cross-toolchain-periph-004.md) | 外设/寄存器 | cross-toolchain | Flash 读写与擦除：写保护与状态寄存器 | 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ 全志 H3 · R07-004） |
| [r07-cross-toolchain-periph-005.md](./r07-cross-toolchain-periph-005.md) | 外设/寄存器 | cross-toolchain | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32 classic ↔ ESP32-C3 · R07-005） |
| [r07-cross-toolchain-periph-006.md](./r07-cross-toolchain-periph-006.md) | 外设/寄存器 | cross-toolchain | OTA/DFU/IAP 固件升级：UART IAP 升级 | 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ STM32F4 · R07-006） |
| [r07-cross-toolchain-periph-007.md](./r07-cross-toolchain-periph-007.md) | 外设/寄存器 | cross-toolchain | 分区表与启动布局：A/B 应用分区 | 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ STM32F1 · R07-007） |
| [r07-cross-toolchain-wiring-001.md](./r07-cross-toolchain-wiring-001.md) | 模块接线 | cross-toolchain | 文件系统与掉电一致性：临时文件写后替换 | 跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF54L15 · R07-001） |
| [r07-cross-toolchain-wiring-002.md](./r07-cross-toolchain-wiring-002.md) | 模块接线 | cross-toolchain | Flash 读写与擦除：双 Bank 交换与回滚 | 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ ATmega328P · R07-002） |
| [r07-cross-toolchain-wiring-003.md](./r07-cross-toolchain-wiring-003.md) | 模块接线 | cross-toolchain | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ ATtiny · R07-003） |
| [r07-cross-toolchain-wiring-004.md](./r07-cross-toolchain-wiring-004.md) | 模块接线 | cross-toolchain | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ 经典 8051 · R07-004） |
| [r07-cross-toolchain-wiring-005.md](./r07-cross-toolchain-wiring-005.md) | 模块接线 | cross-toolchain | 分区表与启动布局：链接脚本与 Flash 偏移 | 跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ STC8 · R07-005） |
| [r07-cross-toolchain-toolchain-001.md](./r07-cross-toolchain-toolchain-001.md) | 工具链命令 | cross-toolchain | EEPROM/NVS 配置存储：无擦除配置写入 | 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32L4/L4+ · R07-001） |
| [r07-cross-toolchain-toolchain-002.md](./r07-cross-toolchain-toolchain-002.md) | 工具链命令 | cross-toolchain | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ RP2040 · R07-002） |
| [r07-cross-toolchain-toolchain-003.md](./r07-cross-toolchain-toolchain-003.md) | 工具链命令 | cross-toolchain | 分区表与启动布局：参数页双备份 | 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：参数页双备份（ESP32-C3 ↔ RP2350 · R07-003） |
| [r07-cross-toolchain-toolchain-004.md](./r07-cross-toolchain-toolchain-004.md) | 工具链命令 | cross-toolchain | 文件系统与掉电一致性：挂载失败排查 | 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ nRF52 · R07-004） |
| [r07-cross-toolchain-toolchain-005.md](./r07-cross-toolchain-toolchain-005.md) | 工具链命令 | cross-toolchain | Flash 读写与擦除：SPI 时序与上拉 | 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ nRF5340 · R07-005） |
| [r07-cross-toolchain-toolchain-006.md](./r07-cross-toolchain-toolchain-006.md) | 工具链命令 | cross-toolchain | EEPROM/NVS 配置存储：掉电配置原子写 | 跨平台工具链命令｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ nRF54L15 · R07-006） |
| [r07-cross-toolchain-error-001.md](./r07-cross-toolchain-error-001.md) | 错误码 | cross-toolchain | 分区表与启动布局：分区标签命名 | 跨平台工具链命令｜ESP32-C3 ↔ RK3568 错误码速查表：分区标签命名（ESP32-C3 ↔ RK3568 · R07-001） |
| [r07-cross-toolchain-error-002.md](./r07-cross-toolchain-error-002.md) | 错误码 | cross-toolchain | 文件系统与掉电一致性：磨损均衡与块分配 | 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ 全志 H3 · R07-002） |
| [r07-cross-toolchain-error-003.md](./r07-cross-toolchain-error-003.md) | 错误码 | cross-toolchain | Flash 读写与擦除：容量识别与 0x9F 命令 | 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ STM32F1 · R07-003） |
| [r07-cross-toolchain-error-004.md](./r07-cross-toolchain-error-004.md) | 错误码 | cross-toolchain | EEPROM/NVS 配置存储：配置版本迁移 | 跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：配置版本迁移（STM32F4 ↔ STM32G4 · R07-004） |
| [r07-cross-toolchain-error-005.md](./r07-cross-toolchain-error-005.md) | 错误码 | cross-toolchain | OTA/DFU/IAP 固件升级：升级前后配置保留 | 跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：升级前后配置保留（STM32F4 ↔ STM32L4/L4+ · R07-005） |
| [r07-cross-toolchain-error-006.md](./r07-cross-toolchain-error-006.md) | 错误码 | cross-toolchain | 分区表与启动布局：分区容量计算 | 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：分区容量计算（STM32F4 ↔ RP2040 · R07-006） |
| [r07-cross-toolchain-error-007.md](./r07-cross-toolchain-error-007.md) | 错误码 | cross-toolchain | 文件系统与掉电一致性：文件系统块大小 | 跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：文件系统块大小（STM32F4 ↔ RP2350 · R07-007） |
| [r07-cross-toolchain-api-001.md](./r07-cross-toolchain-api-001.md) | API 对照 | cross-toolchain | Flash 读写与擦除：Flash 寿命与数据保持 | 跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ STC8 · R07-001） |
| [r07-cross-toolchain-api-002.md](./r07-cross-toolchain-api-002.md) | API 对照 | cross-toolchain | EEPROM/NVS 配置存储：配置区对齐与填充 | 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：配置区对齐与填充（STM32F4 ↔ MSP430G2 LaunchPad · R07-002） |
| [r07-cross-toolchain-api-003.md](./r07-cross-toolchain-api-003.md) | API 对照 | cross-toolchain | OTA/DFU/IAP 固件升级：升级日志与上报 | 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：升级日志与上报（STM32F4 ↔ MSP430F5529 · R07-003） |
| [r07-cross-toolchain-api-004.md](./r07-cross-toolchain-api-004.md) | API 对照 | cross-toolchain | 分区表与启动布局：FATFS 分区对齐 | 跨平台工具链命令｜STM32F4 ↔ 树莓派 5 API 对照速查表：FATFS 分区对齐（STM32F4 ↔ 树莓派 5 · R07-004） |
| [r07-cross-toolchain-api-005.md](./r07-cross-toolchain-api-005.md) | API 对照 | cross-toolchain | 文件系统与掉电一致性：文件系统日志模式 | 跨平台工具链命令｜STM32F4 ↔ RK3568 API 对照速查表：文件系统日志模式（STM32F4 ↔ RK3568 · R07-005） |
| [r07-cross-toolchain-api-006.md](./r07-cross-toolchain-api-006.md) | API 对照 | cross-toolchain | Flash 读写与擦除：外部 Flash 供电与去耦 | 跨平台工具链命令｜STM32F4 ↔ 全志 H3 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ 全志 H3 · R07-006） |
| [r07-cross-toolchain-api-007.md](./r07-cross-toolchain-api-007.md) | API 对照 | cross-toolchain | EEPROM/NVS 配置存储：OTP/配置位存储 | 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：OTP/配置位存储（STM32F1 ↔ STM32G4 · R07-007） |
| [r07-cross-toolchain-api-008.md](./r07-cross-toolchain-api-008.md) | API 对照 | cross-toolchain | OTA/DFU/IAP 固件升级：分区表匹配校验 | 跨平台工具链命令｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：分区表匹配校验（STM32F1 ↔ STM32L4/L4+ · R07-008） |
| [r07-cross-toolchain-api-009.md](./r07-cross-toolchain-api-009.md) | API 对照 | cross-toolchain | 分区表与启动布局：LittleFS 分区起点 | 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ RP2040 · R07-009） |
| [r07-cross-toolchain-porting-001.md](./r07-cross-toolchain-porting-001.md) | 移植/验证 | cross-toolchain | OTA/DFU/IAP 固件升级：密文固件与解密 | 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——密文固件与解密（R07-001） |
| [r07-cross-toolchain-porting-002.md](./r07-cross-toolchain-porting-002.md) | 移植/验证 | cross-toolchain | 分区表与启动布局：分区表文本与镜像匹配 | 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——分区表文本与镜像匹配（R07-002） |
| [r07-cross-toolchain-porting-003.md](./r07-cross-toolchain-porting-003.md) | 移植/验证 | cross-toolchain | 文件系统与掉电一致性：分区格式化 | 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——分区格式化（R07-003） |
| [r07-cross-toolchain-porting-004.md](./r07-cross-toolchain-porting-004.md) | 移植/验证 | cross-toolchain | Flash 读写与擦除：量产烧录与校验 | 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——量产烧录与校验（R07-004） |
| [r07-cross-toolchain-porting-005.md](./r07-cross-toolchain-porting-005.md) | 移植/验证 | cross-toolchain | EEPROM/NVS 配置存储：配置回滚与默认值 | 跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——配置回滚与默认值（R07-005） |
| [r07-cross-toolchain-porting-006.md](./r07-cross-toolchain-porting-006.md) | 移植/验证 | cross-toolchain | OTA/DFU/IAP 固件升级：升级失败自动回退 | 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——升级失败自动回退（R07-006） |
| [r07-cross-toolchain-porting-007.md](./r07-cross-toolchain-porting-007.md) | 移植/验证 | cross-toolchain | 分区表与启动布局：MTD/设备树分区 | 跨平台工具链命令｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——MTD/设备树分区（R07-007） |
| [r07-cross-wiring-pinout-001.md](./r07-cross-wiring-pinout-001.md) | 引脚映射 | cross-wiring | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ STM32F4 · R07-001） |
| [r07-cross-wiring-pinout-002.md](./r07-cross-wiring-pinout-002.md) | 引脚映射 | cross-wiring | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32F1 · R07-002） |
| [r07-cross-wiring-pinout-003.md](./r07-cross-wiring-pinout-003.md) | 引脚映射 | cross-wiring | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 跨平台模块接线｜ESP32-S3 ↔ STM32G4 引脚映射速查表：A/B 双分区 OTA（ESP32-S3 ↔ STM32G4 · R07-003） |
| [r07-cross-wiring-pinout-004.md](./r07-cross-wiring-pinout-004.md) | 引脚映射 | cross-wiring | 分区表与启动布局：分区表偏移与页对齐 | 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ STM32L4/L4+ · R07-004） |
| [r07-cross-wiring-pinout-005.md](./r07-cross-wiring-pinout-005.md) | 引脚映射 | cross-wiring | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ RP2040 · R07-005） |
| [r07-cross-wiring-pinout-006.md](./r07-cross-wiring-pinout-006.md) | 引脚映射 | cross-wiring | Flash 读写与擦除：多线 SPI 模式对照 | 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ RP2350 · R07-006） |
| [r07-cross-wiring-periph-001.md](./r07-cross-wiring-periph-001.md) | 外设/寄存器 | cross-wiring | OTA/DFU/IAP 固件升级：USB DFU 升级 | 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ MSP430G2 LaunchPad · R07-001） |
| [r07-cross-wiring-periph-002.md](./r07-cross-wiring-periph-002.md) | 外设/寄存器 | cross-wiring | 分区表与启动布局：启动槽与 otadata 对照 | 跨平台模块接线｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ MSP430F5529 · R07-002） |
| [r07-cross-wiring-periph-003.md](./r07-cross-wiring-periph-003.md) | 外设/寄存器 | cross-wiring | 文件系统与掉电一致性：根文件系统与只读分区 | 跨平台模块接线｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ 树莓派 5 · R07-003） |
| [r07-cross-wiring-periph-004.md](./r07-cross-wiring-periph-004.md) | 外设/寄存器 | cross-wiring | Flash 读写与擦除：写保护与状态寄存器 | 跨平台模块接线｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ RK3568 · R07-004） |
| [r07-cross-wiring-periph-005.md](./r07-cross-wiring-periph-005.md) | 外设/寄存器 | cross-wiring | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 跨平台模块接线｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S3 ↔ 全志 H3 · R07-005） |
| [r07-cross-wiring-periph-006.md](./r07-cross-wiring-periph-006.md) | 外设/寄存器 | cross-wiring | OTA/DFU/IAP 固件升级：UART IAP 升级 | 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ ESP32-C3 · R07-006） |
| [r07-cross-wiring-wiring-001.md](./r07-cross-wiring-wiring-001.md) | 模块接线 | cross-wiring | 文件系统与掉电一致性：临时文件写后替换 | 跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF5340 · R07-001） |
| [r07-cross-wiring-wiring-002.md](./r07-cross-wiring-wiring-002.md) | 模块接线 | cross-wiring | Flash 读写与擦除：双 Bank 交换与回滚 | 跨平台模块接线｜ESP32 classic ↔ nRF54L15 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ nRF54L15 · R07-002） |
| [r07-cross-wiring-wiring-003.md](./r07-cross-wiring-wiring-003.md) | 模块接线 | cross-wiring | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ ATmega328P · R07-003） |
| [r07-cross-wiring-wiring-004.md](./r07-cross-wiring-wiring-004.md) | 模块接线 | cross-wiring | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ ATtiny · R07-004） |
| [r07-cross-wiring-wiring-005.md](./r07-cross-wiring-wiring-005.md) | 模块接线 | cross-wiring | 分区表与启动布局：链接脚本与 Flash 偏移 | 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ 经典 8051 · R07-005） |
| [r07-cross-wiring-toolchain-001.md](./r07-cross-wiring-toolchain-001.md) | 工具链命令 | cross-wiring | EEPROM/NVS 配置存储：无擦除配置写入 | 跨平台模块接线｜ESP32-C3 ↔ STM32G4 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32G4 · R07-001） |
| [r07-cross-wiring-toolchain-002.md](./r07-cross-wiring-toolchain-002.md) | 工具链命令 | cross-wiring | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ STM32L4/L4+ · R07-002） |
| [r07-cross-wiring-toolchain-003.md](./r07-cross-wiring-toolchain-003.md) | 工具链命令 | cross-wiring | 分区表与启动布局：参数页双备份 | 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：参数页双备份（ESP32-C3 ↔ RP2040 · R07-003） |
| [r07-cross-wiring-toolchain-004.md](./r07-cross-wiring-toolchain-004.md) | 工具链命令 | cross-wiring | 文件系统与掉电一致性：挂载失败排查 | 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ RP2350 · R07-004） |
| [r07-cross-wiring-toolchain-005.md](./r07-cross-wiring-toolchain-005.md) | 工具链命令 | cross-wiring | Flash 读写与擦除：SPI 时序与上拉 | 跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ nRF52 · R07-005） |
| [r07-cross-wiring-error-001.md](./r07-cross-wiring-error-001.md) | 错误码 | cross-wiring | 分区表与启动布局：分区标签命名 | 跨平台模块接线｜ESP32-C3 ↔ 树莓派 5 错误码速查表：分区标签命名（ESP32-C3 ↔ 树莓派 5 · R07-001） |
| [r07-cross-wiring-error-002.md](./r07-cross-wiring-error-002.md) | 错误码 | cross-wiring | 文件系统与掉电一致性：磨损均衡与块分配 | 跨平台模块接线｜ESP32-C3 ↔ RK3568 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ RK3568 · R07-002） |
| [r07-cross-wiring-error-003.md](./r07-cross-wiring-error-003.md) | 错误码 | cross-wiring | Flash 读写与擦除：容量识别与 0x9F 命令 | 跨平台模块接线｜ESP32-C3 ↔ 全志 H3 错误码速查表：容量识别与 0x9F 命令（ESP32-C3 ↔ 全志 H3 · R07-003） |
| [r07-cross-wiring-error-004.md](./r07-cross-wiring-error-004.md) | 错误码 | cross-wiring | EEPROM/NVS 配置存储：配置版本迁移 | 跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：配置版本迁移（STM32F4 ↔ STM32F1 · R07-004） |
| [r07-cross-wiring-error-005.md](./r07-cross-wiring-error-005.md) | 错误码 | cross-wiring | OTA/DFU/IAP 固件升级：升级前后配置保留 | 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：升级前后配置保留（STM32F4 ↔ STM32G4 · R07-005） |
| [r07-cross-wiring-error-006.md](./r07-cross-wiring-error-006.md) | 错误码 | cross-wiring | 分区表与启动布局：分区容量计算 | 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：分区容量计算（STM32F4 ↔ STM32L4/L4+ · R07-006） |
| [r07-cross-wiring-api-001.md](./r07-cross-wiring-api-001.md) | API 对照 | cross-wiring | Flash 读写与擦除：Flash 寿命与数据保持 | 跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ 经典 8051 · R07-001） |
| [r07-cross-wiring-api-002.md](./r07-cross-wiring-api-002.md) | API 对照 | cross-wiring | EEPROM/NVS 配置存储：配置区对齐与填充 | 跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：配置区对齐与填充（STM32F4 ↔ STC8 · R07-002） |
| [r07-cross-wiring-api-003.md](./r07-cross-wiring-api-003.md) | API 对照 | cross-wiring | OTA/DFU/IAP 固件升级：升级日志与上报 | 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：升级日志与上报（STM32F4 ↔ MSP430G2 LaunchPad · R07-003） |
| [r07-cross-wiring-api-004.md](./r07-cross-wiring-api-004.md) | API 对照 | cross-wiring | 分区表与启动布局：FATFS 分区对齐 | 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：FATFS 分区对齐（STM32F4 ↔ MSP430F5529 · R07-004） |
| [r07-cross-wiring-api-005.md](./r07-cross-wiring-api-005.md) | API 对照 | cross-wiring | 文件系统与掉电一致性：文件系统日志模式 | 跨平台模块接线｜STM32F4 ↔ 树莓派 5 API 对照速查表：文件系统日志模式（STM32F4 ↔ 树莓派 5 · R07-005） |
| [r07-cross-wiring-api-006.md](./r07-cross-wiring-api-006.md) | API 对照 | cross-wiring | Flash 读写与擦除：外部 Flash 供电与去耦 | 跨平台模块接线｜STM32F4 ↔ RK3568 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ RK3568 · R07-006） |
| [r07-cross-wiring-api-007.md](./r07-cross-wiring-api-007.md) | API 对照 | cross-wiring | EEPROM/NVS 配置存储：OTP/配置位存储 | 跨平台模块接线｜STM32F4 ↔ 全志 H3 API 对照速查表：OTP/配置位存储（STM32F4 ↔ 全志 H3 · R07-007） |
| [r07-cross-wiring-api-008.md](./r07-cross-wiring-api-008.md) | API 对照 | cross-wiring | OTA/DFU/IAP 固件升级：分区表匹配校验 | 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：分区表匹配校验（STM32F1 ↔ STM32G4 · R07-008） |
| [r07-cross-wiring-porting-001.md](./r07-cross-wiring-porting-001.md) | 移植/验证 | cross-wiring | OTA/DFU/IAP 固件升级：密文固件与解密 | 跨平台模块接线｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——密文固件与解密（R07-001） |
| [r07-cross-wiring-porting-002.md](./r07-cross-wiring-porting-002.md) | 移植/验证 | cross-wiring | 分区表与启动布局：分区表文本与镜像匹配 | 跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区表文本与镜像匹配（R07-002） |
| [r07-cross-wiring-porting-003.md](./r07-cross-wiring-porting-003.md) | 移植/验证 | cross-wiring | 文件系统与掉电一致性：分区格式化 | 跨平台模块接线｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——分区格式化（R07-003） |
| [r07-cross-wiring-porting-004.md](./r07-cross-wiring-porting-004.md) | 移植/验证 | cross-wiring | Flash 读写与擦除：量产烧录与校验 | 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——量产烧录与校验（R07-004） |
| [r07-cross-wiring-porting-005.md](./r07-cross-wiring-porting-005.md) | 移植/验证 | cross-wiring | EEPROM/NVS 配置存储：配置回滚与默认值 | 跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——配置回滚与默认值（R07-005） |
| [r07-cross-wiring-porting-006.md](./r07-cross-wiring-porting-006.md) | 移植/验证 | cross-wiring | OTA/DFU/IAP 固件升级：升级失败自动回退 | 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——升级失败自动回退（R07-006） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 380 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 7 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 76 |
| 音频接口与采集（`i2s-audio`） | 75 |
| 摄像头采集与接口（`camera`） | 79 |
| 显示接口与图形（`display`） | 76 |
| 边缘 AI 推理与加速（`edge-ai`） | 74 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| cross-api | 70 | 引脚映射 9、外设/寄存器 10、模块接线 8、工具链命令 9、错误码 10、API 对照 13、移植/验证 11 |
| cross-peripheral | 55 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 8、API 对照 10、移植/验证 9 |
| cross-pin | 50 | 引脚映射 7、外设/寄存器 7、模块接线 6、工具链命令 6、错误码 7、API 对照 9、移植/验证 8 |
| cross-toolchain | 47 | 引脚映射 6、外设/寄存器 7、模块接线 5、工具链命令 6、错误码 7、API 对照 9、移植/验证 7 |
| cross-error | 56 | 引脚映射 7、外设/寄存器 8、模块接线 6、工具链命令 7、错误码 9、API 对照 10、移植/验证 9 |
| cross-wiring | 42 | 引脚映射 6、外设/寄存器 6、模块接线 5、工具链命令 5、错误码 6、API 对照 8、移植/验证 6 |
| cross-porting | 60 | 引脚映射 8、外设/寄存器 9、模块接线 6、工具链命令 7、错误码 9、API 对照 11、移植/验证 10 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-cross-api-pinout-001.md](./r08-cross-api-pinout-001.md) | 引脚映射 | cross-api | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ RP2040 · R08-001） |
| [r08-cross-api-pinout-002.md](./r08-cross-api-pinout-002.md) | 引脚映射 | cross-api | 音频接口与采集：I2S 主从时钟与采样率 | 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ RP2350 · R08-002） |
| [r08-cross-api-pinout-003.md](./r08-cross-api-pinout-003.md) | 引脚映射 | cross-api | 摄像头采集与接口：摄像头 DVP 并口时序 | 跨平台 API 对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ nRF52 · R08-003） |
| [r08-cross-api-pinout-004.md](./r08-cross-api-pinout-004.md) | 引脚映射 | cross-api | 显示接口与图形：并口 RGB 屏行场同步 | 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ nRF5340 · R08-004） |
| [r08-cross-api-pinout-005.md](./r08-cross-api-pinout-005.md) | 引脚映射 | cross-api | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 跨平台 API 对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ nRF54L15 · R08-005） |
| [r08-cross-api-pinout-006.md](./r08-cross-api-pinout-006.md) | 引脚映射 | cross-api | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ ATmega328P · R08-006） |
| [r08-cross-api-pinout-007.md](./r08-cross-api-pinout-007.md) | 引脚映射 | cross-api | 音频接口与采集：I2S 位深与帧格式 | 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ ATtiny · R08-007） |
| [r08-cross-api-pinout-008.md](./r08-cross-api-pinout-008.md) | 引脚映射 | cross-api | 摄像头采集与接口：摄像头串口链路 通道与速率 | 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-S3 ↔ 经典 8051 · R08-008） |
| [r08-cross-api-pinout-009.md](./r08-cross-api-pinout-009.md) | 引脚映射 | cross-api | 显示接口与图形：SPI 显示 通道初始化 | 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：SPI 显示 通道初始化（ESP32-S3 ↔ STC8 · R08-009） |
| [r08-cross-api-periph-001.md](./r08-cross-api-periph-001.md) | 外设/寄存器 | cross-api | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 跨平台 API 对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ 全志 H3 · R08-001） |
| [r08-cross-api-periph-002.md](./r08-cross-api-periph-002.md) | 外设/寄存器 | cross-api | 显示接口与图形：显示/显示 输出配置 | 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：显示/显示 输出配置（ESP32 classic ↔ ESP32-C3 · R08-002） |
| [r08-cross-api-periph-003.md](./r08-cross-api-periph-003.md) | 外设/寄存器 | cross-api | 边缘 AI 推理与加速：推理时延测量 | 跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：推理时延测量（ESP32 classic ↔ STM32F4 · R08-003） |
| [r08-cross-api-periph-004.md](./r08-cross-api-periph-004.md) | 外设/寄存器 | cross-api | SPI/I2C 屏与触摸：字库与位图存储布局 | 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：字库与位图存储布局（ESP32 classic ↔ STM32F1 · R08-004） |
| [r08-cross-api-periph-005.md](./r08-cross-api-periph-005.md) | 外设/寄存器 | cross-api | 音频接口与采集：数字麦克风 I2S 采集 | 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32 classic ↔ STM32G4 · R08-005） |
| [r08-cross-api-periph-006.md](./r08-cross-api-periph-006.md) | 外设/寄存器 | cross-api | 摄像头采集与接口：帧缓冲与 DMA 采集 | 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ STM32L4/L4+ · R08-006） |
| [r08-cross-api-periph-007.md](./r08-cross-api-periph-007.md) | 外设/寄存器 | cross-api | 显示接口与图形：显示控制器图层叠加 | 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ RP2040 · R08-007） |
| [r08-cross-api-periph-008.md](./r08-cross-api-periph-008.md) | 外设/寄存器 | cross-api | 边缘 AI 推理与加速：摄像头推理流水线 | 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：摄像头推理流水线（ESP32 classic ↔ RP2350 · R08-008） |
| [r08-cross-api-periph-009.md](./r08-cross-api-periph-009.md) | 外设/寄存器 | cross-api | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32 classic ↔ nRF52 · R08-009） |
| [r08-cross-api-periph-010.md](./r08-cross-api-periph-010.md) | 外设/寄存器 | cross-api | 音频接口与采集：I2S 与 I2S 接口差异 | 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：I2S 与 I2S 接口差异（ESP32 classic ↔ nRF5340 · R08-010） |
| [r08-cross-api-wiring-001.md](./r08-cross-api-wiring-001.md) | 模块接线 | cross-api | 边缘 AI 推理与加速：CPU/TinyML 推理 | 跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ 经典 8051 · R08-001） |
| [r08-cross-api-wiring-002.md](./r08-cross-api-wiring-002.md) | 模块接线 | cross-api | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ STC8 · R08-002） |
| [r08-cross-api-wiring-003.md](./r08-cross-api-wiring-003.md) | 模块接线 | cross-api | 音频接口与采集：ADC 麦克风采样与偏置 | 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ MSP430G2 LaunchPad · R08-003） |
| [r08-cross-api-wiring-004.md](./r08-cross-api-wiring-004.md) | 模块接线 | cross-api | 摄像头采集与接口：自动曝光与白平衡 | 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ MSP430F5529 · R08-004） |
| [r08-cross-api-wiring-005.md](./r08-cross-api-wiring-005.md) | 模块接线 | cross-api | 显示接口与图形：帧缓冲双缓冲与撕裂 | 跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ 树莓派 5 · R08-005） |
| [r08-cross-api-wiring-006.md](./r08-cross-api-wiring-006.md) | 模块接线 | cross-api | 边缘 AI 推理与加速：模型转换与校准集 | 跨平台 API 对照｜ESP32 classic ↔ RK3568 模块接线速查表：模型转换与校准集（ESP32 classic ↔ RK3568 · R08-006） |
| [r08-cross-api-wiring-007.md](./r08-cross-api-wiring-007.md) | 模块接线 | cross-api | SPI/I2C 屏与触摸：SPI 屏初始化序列 | 跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：SPI 屏初始化序列（ESP32 classic ↔ 全志 H3 · R08-007） |
| [r08-cross-api-wiring-008.md](./r08-cross-api-wiring-008.md) | 模块接线 | cross-api | 音频接口与采集：DAC 与功放使能时序 | 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：DAC 与功放使能时序（ESP32-C3 ↔ STM32F4 · R08-008） |
| [r08-cross-api-toolchain-001.md](./r08-cross-api-toolchain-001.md) | 工具链命令 | cross-api | 音频接口与采集：音频采样率换算 | 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ nRF52 · R08-001） |
| [r08-cross-api-toolchain-002.md](./r08-cross-api-toolchain-002.md) | 工具链命令 | cross-api | 摄像头采集与接口：摄像头供电与去耦 | 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ nRF5340 · R08-002） |
| [r08-cross-api-toolchain-003.md](./r08-cross-api-toolchain-003.md) | 工具链命令 | cross-api | 显示接口与图形：显示电源上电时序 | 跨平台 API 对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ nRF54L15 · R08-003） |
| [r08-cross-api-toolchain-004.md](./r08-cross-api-toolchain-004.md) | 工具链命令 | cross-api | 边缘 AI 推理与加速：关键词唤醒 KWS | 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ ATmega328P · R08-004） |
| [r08-cross-api-toolchain-005.md](./r08-cross-api-toolchain-005.md) | 工具链命令 | cross-api | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ ATtiny · R08-005） |
| [r08-cross-api-toolchain-006.md](./r08-cross-api-toolchain-006.md) | 工具链命令 | cross-api | 音频接口与采集：音频缓冲欠载处理 | 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ 经典 8051 · R08-006） |
| [r08-cross-api-toolchain-007.md](./r08-cross-api-toolchain-007.md) | 工具链命令 | cross-api | 摄像头采集与接口：排线长度与信号完整性 | 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：排线长度与信号完整性（ESP32-C3 ↔ STC8 · R08-007） |
| [r08-cross-api-toolchain-008.md](./r08-cross-api-toolchain-008.md) | 工具链命令 | cross-api | 显示接口与图形：屏初始化命令序列 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：屏初始化命令序列（ESP32-C3 ↔ MSP430G2 LaunchPad · R08-008） |
| [r08-cross-api-toolchain-009.md](./r08-cross-api-toolchain-009.md) | 工具链命令 | cross-api | 边缘 AI 推理与加速：视觉唤醒词 | 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：视觉唤醒词（ESP32-C3 ↔ MSP430F5529 · R08-009） |
| [r08-cross-api-error-001.md](./r08-cross-api-error-001.md) | 错误码 | cross-api | 显示接口与图形：窗口叠加与透明色 | 跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：窗口叠加与透明色（STM32F4 ↔ STM32G4 · R08-001） |
| [r08-cross-api-error-002.md](./r08-cross-api-error-002.md) | 错误码 | cross-api | 边缘 AI 推理与加速：内存带宽与推理 | 跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：内存带宽与推理（STM32F4 ↔ STM32L4/L4+ · R08-002） |
| [r08-cross-api-error-003.md](./r08-cross-api-error-003.md) | 错误码 | cross-api | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：RGB565 颜色格式转换（STM32F4 ↔ RP2040 · R08-003） |
| [r08-cross-api-error-004.md](./r08-cross-api-error-004.md) | 错误码 | cross-api | 音频接口与采集：音频回环测试方法 | 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：音频回环测试方法（STM32F4 ↔ RP2350 · R08-004） |
| [r08-cross-api-error-005.md](./r08-cross-api-error-005.md) | 错误码 | cross-api | 摄像头采集与接口：摄像头帧丢弃排查 | 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ nRF52 · R08-005） |
| [r08-cross-api-error-006.md](./r08-cross-api-error-006.md) | 错误码 | cross-api | 显示接口与图形：显示色彩格式与色深 | 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：显示色彩格式与色深（STM32F4 ↔ nRF5340 · R08-006） |
| [r08-cross-api-error-007.md](./r08-cross-api-error-007.md) | 错误码 | cross-api | 边缘 AI 推理与加速：双缓冲采集推理 | 跨平台 API 对照｜STM32F4 ↔ nRF54L15 错误码速查表：双缓冲采集推理（STM32F4 ↔ nRF54L15 · R08-007） |
| [r08-cross-api-error-008.md](./r08-cross-api-error-008.md) | 错误码 | cross-api | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：SPI 屏双缓冲与撕裂（STM32F4 ↔ ATmega328P · R08-008） |
| [r08-cross-api-error-009.md](./r08-cross-api-error-009.md) | 错误码 | cross-api | 音频接口与采集：I2S 引脚复用核对 | 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ ATtiny · R08-009） |
| [r08-cross-api-error-010.md](./r08-cross-api-error-010.md) | 错误码 | cross-api | 摄像头采集与接口：图像旋转与裁剪 | 跨平台 API 对照｜STM32F4 ↔ 经典 8051 错误码速查表：图像旋转与裁剪（STM32F4 ↔ 经典 8051 · R08-010） |
| [r08-cross-api-api-001.md](./r08-cross-api-api-001.md) | API 对照 | cross-api | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 跨平台 API 对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ 树莓派 5 · R08-001） |
| [r08-cross-api-api-002.md](./r08-cross-api-api-002.md) | API 对照 | cross-api | 音频接口与采集：麦克风增益与高通滤波 | 跨平台 API 对照｜STM32F4 ↔ RK3568 API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ RK3568 · R08-002） |
| [r08-cross-api-api-003.md](./r08-cross-api-api-003.md) | API 对照 | cross-api | 摄像头采集与接口：摄像头时钟干扰 | 跨平台 API 对照｜STM32F4 ↔ 全志 H3 API 对照速查表：摄像头时钟干扰（STM32F4 ↔ 全志 H3 · R08-003） |
| [r08-cross-api-api-004.md](./r08-cross-api-api-004.md) | API 对照 | cross-api | 显示接口与图形：图形显示管线 | 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：图形显示管线（STM32F1 ↔ STM32G4 · R08-004） |
| [r08-cross-api-api-005.md](./r08-cross-api-api-005.md) | API 对照 | cross-api | 边缘 AI 推理与加速：推理功耗与散热 | 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：推理功耗与散热（STM32F1 ↔ STM32L4/L4+ · R08-005） |
| [r08-cross-api-api-006.md](./r08-cross-api-api-006.md) | API 对照 | cross-api | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：TFT 复位与上电时序（STM32F1 ↔ RP2040 · R08-006） |
| [r08-cross-api-api-007.md](./r08-cross-api-api-007.md) | API 对照 | cross-api | 音频接口与采集：麦克风偏置与隔直电容 | 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：麦克风偏置与隔直电容（STM32F1 ↔ RP2350 · R08-007） |
| [r08-cross-api-api-008.md](./r08-cross-api-api-008.md) | API 对照 | cross-api | 摄像头采集与接口：图像格式 RGB/YUV | 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ nRF52 · R08-008） |
| [r08-cross-api-api-009.md](./r08-cross-api-api-009.md) | API 对照 | cross-api | 显示接口与图形：显示图案与刷新调试 | 跨平台 API 对照｜STM32F1 ↔ nRF5340 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ nRF5340 · R08-009） |
| [r08-cross-api-api-010.md](./r08-cross-api-api-010.md) | API 对照 | cross-api | 边缘 AI 推理与加速：量化误差评估 | 跨平台 API 对照｜STM32F1 ↔ nRF54L15 API 对照速查表：量化误差评估（STM32F1 ↔ nRF54L15 · R08-010） |
| [r08-cross-api-api-011.md](./r08-cross-api-api-011.md) | API 对照 | cross-api | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：SPI 屏窗口裁剪（STM32F1 ↔ ATmega328P · R08-011） |
| [r08-cross-api-api-012.md](./r08-cross-api-api-012.md) | API 对照 | cross-api | 音频接口与采集：扬声器功率与阻抗匹配 | 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：扬声器功率与阻抗匹配（STM32F1 ↔ ATtiny · R08-012） |
| [r08-cross-api-api-013.md](./r08-cross-api-api-013.md) | API 对照 | cross-api | 摄像头采集与接口：低照度与补光 | 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：低照度与补光（STM32F1 ↔ 经典 8051 · R08-013） |
| [r08-cross-api-porting-001.md](./r08-cross-api-porting-001.md) | 移植/验证 | cross-api | 摄像头采集与接口：摄像头待机功耗 | 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——摄像头待机功耗（R08-001） |
| [r08-cross-api-porting-002.md](./r08-cross-api-porting-002.md) | 移植/验证 | cross-api | 显示接口与图形：显示撕裂与刷新同步 | 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——显示撕裂与刷新同步（R08-002） |
| [r08-cross-api-porting-003.md](./r08-cross-api-porting-003.md) | 移植/验证 | cross-api | 边缘 AI 推理与加速：边缘模型存储与加载 | 跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——边缘模型存储与加载（R08-003） |
| [r08-cross-api-porting-004.md](./r08-cross-api-porting-004.md) | 移植/验证 | cross-api | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 跨平台 API 对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——低功耗显示刷新策略（R08-004） |
| [r08-cross-api-porting-005.md](./r08-cross-api-porting-005.md) | 移植/验证 | cross-api | 音频接口与采集：音频 THD 测量 | 跨平台 API 对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——音频 THD 测量（R08-005） |
| [r08-cross-api-porting-006.md](./r08-cross-api-porting-006.md) | 移植/验证 | cross-api | 摄像头采集与接口：图像校验与坏帧 | 跨平台 API 对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——图像校验与坏帧（R08-006） |
| [r08-cross-api-porting-007.md](./r08-cross-api-porting-007.md) | 移植/验证 | cross-api | 显示接口与图形：屏初始化参数读取 | 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——屏初始化参数读取（R08-007） |
| [r08-cross-api-porting-008.md](./r08-cross-api-porting-008.md) | 移植/验证 | cross-api | 边缘 AI 推理与加速：外部推理模块调用 | 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——外部推理模块调用（R08-008） |
| [r08-cross-api-porting-009.md](./r08-cross-api-porting-009.md) | 移植/验证 | cross-api | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——显示内容 CRC 校验（R08-009） |
| [r08-cross-api-porting-010.md](./r08-cross-api-porting-010.md) | 移植/验证 | cross-api | 音频接口与采集：音频 DMA 半传输中断 | 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——音频 DMA 半传输中断（R08-010） |
| [r08-cross-api-porting-011.md](./r08-cross-api-porting-011.md) | 移植/验证 | cross-api | 摄像头采集与接口：双摄像头切换 | 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——双摄像头切换（R08-011） |
| [r08-cross-error-pinout-001.md](./r08-cross-error-pinout-001.md) | 引脚映射 | cross-error | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ STM32L4/L4+ · R08-001） |
| [r08-cross-error-pinout-002.md](./r08-cross-error-pinout-002.md) | 引脚映射 | cross-error | 音频接口与采集：I2S 主从时钟与采样率 | 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ RP2040 · R08-002） |
| [r08-cross-error-pinout-003.md](./r08-cross-error-pinout-003.md) | 引脚映射 | cross-error | 摄像头采集与接口：摄像头 DVP 并口时序 | 跨平台错误码对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ RP2350 · R08-003） |
| [r08-cross-error-pinout-004.md](./r08-cross-error-pinout-004.md) | 引脚映射 | cross-error | 显示接口与图形：并口 RGB 屏行场同步 | 跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ nRF52 · R08-004） |
| [r08-cross-error-pinout-005.md](./r08-cross-error-pinout-005.md) | 引脚映射 | cross-error | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ nRF5340 · R08-005） |
| [r08-cross-error-pinout-006.md](./r08-cross-error-pinout-006.md) | 引脚映射 | cross-error | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 跨平台错误码对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ nRF54L15 · R08-006） |
| [r08-cross-error-pinout-007.md](./r08-cross-error-pinout-007.md) | 引脚映射 | cross-error | 音频接口与采集：I2S 位深与帧格式 | 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ ATmega328P · R08-007） |
| [r08-cross-error-periph-001.md](./r08-cross-error-periph-001.md) | 外设/寄存器 | cross-error | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ RK3568 · R08-001） |
| [r08-cross-error-periph-002.md](./r08-cross-error-periph-002.md) | 外设/寄存器 | cross-error | 显示接口与图形：显示/显示 输出配置 | 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：显示/显示 输出配置（ESP32-S3 ↔ 全志 H3 · R08-002） |
| [r08-cross-error-periph-003.md](./r08-cross-error-periph-003.md) | 外设/寄存器 | cross-error | 边缘 AI 推理与加速：推理时延测量 | 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：推理时延测量（ESP32 classic ↔ ESP32-C3 · R08-003） |
| [r08-cross-error-periph-004.md](./r08-cross-error-periph-004.md) | 外设/寄存器 | cross-error | SPI/I2C 屏与触摸：字库与位图存储布局 | 跨平台错误码对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：字库与位图存储布局（ESP32 classic ↔ STM32F4 · R08-004） |
| [r08-cross-error-periph-005.md](./r08-cross-error-periph-005.md) | 外设/寄存器 | cross-error | 音频接口与采集：数字麦克风 I2S 采集 | 跨平台错误码对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32 classic ↔ STM32F1 · R08-005） |
| [r08-cross-error-periph-006.md](./r08-cross-error-periph-006.md) | 外设/寄存器 | cross-error | 摄像头采集与接口：帧缓冲与 DMA 采集 | 跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ STM32G4 · R08-006） |
| [r08-cross-error-periph-007.md](./r08-cross-error-periph-007.md) | 外设/寄存器 | cross-error | 显示接口与图形：显示控制器图层叠加 | 跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ STM32L4/L4+ · R08-007） |
| [r08-cross-error-periph-008.md](./r08-cross-error-periph-008.md) | 外设/寄存器 | cross-error | 边缘 AI 推理与加速：摄像头推理流水线 | 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：摄像头推理流水线（ESP32 classic ↔ RP2040 · R08-008） |
| [r08-cross-error-wiring-001.md](./r08-cross-error-wiring-001.md) | 模块接线 | cross-error | 边缘 AI 推理与加速：CPU/TinyML 推理 | 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ ATtiny · R08-001） |
| [r08-cross-error-wiring-002.md](./r08-cross-error-wiring-002.md) | 模块接线 | cross-error | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ 经典 8051 · R08-002） |
| [r08-cross-error-wiring-003.md](./r08-cross-error-wiring-003.md) | 模块接线 | cross-error | 音频接口与采集：ADC 麦克风采样与偏置 | 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ STC8 · R08-003） |
| [r08-cross-error-wiring-004.md](./r08-cross-error-wiring-004.md) | 模块接线 | cross-error | 摄像头采集与接口：自动曝光与白平衡 | 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ MSP430G2 LaunchPad · R08-004） |
| [r08-cross-error-wiring-005.md](./r08-cross-error-wiring-005.md) | 模块接线 | cross-error | 显示接口与图形：帧缓冲双缓冲与撕裂 | 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ MSP430F5529 · R08-005） |
| [r08-cross-error-wiring-006.md](./r08-cross-error-wiring-006.md) | 模块接线 | cross-error | 边缘 AI 推理与加速：模型转换与校准集 | 跨平台错误码对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：模型转换与校准集（ESP32 classic ↔ 树莓派 5 · R08-006） |
| [r08-cross-error-toolchain-001.md](./r08-cross-error-toolchain-001.md) | 工具链命令 | cross-error | 音频接口与采集：音频采样率换算 | 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ RP2350 · R08-001） |
| [r08-cross-error-toolchain-002.md](./r08-cross-error-toolchain-002.md) | 工具链命令 | cross-error | 摄像头采集与接口：摄像头供电与去耦 | 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ nRF52 · R08-002） |
| [r08-cross-error-toolchain-003.md](./r08-cross-error-toolchain-003.md) | 工具链命令 | cross-error | 显示接口与图形：显示电源上电时序 | 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ nRF5340 · R08-003） |
| [r08-cross-error-toolchain-004.md](./r08-cross-error-toolchain-004.md) | 工具链命令 | cross-error | 边缘 AI 推理与加速：关键词唤醒 KWS | 跨平台错误码对照｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ nRF54L15 · R08-004） |
| [r08-cross-error-toolchain-005.md](./r08-cross-error-toolchain-005.md) | 工具链命令 | cross-error | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 跨平台错误码对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ ATmega328P · R08-005） |
| [r08-cross-error-toolchain-006.md](./r08-cross-error-toolchain-006.md) | 工具链命令 | cross-error | 音频接口与采集：音频缓冲欠载处理 | 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ ATtiny · R08-006） |
| [r08-cross-error-toolchain-007.md](./r08-cross-error-toolchain-007.md) | 工具链命令 | cross-error | 摄像头采集与接口：排线长度与信号完整性 | 跨平台错误码对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：排线长度与信号完整性（ESP32-C3 ↔ 经典 8051 · R08-007） |
| [r08-cross-error-error-001.md](./r08-cross-error-error-001.md) | 错误码 | cross-error | 显示接口与图形：窗口叠加与透明色 | 跨平台错误码对照｜STM32F4 ↔ STM32F1 错误码速查表：窗口叠加与透明色（STM32F4 ↔ STM32F1 · R08-001） |
| [r08-cross-error-error-002.md](./r08-cross-error-error-002.md) | 错误码 | cross-error | 边缘 AI 推理与加速：内存带宽与推理 | 跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：内存带宽与推理（STM32F4 ↔ STM32G4 · R08-002） |
| [r08-cross-error-error-003.md](./r08-cross-error-error-003.md) | 错误码 | cross-error | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 跨平台错误码对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：RGB565 颜色格式转换（STM32F4 ↔ STM32L4/L4+ · R08-003） |
| [r08-cross-error-error-004.md](./r08-cross-error-error-004.md) | 错误码 | cross-error | 音频接口与采集：音频回环测试方法 | 跨平台错误码对照｜STM32F4 ↔ RP2040 错误码速查表：音频回环测试方法（STM32F4 ↔ RP2040 · R08-004） |
| [r08-cross-error-error-005.md](./r08-cross-error-error-005.md) | 错误码 | cross-error | 摄像头采集与接口：摄像头帧丢弃排查 | 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ RP2350 · R08-005） |
| [r08-cross-error-error-006.md](./r08-cross-error-error-006.md) | 错误码 | cross-error | 显示接口与图形：显示色彩格式与色深 | 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：显示色彩格式与色深（STM32F4 ↔ nRF52 · R08-006） |
| [r08-cross-error-error-007.md](./r08-cross-error-error-007.md) | 错误码 | cross-error | 边缘 AI 推理与加速：双缓冲采集推理 | 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：双缓冲采集推理（STM32F4 ↔ nRF5340 · R08-007） |
| [r08-cross-error-error-008.md](./r08-cross-error-error-008.md) | 错误码 | cross-error | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | 跨平台错误码对照｜STM32F4 ↔ nRF54L15 错误码速查表：SPI 屏双缓冲与撕裂（STM32F4 ↔ nRF54L15 · R08-008） |
| [r08-cross-error-error-009.md](./r08-cross-error-error-009.md) | 错误码 | cross-error | 音频接口与采集：I2S 引脚复用核对 | 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ ATmega328P · R08-009） |
| [r08-cross-error-api-001.md](./r08-cross-error-api-001.md) | API 对照 | cross-error | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ MSP430F5529 · R08-001） |
| [r08-cross-error-api-002.md](./r08-cross-error-api-002.md) | API 对照 | cross-error | 音频接口与采集：麦克风增益与高通滤波 | 跨平台错误码对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ 树莓派 5 · R08-002） |
| [r08-cross-error-api-003.md](./r08-cross-error-api-003.md) | API 对照 | cross-error | 摄像头采集与接口：摄像头时钟干扰 | 跨平台错误码对照｜STM32F4 ↔ RK3568 API 对照速查表：摄像头时钟干扰（STM32F4 ↔ RK3568 · R08-003） |
| [r08-cross-error-api-004.md](./r08-cross-error-api-004.md) | API 对照 | cross-error | 显示接口与图形：图形显示管线 | 跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：图形显示管线（STM32F4 ↔ 全志 H3 · R08-004） |
| [r08-cross-error-api-005.md](./r08-cross-error-api-005.md) | API 对照 | cross-error | 边缘 AI 推理与加速：推理功耗与散热 | 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：推理功耗与散热（STM32F1 ↔ STM32G4 · R08-005） |
| [r08-cross-error-api-006.md](./r08-cross-error-api-006.md) | API 对照 | cross-error | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 跨平台错误码对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：TFT 复位与上电时序（STM32F1 ↔ STM32L4/L4+ · R08-006） |
| [r08-cross-error-api-007.md](./r08-cross-error-api-007.md) | API 对照 | cross-error | 音频接口与采集：麦克风偏置与隔直电容 | 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：麦克风偏置与隔直电容（STM32F1 ↔ RP2040 · R08-007） |
| [r08-cross-error-api-008.md](./r08-cross-error-api-008.md) | API 对照 | cross-error | 摄像头采集与接口：图像格式 RGB/YUV | 跨平台错误码对照｜STM32F1 ↔ RP2350 API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ RP2350 · R08-008） |
| [r08-cross-error-api-009.md](./r08-cross-error-api-009.md) | API 对照 | cross-error | 显示接口与图形：显示图案与刷新调试 | 跨平台错误码对照｜STM32F1 ↔ nRF52 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ nRF52 · R08-009） |
| [r08-cross-error-api-010.md](./r08-cross-error-api-010.md) | API 对照 | cross-error | 边缘 AI 推理与加速：量化误差评估 | 跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：量化误差评估（STM32F1 ↔ nRF5340 · R08-010） |
| [r08-cross-error-porting-001.md](./r08-cross-error-porting-001.md) | 移植/验证 | cross-error | 摄像头采集与接口：摄像头待机功耗 | 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——摄像头待机功耗（R08-001） |
| [r08-cross-error-porting-002.md](./r08-cross-error-porting-002.md) | 移植/验证 | cross-error | 显示接口与图形：显示撕裂与刷新同步 | 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——显示撕裂与刷新同步（R08-002） |
| [r08-cross-error-porting-003.md](./r08-cross-error-porting-003.md) | 移植/验证 | cross-error | 边缘 AI 推理与加速：边缘模型存储与加载 | 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——边缘模型存储与加载（R08-003） |
| [r08-cross-error-porting-004.md](./r08-cross-error-porting-004.md) | 移植/验证 | cross-error | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——低功耗显示刷新策略（R08-004） |
| [r08-cross-error-porting-005.md](./r08-cross-error-porting-005.md) | 移植/验证 | cross-error | 音频接口与采集：音频 THD 测量 | 跨平台错误码对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——音频 THD 测量（R08-005） |
| [r08-cross-error-porting-006.md](./r08-cross-error-porting-006.md) | 移植/验证 | cross-error | 摄像头采集与接口：图像校验与坏帧 | 跨平台错误码对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——图像校验与坏帧（R08-006） |
| [r08-cross-error-porting-007.md](./r08-cross-error-porting-007.md) | 移植/验证 | cross-error | 显示接口与图形：屏初始化参数读取 | 跨平台错误码对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——屏初始化参数读取（R08-007） |
| [r08-cross-error-porting-008.md](./r08-cross-error-porting-008.md) | 移植/验证 | cross-error | 边缘 AI 推理与加速：外部推理模块调用 | 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外部推理模块调用（R08-008） |
| [r08-cross-error-porting-009.md](./r08-cross-error-porting-009.md) | 移植/验证 | cross-error | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——显示内容 CRC 校验（R08-009） |
| [r08-cross-peripheral-pinout-001.md](./r08-cross-peripheral-pinout-001.md) | 引脚映射 | cross-peripheral | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ ESP32-C3 · R08-001） |
| [r08-cross-peripheral-pinout-002.md](./r08-cross-peripheral-pinout-002.md) | 引脚映射 | cross-peripheral | 音频接口与采集：I2S 主从时钟与采样率 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ STM32F4 · R08-002） |
| [r08-cross-peripheral-pinout-003.md](./r08-cross-peripheral-pinout-003.md) | 引脚映射 | cross-peripheral | 摄像头采集与接口：摄像头 DVP 并口时序 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ STM32F1 · R08-003） |
| [r08-cross-peripheral-pinout-004.md](./r08-cross-peripheral-pinout-004.md) | 引脚映射 | cross-peripheral | 显示接口与图形：并口 RGB 屏行场同步 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ STM32G4 · R08-004） |
| [r08-cross-peripheral-pinout-005.md](./r08-cross-peripheral-pinout-005.md) | 引脚映射 | cross-peripheral | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ STM32L4/L4+ · R08-005） |
| [r08-cross-peripheral-pinout-006.md](./r08-cross-peripheral-pinout-006.md) | 引脚映射 | cross-peripheral | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ RP2040 · R08-006） |
| [r08-cross-peripheral-pinout-007.md](./r08-cross-peripheral-pinout-007.md) | 引脚映射 | cross-peripheral | 音频接口与采集：I2S 位深与帧格式 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ RP2350 · R08-007） |
| [r08-cross-peripheral-periph-001.md](./r08-cross-peripheral-periph-001.md) | 外设/寄存器 | cross-peripheral | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 跨平台外设/寄存器对照｜ESP32-S3 ↔ STC8 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ STC8 · R08-001） |
| [r08-cross-peripheral-periph-002.md](./r08-cross-peripheral-periph-002.md) | 外设/寄存器 | cross-peripheral | 显示接口与图形：显示/显示 输出配置 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：显示/显示 输出配置（ESP32-S3 ↔ MSP430G2 LaunchPad · R08-002） |
| [r08-cross-peripheral-periph-003.md](./r08-cross-peripheral-periph-003.md) | 外设/寄存器 | cross-peripheral | 边缘 AI 推理与加速：推理时延测量 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ MSP430F5529 · R08-003） |
| [r08-cross-peripheral-periph-004.md](./r08-cross-peripheral-periph-004.md) | 外设/寄存器 | cross-peripheral | SPI/I2C 屏与触摸：字库与位图存储布局 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：字库与位图存储布局（ESP32-S3 ↔ 树莓派 5 · R08-004） |
| [r08-cross-peripheral-periph-005.md](./r08-cross-peripheral-periph-005.md) | 外设/寄存器 | cross-peripheral | 音频接口与采集：PDM 数字麦克风抽取 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：PDM 数字麦克风抽取（ESP32-S3 ↔ RK3568 · R08-005） |
| [r08-cross-peripheral-periph-006.md](./r08-cross-peripheral-periph-006.md) | 外设/寄存器 | cross-peripheral | 摄像头采集与接口：帧缓冲与 DMA 采集 | 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-S3 ↔ 全志 H3 · R08-006） |
| [r08-cross-peripheral-periph-007.md](./r08-cross-peripheral-periph-007.md) | 外设/寄存器 | cross-peripheral | 显示接口与图形：显示控制器图层叠加 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ ESP32-C3 · R08-007） |
| [r08-cross-peripheral-periph-008.md](./r08-cross-peripheral-periph-008.md) | 外设/寄存器 | cross-peripheral | 边缘 AI 推理与加速：摄像头推理流水线 | 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：摄像头推理流水线（ESP32 classic ↔ STM32F4 · R08-008） |
| [r08-cross-peripheral-wiring-001.md](./r08-cross-peripheral-wiring-001.md) | 模块接线 | cross-peripheral | 边缘 AI 推理与加速：CPU/TinyML 推理 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF52 · R08-001） |
| [r08-cross-peripheral-wiring-002.md](./r08-cross-peripheral-wiring-002.md) | 模块接线 | cross-peripheral | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ nRF5340 · R08-002） |
| [r08-cross-peripheral-wiring-003.md](./r08-cross-peripheral-wiring-003.md) | 模块接线 | cross-peripheral | 音频接口与采集：ADC 麦克风采样与偏置 | 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54L15 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ nRF54L15 · R08-003） |
| [r08-cross-peripheral-wiring-004.md](./r08-cross-peripheral-wiring-004.md) | 模块接线 | cross-peripheral | 摄像头采集与接口：自动曝光与白平衡 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ ATmega328P · R08-004） |
| [r08-cross-peripheral-wiring-005.md](./r08-cross-peripheral-wiring-005.md) | 模块接线 | cross-peripheral | 显示接口与图形：帧缓冲双缓冲与撕裂 | 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ ATtiny · R08-005） |
| [r08-cross-peripheral-wiring-006.md](./r08-cross-peripheral-wiring-006.md) | 模块接线 | cross-peripheral | 边缘 AI 推理与加速：模型转换与校准集 | 跨平台外设/寄存器对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：模型转换与校准集（ESP32 classic ↔ 经典 8051 · R08-006） |
| [r08-cross-peripheral-toolchain-001.md](./r08-cross-peripheral-toolchain-001.md) | 工具链命令 | cross-peripheral | 音频接口与采集：音频采样率换算 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32F1 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ STM32F1 · R08-001） |
| [r08-cross-peripheral-toolchain-002.md](./r08-cross-peripheral-toolchain-002.md) | 工具链命令 | cross-peripheral | 摄像头采集与接口：摄像头供电与去耦 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32G4 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ STM32G4 · R08-002） |
| [r08-cross-peripheral-toolchain-003.md](./r08-cross-peripheral-toolchain-003.md) | 工具链命令 | cross-peripheral | 显示接口与图形：显示电源上电时序 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ STM32L4/L4+ · R08-003） |
| [r08-cross-peripheral-toolchain-004.md](./r08-cross-peripheral-toolchain-004.md) | 工具链命令 | cross-peripheral | 边缘 AI 推理与加速：关键词唤醒 KWS | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ RP2040 · R08-004） |
| [r08-cross-peripheral-toolchain-005.md](./r08-cross-peripheral-toolchain-005.md) | 工具链命令 | cross-peripheral | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ RP2350 · R08-005） |
| [r08-cross-peripheral-toolchain-006.md](./r08-cross-peripheral-toolchain-006.md) | 工具链命令 | cross-peripheral | 音频接口与采集：音频缓冲欠载处理 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ nRF52 · R08-006） |
| [r08-cross-peripheral-toolchain-007.md](./r08-cross-peripheral-toolchain-007.md) | 工具链命令 | cross-peripheral | 摄像头采集与接口：排线长度与信号完整性 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：排线长度与信号完整性（ESP32-C3 ↔ nRF5340 · R08-007） |
| [r08-cross-peripheral-error-001.md](./r08-cross-peripheral-error-001.md) | 错误码 | cross-peripheral | 显示接口与图形：窗口叠加与透明色 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：窗口叠加与透明色（ESP32-C3 ↔ MSP430F5529 · R08-001） |
| [r08-cross-peripheral-error-002.md](./r08-cross-peripheral-error-002.md) | 错误码 | cross-peripheral | 边缘 AI 推理与加速：内存带宽与推理 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 5 错误码速查表：内存带宽与推理（ESP32-C3 ↔ 树莓派 5 · R08-002） |
| [r08-cross-peripheral-error-003.md](./r08-cross-peripheral-error-003.md) | 错误码 | cross-peripheral | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568 错误码速查表：RGB565 颜色格式转换（ESP32-C3 ↔ RK3568 · R08-003） |
| [r08-cross-peripheral-error-004.md](./r08-cross-peripheral-error-004.md) | 错误码 | cross-peripheral | 音频接口与采集：音频回环测试方法 | 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：音频回环测试方法（ESP32-C3 ↔ 全志 H3 · R08-004） |
| [r08-cross-peripheral-error-005.md](./r08-cross-peripheral-error-005.md) | 错误码 | cross-peripheral | 摄像头采集与接口：摄像头帧丢弃排查 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32F1 · R08-005） |
| [r08-cross-peripheral-error-006.md](./r08-cross-peripheral-error-006.md) | 错误码 | cross-peripheral | 显示接口与图形：显示色彩格式与色深 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：显示色彩格式与色深（STM32F4 ↔ STM32G4 · R08-006） |
| [r08-cross-peripheral-error-007.md](./r08-cross-peripheral-error-007.md) | 错误码 | cross-peripheral | 边缘 AI 推理与加速：双缓冲采集推理 | 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：双缓冲采集推理（STM32F4 ↔ STM32L4/L4+ · R08-007） |
| [r08-cross-peripheral-error-008.md](./r08-cross-peripheral-error-008.md) | 错误码 | cross-peripheral | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：SPI 屏双缓冲与撕裂（STM32F4 ↔ RP2040 · R08-008） |
| [r08-cross-peripheral-api-001.md](./r08-cross-peripheral-api-001.md) | API 对照 | cross-peripheral | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ ATtiny · R08-001） |
| [r08-cross-peripheral-api-002.md](./r08-cross-peripheral-api-002.md) | API 对照 | cross-peripheral | 音频接口与采集：麦克风增益与高通滤波 | 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ 经典 8051 · R08-002） |
| [r08-cross-peripheral-api-003.md](./r08-cross-peripheral-api-003.md) | API 对照 | cross-peripheral | 摄像头采集与接口：摄像头时钟干扰 | 跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：摄像头时钟干扰（STM32F4 ↔ STC8 · R08-003） |
| [r08-cross-peripheral-api-004.md](./r08-cross-peripheral-api-004.md) | API 对照 | cross-peripheral | 显示接口与图形：图形显示管线 | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：图形显示管线（STM32F4 ↔ MSP430G2 LaunchPad · R08-004） |
| [r08-cross-peripheral-api-005.md](./r08-cross-peripheral-api-005.md) | API 对照 | cross-peripheral | 边缘 AI 推理与加速：推理功耗与散热 | 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：推理功耗与散热（STM32F4 ↔ MSP430F5529 · R08-005） |
| [r08-cross-peripheral-api-006.md](./r08-cross-peripheral-api-006.md) | API 对照 | cross-peripheral | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：TFT 复位与上电时序（STM32F4 ↔ 树莓派 5 · R08-006） |
| [r08-cross-peripheral-api-007.md](./r08-cross-peripheral-api-007.md) | API 对照 | cross-peripheral | 音频接口与采集：麦克风偏置与隔直电容 | 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568 API 对照速查表：麦克风偏置与隔直电容（STM32F4 ↔ RK3568 · R08-007） |
| [r08-cross-peripheral-api-008.md](./r08-cross-peripheral-api-008.md) | API 对照 | cross-peripheral | 摄像头采集与接口：图像格式 RGB/YUV | 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：图像格式 RGB/YUV（STM32F4 ↔ 全志 H3 · R08-008） |
| [r08-cross-peripheral-api-009.md](./r08-cross-peripheral-api-009.md) | API 对照 | cross-peripheral | 显示接口与图形：显示图案与刷新调试 | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32G4 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ STM32G4 · R08-009） |
| [r08-cross-peripheral-api-010.md](./r08-cross-peripheral-api-010.md) | API 对照 | cross-peripheral | 边缘 AI 推理与加速：量化误差评估 | 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：量化误差评估（STM32F1 ↔ STM32L4/L4+ · R08-010） |
| [r08-cross-peripheral-porting-001.md](./r08-cross-peripheral-porting-001.md) | 移植/验证 | cross-peripheral | 摄像头采集与接口：摄像头待机功耗 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——摄像头待机功耗（R08-001） |
| [r08-cross-peripheral-porting-002.md](./r08-cross-peripheral-porting-002.md) | 移植/验证 | cross-peripheral | 显示接口与图形：显示撕裂与刷新同步 | 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——显示撕裂与刷新同步（R08-002） |
| [r08-cross-peripheral-porting-003.md](./r08-cross-peripheral-porting-003.md) | 移植/验证 | cross-peripheral | 边缘 AI 推理与加速：边缘模型存储与加载 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——边缘模型存储与加载（R08-003） |
| [r08-cross-peripheral-porting-004.md](./r08-cross-peripheral-porting-004.md) | 移植/验证 | cross-peripheral | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——低功耗显示刷新策略（R08-004） |
| [r08-cross-peripheral-porting-005.md](./r08-cross-peripheral-porting-005.md) | 移植/验证 | cross-peripheral | 音频接口与采集：音频 THD 测量 | 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——音频 THD 测量（R08-005） |
| [r08-cross-peripheral-porting-006.md](./r08-cross-peripheral-porting-006.md) | 移植/验证 | cross-peripheral | 摄像头采集与接口：图像校验与坏帧 | 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——图像校验与坏帧（R08-006） |
| [r08-cross-peripheral-porting-007.md](./r08-cross-peripheral-porting-007.md) | 移植/验证 | cross-peripheral | 显示接口与图形：屏初始化参数读取 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——屏初始化参数读取（R08-007） |
| [r08-cross-peripheral-porting-008.md](./r08-cross-peripheral-porting-008.md) | 移植/验证 | cross-peripheral | 边缘 AI 推理与加速：外部推理模块调用 | 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外部推理模块调用（R08-008） |
| [r08-cross-peripheral-porting-009.md](./r08-cross-peripheral-porting-009.md) | 移植/验证 | cross-peripheral | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——显示内容 CRC 校验（R08-009） |
| [r08-cross-pin-pinout-001.md](./r08-cross-pin-pinout-001.md) | 引脚映射 | cross-pin | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ ESP32-C3 · R08-001） |
| [r08-cross-pin-pinout-002.md](./r08-cross-pin-pinout-002.md) | 引脚映射 | cross-pin | 音频接口与采集：I2S 主从时钟与采样率 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ STM32F4 · R08-002） |
| [r08-cross-pin-pinout-003.md](./r08-cross-pin-pinout-003.md) | 引脚映射 | cross-pin | 摄像头采集与接口：摄像头 DVP 并口时序 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F1 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ STM32F1 · R08-003） |
| [r08-cross-pin-pinout-004.md](./r08-cross-pin-pinout-004.md) | 引脚映射 | cross-pin | 显示接口与图形：并口 RGB 屏行场同步 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32G4 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ STM32G4 · R08-004） |
| [r08-cross-pin-pinout-005.md](./r08-cross-pin-pinout-005.md) | 引脚映射 | cross-pin | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ STM32L4/L4+ · R08-005） |
| [r08-cross-pin-pinout-006.md](./r08-cross-pin-pinout-006.md) | 引脚映射 | cross-pin | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ RP2040 · R08-006） |
| [r08-cross-pin-pinout-007.md](./r08-cross-pin-pinout-007.md) | 引脚映射 | cross-pin | 音频接口与采集：I2S 位深与帧格式 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ RP2350 · R08-007） |
| [r08-cross-pin-periph-001.md](./r08-cross-pin-periph-001.md) | 外设/寄存器 | cross-pin | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ STC8 · R08-001） |
| [r08-cross-pin-periph-002.md](./r08-cross-pin-periph-002.md) | 外设/寄存器 | cross-pin | 显示接口与图形：显示/显示 输出配置 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：显示/显示 输出配置（ESP32-S3 ↔ MSP430G2 LaunchPad · R08-002） |
| [r08-cross-pin-periph-003.md](./r08-cross-pin-periph-003.md) | 外设/寄存器 | cross-pin | 边缘 AI 推理与加速：推理时延测量 | 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ MSP430F5529 · R08-003） |
| [r08-cross-pin-periph-004.md](./r08-cross-pin-periph-004.md) | 外设/寄存器 | cross-pin | SPI/I2C 屏与触摸：字库与位图存储布局 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：字库与位图存储布局（ESP32-S3 ↔ 树莓派 5 · R08-004） |
| [r08-cross-pin-periph-005.md](./r08-cross-pin-periph-005.md) | 外设/寄存器 | cross-pin | 音频接口与采集：PDM 数字麦克风抽取 | 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：PDM 数字麦克风抽取（ESP32-S3 ↔ RK3568 · R08-005） |
| [r08-cross-pin-periph-006.md](./r08-cross-pin-periph-006.md) | 外设/寄存器 | cross-pin | 摄像头采集与接口：帧缓冲与 DMA 采集 | 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-S3 ↔ 全志 H3 · R08-006） |
| [r08-cross-pin-periph-007.md](./r08-cross-pin-periph-007.md) | 外设/寄存器 | cross-pin | 显示接口与图形：显示控制器图层叠加 | 跨平台引脚复用与电气｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ ESP32-C3 · R08-007） |
| [r08-cross-pin-wiring-001.md](./r08-cross-pin-wiring-001.md) | 模块接线 | cross-pin | 边缘 AI 推理与加速：CPU/TinyML 推理 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF52 · R08-001） |
| [r08-cross-pin-wiring-002.md](./r08-cross-pin-wiring-002.md) | 模块接线 | cross-pin | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ nRF5340 · R08-002） |
| [r08-cross-pin-wiring-003.md](./r08-cross-pin-wiring-003.md) | 模块接线 | cross-pin | 音频接口与采集：ADC 麦克风采样与偏置 | 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54L15 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ nRF54L15 · R08-003） |
| [r08-cross-pin-wiring-004.md](./r08-cross-pin-wiring-004.md) | 模块接线 | cross-pin | 摄像头采集与接口：自动曝光与白平衡 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ ATmega328P · R08-004） |
| [r08-cross-pin-wiring-005.md](./r08-cross-pin-wiring-005.md) | 模块接线 | cross-pin | 显示接口与图形：帧缓冲双缓冲与撕裂 | 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ ATtiny · R08-005） |
| [r08-cross-pin-wiring-006.md](./r08-cross-pin-wiring-006.md) | 模块接线 | cross-pin | 边缘 AI 推理与加速：模型转换与校准集 | 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：模型转换与校准集（ESP32 classic ↔ 经典 8051 · R08-006） |
| [r08-cross-pin-toolchain-001.md](./r08-cross-pin-toolchain-001.md) | 工具链命令 | cross-pin | 音频接口与采集：音频采样率换算 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ STM32F1 · R08-001） |
| [r08-cross-pin-toolchain-002.md](./r08-cross-pin-toolchain-002.md) | 工具链命令 | cross-pin | 摄像头采集与接口：摄像头供电与去耦 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ STM32G4 · R08-002） |
| [r08-cross-pin-toolchain-003.md](./r08-cross-pin-toolchain-003.md) | 工具链命令 | cross-pin | 显示接口与图形：显示电源上电时序 | 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ STM32L4/L4+ · R08-003） |
| [r08-cross-pin-toolchain-004.md](./r08-cross-pin-toolchain-004.md) | 工具链命令 | cross-pin | 边缘 AI 推理与加速：关键词唤醒 KWS | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ RP2040 · R08-004） |
| [r08-cross-pin-toolchain-005.md](./r08-cross-pin-toolchain-005.md) | 工具链命令 | cross-pin | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ RP2350 · R08-005） |
| [r08-cross-pin-toolchain-006.md](./r08-cross-pin-toolchain-006.md) | 工具链命令 | cross-pin | 音频接口与采集：音频缓冲欠载处理 | 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ nRF52 · R08-006） |
| [r08-cross-pin-error-001.md](./r08-cross-pin-error-001.md) | 错误码 | cross-pin | 显示接口与图形：窗口叠加与透明色 | 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：窗口叠加与透明色（ESP32-C3 ↔ MSP430F5529 · R08-001） |
| [r08-cross-pin-error-002.md](./r08-cross-pin-error-002.md) | 错误码 | cross-pin | 边缘 AI 推理与加速：内存带宽与推理 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 5 错误码速查表：内存带宽与推理（ESP32-C3 ↔ 树莓派 5 · R08-002） |
| [r08-cross-pin-error-003.md](./r08-cross-pin-error-003.md) | 错误码 | cross-pin | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568 错误码速查表：RGB565 颜色格式转换（ESP32-C3 ↔ RK3568 · R08-003） |
| [r08-cross-pin-error-004.md](./r08-cross-pin-error-004.md) | 错误码 | cross-pin | 音频接口与采集：音频回环测试方法 | 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3 错误码速查表：音频回环测试方法（ESP32-C3 ↔ 全志 H3 · R08-004） |
| [r08-cross-pin-error-005.md](./r08-cross-pin-error-005.md) | 错误码 | cross-pin | 摄像头采集与接口：摄像头帧丢弃排查 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32F1 · R08-005） |
| [r08-cross-pin-error-006.md](./r08-cross-pin-error-006.md) | 错误码 | cross-pin | 显示接口与图形：显示色彩格式与色深 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32G4 错误码速查表：显示色彩格式与色深（STM32F4 ↔ STM32G4 · R08-006） |
| [r08-cross-pin-error-007.md](./r08-cross-pin-error-007.md) | 错误码 | cross-pin | 边缘 AI 推理与加速：双缓冲采集推理 | 跨平台引脚复用与电气｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：双缓冲采集推理（STM32F4 ↔ STM32L4/L4+ · R08-007） |
| [r08-cross-pin-api-001.md](./r08-cross-pin-api-001.md) | API 对照 | cross-pin | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ ATtiny · R08-001） |
| [r08-cross-pin-api-002.md](./r08-cross-pin-api-002.md) | API 对照 | cross-pin | 音频接口与采集：麦克风增益与高通滤波 | 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ 经典 8051 · R08-002） |
| [r08-cross-pin-api-003.md](./r08-cross-pin-api-003.md) | API 对照 | cross-pin | 摄像头采集与接口：摄像头时钟干扰 | 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：摄像头时钟干扰（STM32F4 ↔ STC8 · R08-003） |
| [r08-cross-pin-api-004.md](./r08-cross-pin-api-004.md) | API 对照 | cross-pin | 显示接口与图形：图形显示管线 | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：图形显示管线（STM32F4 ↔ MSP430G2 LaunchPad · R08-004） |
| [r08-cross-pin-api-005.md](./r08-cross-pin-api-005.md) | API 对照 | cross-pin | 边缘 AI 推理与加速：推理功耗与散热 | 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：推理功耗与散热（STM32F4 ↔ MSP430F5529 · R08-005） |
| [r08-cross-pin-api-006.md](./r08-cross-pin-api-006.md) | API 对照 | cross-pin | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 5 API 对照速查表：TFT 复位与上电时序（STM32F4 ↔ 树莓派 5 · R08-006） |
| [r08-cross-pin-api-007.md](./r08-cross-pin-api-007.md) | API 对照 | cross-pin | 音频接口与采集：麦克风偏置与隔直电容 | 跨平台引脚复用与电气｜STM32F4 ↔ RK3568 API 对照速查表：麦克风偏置与隔直电容（STM32F4 ↔ RK3568 · R08-007） |
| [r08-cross-pin-api-008.md](./r08-cross-pin-api-008.md) | API 对照 | cross-pin | 摄像头采集与接口：图像格式 RGB/YUV | 跨平台引脚复用与电气｜STM32F4 ↔ 全志 H3 API 对照速查表：图像格式 RGB/YUV（STM32F4 ↔ 全志 H3 · R08-008） |
| [r08-cross-pin-api-009.md](./r08-cross-pin-api-009.md) | API 对照 | cross-pin | 显示接口与图形：显示图案与刷新调试 | 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ STM32G4 · R08-009） |
| [r08-cross-pin-porting-001.md](./r08-cross-pin-porting-001.md) | 移植/验证 | cross-pin | 摄像头采集与接口：摄像头待机功耗 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——摄像头待机功耗（R08-001） |
| [r08-cross-pin-porting-002.md](./r08-cross-pin-porting-002.md) | 移植/验证 | cross-pin | 显示接口与图形：显示撕裂与刷新同步 | 跨平台引脚复用与电气｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——显示撕裂与刷新同步（R08-002） |
| [r08-cross-pin-porting-003.md](./r08-cross-pin-porting-003.md) | 移植/验证 | cross-pin | 边缘 AI 推理与加速：边缘模型存储与加载 | 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——边缘模型存储与加载（R08-003） |
| [r08-cross-pin-porting-004.md](./r08-cross-pin-porting-004.md) | 移植/验证 | cross-pin | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——低功耗显示刷新策略（R08-004） |
| [r08-cross-pin-porting-005.md](./r08-cross-pin-porting-005.md) | 移植/验证 | cross-pin | 音频接口与采集：音频 THD 测量 | 跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——音频 THD 测量（R08-005） |
| [r08-cross-pin-porting-006.md](./r08-cross-pin-porting-006.md) | 移植/验证 | cross-pin | 摄像头采集与接口：图像校验与坏帧 | 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——图像校验与坏帧（R08-006） |
| [r08-cross-pin-porting-007.md](./r08-cross-pin-porting-007.md) | 移植/验证 | cross-pin | 显示接口与图形：屏初始化参数读取 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——屏初始化参数读取（R08-007） |
| [r08-cross-pin-porting-008.md](./r08-cross-pin-porting-008.md) | 移植/验证 | cross-pin | 边缘 AI 推理与加速：外部推理模块调用 | 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外部推理模块调用（R08-008） |
| [r08-cross-porting-pinout-001.md](./r08-cross-porting-pinout-001.md) | 引脚映射 | cross-porting | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32F1 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ STM32F1 · R08-001） |
| [r08-cross-porting-pinout-002.md](./r08-cross-porting-pinout-002.md) | 引脚映射 | cross-porting | 音频接口与采集：I2S 主从时钟与采样率 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ STM32G4 · R08-002） |
| [r08-cross-porting-pinout-003.md](./r08-cross-porting-pinout-003.md) | 引脚映射 | cross-porting | 摄像头采集与接口：摄像头 DVP 并口时序 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ STM32L4/L4+ · R08-003） |
| [r08-cross-porting-pinout-004.md](./r08-cross-porting-pinout-004.md) | 引脚映射 | cross-porting | 显示接口与图形：并口 RGB 屏行场同步 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ RP2040 · R08-004） |
| [r08-cross-porting-pinout-005.md](./r08-cross-porting-pinout-005.md) | 引脚映射 | cross-porting | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ RP2350 · R08-005） |
| [r08-cross-porting-pinout-006.md](./r08-cross-porting-pinout-006.md) | 引脚映射 | cross-porting | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ nRF52 · R08-006） |
| [r08-cross-porting-pinout-007.md](./r08-cross-porting-pinout-007.md) | 引脚映射 | cross-porting | 音频接口与采集：I2S 位深与帧格式 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ nRF5340 · R08-007） |
| [r08-cross-porting-pinout-008.md](./r08-cross-porting-pinout-008.md) | 引脚映射 | cross-porting | 摄像头采集与接口：摄像头串口链路 通道与速率 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-S3 ↔ nRF54L15 · R08-008） |
| [r08-cross-porting-periph-001.md](./r08-cross-porting-periph-001.md) | 外设/寄存器 | cross-porting | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 跨平台移植指南+验证清单｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ MSP430F5529 · R08-001） |
| [r08-cross-porting-periph-002.md](./r08-cross-porting-periph-002.md) | 外设/寄存器 | cross-porting | 显示接口与图形：eDP/HDMI 输出配置 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：eDP/HDMI 输出配置（ESP32-S3 ↔ 树莓派 5 · R08-002） |
| [r08-cross-porting-periph-003.md](./r08-cross-porting-periph-003.md) | 外设/寄存器 | cross-porting | 边缘 AI 推理与加速：推理时延测量 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ RK3568 · R08-003） |
| [r08-cross-porting-periph-004.md](./r08-cross-porting-periph-004.md) | 外设/寄存器 | cross-porting | SPI/I2C 屏与触摸：字库与位图存储布局 | 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：字库与位图存储布局（ESP32-S3 ↔ 全志 H3 · R08-004） |
| [r08-cross-porting-periph-005.md](./r08-cross-porting-periph-005.md) | 外设/寄存器 | cross-porting | 音频接口与采集：数字麦克风 I2S 采集 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32 classic ↔ ESP32-C3 · R08-005） |
| [r08-cross-porting-periph-006.md](./r08-cross-porting-periph-006.md) | 外设/寄存器 | cross-porting | 摄像头采集与接口：帧缓冲与 DMA 采集 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ STM32F4 · R08-006） |
| [r08-cross-porting-periph-007.md](./r08-cross-porting-periph-007.md) | 外设/寄存器 | cross-porting | 显示接口与图形：显示控制器图层叠加 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ STM32F1 · R08-007） |
| [r08-cross-porting-periph-008.md](./r08-cross-porting-periph-008.md) | 外设/寄存器 | cross-porting | 边缘 AI 推理与加速：摄像头推理流水线 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：摄像头推理流水线（ESP32 classic ↔ STM32G4 · R08-008） |
| [r08-cross-porting-periph-009.md](./r08-cross-porting-periph-009.md) | 外设/寄存器 | cross-porting | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32 classic ↔ STM32L4/L4+ · R08-009） |
| [r08-cross-porting-wiring-001.md](./r08-cross-porting-wiring-001.md) | 模块接线 | cross-porting | 边缘 AI 推理与加速：CPU/TinyML 推理 | 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF54L15 · R08-001） |
| [r08-cross-porting-wiring-002.md](./r08-cross-porting-wiring-002.md) | 模块接线 | cross-porting | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ ATmega328P · R08-002） |
| [r08-cross-porting-wiring-003.md](./r08-cross-porting-wiring-003.md) | 模块接线 | cross-porting | 音频接口与采集：ADC 麦克风采样与偏置 | 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ ATtiny · R08-003） |
| [r08-cross-porting-wiring-004.md](./r08-cross-porting-wiring-004.md) | 模块接线 | cross-porting | 摄像头采集与接口：自动曝光与白平衡 | 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ 经典 8051 · R08-004） |
| [r08-cross-porting-wiring-005.md](./r08-cross-porting-wiring-005.md) | 模块接线 | cross-porting | 显示接口与图形：帧缓冲双缓冲与撕裂 | 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ STC8 · R08-005） |
| [r08-cross-porting-wiring-006.md](./r08-cross-porting-wiring-006.md) | 模块接线 | cross-porting | 边缘 AI 推理与加速：模型转换与校准集 | 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：模型转换与校准集（ESP32 classic ↔ MSP430G2 LaunchPad · R08-006） |
| [r08-cross-porting-toolchain-001.md](./r08-cross-porting-toolchain-001.md) | 工具链命令 | cross-porting | 音频接口与采集：音频采样率换算 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ STM32L4/L4+ · R08-001） |
| [r08-cross-porting-toolchain-002.md](./r08-cross-porting-toolchain-002.md) | 工具链命令 | cross-porting | 摄像头采集与接口：摄像头供电与去耦 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2040 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ RP2040 · R08-002） |
| [r08-cross-porting-toolchain-003.md](./r08-cross-porting-toolchain-003.md) | 工具链命令 | cross-porting | 显示接口与图形：显示电源上电时序 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ RP2350 · R08-003） |
| [r08-cross-porting-toolchain-004.md](./r08-cross-porting-toolchain-004.md) | 工具链命令 | cross-porting | 边缘 AI 推理与加速：关键词唤醒 KWS | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ nRF52 · R08-004） |
| [r08-cross-porting-toolchain-005.md](./r08-cross-porting-toolchain-005.md) | 工具链命令 | cross-porting | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ nRF5340 · R08-005） |
| [r08-cross-porting-toolchain-006.md](./r08-cross-porting-toolchain-006.md) | 工具链命令 | cross-porting | 音频接口与采集：音频缓冲欠载处理 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ nRF54L15 · R08-006） |
| [r08-cross-porting-toolchain-007.md](./r08-cross-porting-toolchain-007.md) | 工具链命令 | cross-porting | 摄像头采集与接口：排线长度与信号完整性 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：排线长度与信号完整性（ESP32-C3 ↔ ATmega328P · R08-007） |
| [r08-cross-porting-error-001.md](./r08-cross-porting-error-001.md) | 错误码 | cross-porting | 显示接口与图形：多图层透明度混合 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568 错误码速查表：多图层透明度混合（ESP32-C3 ↔ RK3568 · R08-001） |
| [r08-cross-porting-error-002.md](./r08-cross-porting-error-002.md) | 错误码 | cross-porting | 边缘 AI 推理与加速：内存带宽与推理 | 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3 错误码速查表：内存带宽与推理（ESP32-C3 ↔ 全志 H3 · R08-002） |
| [r08-cross-porting-error-003.md](./r08-cross-porting-error-003.md) | 错误码 | cross-porting | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：RGB565 颜色格式转换（STM32F4 ↔ STM32F1 · R08-003） |
| [r08-cross-porting-error-004.md](./r08-cross-porting-error-004.md) | 错误码 | cross-porting | 音频接口与采集：音频回环测试方法 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：音频回环测试方法（STM32F4 ↔ STM32G4 · R08-004） |
| [r08-cross-porting-error-005.md](./r08-cross-porting-error-005.md) | 错误码 | cross-porting | 摄像头采集与接口：摄像头帧丢弃排查 | 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32L4/L4+ · R08-005） |
| [r08-cross-porting-error-006.md](./r08-cross-porting-error-006.md) | 错误码 | cross-porting | 显示接口与图形：显示色彩格式与色深 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：显示色彩格式与色深（STM32F4 ↔ RP2040 · R08-006） |
| [r08-cross-porting-error-007.md](./r08-cross-porting-error-007.md) | 错误码 | cross-porting | 边缘 AI 推理与加速：双缓冲采集推理 | 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：双缓冲采集推理（STM32F4 ↔ RP2350 · R08-007） |
| [r08-cross-porting-error-008.md](./r08-cross-porting-error-008.md) | 错误码 | cross-porting | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：SPI 屏双缓冲与撕裂（STM32F4 ↔ nRF52 · R08-008） |
| [r08-cross-porting-error-009.md](./r08-cross-porting-error-009.md) | 错误码 | cross-porting | 音频接口与采集：I2S 引脚复用核对 | 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ nRF5340 · R08-009） |
| [r08-cross-porting-api-001.md](./r08-cross-porting-api-001.md) | API 对照 | cross-porting | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ STC8 · R08-001） |
| [r08-cross-porting-api-002.md](./r08-cross-porting-api-002.md) | API 对照 | cross-porting | 音频接口与采集：麦克风增益与高通滤波 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ MSP430G2 LaunchPad · R08-002） |
| [r08-cross-porting-api-003.md](./r08-cross-porting-api-003.md) | API 对照 | cross-porting | 摄像头采集与接口：摄像头时钟干扰 | 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：摄像头时钟干扰（STM32F4 ↔ MSP430F5529 · R08-003） |
| [r08-cross-porting-api-004.md](./r08-cross-porting-api-004.md) | API 对照 | cross-porting | 显示接口与图形：DRM/KMS 显示管线 | 跨平台移植指南+验证清单｜STM32F4 ↔ 树莓派 5 API 对照速查表：DRM/KMS 显示管线（STM32F4 ↔ 树莓派 5 · R08-004） |
| [r08-cross-porting-api-005.md](./r08-cross-porting-api-005.md) | API 对照 | cross-porting | 边缘 AI 推理与加速：推理功耗与散热 | 跨平台移植指南+验证清单｜STM32F4 ↔ RK3568 API 对照速查表：推理功耗与散热（STM32F4 ↔ RK3568 · R08-005） |
| [r08-cross-porting-api-006.md](./r08-cross-porting-api-006.md) | API 对照 | cross-porting | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 跨平台移植指南+验证清单｜STM32F4 ↔ 全志 H3 API 对照速查表：TFT 复位与上电时序（STM32F4 ↔ 全志 H3 · R08-006） |
| [r08-cross-porting-api-007.md](./r08-cross-porting-api-007.md) | API 对照 | cross-porting | 音频接口与采集：麦克风偏置与隔直电容 | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：麦克风偏置与隔直电容（STM32F1 ↔ STM32G4 · R08-007） |
| [r08-cross-porting-api-008.md](./r08-cross-porting-api-008.md) | API 对照 | cross-porting | 摄像头采集与接口：图像格式 RGB/YUV | 跨平台移植指南+验证清单｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ STM32L4/L4+ · R08-008） |
| [r08-cross-porting-api-009.md](./r08-cross-porting-api-009.md) | API 对照 | cross-porting | 显示接口与图形：显示图案与刷新调试 | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ RP2040 · R08-009） |
| [r08-cross-porting-api-010.md](./r08-cross-porting-api-010.md) | API 对照 | cross-porting | 边缘 AI 推理与加速：量化误差评估 | 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：量化误差评估（STM32F1 ↔ RP2350 · R08-010） |
| [r08-cross-porting-api-011.md](./r08-cross-porting-api-011.md) | API 对照 | cross-porting | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：SPI 屏窗口裁剪（STM32F1 ↔ nRF52 · R08-011） |
| [r08-cross-porting-porting-001.md](./r08-cross-porting-porting-001.md) | 移植/验证 | cross-porting | 摄像头采集与接口：摄像头待机功耗 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——摄像头待机功耗（R08-001） |
| [r08-cross-porting-porting-002.md](./r08-cross-porting-porting-002.md) | 移植/验证 | cross-porting | 显示接口与图形：显示撕裂与刷新同步 | 跨平台移植指南+验证清单｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——显示撕裂与刷新同步（R08-002） |
| [r08-cross-porting-porting-003.md](./r08-cross-porting-porting-003.md) | 移植/验证 | cross-porting | 边缘 AI 推理与加速：边缘模型存储与加载 | 跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——边缘模型存储与加载（R08-003） |
| [r08-cross-porting-porting-004.md](./r08-cross-porting-porting-004.md) | 移植/验证 | cross-porting | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——低功耗显示刷新策略（R08-004） |
| [r08-cross-porting-porting-005.md](./r08-cross-porting-porting-005.md) | 移植/验证 | cross-porting | 音频接口与采集：音频 THD 测量 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——音频 THD 测量（R08-005） |
| [r08-cross-porting-porting-006.md](./r08-cross-porting-porting-006.md) | 移植/验证 | cross-porting | 摄像头采集与接口：图像校验与坏帧 | 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——图像校验与坏帧（R08-006） |
| [r08-cross-porting-porting-007.md](./r08-cross-porting-porting-007.md) | 移植/验证 | cross-porting | 显示接口与图形：面板时序参数读取 | 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——面板时序参数读取（R08-007） |
| [r08-cross-porting-porting-008.md](./r08-cross-porting-porting-008.md) | 移植/验证 | cross-porting | 边缘 AI 推理与加速：AI 加速器调用 | 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——AI 加速器调用（R08-008） |
| [r08-cross-porting-porting-009.md](./r08-cross-porting-porting-009.md) | 移植/验证 | cross-porting | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——显示内容 CRC 校验（R08-009） |
| [r08-cross-porting-porting-010.md](./r08-cross-porting-porting-010.md) | 移植/验证 | cross-porting | 音频接口与采集：音频 DMA 半传输中断 | 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——音频 DMA 半传输中断（R08-010） |
| [r08-cross-toolchain-pinout-001.md](./r08-cross-toolchain-pinout-001.md) | 引脚映射 | cross-toolchain | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 跨平台工具链命令｜ESP32-S3 ↔ STM32F1 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ STM32F1 · R08-001） |
| [r08-cross-toolchain-pinout-002.md](./r08-cross-toolchain-pinout-002.md) | 引脚映射 | cross-toolchain | 音频接口与采集：I2S 主从时钟与采样率 | 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ STM32G4 · R08-002） |
| [r08-cross-toolchain-pinout-003.md](./r08-cross-toolchain-pinout-003.md) | 引脚映射 | cross-toolchain | 摄像头采集与接口：摄像头 DVP 并口时序 | 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ STM32L4/L4+ · R08-003） |
| [r08-cross-toolchain-pinout-004.md](./r08-cross-toolchain-pinout-004.md) | 引脚映射 | cross-toolchain | 显示接口与图形：并口 RGB 屏行场同步 | 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ RP2040 · R08-004） |
| [r08-cross-toolchain-pinout-005.md](./r08-cross-toolchain-pinout-005.md) | 引脚映射 | cross-toolchain | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ RP2350 · R08-005） |
| [r08-cross-toolchain-pinout-006.md](./r08-cross-toolchain-pinout-006.md) | 引脚映射 | cross-toolchain | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ nRF52 · R08-006） |
| [r08-cross-toolchain-periph-001.md](./r08-cross-toolchain-periph-001.md) | 外设/寄存器 | cross-toolchain | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ MSP430F5529 · R08-001） |
| [r08-cross-toolchain-periph-002.md](./r08-cross-toolchain-periph-002.md) | 外设/寄存器 | cross-toolchain | 显示接口与图形：eDP/HDMI 输出配置 | 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：eDP/HDMI 输出配置（ESP32-S3 ↔ 树莓派 5 · R08-002） |
| [r08-cross-toolchain-periph-003.md](./r08-cross-toolchain-periph-003.md) | 外设/寄存器 | cross-toolchain | 边缘 AI 推理与加速：推理时延测量 | 跨平台工具链命令｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ RK3568 · R08-003） |
| [r08-cross-toolchain-periph-004.md](./r08-cross-toolchain-periph-004.md) | 外设/寄存器 | cross-toolchain | SPI/I2C 屏与触摸：字库与位图存储布局 | 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：字库与位图存储布局（ESP32-S3 ↔ 全志 H3 · R08-004） |
| [r08-cross-toolchain-periph-005.md](./r08-cross-toolchain-periph-005.md) | 外设/寄存器 | cross-toolchain | 音频接口与采集：数字麦克风 I2S 采集 | 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32 classic ↔ ESP32-C3 · R08-005） |
| [r08-cross-toolchain-periph-006.md](./r08-cross-toolchain-periph-006.md) | 外设/寄存器 | cross-toolchain | 摄像头采集与接口：帧缓冲与 DMA 采集 | 跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ STM32F4 · R08-006） |
| [r08-cross-toolchain-periph-007.md](./r08-cross-toolchain-periph-007.md) | 外设/寄存器 | cross-toolchain | 显示接口与图形：显示控制器图层叠加 | 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：显示控制器图层叠加（ESP32 classic ↔ STM32F1 · R08-007） |
| [r08-cross-toolchain-wiring-001.md](./r08-cross-toolchain-wiring-001.md) | 模块接线 | cross-toolchain | 边缘 AI 推理与加速：CPU/TinyML 推理 | 跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF54L15 · R08-001） |
| [r08-cross-toolchain-wiring-002.md](./r08-cross-toolchain-wiring-002.md) | 模块接线 | cross-toolchain | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ ATmega328P · R08-002） |
| [r08-cross-toolchain-wiring-003.md](./r08-cross-toolchain-wiring-003.md) | 模块接线 | cross-toolchain | 音频接口与采集：ADC 麦克风采样与偏置 | 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ ATtiny · R08-003） |
| [r08-cross-toolchain-wiring-004.md](./r08-cross-toolchain-wiring-004.md) | 模块接线 | cross-toolchain | 摄像头采集与接口：自动曝光与白平衡 | 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ 经典 8051 · R08-004） |
| [r08-cross-toolchain-wiring-005.md](./r08-cross-toolchain-wiring-005.md) | 模块接线 | cross-toolchain | 显示接口与图形：帧缓冲双缓冲与撕裂 | 跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ STC8 · R08-005） |
| [r08-cross-toolchain-toolchain-001.md](./r08-cross-toolchain-toolchain-001.md) | 工具链命令 | cross-toolchain | 音频接口与采集：音频采样率换算 | 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ STM32L4/L4+ · R08-001） |
| [r08-cross-toolchain-toolchain-002.md](./r08-cross-toolchain-toolchain-002.md) | 工具链命令 | cross-toolchain | 摄像头采集与接口：摄像头供电与去耦 | 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ RP2040 · R08-002） |
| [r08-cross-toolchain-toolchain-003.md](./r08-cross-toolchain-toolchain-003.md) | 工具链命令 | cross-toolchain | 显示接口与图形：显示电源上电时序 | 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ RP2350 · R08-003） |
| [r08-cross-toolchain-toolchain-004.md](./r08-cross-toolchain-toolchain-004.md) | 工具链命令 | cross-toolchain | 边缘 AI 推理与加速：关键词唤醒 KWS | 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ nRF52 · R08-004） |
| [r08-cross-toolchain-toolchain-005.md](./r08-cross-toolchain-toolchain-005.md) | 工具链命令 | cross-toolchain | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ nRF5340 · R08-005） |
| [r08-cross-toolchain-toolchain-006.md](./r08-cross-toolchain-toolchain-006.md) | 工具链命令 | cross-toolchain | 音频接口与采集：音频缓冲欠载处理 | 跨平台工具链命令｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ nRF54L15 · R08-006） |
| [r08-cross-toolchain-error-001.md](./r08-cross-toolchain-error-001.md) | 错误码 | cross-toolchain | 显示接口与图形：多图层透明度混合 | 跨平台工具链命令｜ESP32-C3 ↔ RK3568 错误码速查表：多图层透明度混合（ESP32-C3 ↔ RK3568 · R08-001） |
| [r08-cross-toolchain-error-002.md](./r08-cross-toolchain-error-002.md) | 错误码 | cross-toolchain | 边缘 AI 推理与加速：内存带宽与推理 | 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3 错误码速查表：内存带宽与推理（ESP32-C3 ↔ 全志 H3 · R08-002） |
| [r08-cross-toolchain-error-003.md](./r08-cross-toolchain-error-003.md) | 错误码 | cross-toolchain | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：RGB565 颜色格式转换（STM32F4 ↔ STM32F1 · R08-003） |
| [r08-cross-toolchain-error-004.md](./r08-cross-toolchain-error-004.md) | 错误码 | cross-toolchain | 音频接口与采集：音频回环测试方法 | 跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：音频回环测试方法（STM32F4 ↔ STM32G4 · R08-004） |
| [r08-cross-toolchain-error-005.md](./r08-cross-toolchain-error-005.md) | 错误码 | cross-toolchain | 摄像头采集与接口：摄像头帧丢弃排查 | 跨平台工具链命令｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32L4/L4+ · R08-005） |
| [r08-cross-toolchain-error-006.md](./r08-cross-toolchain-error-006.md) | 错误码 | cross-toolchain | 显示接口与图形：显示色彩格式与色深 | 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：显示色彩格式与色深（STM32F4 ↔ RP2040 · R08-006） |
| [r08-cross-toolchain-error-007.md](./r08-cross-toolchain-error-007.md) | 错误码 | cross-toolchain | 边缘 AI 推理与加速：双缓冲采集推理 | 跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：双缓冲采集推理（STM32F4 ↔ RP2350 · R08-007） |
| [r08-cross-toolchain-api-001.md](./r08-cross-toolchain-api-001.md) | API 对照 | cross-toolchain | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ STC8 · R08-001） |
| [r08-cross-toolchain-api-002.md](./r08-cross-toolchain-api-002.md) | API 对照 | cross-toolchain | 音频接口与采集：麦克风增益与高通滤波 | 跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ MSP430G2 LaunchPad · R08-002） |
| [r08-cross-toolchain-api-003.md](./r08-cross-toolchain-api-003.md) | API 对照 | cross-toolchain | 摄像头采集与接口：摄像头时钟干扰 | 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：摄像头时钟干扰（STM32F4 ↔ MSP430F5529 · R08-003） |
| [r08-cross-toolchain-api-004.md](./r08-cross-toolchain-api-004.md) | API 对照 | cross-toolchain | 显示接口与图形：DRM/KMS 显示管线 | 跨平台工具链命令｜STM32F4 ↔ 树莓派 5 API 对照速查表：DRM/KMS 显示管线（STM32F4 ↔ 树莓派 5 · R08-004） |
| [r08-cross-toolchain-api-005.md](./r08-cross-toolchain-api-005.md) | API 对照 | cross-toolchain | 边缘 AI 推理与加速：推理功耗与散热 | 跨平台工具链命令｜STM32F4 ↔ RK3568 API 对照速查表：推理功耗与散热（STM32F4 ↔ RK3568 · R08-005） |
| [r08-cross-toolchain-api-006.md](./r08-cross-toolchain-api-006.md) | API 对照 | cross-toolchain | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 跨平台工具链命令｜STM32F4 ↔ 全志 H3 API 对照速查表：TFT 复位与上电时序（STM32F4 ↔ 全志 H3 · R08-006） |
| [r08-cross-toolchain-api-007.md](./r08-cross-toolchain-api-007.md) | API 对照 | cross-toolchain | 音频接口与采集：麦克风偏置与隔直电容 | 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：麦克风偏置与隔直电容（STM32F1 ↔ STM32G4 · R08-007） |
| [r08-cross-toolchain-api-008.md](./r08-cross-toolchain-api-008.md) | API 对照 | cross-toolchain | 摄像头采集与接口：图像格式 RGB/YUV | 跨平台工具链命令｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ STM32L4/L4+ · R08-008） |
| [r08-cross-toolchain-api-009.md](./r08-cross-toolchain-api-009.md) | API 对照 | cross-toolchain | 显示接口与图形：显示图案与刷新调试 | 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ RP2040 · R08-009） |
| [r08-cross-toolchain-porting-001.md](./r08-cross-toolchain-porting-001.md) | 移植/验证 | cross-toolchain | 摄像头采集与接口：摄像头待机功耗 | 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——摄像头待机功耗（R08-001） |
| [r08-cross-toolchain-porting-002.md](./r08-cross-toolchain-porting-002.md) | 移植/验证 | cross-toolchain | 显示接口与图形：显示撕裂与刷新同步 | 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——显示撕裂与刷新同步（R08-002） |
| [r08-cross-toolchain-porting-003.md](./r08-cross-toolchain-porting-003.md) | 移植/验证 | cross-toolchain | 边缘 AI 推理与加速：边缘模型存储与加载 | 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——边缘模型存储与加载（R08-003） |
| [r08-cross-toolchain-porting-004.md](./r08-cross-toolchain-porting-004.md) | 移植/验证 | cross-toolchain | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——低功耗显示刷新策略（R08-004） |
| [r08-cross-toolchain-porting-005.md](./r08-cross-toolchain-porting-005.md) | 移植/验证 | cross-toolchain | 音频接口与采集：音频 THD 测量 | 跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——音频 THD 测量（R08-005） |
| [r08-cross-toolchain-porting-006.md](./r08-cross-toolchain-porting-006.md) | 移植/验证 | cross-toolchain | 摄像头采集与接口：图像校验与坏帧 | 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——图像校验与坏帧（R08-006） |
| [r08-cross-toolchain-porting-007.md](./r08-cross-toolchain-porting-007.md) | 移植/验证 | cross-toolchain | 显示接口与图形：面板时序参数读取 | 跨平台工具链命令｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——面板时序参数读取（R08-007） |
| [r08-cross-wiring-pinout-001.md](./r08-cross-wiring-pinout-001.md) | 引脚映射 | cross-wiring | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ STM32F4 · R08-001） |
| [r08-cross-wiring-pinout-002.md](./r08-cross-wiring-pinout-002.md) | 引脚映射 | cross-wiring | 音频接口与采集：I2S 主从时钟与采样率 | 跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ STM32F1 · R08-002） |
| [r08-cross-wiring-pinout-003.md](./r08-cross-wiring-pinout-003.md) | 引脚映射 | cross-wiring | 摄像头采集与接口：摄像头 DVP 并口时序 | 跨平台模块接线｜ESP32-S3 ↔ STM32G4 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3 ↔ STM32G4 · R08-003） |
| [r08-cross-wiring-pinout-004.md](./r08-cross-wiring-pinout-004.md) | 引脚映射 | cross-wiring | 显示接口与图形：并口 RGB 屏行场同步 | 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ STM32L4/L4+ · R08-004） |
| [r08-cross-wiring-pinout-005.md](./r08-cross-wiring-pinout-005.md) | 引脚映射 | cross-wiring | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3 ↔ RP2040 · R08-005） |
| [r08-cross-wiring-pinout-006.md](./r08-cross-wiring-pinout-006.md) | 引脚映射 | cross-wiring | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3 ↔ RP2350 · R08-006） |
| [r08-cross-wiring-periph-001.md](./r08-cross-wiring-periph-001.md) | 外设/寄存器 | cross-wiring | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ MSP430G2 LaunchPad · R08-001） |
| [r08-cross-wiring-periph-002.md](./r08-cross-wiring-periph-002.md) | 外设/寄存器 | cross-wiring | 显示接口与图形：显示/显示 输出配置 | 跨平台模块接线｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：显示/显示 输出配置（ESP32-S3 ↔ MSP430F5529 · R08-002） |
| [r08-cross-wiring-periph-003.md](./r08-cross-wiring-periph-003.md) | 外设/寄存器 | cross-wiring | 边缘 AI 推理与加速：推理时延测量 | 跨平台模块接线｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ 树莓派 5 · R08-003） |
| [r08-cross-wiring-periph-004.md](./r08-cross-wiring-periph-004.md) | 外设/寄存器 | cross-wiring | SPI/I2C 屏与触摸：字库与位图存储布局 | 跨平台模块接线｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：字库与位图存储布局（ESP32-S3 ↔ RK3568 · R08-004） |
| [r08-cross-wiring-periph-005.md](./r08-cross-wiring-periph-005.md) | 外设/寄存器 | cross-wiring | 音频接口与采集：PDM 数字麦克风抽取 | 跨平台模块接线｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：PDM 数字麦克风抽取（ESP32-S3 ↔ 全志 H3 · R08-005） |
| [r08-cross-wiring-periph-006.md](./r08-cross-wiring-periph-006.md) | 外设/寄存器 | cross-wiring | 摄像头采集与接口：帧缓冲与 DMA 采集 | 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32 classic ↔ ESP32-C3 · R08-006） |
| [r08-cross-wiring-wiring-001.md](./r08-cross-wiring-wiring-001.md) | 模块接线 | cross-wiring | 边缘 AI 推理与加速：CPU/TinyML 推理 | 跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ nRF5340 · R08-001） |
| [r08-cross-wiring-wiring-002.md](./r08-cross-wiring-wiring-002.md) | 模块接线 | cross-wiring | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 跨平台模块接线｜ESP32 classic ↔ nRF54L15 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ nRF54L15 · R08-002） |
| [r08-cross-wiring-wiring-003.md](./r08-cross-wiring-wiring-003.md) | 模块接线 | cross-wiring | 音频接口与采集：ADC 麦克风采样与偏置 | 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ ATmega328P · R08-003） |
| [r08-cross-wiring-wiring-004.md](./r08-cross-wiring-wiring-004.md) | 模块接线 | cross-wiring | 摄像头采集与接口：自动曝光与白平衡 | 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ ATtiny · R08-004） |
| [r08-cross-wiring-wiring-005.md](./r08-cross-wiring-wiring-005.md) | 模块接线 | cross-wiring | 显示接口与图形：帧缓冲双缓冲与撕裂 | 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ 经典 8051 · R08-005） |
| [r08-cross-wiring-toolchain-001.md](./r08-cross-wiring-toolchain-001.md) | 工具链命令 | cross-wiring | 音频接口与采集：音频采样率换算 | 跨平台模块接线｜ESP32-C3 ↔ STM32G4 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ STM32G4 · R08-001） |
| [r08-cross-wiring-toolchain-002.md](./r08-cross-wiring-toolchain-002.md) | 工具链命令 | cross-wiring | 摄像头采集与接口：摄像头供电与去耦 | 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ STM32L4/L4+ · R08-002） |
| [r08-cross-wiring-toolchain-003.md](./r08-cross-wiring-toolchain-003.md) | 工具链命令 | cross-wiring | 显示接口与图形：显示电源上电时序 | 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ RP2040 · R08-003） |
| [r08-cross-wiring-toolchain-004.md](./r08-cross-wiring-toolchain-004.md) | 工具链命令 | cross-wiring | 边缘 AI 推理与加速：关键词唤醒 KWS | 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ RP2350 · R08-004） |
| [r08-cross-wiring-toolchain-005.md](./r08-cross-wiring-toolchain-005.md) | 工具链命令 | cross-wiring | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ nRF52 · R08-005） |
| [r08-cross-wiring-error-001.md](./r08-cross-wiring-error-001.md) | 错误码 | cross-wiring | 显示接口与图形：多图层透明度混合 | 跨平台模块接线｜ESP32-C3 ↔ 树莓派 5 错误码速查表：多图层透明度混合（ESP32-C3 ↔ 树莓派 5 · R08-001） |
| [r08-cross-wiring-error-002.md](./r08-cross-wiring-error-002.md) | 错误码 | cross-wiring | 边缘 AI 推理与加速：内存带宽与推理 | 跨平台模块接线｜ESP32-C3 ↔ RK3568 错误码速查表：内存带宽与推理（ESP32-C3 ↔ RK3568 · R08-002） |
| [r08-cross-wiring-error-003.md](./r08-cross-wiring-error-003.md) | 错误码 | cross-wiring | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 跨平台模块接线｜ESP32-C3 ↔ 全志 H3 错误码速查表：RGB565 颜色格式转换（ESP32-C3 ↔ 全志 H3 · R08-003） |
| [r08-cross-wiring-error-004.md](./r08-cross-wiring-error-004.md) | 错误码 | cross-wiring | 音频接口与采集：音频回环测试方法 | 跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：音频回环测试方法（STM32F4 ↔ STM32F1 · R08-004） |
| [r08-cross-wiring-error-005.md](./r08-cross-wiring-error-005.md) | 错误码 | cross-wiring | 摄像头采集与接口：摄像头帧丢弃排查 | 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32G4 · R08-005） |
| [r08-cross-wiring-error-006.md](./r08-cross-wiring-error-006.md) | 错误码 | cross-wiring | 显示接口与图形：显示色彩格式与色深 | 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：显示色彩格式与色深（STM32F4 ↔ STM32L4/L4+ · R08-006） |
| [r08-cross-wiring-api-001.md](./r08-cross-wiring-api-001.md) | API 对照 | cross-wiring | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ 经典 8051 · R08-001） |
| [r08-cross-wiring-api-002.md](./r08-cross-wiring-api-002.md) | API 对照 | cross-wiring | 音频接口与采集：麦克风增益与高通滤波 | 跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ STC8 · R08-002） |
| [r08-cross-wiring-api-003.md](./r08-cross-wiring-api-003.md) | API 对照 | cross-wiring | 摄像头采集与接口：摄像头时钟干扰 | 跨平台模块接线｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：摄像头时钟干扰（STM32F4 ↔ MSP430G2 LaunchPad · R08-003） |
| [r08-cross-wiring-api-004.md](./r08-cross-wiring-api-004.md) | API 对照 | cross-wiring | 显示接口与图形：图形显示管线 | 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：图形显示管线（STM32F4 ↔ MSP430F5529 · R08-004） |
| [r08-cross-wiring-api-005.md](./r08-cross-wiring-api-005.md) | API 对照 | cross-wiring | 边缘 AI 推理与加速：推理功耗与散热 | 跨平台模块接线｜STM32F4 ↔ 树莓派 5 API 对照速查表：推理功耗与散热（STM32F4 ↔ 树莓派 5 · R08-005） |
| [r08-cross-wiring-api-006.md](./r08-cross-wiring-api-006.md) | API 对照 | cross-wiring | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 跨平台模块接线｜STM32F4 ↔ RK3568 API 对照速查表：TFT 复位与上电时序（STM32F4 ↔ RK3568 · R08-006） |
| [r08-cross-wiring-api-007.md](./r08-cross-wiring-api-007.md) | API 对照 | cross-wiring | 音频接口与采集：麦克风偏置与隔直电容 | 跨平台模块接线｜STM32F4 ↔ 全志 H3 API 对照速查表：麦克风偏置与隔直电容（STM32F4 ↔ 全志 H3 · R08-007） |
| [r08-cross-wiring-api-008.md](./r08-cross-wiring-api-008.md) | API 对照 | cross-wiring | 摄像头采集与接口：图像格式 RGB/YUV | 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ STM32G4 · R08-008） |
| [r08-cross-wiring-porting-001.md](./r08-cross-wiring-porting-001.md) | 移植/验证 | cross-wiring | 摄像头采集与接口：摄像头待机功耗 | 跨平台模块接线｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——摄像头待机功耗（R08-001） |
| [r08-cross-wiring-porting-002.md](./r08-cross-wiring-porting-002.md) | 移植/验证 | cross-wiring | 显示接口与图形：显示撕裂与刷新同步 | 跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——显示撕裂与刷新同步（R08-002） |
| [r08-cross-wiring-porting-003.md](./r08-cross-wiring-porting-003.md) | 移植/验证 | cross-wiring | 边缘 AI 推理与加速：边缘模型存储与加载 | 跨平台模块接线｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——边缘模型存储与加载（R08-003） |
| [r08-cross-wiring-porting-004.md](./r08-cross-wiring-porting-004.md) | 移植/验证 | cross-wiring | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——低功耗显示刷新策略（R08-004） |
| [r08-cross-wiring-porting-005.md](./r08-cross-wiring-porting-005.md) | 移植/验证 | cross-wiring | 音频接口与采集：音频 THD 测量 | 跨平台模块接线｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——音频 THD 测量（R08-005） |
| [r08-cross-wiring-porting-006.md](./r08-cross-wiring-porting-006.md) | 移植/验证 | cross-wiring | 摄像头采集与接口：图像校验与坏帧 | 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——图像校验与坏帧（R08-006） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
