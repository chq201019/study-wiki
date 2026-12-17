---
title: "MSP430 硬件速查表（R01）"
sidebar_label: "MSP430"
---

# MSP430 硬件速查表（R01）

> 本组共 250 张速查表，覆盖 6 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| msp430g2（MSP430G2 LaunchPad） | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430f5529（MSP430F5529） | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 5、API 对照 6、移植/验证 5 |
| msp430f5525（MSP430F5525） | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 5、错误码 5、API 对照 5、移植/验证 4 |
| msp430f6xx（MSP430F6xx） | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430fr59（MSP430FR59xx） | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 3、错误码 3、API 对照 3、移植/验证 3 |
| msp430-tools（MSP430 工具与低功耗） | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 3、API 对照 4、移植/验证 3 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-msp430-tools-api-001.md](./r01-msp430-tools-api-001.md) | API 对照 | MSP430 工具与低功耗 | MSP430 工具与低功耗 API 对照速查表：SPI 收发（MSP430G2553 / F5529 / F6736 / FR5969 · R01-001） |
| [r01-msp430-tools-api-002.md](./r01-msp430-tools-api-002.md) | API 对照 | MSP430 工具与低功耗 | MSP430 工具与低功耗 API 对照速查表：看门狗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-002） |
| [r01-msp430-tools-api-003.md](./r01-msp430-tools-api-003.md) | API 对照 | MSP430 工具与低功耗 | MSP430 工具与低功耗 API 对照速查表：RTC/时钟配置（G2）（MSP430G2553 / F5529 / F6736 / FR5969 · R01-003） |
| [r01-msp430-tools-api-004.md](./r01-msp430-tools-api-004.md) | API 对照 | MSP430 工具与低功耗 | MSP430 工具与低功耗 API 对照速查表：ADC 读取（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-004） |
| [r01-msp430-tools-error-001.md](./r01-msp430-tools-error-001.md) | 错误码 | MSP430 工具与低功耗 | MSP430 工具与低功耗 错误码速查表：SPI 通信错位/读回 0xFF（MSP430G2553 / F5529 / F6736 / FR5969 · R01-001） |
| [r01-msp430-tools-error-002.md](./r01-msp430-tools-error-002.md) | 错误码 | MSP430 工具与低功耗 | MSP430 工具与低功耗 错误码速查表：I2C 通信失败/NACK（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-002） |
| [r01-msp430-tools-error-003.md](./r01-msp430-tools-error-003.md) | 错误码 | MSP430 工具与低功耗 | MSP430 工具与低功耗 错误码速查表：UART 乱码/收不到数据（MSP430G2553 / F5529 / F6736 / FR5969 · R01-003） |
| [r01-msp430-tools-periph-001.md](./r01-msp430-tools-periph-001.md) | 外设/寄存器 | MSP430 工具与低功耗 | MSP430 工具与低功耗 外设/寄存器速查表：ADC10（G2）（MSP430G2553 / F5529 / F6736 / FR5969 · R01-001） |
| [r01-msp430-tools-periph-002.md](./r01-msp430-tools-periph-002.md) | 外设/寄存器 | MSP430 工具与低功耗 | MSP430 工具与低功耗 外设/寄存器速查表：时钟系统（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-002） |
| [r01-msp430-tools-periph-003.md](./r01-msp430-tools-periph-003.md) | 外设/寄存器 | MSP430 工具与低功耗 | MSP430 工具与低功耗 外设/寄存器速查表：USCI/eUSCI I2C（MSP430G2553 / F5529 / F6736 / FR5969 · R01-003） |
| [r01-msp430-tools-periph-004.md](./r01-msp430-tools-periph-004.md) | 外设/寄存器 | MSP430 工具与低功耗 | MSP430 工具与低功耗 外设/寄存器速查表：SYS / 复位 / 中断（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-004） |
| [r01-msp430-tools-periph-005.md](./r01-msp430-tools-periph-005.md) | 外设/寄存器 | MSP430 工具与低功耗 | MSP430 工具与低功耗 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430G2553 / F5529 / F6736 / FR5969 · R01-005） |
| [r01-msp430-tools-periph-006.md](./r01-msp430-tools-periph-006.md) | 外设/寄存器 | MSP430 工具与低功耗 | MSP430 工具与低功耗 外设/寄存器速查表：JTAG / SBW 调试（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-006） |
| [r01-msp430-tools-pinout-001.md](./r01-msp430-tools-pinout-001.md) | 引脚映射 | MSP430 工具与低功耗 | MSP430 工具与低功耗 引脚映射速查表：电源去耦（MSP430G2553 / F5529 / F6736 / FR5969 · R01-001） |
| [r01-msp430-tools-pinout-002.md](./r01-msp430-tools-pinout-002.md) | 引脚映射 | MSP430 工具与低功耗 | MSP430 工具与低功耗 引脚映射速查表：启动与复位（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-002） |
| [r01-msp430-tools-pinout-003.md](./r01-msp430-tools-pinout-003.md) | 引脚映射 | MSP430 工具与低功耗 | MSP430 工具与低功耗 引脚映射速查表：启动与复位（MSP430G2553 / F5529 / F6736 / FR5969 · R01-003） |
| [r01-msp430-tools-pinout-004.md](./r01-msp430-tools-pinout-004.md) | 引脚映射 | MSP430 工具与低功耗 | MSP430 工具与低功耗 引脚映射速查表：时钟故障（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-004） |
| [r01-msp430-tools-pinout-005.md](./r01-msp430-tools-pinout-005.md) | 引脚映射 | MSP430 工具与低功耗 | MSP430 工具与低功耗 引脚映射速查表：定时器唤醒（MSP430G2553 / F5529 / F6736 / FR5969 · R01-005） |
| [r01-msp430-tools-pinout-006.md](./r01-msp430-tools-pinout-006.md) | 引脚映射 | MSP430 工具与低功耗 | MSP430 工具与低功耗 引脚映射速查表：下载与调试接口（MSP430 工具与低功耗）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-006） |
| [r01-msp430-tools-porting-001.md](./r01-msp430-tools-porting-001.md) | 移植/验证 | MSP430 工具与低功耗 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：GPIO 与引脚映射（MSP430G2553 / F5529 / F6736 / FR5969 · R01-001） |
| [r01-msp430-tools-porting-002.md](./r01-msp430-tools-porting-002.md) | 移植/验证 | MSP430 工具与低功耗 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-002） |
| [r01-msp430-tools-porting-003.md](./r01-msp430-tools-porting-003.md) | 移植/验证 | MSP430 工具与低功耗 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP430G2553 / F5529 / F6736 / FR5969 · R01-003） |
| [r01-msp430-tools-toolchain-001.md](./r01-msp430-tools-toolchain-001.md) | 工具链命令 | MSP430 工具与低功耗 | MSP430 工具与低功耗 工具链命令速查表：编译错误定位（MSP430G2553 / F5529 / F6736 / FR5969 · R01-001） |
| [r01-msp430-tools-toolchain-002.md](./r01-msp430-tools-toolchain-002.md) | 工具链命令 | MSP430 工具与低功耗 | MSP430 工具与低功耗 工具链命令速查表：GDB 调试（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-002） |
| [r01-msp430-tools-toolchain-003.md](./r01-msp430-tools-toolchain-003.md) | 工具链命令 | MSP430 工具与低功耗 | MSP430 工具与低功耗 工具链命令速查表：DDL/Device Pack（MSP430G2553 / F5529 / F6736 / FR5969 · R01-003） |
| [r01-msp430-tools-toolchain-004.md](./r01-msp430-tools-toolchain-004.md) | 工具链命令 | MSP430 工具与低功耗 | MSP430 工具与低功耗 工具链命令速查表：mspdebug 烧录（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-004） |
| [r01-msp430-tools-toolchain-005.md](./r01-msp430-tools-toolchain-005.md) | 工具链命令 | MSP430 工具与低功耗 | MSP430 工具与低功耗 工具链命令速查表：BSL 恢复（MSP430G2553 / F5529 / F6736 / FR5969 · R01-005） |
| [r01-msp430-tools-wiring-001.md](./r01-msp430-tools-wiring-001.md) | 模块接线 | MSP430 工具与低功耗 | MSP430 工具与低功耗 模块接线速查表：GPS NEO-6M（MSP430G2553 / F5529 / F6736 / FR5969 · R01-001） |
| [r01-msp430-tools-wiring-002.md](./r01-msp430-tools-wiring-002.md) | 模块接线 | MSP430 工具与低功耗 | MSP430 工具与低功耗 模块接线速查表：MAX485 RS485（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R01-002） |
| [r01-msp430-tools-wiring-003.md](./r01-msp430-tools-wiring-003.md) | 模块接线 | MSP430 工具与低功耗 | MSP430 工具与低功耗 模块接线速查表：继电器模块（MSP430G2553 / F5529 / F6736 / FR5969 · R01-003） |
| [r01-msp430f5525-api-001.md](./r01-msp430f5525-api-001.md) | API 对照 | MSP430F5525 | MSP430F5525 API 对照速查表：看门狗（MSP430F5525 · R01-001） |
| [r01-msp430f5525-api-002.md](./r01-msp430f5525-api-002.md) | API 对照 | MSP430F5525 | MSP430F5525 API 对照速查表：SPI 收发（MSP430F5524 · R01-002） |
| [r01-msp430f5525-api-003.md](./r01-msp430f5525-api-003.md) | API 对照 | MSP430F5525 | MSP430F5525 API 对照速查表：I2C 读写（MSP430F5528 · R01-003） |
| [r01-msp430f5525-api-004.md](./r01-msp430f5525-api-004.md) | API 对照 | MSP430F5525 | MSP430F5525 API 对照速查表：外部中断（MSP430F5510 · R01-004） |
| [r01-msp430f5525-api-005.md](./r01-msp430f5525-api-005.md) | API 对照 | MSP430F5525 | MSP430F5525 API 对照速查表：DMA 传输（MSP430F5525 · R01-005） |
| [r01-msp430f5525-error-001.md](./r01-msp430f5525-error-001.md) | 错误码 | MSP430F5525 | MSP430F5525 错误码速查表：G2 上电程序不执行/端口初始化无效（MSP430F5525 · R01-001） |
| [r01-msp430f5525-error-002.md](./r01-msp430f5525-error-002.md) | 错误码 | MSP430F5525 | MSP430F5525 错误码速查表：I2C 通信失败/NACK（MSP430F5524 · R01-002） |
| [r01-msp430f5525-error-003.md](./r01-msp430f5525-error-003.md) | 错误码 | MSP430F5525 | MSP430F5525 错误码速查表：Device locked / Security fuse / BS…（MSP430F5528 · R01-003） |
| [r01-msp430f5525-error-004.md](./r01-msp430f5525-error-004.md) | 错误码 | MSP430F5525 | MSP430F5525 错误码速查表：ADC 读数为 0/异常跳动（MSP430F5510 · R01-004） |
| [r01-msp430f5525-error-005.md](./r01-msp430f5525-error-005.md) | 错误码 | MSP430F5525 | MSP430F5525 错误码速查表：CCS 调试器连接失败/固件更新（MSP430F5525 · R01-005） |
| [r01-msp430f5525-periph-001.md](./r01-msp430f5525-periph-001.md) | 外设/寄存器 | MSP430F5525 | MSP430F5525 外设/寄存器速查表：USCI / eUSCI I2C（MSP430F5525 · R01-001） |
| [r01-msp430f5525-periph-002.md](./r01-msp430f5525-periph-002.md) | 外设/寄存器 | MSP430F5525 | MSP430F5525 外设/寄存器速查表：定时器 / RTC（F5xx）（MSP430F5524 · R01-002） |
| [r01-msp430f5525-periph-003.md](./r01-msp430f5525-periph-003.md) | 外设/寄存器 | MSP430F5525 | MSP430F5525 外设/寄存器速查表：GPIO（MSP430F5528 · R01-003） |
| [r01-msp430f5525-periph-004.md](./r01-msp430f5525-periph-004.md) | 外设/寄存器 | MSP430F5525 | MSP430F5525 外设/寄存器速查表：定时器 / RTC（F5xx）（MSP430F5510 · R01-004） |
| [r01-msp430f5525-periph-005.md](./r01-msp430f5525-periph-005.md) | 外设/寄存器 | MSP430F5525 | MSP430F5525 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430F5525 · R01-005） |
| [r01-msp430f5525-periph-006.md](./r01-msp430f5525-periph-006.md) | 外设/寄存器 | MSP430F5525 | MSP430F5525 外设/寄存器速查表：DMA 控制器（MSP430F5524 · R01-006） |
| [r01-msp430f5525-periph-007.md](./r01-msp430f5525-periph-007.md) | 外设/寄存器 | MSP430F5525 | MSP430F5525 外设/寄存器速查表：USCI/eUSCI I2C（MSP430F5528 · R01-007） |
| [r01-msp430f5525-periph-008.md](./r01-msp430f5525-periph-008.md) | 外设/寄存器 | MSP430F5525 | MSP430F5525 外设/寄存器速查表：FRAM / Flash（MSP430F5510 · R01-008） |
| [r01-msp430f5525-pinout-001.md](./r01-msp430f5525-pinout-001.md) | 引脚映射 | MSP430F5525 | MSP430F5525 引脚映射速查表：P8.0–P8.3（MSP430F5525 · R01-001） |
| [r01-msp430f5525-pinout-002.md](./r01-msp430f5525-pinout-002.md) | 引脚映射 | MSP430F5525 | MSP430F5525 引脚映射速查表：ADC12_A（MSP430F5524 · R01-002） |
| [r01-msp430f5525-pinout-003.md](./r01-msp430f5525-pinout-003.md) | 引脚映射 | MSP430F5525 | MSP430F5525 引脚映射速查表：ADC12_A（MSP430F5528 · R01-003） |
| [r01-msp430f5525-pinout-004.md](./r01-msp430f5525-pinout-004.md) | 引脚映射 | MSP430F5525 | MSP430F5525 引脚映射速查表：PWM/定时器资源（MSP430F5525）（MSP430F5510 · R01-004） |
| [r01-msp430f5525-pinout-005.md](./r01-msp430f5525-pinout-005.md) | 引脚映射 | MSP430F5525 | MSP430F5525 引脚映射速查表：串口/总线默认引脚（MSP430F5525）（MSP430F5525 · R01-005） |
| [r01-msp430f5525-pinout-006.md](./r01-msp430f5525-pinout-006.md) | 引脚映射 | MSP430F5525 | MSP430F5525 引脚映射速查表：电源与去耦（MSP430F5525）（MSP430F5524 · R01-006） |
| [r01-msp430f5525-pinout-007.md](./r01-msp430f5525-pinout-007.md) | 引脚映射 | MSP430F5525 | MSP430F5525 引脚映射速查表：电源与去耦（MSP430F5525）（MSP430F5528 · R01-007） |
| [r01-msp430f5525-pinout-008.md](./r01-msp430f5525-pinout-008.md) | 引脚映射 | MSP430F5525 | MSP430F5525 引脚映射速查表：下载与调试接口（MSP430F5525）（MSP430F5510 · R01-008） |
| [r01-msp430f5525-porting-001.md](./r01-msp430f5525-porting-001.md) | 移植/验证 | MSP430F5525 | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：GPIO 与引脚映射（MSP430F5525 · R01-001） |
| [r01-msp430f5525-porting-002.md](./r01-msp430f5525-porting-002.md) | 移植/验证 | MSP430F5525 | MSP430F5525 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP430F5524 · R01-002） |
| [r01-msp430f5525-porting-003.md](./r01-msp430f5525-porting-003.md) | 移植/验证 | MSP430F5525 | MSP430F5525 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP430F5528 · R01-003） |
| [r01-msp430f5525-porting-004.md](./r01-msp430f5525-porting-004.md) | 移植/验证 | MSP430F5525 | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器（MSP430F5510 · R01-004） |
| [r01-msp430f5525-toolchain-001.md](./r01-msp430f5525-toolchain-001.md) | 工具链命令 | MSP430F5525 | MSP430F5525 工具链命令速查表：mspdebug 读取/擦除（MSP430F5525 · R01-001） |
| [r01-msp430f5525-toolchain-002.md](./r01-msp430f5525-toolchain-002.md) | 工具链命令 | MSP430F5525 | MSP430F5525 工具链命令速查表：UniFlash 烧录（MSP430F5524 · R01-002） |
| [r01-msp430f5525-toolchain-003.md](./r01-msp430f5525-toolchain-003.md) | 工具链命令 | MSP430F5525 | MSP430F5525 工具链命令速查表：CCS 无头构建（MSP430F5528 · R01-003） |
| [r01-msp430f5525-toolchain-004.md](./r01-msp430f5525-toolchain-004.md) | 工具链命令 | MSP430F5525 | MSP430F5525 工具链命令速查表：DDL/Device Pack（MSP430F5510 · R01-004） |
| [r01-msp430f5525-toolchain-005.md](./r01-msp430f5525-toolchain-005.md) | 工具链命令 | MSP430F5525 | MSP430F5525 工具链命令速查表：mspdebug 运行/复位（MSP430F5525 · R01-005） |
| [r01-msp430f5525-wiring-001.md](./r01-msp430f5525-wiring-001.md) | 模块接线 | MSP430F5525 | MSP430F5525 模块接线速查表：ST7789/ILI9341 SPI TFT（MSP430F5525 · R01-001） |
| [r01-msp430f5525-wiring-002.md](./r01-msp430f5525-wiring-002.md) | 模块接线 | MSP430F5525 | MSP430F5525 模块接线速查表：HC-SR04（MSP430F5524 · R01-002） |
| [r01-msp430f5525-wiring-003.md](./r01-msp430f5525-wiring-003.md) | 模块接线 | MSP430F5525 | MSP430F5525 模块接线速查表：INA219 / ADS1115（MSP430F5528 · R01-003） |
| [r01-msp430f5525-wiring-004.md](./r01-msp430f5525-wiring-004.md) | 模块接线 | MSP430F5525 | MSP430F5525 模块接线速查表：旋转编码器/按键（MSP430F5510 · R01-004） |
| [r01-msp430f5525-wiring-005.md](./r01-msp430f5525-wiring-005.md) | 模块接线 | MSP430F5525 | MSP430F5525 模块接线速查表：SG90/MG996R 舵机（MSP430F5525 · R01-005） |
| [r01-msp430f5529-api-001.md](./r01-msp430f5529-api-001.md) | API 对照 | MSP430F5529 | MSP430F5529 API 对照速查表：USB CDC（MSP-EXP430F5529LP · R01-001） |
| [r01-msp430f5529-api-002.md](./r01-msp430f5529-api-002.md) | API 对照 | MSP430F5529 | MSP430F5529 API 对照速查表：定时器中断/延时（MSP430F5529IPN · R01-002） |
| [r01-msp430f5529-api-003.md](./r01-msp430f5529-api-003.md) | API 对照 | MSP430F5529 | MSP430F5529 API 对照速查表：RTC 日历（MSP430F5529 · R01-003） |
| [r01-msp430f5529-api-004.md](./r01-msp430f5529-api-004.md) | API 对照 | MSP430F5529 | MSP430F5529 API 对照速查表：睡眠/低功耗（MSP430F5528 · R01-004） |
| [r01-msp430f5529-api-005.md](./r01-msp430f5529-api-005.md) | API 对照 | MSP430F5529 | MSP430F5529 API 对照速查表：PWM 输出（MSP-EXP430F5529LP · R01-005） |
| [r01-msp430f5529-api-006.md](./r01-msp430f5529-api-006.md) | API 对照 | MSP430F5529 | MSP430F5529 API 对照速查表：RTC 日历（MSP430F5529IPN · R01-006） |
| [r01-msp430f5529-error-001.md](./r01-msp430f5529-error-001.md) | 错误码 | MSP430F5529 | MSP430F5529 错误码速查表：mspdebug: could not open device / …（MSP-EXP430F5529LP · R01-001） |
| [r01-msp430f5529-error-002.md](./r01-msp430f5529-error-002.md) | 错误码 | MSP430F5529 | MSP430F5529 错误码速查表：芯片反复复位 / 不运行（MSP430F5529IPN · R01-002） |
| [r01-msp430f5529-error-003.md](./r01-msp430f5529-error-003.md) | 错误码 | MSP430F5529 | MSP430F5529 错误码速查表：程序大小/优化后延时不准（MSP430F5529 · R01-003） |
| [r01-msp430f5529-error-004.md](./r01-msp430f5529-error-004.md) | 错误码 | MSP430F5529 | MSP430F5529 错误码速查表：I2C 通信失败/NACK（MSP430F5528 · R01-004） |
| [r01-msp430f5529-error-005.md](./r01-msp430f5529-error-005.md) | 错误码 | MSP430F5529 | MSP430F5529 错误码速查表：ADC 读数为 0/异常跳动（MSP-EXP430F5529LP · R01-005） |
| [r01-msp430f5529-periph-001.md](./r01-msp430f5529-periph-001.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：USB（F5529/F6xx 按型号）（MSP-EXP430F5529LP · R01-001） |
| [r01-msp430f5529-periph-002.md](./r01-msp430f5529-periph-002.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：JTAG / SBW 调试（MSP430F5529IPN · R01-002） |
| [r01-msp430f5529-periph-003.md](./r01-msp430f5529-periph-003.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：ADC12（F5xx/FR59）（MSP430F5529 · R01-003） |
| [r01-msp430f5529-periph-004.md](./r01-msp430f5529-periph-004.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：低功耗模式（MSP430F5528 · R01-004） |
| [r01-msp430f5529-periph-005.md](./r01-msp430f5529-periph-005.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP430F5529LP · R01-005） |
| [r01-msp430f5529-periph-006.md](./r01-msp430f5529-periph-006.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：看门狗 WDT（MSP430F5529IPN · R01-006） |
| [r01-msp430f5529-periph-007.md](./r01-msp430f5529-periph-007.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：USCI（G2）/ eUSCI（F5xx+）UART（MSP430F5529 · R01-007） |
| [r01-msp430f5529-periph-008.md](./r01-msp430f5529-periph-008.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：低功耗模式（MSP430F5528 · R01-008） |
| [r01-msp430f5529-periph-009.md](./r01-msp430f5529-periph-009.md) | 外设/寄存器 | MSP430F5529 | MSP430F5529 外设/寄存器速查表：比较器 / 运放 / SD24（MSP-EXP430F5529LP · R01-009） |
| [r01-msp430f5529-pinout-001.md](./r01-msp430f5529-pinout-001.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：RST/NMI / TEST（MSP-EXP430F5529LP · R01-001） |
| [r01-msp430f5529-pinout-002.md](./r01-msp430f5529-pinout-002.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：电气与驱动能力（MSP430F5529）（MSP430F5529IPN · R01-002） |
| [r01-msp430f5529-pinout-003.md](./r01-msp430f5529-pinout-003.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：RTC_C / 低功耗（MSP430F5529 · R01-003） |
| [r01-msp430f5529-pinout-004.md](./r01-msp430f5529-pinout-004.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：USCI_A0/A1 / B0/B1（MSP430F5528 · R01-004） |
| [r01-msp430f5529-pinout-005.md](./r01-msp430f5529-pinout-005.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：引脚分配与 strapping 检查（MSP430F5529）（MSP-EXP430F5529LP · R01-005） |
| [r01-msp430f5529-pinout-006.md](./r01-msp430f5529-pinout-006.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：RST/NMI / TEST（MSP430F5529IPN · R01-006） |
| [r01-msp430f5529-pinout-007.md](./r01-msp430f5529-pinout-007.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：P6.0–P6.7（MSP430F5529 · R01-007） |
| [r01-msp430f5529-pinout-008.md](./r01-msp430f5529-pinout-008.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：P4.0–P4.7（MSP430F5528 · R01-008） |
| [r01-msp430f5529-pinout-009.md](./r01-msp430f5529-pinout-009.md) | 引脚映射 | MSP430F5529 | MSP430F5529 引脚映射速查表：电源与去耦（MSP430F5529）（MSP-EXP430F5529LP · R01-009） |
| [r01-msp430f5529-porting-001.md](./r01-msp430f5529-porting-001.md) | 移植/验证 | MSP430F5529 | MSP430F5529 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP-EXP430F5529LP · R01-001） |
| [r01-msp430f5529-porting-002.md](./r01-msp430f5529-porting-002.md) | 移植/验证 | MSP430F5529 | MSP430F5529 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP430F5529IPN · R01-002） |
| [r01-msp430f5529-porting-003.md](./r01-msp430f5529-porting-003.md) | 移植/验证 | MSP430F5529 | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：UART/I2C/SPI 外设（MSP430F5529 · R01-003） |
| [r01-msp430f5529-porting-004.md](./r01-msp430f5529-porting-004.md) | 移植/验证 | MSP430F5529 | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器（MSP430F5528 · R01-004） |
| [r01-msp430f5529-porting-005.md](./r01-msp430f5529-porting-005.md) | 移植/验证 | MSP430F5529 | MSP430F5529 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：ADC/PWM 模拟外设（MSP-EXP430F5529LP · R01-005） |
| [r01-msp430f5529-toolchain-001.md](./r01-msp430f5529-toolchain-001.md) | 工具链命令 | MSP430F5529 | MSP430F5529 工具链命令速查表：TCL 自动化（mspdebug）（MSP-EXP430F5529LP · R01-001） |
| [r01-msp430f5529-toolchain-002.md](./r01-msp430f5529-toolchain-002.md) | 工具链命令 | MSP430F5529 | MSP430F5529 工具链命令速查表：GDB 调试（MSP430F5529IPN · R01-002） |
| [r01-msp430f5529-toolchain-003.md](./r01-msp430f5529-toolchain-003.md) | 工具链命令 | MSP430F5529 | MSP430F5529 工具链命令速查表：MSP430Flasher（MSP430F5529 · R01-003） |
| [r01-msp430f5529-toolchain-004.md](./r01-msp430f5529-toolchain-004.md) | 工具链命令 | MSP430F5529 | MSP430F5529 工具链命令速查表：UniFlash 烧录（MSP430F5528 · R01-004） |
| [r01-msp430f5529-toolchain-005.md](./r01-msp430f5529-toolchain-005.md) | 工具链命令 | MSP430F5529 | MSP430F5529 工具链命令速查表：生成 HEX（MSP-EXP430F5529LP · R01-005） |
| [r01-msp430f5529-toolchain-006.md](./r01-msp430f5529-toolchain-006.md) | 工具链命令 | MSP430F5529 | MSP430F5529 工具链命令速查表：反汇编（MSP430F5529IPN · R01-006） |
| [r01-msp430f5529-wiring-001.md](./r01-msp430f5529-wiring-001.md) | 模块接线 | MSP430F5529 | MSP430F5529 模块接线速查表：I2C OLED SSD1306（MSP-EXP430F5529LP · R01-001） |
| [r01-msp430f5529-wiring-002.md](./r01-msp430f5529-wiring-002.md) | 模块接线 | MSP430F5529 | MSP430F5529 模块接线速查表：NRF24L01+（MSP430F5529IPN · R01-002） |
| [r01-msp430f5529-wiring-003.md](./r01-msp430f5529-wiring-003.md) | 模块接线 | MSP430F5529 | MSP430F5529 模块接线速查表：HX711 称重（MSP430F5529 · R01-003） |
| [r01-msp430f5529-wiring-004.md](./r01-msp430f5529-wiring-004.md) | 模块接线 | MSP430F5529 | MSP430F5529 模块接线速查表：SX1278 LoRa（MSP430F5528 · R01-004） |
| [r01-msp430f5529-wiring-005.md](./r01-msp430f5529-wiring-005.md) | 模块接线 | MSP430F5529 | MSP430F5529 模块接线速查表：microSD（SPI）（MSP-EXP430F5529LP · R01-005） |
| [r01-msp430f6xx-api-001.md](./r01-msp430f6xx-api-001.md) | API 对照 | MSP430F6xx | MSP430F6xx API 对照速查表：DMA 传输（MSP430F6736 · R01-001） |
| [r01-msp430f6xx-api-002.md](./r01-msp430f6xx-api-002.md) | API 对照 | MSP430F6xx | MSP430F6xx API 对照速查表：UART 初始化/发送（MSP430F6779 · R01-002） |
| [r01-msp430f6xx-api-003.md](./r01-msp430f6xx-api-003.md) | API 对照 | MSP430F6xx | MSP430F6xx API 对照速查表：DMA 传输（MSP430F6638 · R01-003） |
| [r01-msp430f6xx-api-004.md](./r01-msp430f6xx-api-004.md) | API 对照 | MSP430F6xx | MSP430F6xx API 对照速查表：Flash/FRAM 存储（MSP430F67791 · R01-004） |
| [r01-msp430f6xx-api-005.md](./r01-msp430f6xx-api-005.md) | API 对照 | MSP430F6xx | MSP430F6xx API 对照速查表：ADC 读取（MSP430F6736 · R01-005） |
| [r01-msp430f6xx-api-006.md](./r01-msp430f6xx-api-006.md) | API 对照 | MSP430F6xx | MSP430F6xx API 对照速查表：ADC 读取（MSP430F6779 · R01-006） |
| [r01-msp430f6xx-error-001.md](./r01-msp430f6xx-error-001.md) | 错误码 | MSP430F6xx | MSP430F6xx 错误码速查表：HardFault / 程序跑飞 / 启动失败（MSP430F6736 · R01-001） |
| [r01-msp430f6xx-error-002.md](./r01-msp430f6xx-error-002.md) | 错误码 | MSP430F6xx | MSP430F6xx 错误码速查表：低功耗模式无法唤醒/电流仍很高（MSP430F6779 · R01-002） |
| [r01-msp430f6xx-error-003.md](./r01-msp430f6xx-error-003.md) | 错误码 | MSP430F6xx | MSP430F6xx 错误码速查表：Device locked / Security fuse / BS…（MSP430F6638 · R01-003） |
| [r01-msp430f6xx-error-004.md](./r01-msp430f6xx-error-004.md) | 错误码 | MSP430F6xx | MSP430F6xx 错误码速查表：I2C 通信失败/NACK（MSP430F67791 · R01-004） |
| [r01-msp430f6xx-error-005.md](./r01-msp430f6xx-error-005.md) | 错误码 | MSP430F6xx | MSP430F6xx 错误码速查表：芯片反复复位 / 不运行（MSP430F6736 · R01-005） |
| [r01-msp430f6xx-error-006.md](./r01-msp430f6xx-error-006.md) | 错误码 | MSP430F6xx | MSP430F6xx 错误码速查表：region 'rom' overflowed / section …（MSP430F6779 · R01-006） |
| [r01-msp430f6xx-error-007.md](./r01-msp430f6xx-error-007.md) | 错误码 | MSP430F6xx | MSP430F6xx 错误码速查表：msp430-elf-gcc: error: unrecognize…（MSP430F6638 · R01-007） |
| [r01-msp430f6xx-periph-001.md](./r01-msp430f6xx-periph-001.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：USCI / eUSCI I2C（MSP430F6736 · R01-001） |
| [r01-msp430f6xx-periph-002.md](./r01-msp430f6xx-periph-002.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430F6779 · R01-002） |
| [r01-msp430f6xx-periph-003.md](./r01-msp430f6xx-periph-003.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：JTAG / SBW 调试（MSP430F6638 · R01-003） |
| [r01-msp430f6xx-periph-004.md](./r01-msp430f6xx-periph-004.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：GPIO（MSP430F67791 · R01-004） |
| [r01-msp430f6xx-periph-005.md](./r01-msp430f6xx-periph-005.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430F6736 · R01-005） |
| [r01-msp430f6xx-periph-006.md](./r01-msp430f6xx-periph-006.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：ADC10 / ADC12（MSP430F6779 · R01-006） |
| [r01-msp430f6xx-periph-007.md](./r01-msp430f6xx-periph-007.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：USCI/eUSCI I2C（MSP430F6638 · R01-007） |
| [r01-msp430f6xx-periph-008.md](./r01-msp430f6xx-periph-008.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 按型号）（MSP430F67791 · R01-008） |
| [r01-msp430f6xx-periph-009.md](./r01-msp430f6xx-periph-009.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6736 · R01-009） |
| [r01-msp430f6xx-periph-010.md](./r01-msp430f6xx-periph-010.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：USCI / eUSCI SPI（MSP430F6779 · R01-010） |
| [r01-msp430f6xx-periph-011.md](./r01-msp430f6xx-periph-011.md) | 外设/寄存器 | MSP430F6xx | MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6638 · R01-011） |
| [r01-msp430f6xx-pinout-001.md](./r01-msp430f6xx-pinout-001.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：P2.0–P2.7（MSP430F6736 · R01-001） |
| [r01-msp430f6xx-pinout-002.md](./r01-msp430f6xx-pinout-002.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：P1.0–P1.7（MSP430F6779 · R01-002） |
| [r01-msp430f6xx-pinout-003.md](./r01-msp430f6xx-pinout-003.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：GPIO 中断/低功耗（MSP430F6638 · R01-003） |
| [r01-msp430f6xx-pinout-004.md](./r01-msp430f6xx-pinout-004.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：LCD 控制器（MSP430F67791 · R01-004） |
| [r01-msp430f6xx-pinout-005.md](./r01-msp430f6xx-pinout-005.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：串口/总线默认引脚（MSP430F6xx）（MSP430F6736 · R01-005） |
| [r01-msp430f6xx-pinout-006.md](./r01-msp430f6xx-pinout-006.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：ADC/模拟输入（MSP430F6xx）（MSP430F6779 · R01-006） |
| [r01-msp430f6xx-pinout-007.md](./r01-msp430f6xx-pinout-007.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：P4.0–P4.7（MSP430F6638 · R01-007） |
| [r01-msp430f6xx-pinout-008.md](./r01-msp430f6xx-pinout-008.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：低功耗/唤醒（MSP430F6xx）（MSP430F67791 · R01-008） |
| [r01-msp430f6xx-pinout-009.md](./r01-msp430f6xx-pinout-009.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：DMA / 低功耗（MSP430F6736 · R01-009） |
| [r01-msp430f6xx-pinout-010.md](./r01-msp430f6xx-pinout-010.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：串口/总线默认引脚（MSP430F6xx）（MSP430F6779 · R01-010） |
| [r01-msp430f6xx-pinout-011.md](./r01-msp430f6xx-pinout-011.md) | 引脚映射 | MSP430F6xx | MSP430F6xx 引脚映射速查表：LCD 控制器（MSP430F6638 · R01-011） |
| [r01-msp430f6xx-porting-001.md](./r01-msp430f6xx-porting-001.md) | 移植/验证 | MSP430F6xx | MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP430F6736 · R01-001） |
| [r01-msp430f6xx-porting-002.md](./r01-msp430f6xx-porting-002.md) | 移植/验证 | MSP430F6xx | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP430F6779 · R01-002） |
| [r01-msp430f6xx-porting-003.md](./r01-msp430f6xx-porting-003.md) | 移植/验证 | MSP430F6xx | MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP430F6638 · R01-003） |
| [r01-msp430f6xx-porting-004.md](./r01-msp430f6xx-porting-004.md) | 移植/验证 | MSP430F6xx | MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器（MSP430F67791 · R01-004） |
| [r01-msp430f6xx-porting-005.md](./r01-msp430f6xx-porting-005.md) | 移植/验证 | MSP430F6xx | MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：ADC/PWM 模拟外设（MSP430F6736 · R01-005） |
| [r01-msp430f6xx-toolchain-001.md](./r01-msp430f6xx-toolchain-001.md) | 工具链命令 | MSP430F6xx | MSP430F6xx 工具链命令速查表：TCL 自动化（mspdebug）（MSP430F6736 · R01-001） |
| [r01-msp430f6xx-toolchain-002.md](./r01-msp430f6xx-toolchain-002.md) | 工具链命令 | MSP430F6xx | MSP430F6xx 工具链命令速查表：读取器件信息（MSP430F6779 · R01-002） |
| [r01-msp430f6xx-toolchain-003.md](./r01-msp430f6xx-toolchain-003.md) | 工具链命令 | MSP430F6xx | MSP430F6xx 工具链命令速查表：BSL 恢复（MSP430F6638 · R01-003） |
| [r01-msp430f6xx-toolchain-004.md](./r01-msp430f6xx-toolchain-004.md) | 工具链命令 | MSP430F6xx | MSP430F6xx 工具链命令速查表：功耗测量（EnergyTrace）（MSP430F67791 · R01-004） |
| [r01-msp430f6xx-toolchain-005.md](./r01-msp430f6xx-toolchain-005.md) | 工具链命令 | MSP430F6xx | MSP430F6xx 工具链命令速查表：功耗测量（EnergyTrace）（MSP430F6736 · R01-005） |
| [r01-msp430f6xx-toolchain-006.md](./r01-msp430f6xx-toolchain-006.md) | 工具链命令 | MSP430F6xx | MSP430F6xx 工具链命令速查表：反汇编（MSP430F6779 · R01-006） |
| [r01-msp430f6xx-toolchain-007.md](./r01-msp430f6xx-toolchain-007.md) | 工具链命令 | MSP430F6xx | MSP430F6xx 工具链命令速查表：编译错误定位（MSP430F6638 · R01-007） |
| [r01-msp430f6xx-toolchain-008.md](./r01-msp430f6xx-toolchain-008.md) | 工具链命令 | MSP430F6xx | MSP430F6xx 工具链命令速查表：查看大小（MSP430F67791 · R01-008） |
| [r01-msp430f6xx-wiring-001.md](./r01-msp430f6xx-wiring-001.md) | 模块接线 | MSP430F6xx | MSP430F6xx 模块接线速查表：INA219 / ADS1115（MSP430F6736 · R01-001） |
| [r01-msp430f6xx-wiring-002.md](./r01-msp430f6xx-wiring-002.md) | 模块接线 | MSP430F6xx | MSP430F6xx 模块接线速查表：DHT22/DHT11（MSP430F6779 · R01-002） |
| [r01-msp430f6xx-wiring-003.md](./r01-msp430f6xx-wiring-003.md) | 模块接线 | MSP430F6xx | MSP430F6xx 模块接线速查表：HX711 称重（MSP430F6638 · R01-003） |
| [r01-msp430f6xx-wiring-004.md](./r01-msp430f6xx-wiring-004.md) | 模块接线 | MSP430F6xx | MSP430F6xx 模块接线速查表：ST7789/ILI9341 SPI TFT（MSP430F67791 · R01-004） |
| [r01-msp430f6xx-wiring-005.md](./r01-msp430f6xx-wiring-005.md) | 模块接线 | MSP430F6xx | MSP430F6xx 模块接线速查表：INA219 / ADS1115（MSP430F6736 · R01-005） |
| [r01-msp430f6xx-wiring-006.md](./r01-msp430f6xx-wiring-006.md) | 模块接线 | MSP430F6xx | MSP430F6xx 模块接线速查表：INA219 / ADS1115（MSP430F6779 · R01-006） |
| [r01-msp430f6xx-wiring-007.md](./r01-msp430f6xx-wiring-007.md) | 模块接线 | MSP430F6xx | MSP430F6xx 模块接线速查表：DS18B20（MSP430F6638 · R01-007） |
| [r01-msp430fr59-api-001.md](./r01-msp430fr59-api-001.md) | API 对照 | MSP430FR59xx | MSP430FR59xx API 对照速查表：USB（F5529/F6xx）（MSP430FR5969 · R01-001） |
| [r01-msp430fr59-api-002.md](./r01-msp430fr59-api-002.md) | API 对照 | MSP430FR59xx | MSP430FR59xx API 对照速查表：RTC 日历（F5xx）（MSP430FR5994 · R01-002） |
| [r01-msp430fr59-api-003.md](./r01-msp430fr59-api-003.md) | API 对照 | MSP430FR59xx | MSP430FR59xx API 对照速查表：I2C 读写（MSP-EXP430FR5969 LaunchPad · R01-003） |
| [r01-msp430fr59-error-001.md](./r01-msp430fr59-error-001.md) | 错误码 | MSP430FR59xx | MSP430FR59xx 错误码速查表：I2C 通信失败/NACK（MSP430FR5969 · R01-001） |
| [r01-msp430fr59-error-002.md](./r01-msp430fr59-error-002.md) | 错误码 | MSP430FR59xx | MSP430FR59xx 错误码速查表：region 'rom' overflowed / section …（MSP430FR5994 · R01-002） |
| [r01-msp430fr59-error-003.md](./r01-msp430fr59-error-003.md) | 错误码 | MSP430FR59xx | MSP430FR59xx 错误码速查表：Device locked / Security fuse / BS…（MSP-EXP430FR5969 LaunchPad · R01-003） |
| [r01-msp430fr59-periph-001.md](./r01-msp430fr59-periph-001.md) | 外设/寄存器 | MSP430FR59xx | MSP430FR59xx 外设/寄存器速查表：WDT / 复位（MSP430FR5969 · R01-001） |
| [r01-msp430fr59-periph-002.md](./r01-msp430fr59-periph-002.md) | 外设/寄存器 | MSP430FR59xx | MSP430FR59xx 外设/寄存器速查表：SYS / 复位 / 中断（MSP430FR5994 · R01-002） |
| [r01-msp430fr59-periph-003.md](./r01-msp430fr59-periph-003.md) | 外设/寄存器 | MSP430FR59xx | MSP430FR59xx 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP430FR5969 LaunchPad · R01-003） |
| [r01-msp430fr59-periph-004.md](./r01-msp430fr59-periph-004.md) | 外设/寄存器 | MSP430FR59xx | MSP430FR59xx 外设/寄存器速查表：SD24（F6xx）（MSP430FR5949 · R01-004） |
| [r01-msp430fr59-periph-005.md](./r01-msp430fr59-periph-005.md) | 外设/寄存器 | MSP430FR59xx | MSP430FR59xx 外设/寄存器速查表：GPIO（MSP430FR5969 · R01-005） |
| [r01-msp430fr59-pinout-001.md](./r01-msp430fr59-pinout-001.md) | 引脚映射 | MSP430FR59xx | MSP430FR59xx 引脚映射速查表：RST/NMI / TEST（MSP430FR5969 · R01-001） |
| [r01-msp430fr59-pinout-002.md](./r01-msp430fr59-pinout-002.md) | 引脚映射 | MSP430FR59xx | MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）（MSP430FR5994 · R01-002） |
| [r01-msp430fr59-pinout-003.md](./r01-msp430fr59-pinout-003.md) | 引脚映射 | MSP430FR59xx | MSP430FR59xx 引脚映射速查表：引脚分配与 strapping 检查（MSP430FR59xx）（MSP-EXP430FR5969 LaunchPad · R01-003） |
| [r01-msp430fr59-pinout-004.md](./r01-msp430fr59-pinout-004.md) | 引脚映射 | MSP430FR59xx | MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）（MSP430FR5949 · R01-004） |
| [r01-msp430fr59-pinout-005.md](./r01-msp430fr59-pinout-005.md) | 引脚映射 | MSP430FR59xx | MSP430FR59xx 引脚映射速查表：DMA / 低功耗（MSP430FR5969 · R01-005） |
| [r01-msp430fr59-porting-001.md](./r01-msp430fr59-porting-001.md) | 移植/验证 | MSP430FR59xx | MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP430FR5969 · R01-001） |
| [r01-msp430fr59-porting-002.md](./r01-msp430fr59-porting-002.md) | 移植/验证 | MSP430FR59xx | MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP430FR5994 · R01-002） |
| [r01-msp430fr59-porting-003.md](./r01-msp430fr59-porting-003.md) | 移植/验证 | MSP430FR59xx | MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP-EXP430FR5969 LaunchPad · R01-003） |
| [r01-msp430fr59-toolchain-001.md](./r01-msp430fr59-toolchain-001.md) | 工具链命令 | MSP430FR59xx | MSP430FR59xx 工具链命令速查表：GCC 编译（MSP430FR5969 · R01-001） |
| [r01-msp430fr59-toolchain-002.md](./r01-msp430fr59-toolchain-002.md) | 工具链命令 | MSP430FR59xx | MSP430FR59xx 工具链命令速查表：BSL 恢复（MSP430FR5994 · R01-002） |
| [r01-msp430fr59-toolchain-003.md](./r01-msp430fr59-toolchain-003.md) | 工具链命令 | MSP430FR59xx | MSP430FR59xx 工具链命令速查表：mspdebug 读取/擦除（MSP-EXP430FR5969 LaunchPad · R01-003） |
| [r01-msp430fr59-wiring-001.md](./r01-msp430fr59-wiring-001.md) | 模块接线 | MSP430FR59xx | MSP430FR59xx 模块接线速查表：MPU6050（MSP430FR5969 · R01-001） |
| [r01-msp430fr59-wiring-002.md](./r01-msp430fr59-wiring-002.md) | 模块接线 | MSP430FR59xx | MSP430FR59xx 模块接线速查表：SG90/MG996R 舵机（MSP430FR5994 · R01-002） |
| [r01-msp430fr59-wiring-003.md](./r01-msp430fr59-wiring-003.md) | 模块接线 | MSP430FR59xx | MSP430FR59xx 模块接线速查表：I2C OLED SSD1306（MSP-EXP430FR5969 LaunchPad · R01-003） |
| [r01-msp430g2-api-001.md](./r01-msp430g2-api-001.md) | API 对照 | MSP430G2 LaunchPad | MSP430G2 LaunchPad API 对照速查表：USB（F5529/F6xx）（MSP-EXP430G2ET (MSP430G2553) · R01-001） |
| [r01-msp430g2-api-002.md](./r01-msp430g2-api-002.md) | API 对照 | MSP430G2 LaunchPad | MSP430G2 LaunchPad API 对照速查表：RTC/时钟配置（G2）（MSP430G2452 · R01-002） |
| [r01-msp430g2-api-003.md](./r01-msp430g2-api-003.md) | API 对照 | MSP430G2 LaunchPad | MSP430G2 LaunchPad API 对照速查表：I2C 读写（MSP430G2231 · R01-003） |
| [r01-msp430g2-api-004.md](./r01-msp430g2-api-004.md) | API 对照 | MSP430G2 LaunchPad | MSP430G2 LaunchPad API 对照速查表：定时器中断/延时（MSP430G2553IN20 · R01-004） |
| [r01-msp430g2-api-005.md](./r01-msp430g2-api-005.md) | API 对照 | MSP430G2 LaunchPad | MSP430G2 LaunchPad API 对照速查表：USB（F5529/F6xx）（MSP-EXP430G2ET (MSP430G2553) · R01-005） |
| [r01-msp430g2-api-006.md](./r01-msp430g2-api-006.md) | API 对照 | MSP430G2 LaunchPad | MSP430G2 LaunchPad API 对照速查表：DMA 传输（MSP430G2452 · R01-006） |
| [r01-msp430g2-error-001.md](./r01-msp430g2-error-001.md) | 错误码 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 错误码速查表：mspdebug: could not open device / …（MSP-EXP430G2ET (MSP430G2553) · R01-001） |
| [r01-msp430g2-error-002.md](./r01-msp430g2-error-002.md) | 错误码 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 错误码速查表：FR59 LaunchPad 下载后运行异常（MSP430G2452 · R01-002） |
| [r01-msp430g2-error-003.md](./r01-msp430g2-error-003.md) | 错误码 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 错误码速查表：UART 乱码/收不到数据（MSP430G2231 · R01-003） |
| [r01-msp430g2-error-004.md](./r01-msp430g2-error-004.md) | 错误码 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 错误码速查表：G2 上电程序不执行/端口初始化无效（MSP430G2553IN20 · R01-004） |
| [r01-msp430g2-error-005.md](./r01-msp430g2-error-005.md) | 错误码 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 错误码速查表：SPI 通信错位/读回 0xFF（MSP-EXP430G2ET (MSP430G2553) · R01-005） |
| [r01-msp430g2-error-006.md](./r01-msp430g2-error-006.md) | 错误码 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 错误码速查表：I2C 通信失败/NACK（MSP430G2452 · R01-006） |
| [r01-msp430g2-error-007.md](./r01-msp430g2-error-007.md) | 错误码 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 错误码速查表：CCS 调试器连接失败/固件更新（MSP430G2231 · R01-007） |
| [r01-msp430g2-periph-001.md](./r01-msp430g2-periph-001.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP430G2ET (MSP430G2553) · R01-001） |
| [r01-msp430g2-periph-002.md](./r01-msp430g2-periph-002.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：比较器 / 运放 / SD24（MSP430G2452 · R01-002） |
| [r01-msp430g2-periph-003.md](./r01-msp430g2-periph-003.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：USB（F5529/F6xx 按型号）（MSP430G2231 · R01-003） |
| [r01-msp430g2-periph-004.md](./r01-msp430g2-periph-004.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：USCI / eUSCI I2C（MSP430G2553IN20 · R01-004） |
| [r01-msp430g2-periph-005.md](./r01-msp430g2-periph-005.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式（MSP-EXP430G2ET (MSP430G2553) · R01-005） |
| [r01-msp430g2-periph-006.md](./r01-msp430g2-periph-006.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（MSP430G2452 · R01-006） |
| [r01-msp430g2-periph-007.md](./r01-msp430g2-periph-007.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：ADC10（G2）（MSP430G2231 · R01-007） |
| [r01-msp430g2-periph-008.md](./r01-msp430g2-periph-008.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：FRAM（FR59xx）（MSP430G2553IN20 · R01-008） |
| [r01-msp430g2-periph-009.md](./r01-msp430g2-periph-009.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式（MSP-EXP430G2ET (MSP430G2553) · R01-009） |
| [r01-msp430g2-periph-010.md](./r01-msp430g2-periph-010.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：FRAM（FR59xx）（MSP430G2452 · R01-010） |
| [r01-msp430g2-periph-011.md](./r01-msp430g2-periph-011.md) | 外设/寄存器 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 外设/寄存器速查表：GPIO 中断（MSP430G2231 · R01-011） |
| [r01-msp430g2-pinout-001.md](./r01-msp430g2-pinout-001.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：ADC/模拟输入（MSP430G2 LaunchPad）（MSP-EXP430G2ET (MSP430G2553) · R01-001） |
| [r01-msp430g2-pinout-002.md](./r01-msp430g2-pinout-002.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：P1.4（MSP430G2452 · R01-002） |
| [r01-msp430g2-pinout-003.md](./r01-msp430g2-pinout-003.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：电源与去耦（MSP430G2 LaunchPad）（MSP430G2231 · R01-003） |
| [r01-msp430g2-pinout-004.md](./r01-msp430g2-pinout-004.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：USCI_A0 / B0（MSP430G2553IN20 · R01-004） |
| [r01-msp430g2-pinout-005.md](./r01-msp430g2-pinout-005.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：电气与驱动能力（MSP430G2 LaunchPad）（MSP-EXP430G2ET (MSP430G2553) · R01-005） |
| [r01-msp430g2-pinout-006.md](./r01-msp430g2-pinout-006.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：ADC/模拟输入（MSP430G2 LaunchPad）（MSP430G2452 · R01-006） |
| [r01-msp430g2-pinout-007.md](./r01-msp430g2-pinout-007.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：PWM/定时器资源（MSP430G2 LaunchPad）（MSP430G2231 · R01-007） |
| [r01-msp430g2-pinout-008.md](./r01-msp430g2-pinout-008.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：Flash/PSRAM/存储占用（MSP430G2 LaunchPad）（MSP430G2553IN20 · R01-008） |
| [r01-msp430g2-pinout-009.md](./r01-msp430g2-pinout-009.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：电源与去耦（MSP430G2 LaunchPad）（MSP-EXP430G2ET (MSP430G2553) · R01-009） |
| [r01-msp430g2-pinout-010.md](./r01-msp430g2-pinout-010.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：RST/NMI（MSP430G2452 · R01-010） |
| [r01-msp430g2-pinout-011.md](./r01-msp430g2-pinout-011.md) | 引脚映射 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 引脚映射速查表：P1.5（MSP430G2231 · R01-011） |
| [r01-msp430g2-porting-001.md](./r01-msp430g2-porting-001.md) | 移植/验证 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP-EXP430G2ET (MSP430G2553) · R01-001） |
| [r01-msp430g2-porting-002.md](./r01-msp430g2-porting-002.md) | 移植/验证 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP430G2452 · R01-002） |
| [r01-msp430g2-porting-003.md](./r01-msp430g2-porting-003.md) | 移植/验证 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：UART/I2C/SPI 外设（MSP430G2231 · R01-003） |
| [r01-msp430g2-porting-004.md](./r01-msp430g2-porting-004.md) | 移植/验证 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器（MSP430G2553IN20 · R01-004） |
| [r01-msp430g2-porting-005.md](./r01-msp430g2-porting-005.md) | 移植/验证 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：ADC/PWM 模拟外设（MSP-EXP430G2ET (MSP430G2553) · R01-005） |
| [r01-msp430g2-toolchain-001.md](./r01-msp430g2-toolchain-001.md) | 工具链命令 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 工具链命令速查表：反汇编（MSP-EXP430G2ET (MSP430G2553) · R01-001） |
| [r01-msp430g2-toolchain-002.md](./r01-msp430g2-toolchain-002.md) | 工具链命令 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 工具链命令速查表：GCC 编译（MSP430G2452 · R01-002） |
| [r01-msp430g2-toolchain-003.md](./r01-msp430g2-toolchain-003.md) | 工具链命令 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 工具链命令速查表：功耗测量（EnergyTrace）（MSP430G2231 · R01-003） |
| [r01-msp430g2-toolchain-004.md](./r01-msp430g2-toolchain-004.md) | 工具链命令 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 工具链命令速查表：读取器件信息（MSP430G2553IN20 · R01-004） |
| [r01-msp430g2-toolchain-005.md](./r01-msp430g2-toolchain-005.md) | 工具链命令 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 工具链命令速查表：反汇编（MSP-EXP430G2ET (MSP430G2553) · R01-005） |
| [r01-msp430g2-toolchain-006.md](./r01-msp430g2-toolchain-006.md) | 工具链命令 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 工具链命令速查表：mspdebug 运行/复位（MSP430G2452 · R01-006） |
| [r01-msp430g2-toolchain-007.md](./r01-msp430g2-toolchain-007.md) | 工具链命令 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 工具链命令速查表：UniFlash 烧录（MSP430G2231 · R01-007） |
| [r01-msp430g2-toolchain-008.md](./r01-msp430g2-toolchain-008.md) | 工具链命令 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 工具链命令速查表：查看复位/中断（MSP430G2553IN20 · R01-008） |
| [r01-msp430g2-wiring-001.md](./r01-msp430g2-wiring-001.md) | 模块接线 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 模块接线速查表：NRF24L01+（MSP-EXP430G2ET (MSP430G2553) · R01-001） |
| [r01-msp430g2-wiring-002.md](./r01-msp430g2-wiring-002.md) | 模块接线 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 模块接线速查表：继电器模块（MSP430G2452 · R01-002） |
| [r01-msp430g2-wiring-003.md](./r01-msp430g2-wiring-003.md) | 模块接线 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 模块接线速查表：旋转编码器/按键（MSP430G2231 · R01-003） |
| [r01-msp430g2-wiring-004.md](./r01-msp430g2-wiring-004.md) | 模块接线 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 模块接线速查表：DHT22/DHT11（MSP430G2553IN20 · R01-004） |
| [r01-msp430g2-wiring-005.md](./r01-msp430g2-wiring-005.md) | 模块接线 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 模块接线速查表：DS18B20（MSP-EXP430G2ET (MSP430G2553) · R01-005） |
| [r01-msp430g2-wiring-006.md](./r01-msp430g2-wiring-006.md) | 模块接线 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 模块接线速查表：DS18B20（MSP430G2452 · R01-006） |
| [r01-msp430g2-wiring-007.md](./r01-msp430g2-wiring-007.md) | 模块接线 | MSP430G2 LaunchPad | MSP430G2 LaunchPad 模块接线速查表：FRAM 日志/能量采集（MSP430G2231 · R01-007） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 250 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 6 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| msp430g2 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430f5529 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 5、API 对照 6、移植/验证 5 |
| msp430f5525 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 5、错误码 5、API 对照 5、移植/验证 4 |
| msp430f6xx | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430fr59 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 3、错误码 3、API 对照 3、移植/验证 3 |
| msp430-tools | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 3、API 对照 4、移植/验证 3 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-msp430-tools-pinout-001.md](./r02-msp430-tools-pinout-001.md) | 引脚映射 | msp430-tools | GPIO 输入输出与上下拉 | MSP430 工具与低功耗 引脚映射速查表：GPIO 输入输出与上下拉（MSP430 GCC 14.2 + mspdebug · R02-001） |
| [r02-msp430-tools-pinout-002.md](./r02-msp430-tools-pinout-002.md) | 引脚映射 | msp430-tools | 中断引脚与边沿触发映射 | MSP430 工具与低功耗 引脚映射速查表：中断引脚与边沿触发映射（TI CCS 20.x + MSP430Ware · R02-002） |
| [r02-msp430-tools-pinout-003.md](./r02-msp430-tools-pinout-003.md) | 引脚映射 | msp430-tools | 定时器通道与 PWM 输出引脚 | MSP430 工具与低功耗 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-FET / eZ-FET · R02-003） |
| [r02-msp430-tools-pinout-004.md](./r02-msp430-tools-pinout-004.md) | 引脚映射 | msp430-tools | PxSEL 复用与 SBW 调试引脚 | MSP430 工具与低功耗 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R02-004） |
| [r02-msp430-tools-pinout-005.md](./r02-msp430-tools-pinout-005.md) | 引脚映射 | msp430-tools | 低功耗唤醒引脚 | MSP430 工具与低功耗 引脚映射速查表：低功耗唤醒引脚（EnergyTrace 功耗测量 · R02-005） |
| [r02-msp430-tools-pinout-006.md](./r02-msp430-tools-pinout-006.md) | 引脚映射 | msp430-tools | 启动/Strapping 与复位引脚 | MSP430 工具与低功耗 引脚映射速查表：启动/Strapping 与复位引脚（MSP430 GCC 14.2 + mspdebug · R02-006） |
| [r02-msp430-tools-periph-001.md](./r02-msp430-tools-periph-001.md) | 外设/寄存器 | msp430-tools | Timer_A/B CCR 与 OUTMOD 配置 | MSP430 工具与低功耗 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP430 GCC 14.2 + mspdebug · R02-001） |
| [r02-msp430-tools-periph-002.md](./r02-msp430-tools-periph-002.md) | 外设/寄存器 | msp430-tools | Timer_B 影子寄存器与故障保护 | MSP430 工具与低功耗 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（TI CCS 20.x + MSP430Ware · R02-002） |
| [r02-msp430-tools-periph-003.md](./r02-msp430-tools-periph-003.md) | 外设/寄存器 | msp430-tools | 低功耗模式与唤醒寄存器 | MSP430 工具与低功耗 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-FET / eZ-FET · R02-003） |
| [r02-msp430-tools-periph-004.md](./r02-msp430-tools-periph-004.md) | 外设/寄存器 | msp430-tools | WDTCTL 看门狗寄存器 | MSP430 工具与低功耗 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R02-004） |
| [r02-msp430-tools-periph-005.md](./r02-msp430-tools-periph-005.md) | 外设/寄存器 | msp430-tools | 外设时钟使能与复位 | MSP430 工具与低功耗 外设/寄存器速查表：外设时钟使能与复位（EnergyTrace 功耗测量 · R02-005） |
| [r02-msp430-tools-periph-006.md](./r02-msp430-tools-periph-006.md) | 外设/寄存器 | msp430-tools | PxSEL/PxSEL0/PxSEL1 复用寄存器 | MSP430 工具与低功耗 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP430 GCC 14.2 + mspdebug · R02-006） |
| [r02-msp430-tools-wiring-001.md](./r02-msp430-tools-wiring-001.md) | 模块接线 | msp430-tools | 光敏/LDR 与 ADC 分压 | MSP430 工具与低功耗 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430 GCC 14.2 + mspdebug · R02-001） |
| [r02-msp430-tools-wiring-002.md](./r02-msp430-tools-wiring-002.md) | 模块接线 | msp430-tools | 1-Wire DS18B20 温度传感器 | MSP430 工具与低功耗 模块接线速查表：1-Wire DS18B20 温度传感器（TI CCS 20.x + MSP430Ware · R02-002） |
| [r02-msp430-tools-wiring-003.md](./r02-msp430-tools-wiring-003.md) | 模块接线 | msp430-tools | 电机驱动 A4988/TB6612 | MSP430 工具与低功耗 模块接线速查表：电机驱动 A4988/TB6612（MSP-FET / eZ-FET · R02-003） |
| [r02-msp430-tools-toolchain-001.md](./r02-msp430-tools-toolchain-001.md) | 工具链命令 | msp430-tools | CMake/Kconfig 配置 | MSP430 工具与低功耗 工具链命令速查表：CMake/Kconfig 配置（MSP430 GCC 14.2 + mspdebug · R02-001） |
| [r02-msp430-tools-toolchain-002.md](./r02-msp430-tools-toolchain-002.md) | 工具链命令 | msp430-tools | OpenOCD/GDB 脚本 | MSP430 工具与低功耗 工具链命令速查表：OpenOCD/GDB 脚本（TI CCS 20.x + MSP430Ware · R02-002） |
| [r02-msp430-tools-toolchain-003.md](./r02-msp430-tools-toolchain-003.md) | 工具链命令 | msp430-tools | USB/串口设备权限排查 | MSP430 工具与低功耗 工具链命令速查表：USB/串口设备权限排查（MSP-FET / eZ-FET · R02-003） |
| [r02-msp430-tools-toolchain-004.md](./r02-msp430-tools-toolchain-004.md) | 工具链命令 | msp430-tools | 批量编译与复现构建 | MSP430 工具与低功耗 工具链命令速查表：批量编译与复现构建（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R02-004） |
| [r02-msp430-tools-toolchain-005.md](./r02-msp430-tools-toolchain-005.md) | 工具链命令 | msp430-tools | 迁移后的工具链切换 | MSP430 工具与低功耗 工具链命令速查表：迁移后的工具链切换（EnergyTrace 功耗测量 · R02-005） |
| [r02-msp430-tools-error-001.md](./r02-msp430-tools-error-001.md) | 错误码 | msp430-tools | 复位/跑飞与栈溢出 | MSP430 工具与低功耗 错误码速查表：复位/跑飞与栈溢出（MSP430 GCC 14.2 + mspdebug · R02-001） |
| [r02-msp430-tools-error-002.md](./r02-msp430-tools-error-002.md) | 错误码 | msp430-tools | GPIO 输出无效/引脚占用 | MSP430 工具与低功耗 错误码速查表：GPIO 输出无效/引脚占用（TI CCS 20.x + MSP430Ware · R02-002） |
| [r02-msp430-tools-error-003.md](./r02-msp430-tools-error-003.md) | 错误码 | msp430-tools | 中断不进与中断风暴 | MSP430 工具与低功耗 错误码速查表：中断不进与中断风暴（MSP-FET / eZ-FET · R02-003） |
| [r02-msp430-tools-api-001.md](./r02-msp430-tools-api-001.md) | API 对照 | msp430-tools | 低功耗进入与唤醒 API | MSP430 工具与低功耗 API 对照速查表：低功耗进入与唤醒 API（MSP430 GCC 14.2 + mspdebug · R02-001） |
| [r02-msp430-tools-api-002.md](./r02-msp430-tools-api-002.md) | API 对照 | msp430-tools | 看门狗 API | MSP430 工具与低功耗 API 对照速查表：看门狗 API（TI CCS 20.x + MSP430Ware · R02-002） |
| [r02-msp430-tools-api-003.md](./r02-msp430-tools-api-003.md) | API 对照 | msp430-tools | RTC/低功耗定时 API | MSP430 工具与低功耗 API 对照速查表：RTC/低功耗定时 API（MSP-FET / eZ-FET · R02-003） |
| [r02-msp430-tools-api-004.md](./r02-msp430-tools-api-004.md) | API 对照 | msp430-tools | 外设时钟配置 API | MSP430 工具与低功耗 API 对照速查表：外设时钟配置 API（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R02-004） |
| [r02-msp430-tools-porting-001.md](./r02-msp430-tools-porting-001.md) | 移植/验证 | msp430-tools | 引脚复用与启动约束迁移 | MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——引脚复用与启动约束迁移（STM32L4/L4+ → MSP430 工具与低功耗 · R02-001） |
| [r02-msp430-tools-porting-002.md](./r02-msp430-tools-porting-002.md) | 移植/验证 | msp430-tools | RTOS/SDK 适配迁移 | MSP430 工具与低功耗 移植/验证速查表：从 ATmega328P 迁到 MSP430 工具与低功耗——RTOS/SDK 适配迁移（ATmega328P → MSP430 工具与低功耗 · R02-002） |
| [r02-msp430-tools-porting-003.md](./r02-msp430-tools-porting-003.md) | 移植/验证 | msp430-tools | 调试引脚与烧录接口迁移 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——调试引脚与烧录接口迁移（MSP430F5525 → MSP430 工具与低功耗 · R02-003） |
| [r02-msp430f5525-pinout-001.md](./r02-msp430f5525-pinout-001.md) | 引脚映射 | msp430f5525 | GPIO 输入输出与上下拉 | MSP430F5525 引脚映射速查表：GPIO 输入输出与上下拉（MSP430F5525（LQFP-64） · R02-001） |
| [r02-msp430f5525-pinout-002.md](./r02-msp430f5525-pinout-002.md) | 引脚映射 | msp430f5525 | 中断引脚与边沿触发映射 | MSP430F5525 引脚映射速查表：中断引脚与边沿触发映射（MSP430F552x 系列 · R02-002） |
| [r02-msp430f5525-pinout-003.md](./r02-msp430f5525-pinout-003.md) | 引脚映射 | msp430f5525 | 定时器通道与 PWM 输出引脚 | MSP430F5525 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP430F5524 · R02-003） |
| [r02-msp430f5525-pinout-004.md](./r02-msp430f5525-pinout-004.md) | 引脚映射 | msp430f5525 | PxSEL 复用与 SBW 调试引脚 | MSP430F5525 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430F5528 · R02-004） |
| [r02-msp430f5525-pinout-005.md](./r02-msp430f5525-pinout-005.md) | 引脚映射 | msp430f5525 | 低功耗唤醒引脚 | MSP430F5525 引脚映射速查表：低功耗唤醒引脚（MSP430F5525 最小系统板 · R02-005） |
| [r02-msp430f5525-pinout-006.md](./r02-msp430f5525-pinout-006.md) | 引脚映射 | msp430f5525 | 启动/Strapping 与复位引脚 | MSP430F5525 引脚映射速查表：启动/Strapping 与复位引脚（MSP430F5525（LQFP-64） · R02-006） |
| [r02-msp430f5525-pinout-007.md](./r02-msp430f5525-pinout-007.md) | 引脚映射 | msp430f5525 | ADC/模拟输入与参考电压 | MSP430F5525 引脚映射速查表：ADC/模拟输入与参考电压（MSP430F552x 系列 · R02-007） |
| [r02-msp430f5525-pinout-008.md](./r02-msp430f5525-pinout-008.md) | 引脚映射 | msp430f5525 | I2C/SPI/UART 复用引脚 | MSP430F5525 引脚映射速查表：I2C/SPI/UART 复用引脚（MSP430F5524 · R02-008） |
| [r02-msp430f5525-periph-001.md](./r02-msp430f5525-periph-001.md) | 外设/寄存器 | msp430f5525 | Timer_A/B CCR 与 OUTMOD 配置 | MSP430F5525 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP430F5525（LQFP-64） · R02-001） |
| [r02-msp430f5525-periph-002.md](./r02-msp430f5525-periph-002.md) | 外设/寄存器 | msp430f5525 | Timer_B 影子寄存器与故障保护 | MSP430F5525 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430F552x 系列 · R02-002） |
| [r02-msp430f5525-periph-003.md](./r02-msp430f5525-periph-003.md) | 外设/寄存器 | msp430f5525 | 低功耗模式与唤醒寄存器 | MSP430F5525 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430F5524 · R02-003） |
| [r02-msp430f5525-periph-004.md](./r02-msp430f5525-periph-004.md) | 外设/寄存器 | msp430f5525 | WDTCTL 看门狗寄存器 | MSP430F5525 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430F5528 · R02-004） |
| [r02-msp430f5525-periph-005.md](./r02-msp430f5525-periph-005.md) | 外设/寄存器 | msp430f5525 | 外设时钟使能与复位 | MSP430F5525 外设/寄存器速查表：外设时钟使能与复位（MSP430F5525 最小系统板 · R02-005） |
| [r02-msp430f5525-periph-006.md](./r02-msp430f5525-periph-006.md) | 外设/寄存器 | msp430f5525 | PxSEL/PxSEL0/PxSEL1 复用寄存器 | MSP430F5525 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP430F5525（LQFP-64） · R02-006） |
| [r02-msp430f5525-periph-007.md](./r02-msp430f5525-periph-007.md) | 外设/寄存器 | msp430f5525 | Timer_A/B 捕获与编码器模式 | MSP430F5525 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430F552x 系列 · R02-007） |
| [r02-msp430f5525-periph-008.md](./r02-msp430f5525-periph-008.md) | 外设/寄存器 | msp430f5525 | ADC/比较器触发与采样寄存器 | MSP430F5525 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP430F5524 · R02-008） |
| [r02-msp430f5525-wiring-001.md](./r02-msp430f5525-wiring-001.md) | 模块接线 | msp430f5525 | 光敏/LDR 与 ADC 分压 | MSP430F5525 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430F5525（LQFP-64） · R02-001） |
| [r02-msp430f5525-wiring-002.md](./r02-msp430f5525-wiring-002.md) | 模块接线 | msp430f5525 | 1-Wire DS18B20 温度传感器 | MSP430F5525 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430F552x 系列 · R02-002） |
| [r02-msp430f5525-wiring-003.md](./r02-msp430f5525-wiring-003.md) | 模块接线 | msp430f5525 | 电机驱动 A4988/TB6612 | MSP430F5525 模块接线速查表：电机驱动 A4988/TB6612（MSP430F5524 · R02-003） |
| [r02-msp430f5525-wiring-004.md](./r02-msp430f5525-wiring-004.md) | 模块接线 | msp430f5525 | 旋转编码器 + 定时器正交解码 | MSP430F5525 模块接线速查表：旋转编码器 + 定时器正交解码（MSP430F5528 · R02-004） |
| [r02-msp430f5525-wiring-005.md](./r02-msp430f5525-wiring-005.md) | 模块接线 | msp430f5525 | 中断按键与低功耗唤醒 | MSP430F5525 模块接线速查表：中断按键与低功耗唤醒（MSP430F5525 最小系统板 · R02-005） |
| [r02-msp430f5525-toolchain-001.md](./r02-msp430f5525-toolchain-001.md) | 工具链命令 | msp430f5525 | CMake/Kconfig 配置 | MSP430F5525 工具链命令速查表：CMake/Kconfig 配置（MSP430F5525（LQFP-64） · R02-001） |
| [r02-msp430f5525-toolchain-002.md](./r02-msp430f5525-toolchain-002.md) | 工具链命令 | msp430f5525 | OpenOCD/GDB 脚本 | MSP430F5525 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F552x 系列 · R02-002） |
| [r02-msp430f5525-toolchain-003.md](./r02-msp430f5525-toolchain-003.md) | 工具链命令 | msp430f5525 | USB/串口设备权限排查 | MSP430F5525 工具链命令速查表：USB/串口设备权限排查（MSP430F5524 · R02-003） |
| [r02-msp430f5525-toolchain-004.md](./r02-msp430f5525-toolchain-004.md) | 工具链命令 | msp430f5525 | 批量编译与复现构建 | MSP430F5525 工具链命令速查表：批量编译与复现构建（MSP430F5528 · R02-004） |
| [r02-msp430f5525-toolchain-005.md](./r02-msp430f5525-toolchain-005.md) | 工具链命令 | msp430f5525 | 迁移后的工具链切换 | MSP430F5525 工具链命令速查表：迁移后的工具链切换（MSP430F5525 最小系统板 · R02-005） |
| [r02-msp430f5525-error-001.md](./r02-msp430f5525-error-001.md) | 错误码 | msp430f5525 | 复位/跑飞与栈溢出 | MSP430F5525 错误码速查表：复位/跑飞与栈溢出（MSP430F5525（LQFP-64） · R02-001） |
| [r02-msp430f5525-error-002.md](./r02-msp430f5525-error-002.md) | 错误码 | msp430f5525 | GPIO 输出无效/引脚占用 | MSP430F5525 错误码速查表：GPIO 输出无效/引脚占用（MSP430F552x 系列 · R02-002） |
| [r02-msp430f5525-error-003.md](./r02-msp430f5525-error-003.md) | 错误码 | msp430f5525 | 中断不进与中断风暴 | MSP430F5525 错误码速查表：中断不进与中断风暴（MSP430F5524 · R02-003） |
| [r02-msp430f5525-error-004.md](./r02-msp430f5525-error-004.md) | 错误码 | msp430f5525 | 定时器/PWM 无输出 | MSP430F5525 错误码速查表：定时器/PWM 无输出（MSP430F5528 · R02-004） |
| [r02-msp430f5525-error-005.md](./r02-msp430f5525-error-005.md) | 错误码 | msp430f5525 | 时钟/波特率偏差 | MSP430F5525 错误码速查表：时钟/波特率偏差（MSP430F5525 最小系统板 · R02-005） |
| [r02-msp430f5525-api-001.md](./r02-msp430f5525-api-001.md) | API 对照 | msp430f5525 | 低功耗进入与唤醒 API | MSP430F5525 API 对照速查表：低功耗进入与唤醒 API（MSP430F5525（LQFP-64） · R02-001） |
| [r02-msp430f5525-api-002.md](./r02-msp430f5525-api-002.md) | API 对照 | msp430f5525 | 看门狗 API | MSP430F5525 API 对照速查表：看门狗 API（MSP430F552x 系列 · R02-002） |
| [r02-msp430f5525-api-003.md](./r02-msp430f5525-api-003.md) | API 对照 | msp430f5525 | RTC/低功耗定时 API | MSP430F5525 API 对照速查表：RTC/低功耗定时 API（MSP430F5524 · R02-003） |
| [r02-msp430f5525-api-004.md](./r02-msp430f5525-api-004.md) | API 对照 | msp430f5525 | 外设时钟配置 API | MSP430F5525 API 对照速查表：外设时钟配置 API（MSP430F5528 · R02-004） |
| [r02-msp430f5525-api-005.md](./r02-msp430f5525-api-005.md) | API 对照 | msp430f5525 | GPIO 复用/引脚配置 API | MSP430F5525 API 对照速查表：GPIO 复用/引脚配置 API（MSP430F5525 最小系统板 · R02-005） |
| [r02-msp430f5525-porting-001.md](./r02-msp430f5525-porting-001.md) | 移植/验证 | msp430f5525 | 引脚复用与启动约束迁移 | MSP430F5525 移植/验证速查表：从 MSP430F5529 迁到 MSP430F5525——引脚复用与启动约束迁移（MSP430F5529 → MSP430F5525 · R02-001） |
| [r02-msp430f5525-porting-002.md](./r02-msp430f5525-porting-002.md) | 移植/验证 | msp430f5525 | RTOS/SDK 适配迁移 | MSP430F5525 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5525——RTOS/SDK 适配迁移（STM32L4/L4+ → MSP430F5525 · R02-002） |
| [r02-msp430f5525-porting-003.md](./r02-msp430f5525-porting-003.md) | 移植/验证 | msp430f5525 | 调试引脚与烧录接口迁移 | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5525——调试引脚与烧录接口迁移（MSP430G2 LaunchPad → MSP430F5525 · R02-003） |
| [r02-msp430f5525-porting-004.md](./r02-msp430f5525-porting-004.md) | 移植/验证 | msp430f5525 | RTC/低功耗定时迁移 | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5525——RTC/低功耗定时迁移（MSP430G2 LaunchPad → MSP430F5525 · R02-004） |
| [r02-msp430f5529-pinout-001.md](./r02-msp430f5529-pinout-001.md) | 引脚映射 | msp430f5529 | GPIO 输入输出与上下拉 | MSP430F5529 引脚映射速查表：GPIO 输入输出与上下拉（MSP-EXP430F5529LP LaunchPad · R02-001） |
| [r02-msp430f5529-pinout-002.md](./r02-msp430f5529-pinout-002.md) | 引脚映射 | msp430f5529 | 中断引脚与边沿触发映射 | MSP430F5529 引脚映射速查表：中断引脚与边沿触发映射（MSP430F5529（80-pin LQFP） · R02-002） |
| [r02-msp430f5529-pinout-003.md](./r02-msp430f5529-pinout-003.md) | 引脚映射 | msp430f5529 | 定时器通道与 PWM 输出引脚 | MSP430F5529 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP430F5528 · R02-003） |
| [r02-msp430f5529-pinout-004.md](./r02-msp430f5529-pinout-004.md) | 引脚映射 | msp430f5529 | PxSEL 复用与 SBW 调试引脚 | MSP430F5529 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430F5529 LaunchPad 侧排针 · R02-004） |
| [r02-msp430f5529-pinout-005.md](./r02-msp430f5529-pinout-005.md) | 引脚映射 | msp430f5529 | 低功耗唤醒引脚 | MSP430F5529 引脚映射速查表：低功耗唤醒引脚（MSP430F5529 USB 板 · R02-005） |
| [r02-msp430f5529-pinout-006.md](./r02-msp430f5529-pinout-006.md) | 引脚映射 | msp430f5529 | 启动/Strapping 与复位引脚 | MSP430F5529 引脚映射速查表：启动/Strapping 与复位引脚（MSP-EXP430F5529LP LaunchPad · R02-006） |
| [r02-msp430f5529-pinout-007.md](./r02-msp430f5529-pinout-007.md) | 引脚映射 | msp430f5529 | ADC/模拟输入与参考电压 | MSP430F5529 引脚映射速查表：ADC/模拟输入与参考电压（MSP430F5529（80-pin LQFP） · R02-007） |
| [r02-msp430f5529-pinout-008.md](./r02-msp430f5529-pinout-008.md) | 引脚映射 | msp430f5529 | I2C/SPI/UART 复用引脚 | MSP430F5529 引脚映射速查表：I2C/SPI/UART 复用引脚（MSP430F5528 · R02-008） |
| [r02-msp430f5529-pinout-009.md](./r02-msp430f5529-pinout-009.md) | 引脚映射 | msp430f5529 | 板载 LED 与按键引脚 | MSP430F5529 引脚映射速查表：板载 LED 与按键引脚（MSP430F5529 LaunchPad 侧排针 · R02-009） |
| [r02-msp430f5529-periph-001.md](./r02-msp430f5529-periph-001.md) | 外设/寄存器 | msp430f5529 | Timer_A/B CCR 与 OUTMOD 配置 | MSP430F5529 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP-EXP430F5529LP LaunchPad · R02-001） |
| [r02-msp430f5529-periph-002.md](./r02-msp430f5529-periph-002.md) | 外设/寄存器 | msp430f5529 | Timer_B 影子寄存器与故障保护 | MSP430F5529 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430F5529（80-pin LQFP） · R02-002） |
| [r02-msp430f5529-periph-003.md](./r02-msp430f5529-periph-003.md) | 外设/寄存器 | msp430f5529 | 低功耗模式与唤醒寄存器 | MSP430F5529 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430F5528 · R02-003） |
| [r02-msp430f5529-periph-004.md](./r02-msp430f5529-periph-004.md) | 外设/寄存器 | msp430f5529 | WDTCTL 看门狗寄存器 | MSP430F5529 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430F5529 LaunchPad 侧排针 · R02-004） |
| [r02-msp430f5529-periph-005.md](./r02-msp430f5529-periph-005.md) | 外设/寄存器 | msp430f5529 | 外设时钟使能与复位 | MSP430F5529 外设/寄存器速查表：外设时钟使能与复位（MSP430F5529 USB 板 · R02-005） |
| [r02-msp430f5529-periph-006.md](./r02-msp430f5529-periph-006.md) | 外设/寄存器 | msp430f5529 | PxSEL/PxSEL0/PxSEL1 复用寄存器 | MSP430F5529 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP-EXP430F5529LP LaunchPad · R02-006） |
| [r02-msp430f5529-periph-007.md](./r02-msp430f5529-periph-007.md) | 外设/寄存器 | msp430f5529 | Timer_A/B 捕获与编码器模式 | MSP430F5529 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430F5529（80-pin LQFP） · R02-007） |
| [r02-msp430f5529-periph-008.md](./r02-msp430f5529-periph-008.md) | 外设/寄存器 | msp430f5529 | ADC/比较器触发与采样寄存器 | MSP430F5529 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP430F5528 · R02-008） |
| [r02-msp430f5529-periph-009.md](./r02-msp430f5529-periph-009.md) | 外设/寄存器 | msp430f5529 | RTC_A/C 与 LPM 定时 | MSP430F5529 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MSP430F5529 LaunchPad 侧排针 · R02-009） |
| [r02-msp430f5529-wiring-001.md](./r02-msp430f5529-wiring-001.md) | 模块接线 | msp430f5529 | 光敏/LDR 与 ADC 分压 | MSP430F5529 模块接线速查表：光敏/LDR 与 ADC 分压（MSP-EXP430F5529LP LaunchPad · R02-001） |
| [r02-msp430f5529-wiring-002.md](./r02-msp430f5529-wiring-002.md) | 模块接线 | msp430f5529 | 1-Wire DS18B20 温度传感器 | MSP430F5529 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430F5529（80-pin LQFP） · R02-002） |
| [r02-msp430f5529-wiring-003.md](./r02-msp430f5529-wiring-003.md) | 模块接线 | msp430f5529 | 电机驱动 A4988/TB6612 | MSP430F5529 模块接线速查表：电机驱动 A4988/TB6612（MSP430F5528 · R02-003） |
| [r02-msp430f5529-wiring-004.md](./r02-msp430f5529-wiring-004.md) | 模块接线 | msp430f5529 | 旋转编码器 + 定时器正交解码 | MSP430F5529 模块接线速查表：旋转编码器 + 定时器正交解码（MSP430F5529 LaunchPad 侧排针 · R02-004） |
| [r02-msp430f5529-wiring-005.md](./r02-msp430f5529-wiring-005.md) | 模块接线 | msp430f5529 | 中断按键与低功耗唤醒 | MSP430F5529 模块接线速查表：中断按键与低功耗唤醒（MSP430F5529 USB 板 · R02-005） |
| [r02-msp430f5529-toolchain-001.md](./r02-msp430f5529-toolchain-001.md) | 工具链命令 | msp430f5529 | CMake/Kconfig 配置 | MSP430F5529 工具链命令速查表：CMake/Kconfig 配置（MSP-EXP430F5529LP LaunchPad · R02-001） |
| [r02-msp430f5529-toolchain-002.md](./r02-msp430f5529-toolchain-002.md) | 工具链命令 | msp430f5529 | OpenOCD/GDB 脚本 | MSP430F5529 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F5529（80-pin LQFP） · R02-002） |
| [r02-msp430f5529-toolchain-003.md](./r02-msp430f5529-toolchain-003.md) | 工具链命令 | msp430f5529 | USB/串口设备权限排查 | MSP430F5529 工具链命令速查表：USB/串口设备权限排查（MSP430F5528 · R02-003） |
| [r02-msp430f5529-toolchain-004.md](./r02-msp430f5529-toolchain-004.md) | 工具链命令 | msp430f5529 | 批量编译与复现构建 | MSP430F5529 工具链命令速查表：批量编译与复现构建（MSP430F5529 LaunchPad 侧排针 · R02-004） |
| [r02-msp430f5529-toolchain-005.md](./r02-msp430f5529-toolchain-005.md) | 工具链命令 | msp430f5529 | 迁移后的工具链切换 | MSP430F5529 工具链命令速查表：迁移后的工具链切换（MSP430F5529 USB 板 · R02-005） |
| [r02-msp430f5529-toolchain-006.md](./r02-msp430f5529-toolchain-006.md) | 工具链命令 | msp430f5529 | SDK 安装与版本检查 | MSP430F5529 工具链命令速查表：SDK 安装与版本检查（MSP-EXP430F5529LP LaunchPad · R02-006） |
| [r02-msp430f5529-error-001.md](./r02-msp430f5529-error-001.md) | 错误码 | msp430f5529 | 复位/跑飞与栈溢出 | MSP430F5529 错误码速查表：复位/跑飞与栈溢出（MSP-EXP430F5529LP LaunchPad · R02-001） |
| [r02-msp430f5529-error-002.md](./r02-msp430f5529-error-002.md) | 错误码 | msp430f5529 | GPIO 输出无效/引脚占用 | MSP430F5529 错误码速查表：GPIO 输出无效/引脚占用（MSP430F5529（80-pin LQFP） · R02-002） |
| [r02-msp430f5529-error-003.md](./r02-msp430f5529-error-003.md) | 错误码 | msp430f5529 | 中断不进与中断风暴 | MSP430F5529 错误码速查表：中断不进与中断风暴（MSP430F5528 · R02-003） |
| [r02-msp430f5529-error-004.md](./r02-msp430f5529-error-004.md) | 错误码 | msp430f5529 | 定时器/PWM 无输出 | MSP430F5529 错误码速查表：定时器/PWM 无输出（MSP430F5529 LaunchPad 侧排针 · R02-004） |
| [r02-msp430f5529-error-005.md](./r02-msp430f5529-error-005.md) | 错误码 | msp430f5529 | 时钟/波特率偏差 | MSP430F5529 错误码速查表：时钟/波特率偏差（MSP430F5529 USB 板 · R02-005） |
| [r02-msp430f5529-api-001.md](./r02-msp430f5529-api-001.md) | API 对照 | msp430f5529 | 低功耗进入与唤醒 API | MSP430F5529 API 对照速查表：低功耗进入与唤醒 API（MSP-EXP430F5529LP LaunchPad · R02-001） |
| [r02-msp430f5529-api-002.md](./r02-msp430f5529-api-002.md) | API 对照 | msp430f5529 | 看门狗 API | MSP430F5529 API 对照速查表：看门狗 API（MSP430F5529（80-pin LQFP） · R02-002） |
| [r02-msp430f5529-api-003.md](./r02-msp430f5529-api-003.md) | API 对照 | msp430f5529 | RTC/低功耗定时 API | MSP430F5529 API 对照速查表：RTC/低功耗定时 API（MSP430F5528 · R02-003） |
| [r02-msp430f5529-api-004.md](./r02-msp430f5529-api-004.md) | API 对照 | msp430f5529 | 外设时钟配置 API | MSP430F5529 API 对照速查表：外设时钟配置 API（MSP430F5529 LaunchPad 侧排针 · R02-004） |
| [r02-msp430f5529-api-005.md](./r02-msp430f5529-api-005.md) | API 对照 | msp430f5529 | GPIO 复用/引脚配置 API | MSP430F5529 API 对照速查表：GPIO 复用/引脚配置 API（MSP430F5529 USB 板 · R02-005） |
| [r02-msp430f5529-api-006.md](./r02-msp430f5529-api-006.md) | API 对照 | msp430f5529 | 中断使能与优先级 API | MSP430F5529 API 对照速查表：中断使能与优先级 API（MSP-EXP430F5529LP LaunchPad · R02-006） |
| [r02-msp430f5529-porting-001.md](./r02-msp430f5529-porting-001.md) | 移植/验证 | msp430f5529 | 引脚复用与启动约束迁移 | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529——引脚复用与启动约束迁移（MSP430G2 LaunchPad → MSP430F5529 · R02-001） |
| [r02-msp430f5529-porting-002.md](./r02-msp430f5529-porting-002.md) | 移植/验证 | msp430f5529 | RTOS/SDK 适配迁移 | MSP430F5529 移植/验证速查表：从 ATmega328P 迁到 MSP430F5529——RTOS/SDK 适配迁移（ATmega328P → MSP430F5529 · R02-002） |
| [r02-msp430f5529-porting-003.md](./r02-msp430f5529-porting-003.md) | 移植/验证 | msp430f5529 | 调试引脚与烧录接口迁移 | MSP430F5529 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F5529——调试引脚与烧录接口迁移（MSP430FR59xx → MSP430F5529 · R02-003） |
| [r02-msp430f5529-porting-004.md](./r02-msp430f5529-porting-004.md) | 移植/验证 | msp430f5529 | RTC/低功耗定时迁移 | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529——RTC/低功耗定时迁移（MSP430G2 LaunchPad → MSP430F5529 · R02-004） |
| [r02-msp430f5529-porting-005.md](./r02-msp430f5529-porting-005.md) | 移植/验证 | msp430f5529 | ADC/比较器迁移 | MSP430F5529 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5529——ADC/比较器迁移（MSP430F6xx → MSP430F5529 · R02-005） |
| [r02-msp430f6xx-pinout-001.md](./r02-msp430f6xx-pinout-001.md) | 引脚映射 | msp430f6xx | GPIO 输入输出与上下拉 | MSP430F6xx 引脚映射速查表：GPIO 输入输出与上下拉（MSP430F6736（100-pin） · R02-001） |
| [r02-msp430f6xx-pinout-002.md](./r02-msp430f6xx-pinout-002.md) | 引脚映射 | msp430f6xx | 中断引脚与边沿触发映射 | MSP430F6xx 引脚映射速查表：中断引脚与边沿触发映射（MSP430F6726 · R02-002） |
| [r02-msp430f6xx-pinout-003.md](./r02-msp430f6xx-pinout-003.md) | 引脚映射 | msp430f6xx | 定时器通道与 PWM 输出引脚 | MSP430F6xx 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP430F67641 · R02-003） |
| [r02-msp430f6xx-pinout-004.md](./r02-msp430f6xx-pinout-004.md) | 引脚映射 | msp430f6xx | PxSEL 复用与 SBW 调试引脚 | MSP430F6xx 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430F6779 · R02-004） |
| [r02-msp430f6xx-pinout-005.md](./r02-msp430f6xx-pinout-005.md) | 引脚映射 | msp430f6xx | 低功耗唤醒引脚 | MSP430F6xx 引脚映射速查表：低功耗唤醒引脚（MSP430F6xx 评估板 · R02-005） |
| [r02-msp430f6xx-pinout-006.md](./r02-msp430f6xx-pinout-006.md) | 引脚映射 | msp430f6xx | 启动/Strapping 与复位引脚 | MSP430F6xx 引脚映射速查表：启动/Strapping 与复位引脚（MSP430F6736（100-pin） · R02-006） |
| [r02-msp430f6xx-pinout-007.md](./r02-msp430f6xx-pinout-007.md) | 引脚映射 | msp430f6xx | ADC/模拟输入与参考电压 | MSP430F6xx 引脚映射速查表：ADC/模拟输入与参考电压（MSP430F6726 · R02-007） |
| [r02-msp430f6xx-pinout-008.md](./r02-msp430f6xx-pinout-008.md) | 引脚映射 | msp430f6xx | I2C/SPI/UART 复用引脚 | MSP430F6xx 引脚映射速查表：I2C/SPI/UART 复用引脚（MSP430F67641 · R02-008） |
| [r02-msp430f6xx-pinout-009.md](./r02-msp430f6xx-pinout-009.md) | 引脚映射 | msp430f6xx | 板载 LED 与按键引脚 | MSP430F6xx 引脚映射速查表：板载 LED 与按键引脚（MSP430F6779 · R02-009） |
| [r02-msp430f6xx-pinout-010.md](./r02-msp430f6xx-pinout-010.md) | 引脚映射 | msp430f6xx | 电源、地与去耦引脚 | MSP430F6xx 引脚映射速查表：电源、地与去耦引脚（MSP430F6xx 评估板 · R02-010） |
| [r02-msp430f6xx-pinout-011.md](./r02-msp430f6xx-pinout-011.md) | 引脚映射 | msp430f6xx | 晶振与时钟引脚 | MSP430F6xx 引脚映射速查表：晶振与时钟引脚（MSP430F6736（100-pin） · R02-011） |
| [r02-msp430f6xx-periph-001.md](./r02-msp430f6xx-periph-001.md) | 外设/寄存器 | msp430f6xx | Timer_A/B CCR 与 OUTMOD 配置 | MSP430F6xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP430F6736（100-pin） · R02-001） |
| [r02-msp430f6xx-periph-002.md](./r02-msp430f6xx-periph-002.md) | 外设/寄存器 | msp430f6xx | Timer_B 影子寄存器与故障保护 | MSP430F6xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430F6726 · R02-002） |
| [r02-msp430f6xx-periph-003.md](./r02-msp430f6xx-periph-003.md) | 外设/寄存器 | msp430f6xx | 低功耗模式与唤醒寄存器 | MSP430F6xx 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430F67641 · R02-003） |
| [r02-msp430f6xx-periph-004.md](./r02-msp430f6xx-periph-004.md) | 外设/寄存器 | msp430f6xx | WDTCTL 看门狗寄存器 | MSP430F6xx 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430F6779 · R02-004） |
| [r02-msp430f6xx-periph-005.md](./r02-msp430f6xx-periph-005.md) | 外设/寄存器 | msp430f6xx | 外设时钟使能与复位 | MSP430F6xx 外设/寄存器速查表：外设时钟使能与复位（MSP430F6xx 评估板 · R02-005） |
| [r02-msp430f6xx-periph-006.md](./r02-msp430f6xx-periph-006.md) | 外设/寄存器 | msp430f6xx | PxSEL/PxSEL0/PxSEL1 复用寄存器 | MSP430F6xx 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP430F6736（100-pin） · R02-006） |
| [r02-msp430f6xx-periph-007.md](./r02-msp430f6xx-periph-007.md) | 外设/寄存器 | msp430f6xx | Timer_A/B 捕获与编码器模式 | MSP430F6xx 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430F6726 · R02-007） |
| [r02-msp430f6xx-periph-008.md](./r02-msp430f6xx-periph-008.md) | 外设/寄存器 | msp430f6xx | ADC/比较器触发与采样寄存器 | MSP430F6xx 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP430F67641 · R02-008） |
| [r02-msp430f6xx-periph-009.md](./r02-msp430f6xx-periph-009.md) | 外设/寄存器 | msp430f6xx | RTC_A/C 与 LPM 定时 | MSP430F6xx 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MSP430F6779 · R02-009） |
| [r02-msp430f6xx-periph-010.md](./r02-msp430f6xx-periph-010.md) | 外设/寄存器 | msp430f6xx | DMA 与 Timer_A/B 触发联动 | MSP430F6xx 外设/寄存器速查表：DMA 与 Timer_A/B 触发联动（MSP430F6xx 评估板 · R02-010） |
| [r02-msp430f6xx-periph-011.md](./r02-msp430f6xx-periph-011.md) | 外设/寄存器 | msp430f6xx | 中断优先级与向量表配置 | MSP430F6xx 外设/寄存器速查表：中断优先级与向量表配置（MSP430F6736（100-pin） · R02-011） |
| [r02-msp430f6xx-wiring-001.md](./r02-msp430f6xx-wiring-001.md) | 模块接线 | msp430f6xx | 光敏/LDR 与 ADC 分压 | MSP430F6xx 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430F6736（100-pin） · R02-001） |
| [r02-msp430f6xx-wiring-002.md](./r02-msp430f6xx-wiring-002.md) | 模块接线 | msp430f6xx | 1-Wire DS18B20 温度传感器 | MSP430F6xx 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430F6726 · R02-002） |
| [r02-msp430f6xx-wiring-003.md](./r02-msp430f6xx-wiring-003.md) | 模块接线 | msp430f6xx | 电机驱动 A4988/TB6612 | MSP430F6xx 模块接线速查表：电机驱动 A4988/TB6612（MSP430F67641 · R02-003） |
| [r02-msp430f6xx-wiring-004.md](./r02-msp430f6xx-wiring-004.md) | 模块接线 | msp430f6xx | 旋转编码器 + 定时器正交解码 | MSP430F6xx 模块接线速查表：旋转编码器 + 定时器正交解码（MSP430F6779 · R02-004） |
| [r02-msp430f6xx-wiring-005.md](./r02-msp430f6xx-wiring-005.md) | 模块接线 | msp430f6xx | 中断按键与低功耗唤醒 | MSP430F6xx 模块接线速查表：中断按键与低功耗唤醒（MSP430F6xx 评估板 · R02-005） |
| [r02-msp430f6xx-wiring-006.md](./r02-msp430f6xx-wiring-006.md) | 模块接线 | msp430f6xx | 多模块共地与电源分配 | MSP430F6xx 模块接线速查表：多模块共地与电源分配（MSP430F6736（100-pin） · R02-006） |
| [r02-msp430f6xx-wiring-007.md](./r02-msp430f6xx-wiring-007.md) | 模块接线 | msp430f6xx | 电平转换 3.3V/5V 模块 | MSP430F6xx 模块接线速查表：电平转换 3.3V/5V 模块（MSP430F6726 · R02-007） |
| [r02-msp430f6xx-toolchain-001.md](./r02-msp430f6xx-toolchain-001.md) | 工具链命令 | msp430f6xx | CMake/Kconfig 配置 | MSP430F6xx 工具链命令速查表：CMake/Kconfig 配置（MSP430F6736（100-pin） · R02-001） |
| [r02-msp430f6xx-toolchain-002.md](./r02-msp430f6xx-toolchain-002.md) | 工具链命令 | msp430f6xx | OpenOCD/GDB 脚本 | MSP430F6xx 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F6726 · R02-002） |
| [r02-msp430f6xx-toolchain-003.md](./r02-msp430f6xx-toolchain-003.md) | 工具链命令 | msp430f6xx | USB/串口设备权限排查 | MSP430F6xx 工具链命令速查表：USB/串口设备权限排查（MSP430F67641 · R02-003） |
| [r02-msp430f6xx-toolchain-004.md](./r02-msp430f6xx-toolchain-004.md) | 工具链命令 | msp430f6xx | 批量编译与复现构建 | MSP430F6xx 工具链命令速查表：批量编译与复现构建（MSP430F6779 · R02-004） |
| [r02-msp430f6xx-toolchain-005.md](./r02-msp430f6xx-toolchain-005.md) | 工具链命令 | msp430f6xx | 迁移后的工具链切换 | MSP430F6xx 工具链命令速查表：迁移后的工具链切换（MSP430F6xx 评估板 · R02-005） |
| [r02-msp430f6xx-toolchain-006.md](./r02-msp430f6xx-toolchain-006.md) | 工具链命令 | msp430f6xx | SDK 安装与版本检查 | MSP430F6xx 工具链命令速查表：SDK 安装与版本检查（MSP430F6736（100-pin） · R02-006） |
| [r02-msp430f6xx-toolchain-007.md](./r02-msp430f6xx-toolchain-007.md) | 工具链命令 | msp430f6xx | 目标芯片/板级选择 | MSP430F6xx 工具链命令速查表：目标芯片/板级选择（MSP430F6726 · R02-007） |
| [r02-msp430f6xx-toolchain-008.md](./r02-msp430f6xx-toolchain-008.md) | 工具链命令 | msp430f6xx | 构建与编译命令 | MSP430F6xx 工具链命令速查表：构建与编译命令（MSP430F67641 · R02-008） |
| [r02-msp430f6xx-error-001.md](./r02-msp430f6xx-error-001.md) | 错误码 | msp430f6xx | 复位/跑飞与栈溢出 | MSP430F6xx 错误码速查表：复位/跑飞与栈溢出（MSP430F6736（100-pin） · R02-001） |
| [r02-msp430f6xx-error-002.md](./r02-msp430f6xx-error-002.md) | 错误码 | msp430f6xx | GPIO 输出无效/引脚占用 | MSP430F6xx 错误码速查表：GPIO 输出无效/引脚占用（MSP430F6726 · R02-002） |
| [r02-msp430f6xx-error-003.md](./r02-msp430f6xx-error-003.md) | 错误码 | msp430f6xx | 中断不进与中断风暴 | MSP430F6xx 错误码速查表：中断不进与中断风暴（MSP430F67641 · R02-003） |
| [r02-msp430f6xx-error-004.md](./r02-msp430f6xx-error-004.md) | 错误码 | msp430f6xx | 定时器/PWM 无输出 | MSP430F6xx 错误码速查表：定时器/PWM 无输出（MSP430F6779 · R02-004） |
| [r02-msp430f6xx-error-005.md](./r02-msp430f6xx-error-005.md) | 错误码 | msp430f6xx | 时钟/波特率偏差 | MSP430F6xx 错误码速查表：时钟/波特率偏差（MSP430F6xx 评估板 · R02-005） |
| [r02-msp430f6xx-error-006.md](./r02-msp430f6xx-error-006.md) | 错误码 | msp430f6xx | 低功耗无法唤醒/电流偏高 | MSP430F6xx 错误码速查表：低功耗无法唤醒/电流偏高（MSP430F6736（100-pin） · R02-006） |
| [r02-msp430f6xx-error-007.md](./r02-msp430f6xx-error-007.md) | 错误码 | msp430f6xx | 看门狗复位循环 | MSP430F6xx 错误码速查表：看门狗复位循环（MSP430F6726 · R02-007） |
| [r02-msp430f6xx-api-001.md](./r02-msp430f6xx-api-001.md) | API 对照 | msp430f6xx | 低功耗进入与唤醒 API | MSP430F6xx API 对照速查表：低功耗进入与唤醒 API（MSP430F6736（100-pin） · R02-001） |
| [r02-msp430f6xx-api-002.md](./r02-msp430f6xx-api-002.md) | API 对照 | msp430f6xx | 看门狗 API | MSP430F6xx API 对照速查表：看门狗 API（MSP430F6726 · R02-002） |
| [r02-msp430f6xx-api-003.md](./r02-msp430f6xx-api-003.md) | API 对照 | msp430f6xx | RTC/低功耗定时 API | MSP430F6xx API 对照速查表：RTC/低功耗定时 API（MSP430F67641 · R02-003） |
| [r02-msp430f6xx-api-004.md](./r02-msp430f6xx-api-004.md) | API 对照 | msp430f6xx | 外设时钟配置 API | MSP430F6xx API 对照速查表：外设时钟配置 API（MSP430F6779 · R02-004） |
| [r02-msp430f6xx-api-005.md](./r02-msp430f6xx-api-005.md) | API 对照 | msp430f6xx | GPIO 复用/引脚配置 API | MSP430F6xx API 对照速查表：GPIO 复用/引脚配置 API（MSP430F6xx 评估板 · R02-005） |
| [r02-msp430f6xx-api-006.md](./r02-msp430f6xx-api-006.md) | API 对照 | msp430f6xx | 中断使能与优先级 API | MSP430F6xx API 对照速查表：中断使能与优先级 API（MSP430F6736（100-pin） · R02-006） |
| [r02-msp430f6xx-porting-001.md](./r02-msp430f6xx-porting-001.md) | 移植/验证 | msp430f6xx | 引脚复用与启动约束迁移 | MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——引脚复用与启动约束迁移（STM32L4/L4+ → MSP430F6xx · R02-001） |
| [r02-msp430f6xx-porting-002.md](./r02-msp430f6xx-porting-002.md) | 移植/验证 | msp430f6xx | RTOS/SDK 适配迁移 | MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——RTOS/SDK 适配迁移（ATmega328P → MSP430F6xx · R02-002） |
| [r02-msp430f6xx-porting-003.md](./r02-msp430f6xx-porting-003.md) | 移植/验证 | msp430f6xx | 调试引脚与烧录接口迁移 | MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——调试引脚与烧录接口迁移（ATmega328P → MSP430F6xx · R02-003） |
| [r02-msp430f6xx-porting-004.md](./r02-msp430f6xx-porting-004.md) | 移植/验证 | msp430f6xx | RTC/低功耗定时迁移 | MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——RTC/低功耗定时迁移（STM32L4/L4+ → MSP430F6xx · R02-004） |
| [r02-msp430f6xx-porting-005.md](./r02-msp430f6xx-porting-005.md) | 移植/验证 | msp430f6xx | ADC/比较器迁移 | MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——ADC/比较器迁移（ATmega328P → MSP430F6xx · R02-005） |
| [r02-msp430fr59-pinout-001.md](./r02-msp430fr59-pinout-001.md) | 引脚映射 | msp430fr59 | GPIO 输入输出与上下拉 | MSP430FR59xx 引脚映射速查表：GPIO 输入输出与上下拉（MSP430FR5969 · R02-001） |
| [r02-msp430fr59-pinout-002.md](./r02-msp430fr59-pinout-002.md) | 引脚映射 | msp430fr59 | 中断引脚与边沿触发映射 | MSP430FR59xx 引脚映射速查表：中断引脚与边沿触发映射（MSP430FR5994 · R02-002） |
| [r02-msp430fr59-pinout-003.md](./r02-msp430fr59-pinout-003.md) | 引脚映射 | msp430fr59 | 定时器通道与 PWM 输出引脚 | MSP430FR59xx 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-EXP430FR5969 LaunchPad · R02-003） |
| [r02-msp430fr59-pinout-004.md](./r02-msp430fr59-pinout-004.md) | 引脚映射 | msp430fr59 | PxSEL 复用与 SBW 调试引脚 | MSP430FR59xx 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430FR59691 · R02-004） |
| [r02-msp430fr59-pinout-005.md](./r02-msp430fr59-pinout-005.md) | 引脚映射 | msp430fr59 | 低功耗唤醒引脚 | MSP430FR59xx 引脚映射速查表：低功耗唤醒引脚（MSP430FR58xx · R02-005） |
| [r02-msp430fr59-periph-001.md](./r02-msp430fr59-periph-001.md) | 外设/寄存器 | msp430fr59 | Timer_A/B CCR 与 OUTMOD 配置 | MSP430FR59xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP430FR5969 · R02-001） |
| [r02-msp430fr59-periph-002.md](./r02-msp430fr59-periph-002.md) | 外设/寄存器 | msp430fr59 | Timer_B 影子寄存器与故障保护 | MSP430FR59xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430FR5994 · R02-002） |
| [r02-msp430fr59-periph-003.md](./r02-msp430fr59-periph-003.md) | 外设/寄存器 | msp430fr59 | 低功耗模式与唤醒寄存器 | MSP430FR59xx 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-EXP430FR5969 LaunchPad · R02-003） |
| [r02-msp430fr59-periph-004.md](./r02-msp430fr59-periph-004.md) | 外设/寄存器 | msp430fr59 | WDTCTL 看门狗寄存器 | MSP430FR59xx 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430FR59691 · R02-004） |
| [r02-msp430fr59-periph-005.md](./r02-msp430fr59-periph-005.md) | 外设/寄存器 | msp430fr59 | 外设时钟使能与复位 | MSP430FR59xx 外设/寄存器速查表：外设时钟使能与复位（MSP430FR58xx · R02-005） |
| [r02-msp430fr59-wiring-001.md](./r02-msp430fr59-wiring-001.md) | 模块接线 | msp430fr59 | 光敏/LDR 与 ADC 分压 | MSP430FR59xx 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430FR5969 · R02-001） |
| [r02-msp430fr59-wiring-002.md](./r02-msp430fr59-wiring-002.md) | 模块接线 | msp430fr59 | 1-Wire DS18B20 温度传感器 | MSP430FR59xx 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430FR5994 · R02-002） |
| [r02-msp430fr59-wiring-003.md](./r02-msp430fr59-wiring-003.md) | 模块接线 | msp430fr59 | 电机驱动 A4988/TB6612 | MSP430FR59xx 模块接线速查表：电机驱动 A4988/TB6612（MSP-EXP430FR5969 LaunchPad · R02-003） |
| [r02-msp430fr59-toolchain-001.md](./r02-msp430fr59-toolchain-001.md) | 工具链命令 | msp430fr59 | CMake/Kconfig 配置 | MSP430FR59xx 工具链命令速查表：CMake/Kconfig 配置（MSP430FR5969 · R02-001） |
| [r02-msp430fr59-toolchain-002.md](./r02-msp430fr59-toolchain-002.md) | 工具链命令 | msp430fr59 | OpenOCD/GDB 脚本 | MSP430FR59xx 工具链命令速查表：OpenOCD/GDB 脚本（MSP430FR5994 · R02-002） |
| [r02-msp430fr59-toolchain-003.md](./r02-msp430fr59-toolchain-003.md) | 工具链命令 | msp430fr59 | USB/串口设备权限排查 | MSP430FR59xx 工具链命令速查表：USB/串口设备权限排查（MSP-EXP430FR5969 LaunchPad · R02-003） |
| [r02-msp430fr59-error-001.md](./r02-msp430fr59-error-001.md) | 错误码 | msp430fr59 | 复位/跑飞与栈溢出 | MSP430FR59xx 错误码速查表：复位/跑飞与栈溢出（MSP430FR5969 · R02-001） |
| [r02-msp430fr59-error-002.md](./r02-msp430fr59-error-002.md) | 错误码 | msp430fr59 | GPIO 输出无效/引脚占用 | MSP430FR59xx 错误码速查表：GPIO 输出无效/引脚占用（MSP430FR5994 · R02-002） |
| [r02-msp430fr59-error-003.md](./r02-msp430fr59-error-003.md) | 错误码 | msp430fr59 | 中断不进与中断风暴 | MSP430FR59xx 错误码速查表：中断不进与中断风暴（MSP-EXP430FR5969 LaunchPad · R02-003） |
| [r02-msp430fr59-api-001.md](./r02-msp430fr59-api-001.md) | API 对照 | msp430fr59 | 低功耗进入与唤醒 API | MSP430FR59xx API 对照速查表：低功耗进入与唤醒 API（MSP430FR5969 · R02-001） |
| [r02-msp430fr59-api-002.md](./r02-msp430fr59-api-002.md) | API 对照 | msp430fr59 | 看门狗 API | MSP430FR59xx API 对照速查表：看门狗 API（MSP430FR5994 · R02-002） |
| [r02-msp430fr59-api-003.md](./r02-msp430fr59-api-003.md) | API 对照 | msp430fr59 | RTC/低功耗定时 API | MSP430FR59xx API 对照速查表：RTC/低功耗定时 API（MSP-EXP430FR5969 LaunchPad · R02-003） |
| [r02-msp430fr59-porting-001.md](./r02-msp430fr59-porting-001.md) | 移植/验证 | msp430fr59 | 引脚复用与启动约束迁移 | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——引脚复用与启动约束迁移（MSP430F5525 → MSP430FR59xx · R02-001） |
| [r02-msp430fr59-porting-002.md](./r02-msp430fr59-porting-002.md) | 移植/验证 | msp430fr59 | RTOS/SDK 适配迁移 | MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx——RTOS/SDK 适配迁移（MSP430F5529 → MSP430FR59xx · R02-002） |
| [r02-msp430fr59-porting-003.md](./r02-msp430fr59-porting-003.md) | 移植/验证 | msp430fr59 | 调试引脚与烧录接口迁移 | MSP430FR59xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx——调试引脚与烧录接口迁移（MSP430G2 LaunchPad → MSP430FR59xx · R02-003） |
| [r02-msp430g2-pinout-001.md](./r02-msp430g2-pinout-001.md) | 引脚映射 | msp430g2 | GPIO 输入输出与上下拉 | MSP430G2 LaunchPad 引脚映射速查表：GPIO 输入输出与上下拉（MSP-EXP430G2ET（MSP430G2553） · R02-001） |
| [r02-msp430g2-pinout-002.md](./r02-msp430g2-pinout-002.md) | 引脚映射 | msp430g2 | 中断引脚与边沿触发映射 | MSP430G2 LaunchPad 引脚映射速查表：中断引脚与边沿触发映射（MSP430G2553（DIP-20） · R02-002） |
| [r02-msp430g2-pinout-003.md](./r02-msp430g2-pinout-003.md) | 引脚映射 | msp430g2 | 定时器通道与 PWM 输出引脚 | MSP430G2 LaunchPad 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP430G2452 · R02-003） |
| [r02-msp430g2-pinout-004.md](./r02-msp430g2-pinout-004.md) | 引脚映射 | msp430g2 | PxSEL 复用与 SBW 调试引脚 | MSP430G2 LaunchPad 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430G2231 · R02-004） |
| [r02-msp430g2-pinout-005.md](./r02-msp430g2-pinout-005.md) | 引脚映射 | msp430g2 | 低功耗唤醒引脚 | MSP430G2 LaunchPad 引脚映射速查表：低功耗唤醒引脚（MSP430G2955 · R02-005） |
| [r02-msp430g2-pinout-006.md](./r02-msp430g2-pinout-006.md) | 引脚映射 | msp430g2 | 启动/Strapping 与复位引脚 | MSP430G2 LaunchPad 引脚映射速查表：启动/Strapping 与复位引脚（MSP-EXP430G2ET（MSP430G2553） · R02-006） |
| [r02-msp430g2-pinout-007.md](./r02-msp430g2-pinout-007.md) | 引脚映射 | msp430g2 | ADC/模拟输入与参考电压 | MSP430G2 LaunchPad 引脚映射速查表：ADC/模拟输入与参考电压（MSP430G2553（DIP-20） · R02-007） |
| [r02-msp430g2-pinout-008.md](./r02-msp430g2-pinout-008.md) | 引脚映射 | msp430g2 | I2C/SPI/UART 复用引脚 | MSP430G2 LaunchPad 引脚映射速查表：I2C/SPI/UART 复用引脚（MSP430G2452 · R02-008） |
| [r02-msp430g2-pinout-009.md](./r02-msp430g2-pinout-009.md) | 引脚映射 | msp430g2 | 板载 LED 与按键引脚 | MSP430G2 LaunchPad 引脚映射速查表：板载 LED 与按键引脚（MSP430G2231 · R02-009） |
| [r02-msp430g2-pinout-010.md](./r02-msp430g2-pinout-010.md) | 引脚映射 | msp430g2 | 电源、地与去耦引脚 | MSP430G2 LaunchPad 引脚映射速查表：电源、地与去耦引脚（MSP430G2955 · R02-010） |
| [r02-msp430g2-pinout-011.md](./r02-msp430g2-pinout-011.md) | 引脚映射 | msp430g2 | 晶振与时钟引脚 | MSP430G2 LaunchPad 引脚映射速查表：晶振与时钟引脚（MSP-EXP430G2ET（MSP430G2553） · R02-011） |
| [r02-msp430g2-periph-001.md](./r02-msp430g2-periph-001.md) | 外设/寄存器 | msp430g2 | Timer_A/B CCR 与 OUTMOD 配置 | MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP-EXP430G2ET（MSP430G2553） · R02-001） |
| [r02-msp430g2-periph-002.md](./r02-msp430g2-periph-002.md) | 外设/寄存器 | msp430g2 | Timer_B 影子寄存器与故障保护 | MSP430G2 LaunchPad 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430G2553（DIP-20） · R02-002） |
| [r02-msp430g2-periph-003.md](./r02-msp430g2-periph-003.md) | 外设/寄存器 | msp430g2 | 低功耗模式与唤醒寄存器 | MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430G2452 · R02-003） |
| [r02-msp430g2-periph-004.md](./r02-msp430g2-periph-004.md) | 外设/寄存器 | msp430g2 | WDTCTL 看门狗寄存器 | MSP430G2 LaunchPad 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430G2231 · R02-004） |
| [r02-msp430g2-periph-005.md](./r02-msp430g2-periph-005.md) | 外设/寄存器 | msp430g2 | 外设时钟使能与复位 | MSP430G2 LaunchPad 外设/寄存器速查表：外设时钟使能与复位（MSP430G2955 · R02-005） |
| [r02-msp430g2-periph-006.md](./r02-msp430g2-periph-006.md) | 外设/寄存器 | msp430g2 | PxSEL/PxSEL0/PxSEL1 复用寄存器 | MSP430G2 LaunchPad 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP-EXP430G2ET（MSP430G2553） · R02-006） |
| [r02-msp430g2-periph-007.md](./r02-msp430g2-periph-007.md) | 外设/寄存器 | msp430g2 | Timer_A/B 捕获与编码器模式 | MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430G2553（DIP-20） · R02-007） |
| [r02-msp430g2-periph-008.md](./r02-msp430g2-periph-008.md) | 外设/寄存器 | msp430g2 | ADC/比较器触发与采样寄存器 | MSP430G2 LaunchPad 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP430G2452 · R02-008） |
| [r02-msp430g2-periph-009.md](./r02-msp430g2-periph-009.md) | 外设/寄存器 | msp430g2 | RTC_A/C 与 LPM 定时 | MSP430G2 LaunchPad 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MSP430G2231 · R02-009） |
| [r02-msp430g2-periph-010.md](./r02-msp430g2-periph-010.md) | 外设/寄存器 | msp430g2 | DMA 与 Timer_A/B 触发联动 | MSP430G2 LaunchPad 外设/寄存器速查表：DMA 与 Timer_A/B 触发联动（MSP430G2955 · R02-010） |
| [r02-msp430g2-periph-011.md](./r02-msp430g2-periph-011.md) | 外设/寄存器 | msp430g2 | 中断优先级与向量表配置 | MSP430G2 LaunchPad 外设/寄存器速查表：中断优先级与向量表配置（MSP-EXP430G2ET（MSP430G2553） · R02-011） |
| [r02-msp430g2-wiring-001.md](./r02-msp430g2-wiring-001.md) | 模块接线 | msp430g2 | 光敏/LDR 与 ADC 分压 | MSP430G2 LaunchPad 模块接线速查表：光敏/LDR 与 ADC 分压（MSP-EXP430G2ET（MSP430G2553） · R02-001） |
| [r02-msp430g2-wiring-002.md](./r02-msp430g2-wiring-002.md) | 模块接线 | msp430g2 | 1-Wire DS18B20 温度传感器 | MSP430G2 LaunchPad 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430G2553（DIP-20） · R02-002） |
| [r02-msp430g2-wiring-003.md](./r02-msp430g2-wiring-003.md) | 模块接线 | msp430g2 | 电机驱动 A4988/TB6612 | MSP430G2 LaunchPad 模块接线速查表：电机驱动 A4988/TB6612（MSP430G2452 · R02-003） |
| [r02-msp430g2-wiring-004.md](./r02-msp430g2-wiring-004.md) | 模块接线 | msp430g2 | 旋转编码器 + 定时器正交解码 | MSP430G2 LaunchPad 模块接线速查表：旋转编码器 + 定时器正交解码（MSP430G2231 · R02-004） |
| [r02-msp430g2-wiring-005.md](./r02-msp430g2-wiring-005.md) | 模块接线 | msp430g2 | 中断按键与低功耗唤醒 | MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒（MSP430G2955 · R02-005） |
| [r02-msp430g2-wiring-006.md](./r02-msp430g2-wiring-006.md) | 模块接线 | msp430g2 | 多模块共地与电源分配 | MSP430G2 LaunchPad 模块接线速查表：多模块共地与电源分配（MSP-EXP430G2ET（MSP430G2553） · R02-006） |
| [r02-msp430g2-wiring-007.md](./r02-msp430g2-wiring-007.md) | 模块接线 | msp430g2 | 电平转换 3.3V/5V 模块 | MSP430G2 LaunchPad 模块接线速查表：电平转换 3.3V/5V 模块（MSP430G2553（DIP-20） · R02-007） |
| [r02-msp430g2-toolchain-001.md](./r02-msp430g2-toolchain-001.md) | 工具链命令 | msp430g2 | CMake/Kconfig 配置 | MSP430G2 LaunchPad 工具链命令速查表：CMake/Kconfig 配置（MSP-EXP430G2ET（MSP430G2553） · R02-001） |
| [r02-msp430g2-toolchain-002.md](./r02-msp430g2-toolchain-002.md) | 工具链命令 | msp430g2 | OpenOCD/GDB 脚本 | MSP430G2 LaunchPad 工具链命令速查表：OpenOCD/GDB 脚本（MSP430G2553（DIP-20） · R02-002） |
| [r02-msp430g2-toolchain-003.md](./r02-msp430g2-toolchain-003.md) | 工具链命令 | msp430g2 | USB/串口设备权限排查 | MSP430G2 LaunchPad 工具链命令速查表：USB/串口设备权限排查（MSP430G2452 · R02-003） |
| [r02-msp430g2-toolchain-004.md](./r02-msp430g2-toolchain-004.md) | 工具链命令 | msp430g2 | 批量编译与复现构建 | MSP430G2 LaunchPad 工具链命令速查表：批量编译与复现构建（MSP430G2231 · R02-004） |
| [r02-msp430g2-toolchain-005.md](./r02-msp430g2-toolchain-005.md) | 工具链命令 | msp430g2 | 迁移后的工具链切换 | MSP430G2 LaunchPad 工具链命令速查表：迁移后的工具链切换（MSP430G2955 · R02-005） |
| [r02-msp430g2-toolchain-006.md](./r02-msp430g2-toolchain-006.md) | 工具链命令 | msp430g2 | SDK 安装与版本检查 | MSP430G2 LaunchPad 工具链命令速查表：SDK 安装与版本检查（MSP-EXP430G2ET（MSP430G2553） · R02-006） |
| [r02-msp430g2-toolchain-007.md](./r02-msp430g2-toolchain-007.md) | 工具链命令 | msp430g2 | 目标芯片/板级选择 | MSP430G2 LaunchPad 工具链命令速查表：目标芯片/板级选择（MSP430G2553（DIP-20） · R02-007） |
| [r02-msp430g2-toolchain-008.md](./r02-msp430g2-toolchain-008.md) | 工具链命令 | msp430g2 | 构建与编译命令 | MSP430G2 LaunchPad 工具链命令速查表：构建与编译命令（MSP430G2452 · R02-008） |
| [r02-msp430g2-error-001.md](./r02-msp430g2-error-001.md) | 错误码 | msp430g2 | 复位/跑飞与栈溢出 | MSP430G2 LaunchPad 错误码速查表：复位/跑飞与栈溢出（MSP-EXP430G2ET（MSP430G2553） · R02-001） |
| [r02-msp430g2-error-002.md](./r02-msp430g2-error-002.md) | 错误码 | msp430g2 | GPIO 输出无效/引脚占用 | MSP430G2 LaunchPad 错误码速查表：GPIO 输出无效/引脚占用（MSP430G2553（DIP-20） · R02-002） |
| [r02-msp430g2-error-003.md](./r02-msp430g2-error-003.md) | 错误码 | msp430g2 | 中断不进与中断风暴 | MSP430G2 LaunchPad 错误码速查表：中断不进与中断风暴（MSP430G2452 · R02-003） |
| [r02-msp430g2-error-004.md](./r02-msp430g2-error-004.md) | 错误码 | msp430g2 | 定时器/PWM 无输出 | MSP430G2 LaunchPad 错误码速查表：定时器/PWM 无输出（MSP430G2231 · R02-004） |
| [r02-msp430g2-error-005.md](./r02-msp430g2-error-005.md) | 错误码 | msp430g2 | 时钟/波特率偏差 | MSP430G2 LaunchPad 错误码速查表：时钟/波特率偏差（MSP430G2955 · R02-005） |
| [r02-msp430g2-error-006.md](./r02-msp430g2-error-006.md) | 错误码 | msp430g2 | 低功耗无法唤醒/电流偏高 | MSP430G2 LaunchPad 错误码速查表：低功耗无法唤醒/电流偏高（MSP-EXP430G2ET（MSP430G2553） · R02-006） |
| [r02-msp430g2-error-007.md](./r02-msp430g2-error-007.md) | 错误码 | msp430g2 | 看门狗复位循环 | MSP430G2 LaunchPad 错误码速查表：看门狗复位循环（MSP430G2553（DIP-20） · R02-007） |
| [r02-msp430g2-api-001.md](./r02-msp430g2-api-001.md) | API 对照 | msp430g2 | 低功耗进入与唤醒 API | MSP430G2 LaunchPad API 对照速查表：低功耗进入与唤醒 API（MSP-EXP430G2ET（MSP430G2553） · R02-001） |
| [r02-msp430g2-api-002.md](./r02-msp430g2-api-002.md) | API 对照 | msp430g2 | 看门狗 API | MSP430G2 LaunchPad API 对照速查表：看门狗 API（MSP430G2553（DIP-20） · R02-002） |
| [r02-msp430g2-api-003.md](./r02-msp430g2-api-003.md) | API 对照 | msp430g2 | RTC/低功耗定时 API | MSP430G2 LaunchPad API 对照速查表：RTC/低功耗定时 API（MSP430G2452 · R02-003） |
| [r02-msp430g2-api-004.md](./r02-msp430g2-api-004.md) | API 对照 | msp430g2 | 外设时钟配置 API | MSP430G2 LaunchPad API 对照速查表：外设时钟配置 API（MSP430G2231 · R02-004） |
| [r02-msp430g2-api-005.md](./r02-msp430g2-api-005.md) | API 对照 | msp430g2 | GPIO 复用/引脚配置 API | MSP430G2 LaunchPad API 对照速查表：GPIO 复用/引脚配置 API（MSP430G2955 · R02-005） |
| [r02-msp430g2-api-006.md](./r02-msp430g2-api-006.md) | API 对照 | msp430g2 | 中断使能与优先级 API | MSP430G2 LaunchPad API 对照速查表：中断使能与优先级 API（MSP-EXP430G2ET（MSP430G2553） · R02-006） |
| [r02-msp430g2-porting-001.md](./r02-msp430g2-porting-001.md) | 移植/验证 | msp430g2 | 引脚复用与启动约束迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——引脚复用与启动约束迁移（MSP430F5529 → MSP430G2 LaunchPad · R02-001） |
| [r02-msp430g2-porting-002.md](./r02-msp430g2-porting-002.md) | 移植/验证 | msp430g2 | RTOS/SDK 适配迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32L4/L4+ → MSP430G2 LaunchPad · R02-002） |
| [r02-msp430g2-porting-003.md](./r02-msp430g2-porting-003.md) | 移植/验证 | msp430g2 | 调试引脚与烧录接口迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——调试引脚与烧录接口迁移（MSP430F6xx → MSP430G2 LaunchPad · R02-003） |
| [r02-msp430g2-porting-004.md](./r02-msp430g2-porting-004.md) | 移植/验证 | msp430g2 | RTC/低功耗定时迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——RTC/低功耗定时迁移（ATmega328P → MSP430G2 LaunchPad · R02-004） |
| [r02-msp430g2-porting-005.md](./r02-msp430g2-porting-005.md) | 移植/验证 | msp430g2 | ADC/比较器迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——ADC/比较器迁移（MSP430FR59xx → MSP430G2 LaunchPad · R02-005） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 250 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 6 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| msp430g2 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430f5529 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 5、API 对照 6、移植/验证 5 |
| msp430f5525 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 5、错误码 5、API 对照 5、移植/验证 4 |
| msp430f6xx | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430fr59 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 3、错误码 3、API 对照 3、移植/验证 3 |
| msp430-tools | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 3、API 对照 4、移植/验证 3 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-msp430-tools-pinout-001.md](./r03-msp430-tools-pinout-001.md) | 引脚映射 | msp430-tools | UART：UART 隔离/浪涌保护与共地引脚 | MSP430 工具与低功耗 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（MSP430 GCC 14.2 + mspdebug · R03-001） |
| [r03-msp430-tools-pinout-002.md](./r03-msp430-tools-pinout-002.md) | 引脚映射 | msp430-tools | UART：UART 波特率误差与晶振时钟引脚 | MSP430 工具与低功耗 引脚映射速查表：UART 波特率误差与晶振时钟引脚（TI CCS 20.x + MSP430Ware · R03-002） |
| [r03-msp430-tools-pinout-003.md](./r03-msp430-tools-pinout-003.md) | 引脚映射 | msp430-tools | CAN：CAN TX/RX 收发器引脚与终端电阻 | MSP430 工具与低功耗 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP-FET / eZ-FET · R03-003） |
| [r03-msp430-tools-pinout-004.md](./r03-msp430-tools-pinout-004.md) | 引脚映射 | msp430-tools | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | MSP430 工具与低功耗 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R03-004） |
| [r03-msp430-tools-pinout-005.md](./r03-msp430-tools-pinout-005.md) | 引脚映射 | msp430-tools | CAN：CAN 隔离收发器与共模电感引脚 | MSP430 工具与低功耗 引脚映射速查表：CAN 隔离收发器与共模电感引脚（EnergyTrace 功耗测量 · R03-005） |
| [r03-msp430-tools-pinout-006.md](./r03-msp430-tools-pinout-006.md) | 引脚映射 | msp430-tools | CAN：CAN 位定时与采样点时钟源引脚 | MSP430 工具与低功耗 引脚映射速查表：CAN 位定时与采样点时钟源引脚（MSP430 GCC 14.2 + mspdebug · R03-006） |
| [r03-msp430-tools-periph-001.md](./r03-msp430-tools-periph-001.md) | 外设/寄存器 | msp430-tools | CAN：CAN 2.0B 位定时与帧格式 | MSP430 工具与低功耗 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（MSP430 GCC 14.2 + mspdebug · R03-001） |
| [r03-msp430-tools-periph-002.md](./r03-msp430-tools-periph-002.md) | 外设/寄存器 | msp430-tools | CAN：CAN 收发器待机/使能与唤醒寄存器 | MSP430 工具与低功耗 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（TI CCS 20.x + MSP430Ware · R03-002） |
| [r03-msp430-tools-periph-003.md](./r03-msp430-tools-periph-003.md) | 外设/寄存器 | msp430-tools | I2C：I2C 控制寄存器与 START/STOP 命令序列 | MSP430 工具与低功耗 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（MSP-FET / eZ-FET · R03-003） |
| [r03-msp430-tools-periph-004.md](./r03-msp430-tools-periph-004.md) | 外设/寄存器 | msp430-tools | I2C：I2C 地址寄存器与读写位配置 | MSP430 工具与低功耗 外设/寄存器速查表：I2C 地址寄存器与读写位配置（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R03-004） |
| [r03-msp430-tools-periph-005.md](./r03-msp430-tools-periph-005.md) | 外设/寄存器 | msp430-tools | I2C：I2C 时钟分频/时序寄存器计算 | MSP430 工具与低功耗 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（EnergyTrace 功耗测量 · R03-005） |
| [r03-msp430-tools-periph-006.md](./r03-msp430-tools-periph-006.md) | 外设/寄存器 | msp430-tools | I2C：I2C 状态寄存器与 NACK/仲裁标志 | MSP430 工具与低功耗 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（MSP430 GCC 14.2 + mspdebug · R03-006） |
| [r03-msp430-tools-wiring-001.md](./r03-msp430-tools-wiring-001.md) | 模块接线 | msp430-tools | I2C：I2C 上拉电阻选型与总线电容 | MSP430 工具与低功耗 模块接线速查表：I2C 上拉电阻选型与总线电容（MSP430 GCC 14.2 + mspdebug · R03-001） |
| [r03-msp430-tools-wiring-002.md](./r03-msp430-tools-wiring-002.md) | 模块接线 | msp430-tools | I2C：I2C 逻辑分析仪抓包接线 | MSP430 工具与低功耗 模块接线速查表：I2C 逻辑分析仪抓包接线（TI CCS 20.x + MSP430Ware · R03-002） |
| [r03-msp430-tools-wiring-003.md](./r03-msp430-tools-wiring-003.md) | 模块接线 | msp430-tools | SPI：SPI TFT/OLED 屏模块接线 | MSP430 工具与低功耗 模块接线速查表：SPI TFT/OLED 屏模块接线（MSP-FET / eZ-FET · R03-003） |
| [r03-msp430-tools-toolchain-001.md](./r03-msp430-tools-toolchain-001.md) | 工具链命令 | msp430-tools | SPI：SPI 设备树/spidev 测试命令 | MSP430 工具与低功耗 工具链命令速查表：SPI 设备树/spidev 测试命令（MSP430 GCC 14.2 + mspdebug · R03-001） |
| [r03-msp430-tools-toolchain-002.md](./r03-msp430-tools-toolchain-002.md) | 工具链命令 | msp430-tools | SPI：SPI 错误日志与寄存器 dump 命令 | MSP430 工具与低功耗 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（TI CCS 20.x + MSP430Ware · R03-002） |
| [r03-msp430-tools-toolchain-003.md](./r03-msp430-tools-toolchain-003.md) | 工具链命令 | msp430-tools | UART：UART 串口工具与波特率测试命令 | MSP430 工具与低功耗 工具链命令速查表：UART 串口工具与波特率测试命令（MSP-FET / eZ-FET · R03-003） |
| [r03-msp430-tools-toolchain-004.md](./r03-msp430-tools-toolchain-004.md) | 工具链命令 | msp430-tools | UART：UART 日志捕获与时间戳命令 | MSP430 工具与低功耗 工具链命令速查表：UART 日志捕获与时间戳命令（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R03-004） |
| [r03-msp430-tools-toolchain-005.md](./r03-msp430-tools-toolchain-005.md) | 工具链命令 | msp430-tools | UART：UART 回环/收发压力测试命令 | MSP430 工具与低功耗 工具链命令速查表：UART 回环/收发压力测试命令（EnergyTrace 功耗测量 · R03-005） |
| [r03-msp430-tools-error-001.md](./r03-msp430-tools-error-001.md) | 错误码 | msp430-tools | UART：UART DMA+IDLE 丢帧/分包错误 | MSP430 工具与低功耗 错误码速查表：UART DMA+IDLE 丢帧/分包错误（MSP430 GCC 14.2 + mspdebug · R03-001） |
| [r03-msp430-tools-error-002.md](./r03-msp430-tools-error-002.md) | 错误码 | msp430-tools | UART：UART RS485 方向切换丢包错误 | MSP430 工具与低功耗 错误码速查表：UART RS485 方向切换丢包错误（TI CCS 20.x + MSP430Ware · R03-002） |
| [r03-msp430-tools-error-003.md](./r03-msp430-tools-error-003.md) | 错误码 | msp430-tools | CAN：CAN 无 ACK/错误帧与总线关闭 | MSP430 工具与低功耗 错误码速查表：CAN 无 ACK/错误帧与总线关闭（MSP-FET / eZ-FET · R03-003） |
| [r03-msp430-tools-api-001.md](./r03-msp430-tools-api-001.md) | API 对照 | msp430-tools | CAN：CAN 收发器控制/低功耗 API | MSP430 工具与低功耗 API 对照速查表：CAN 收发器控制/低功耗 API（MSP430 GCC 14.2 + mspdebug · R03-001） |
| [r03-msp430-tools-api-002.md](./r03-msp430-tools-api-002.md) | API 对照 | msp430-tools | CAN：CAN 不同 SDK/协议栈 API 差异 | MSP430 工具与低功耗 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（TI CCS 20.x + MSP430Ware · R03-002） |
| [r03-msp430-tools-api-003.md](./r03-msp430-tools-api-003.md) | API 对照 | msp430-tools | I2C：I2C 主机初始化与写寄存器 API | MSP430 工具与低功耗 API 对照速查表：I2C 主机初始化与写寄存器 API（MSP-FET / eZ-FET · R03-003） |
| [r03-msp430-tools-api-004.md](./r03-msp430-tools-api-004.md) | API 对照 | msp430-tools | I2C：I2C 读寄存器/批量读写 API | MSP430 工具与低功耗 API 对照速查表：I2C 读寄存器/批量读写 API（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R03-004） |
| [r03-msp430-tools-porting-001.md](./r03-msp430-tools-porting-001.md) | 移植/验证 | msp430-tools | I2C：I2C 驱动分层与测试迁移 | MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——I2C 驱动分层与测试迁移（STM32L4/L4+ → MSP430 工具与低功耗 · R03-001） |
| [r03-msp430-tools-porting-002.md](./r03-msp430-tools-porting-002.md) | 移植/验证 | msp430-tools | I2C：I2C 多从机/总线拓扑迁移 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——I2C 多从机/总线拓扑迁移（MSP430FR59xx → MSP430 工具与低功耗 · R03-002） |
| [r03-msp430-tools-porting-003.md](./r03-msp430-tools-porting-003.md) | 移植/验证 | msp430-tools | SPI：SPI 主机/模式配置迁移 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430 工具与低功耗——SPI 主机/模式配置迁移（MSP430G2 LaunchPad → MSP430 工具与低功耗 · R03-003） |
| [r03-msp430f5525-pinout-001.md](./r03-msp430f5525-pinout-001.md) | 引脚映射 | msp430f5525 | I2C：I2C 400kHz/1MHz 模式引脚电气 | MSP430F5525 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（MSP430F5525（LQFP-64） · R03-001） |
| [r03-msp430f5525-pinout-002.md](./r03-msp430f5525-pinout-002.md) | 引脚映射 | msp430f5525 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | MSP430F5525 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（MSP430F552x 系列 · R03-002） |
| [r03-msp430f5525-pinout-003.md](./r03-msp430f5525-pinout-003.md) | 引脚映射 | msp430f5525 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | MSP430F5525 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（MSP430F5524 · R03-003） |
| [r03-msp430f5525-pinout-004.md](./r03-msp430f5525-pinout-004.md) | 引脚映射 | msp430f5525 | SPI：SPI 多从机 CS 引脚与片选扩展 | MSP430F5525 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（MSP430F5528 · R03-004） |
| [r03-msp430f5525-pinout-005.md](./r03-msp430f5525-pinout-005.md) | 引脚映射 | msp430f5525 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | MSP430F5525 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（MSP430F5525 最小系统板 · R03-005） |
| [r03-msp430f5525-pinout-006.md](./r03-msp430f5525-pinout-006.md) | 引脚映射 | msp430f5525 | SPI：SPI DMA 通道与引脚复用 | MSP430F5525 引脚映射速查表：SPI DMA 通道与引脚复用（MSP430F5525（LQFP-64） · R03-006） |
| [r03-msp430f5525-pinout-007.md](./r03-msp430f5525-pinout-007.md) | 引脚映射 | msp430f5525 | SPI：SPI Flash/存储启动占用引脚避让 | MSP430F5525 引脚映射速查表：SPI Flash/存储启动占用引脚避让（MSP430F552x 系列 · R03-007） |
| [r03-msp430f5525-pinout-008.md](./r03-msp430f5525-pinout-008.md) | 引脚映射 | msp430f5525 | SPI：SPI 串联电阻与电平转换引脚 | MSP430F5525 引脚映射速查表：SPI 串联电阻与电平转换引脚（MSP430F5524 · R03-008） |
| [r03-msp430f5525-periph-001.md](./r03-msp430f5525-periph-001.md) | 外设/寄存器 | msp430f5525 | SPI：SPI 四线 QSPI 控制与地址模式 | MSP430F5525 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（MSP430F5525（LQFP-64） · R03-001） |
| [r03-msp430f5525-periph-002.md](./r03-msp430f5525-periph-002.md) | 外设/寄存器 | msp430f5525 | UART：UART 控制寄存器与使能位配置 | MSP430F5525 外设/寄存器速查表：UART 控制寄存器与使能位配置（MSP430F552x 系列 · R03-002） |
| [r03-msp430f5525-periph-003.md](./r03-msp430f5525-periph-003.md) | 外设/寄存器 | msp430f5525 | UART：UART 波特率寄存器与误差计算 | MSP430F5525 外设/寄存器速查表：UART 波特率寄存器与误差计算（MSP430F5524 · R03-003） |
| [r03-msp430f5525-periph-004.md](./r03-msp430f5525-periph-004.md) | 外设/寄存器 | msp430f5525 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | MSP430F5525 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（MSP430F5528 · R03-004） |
| [r03-msp430f5525-periph-005.md](./r03-msp430f5525-periph-005.md) | 外设/寄存器 | msp430f5525 | UART：UART 中断使能与接收/发送中断 | MSP430F5525 外设/寄存器速查表：UART 中断使能与接收/发送中断（MSP430F5525 最小系统板 · R03-005） |
| [r03-msp430f5525-periph-006.md](./r03-msp430f5525-periph-006.md) | 外设/寄存器 | msp430f5525 | UART：UART DMA 与 IDLE 断帧寄存器 | MSP430F5525 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（MSP430F5525（LQFP-64） · R03-006） |
| [r03-msp430f5525-periph-007.md](./r03-msp430f5525-periph-007.md) | 外设/寄存器 | msp430f5525 | UART：UART 硬件流控 RTS/CTS 寄存器 | MSP430F5525 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（MSP430F552x 系列 · R03-007） |
| [r03-msp430f5525-periph-008.md](./r03-msp430f5525-periph-008.md) | 外设/寄存器 | msp430f5525 | UART：UART RS485 方向控制寄存器 | MSP430F5525 外设/寄存器速查表：UART RS485 方向控制寄存器（MSP430F5524 · R03-008） |
| [r03-msp430f5525-wiring-001.md](./r03-msp430f5525-wiring-001.md) | 模块接线 | msp430f5525 | UART：UART 多机通信与地址接线 | MSP430F5525 模块接线速查表：UART 多机通信与地址接线（MSP430F5525（LQFP-64） · R03-001） |
| [r03-msp430f5525-wiring-002.md](./r03-msp430f5525-wiring-002.md) | 模块接线 | msp430f5525 | CAN：CAN 收发器模块与 120Ω 终端 | MSP430F5525 模块接线速查表：CAN 收发器模块与 120Ω 终端（MSP430F552x 系列 · R03-002） |
| [r03-msp430f5525-wiring-003.md](./r03-msp430f5525-wiring-003.md) | 模块接线 | msp430f5525 | CAN：CAN 2.0B 收发器与分裂终端接线 | MSP430F5525 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（MSP430F5524 · R03-003） |
| [r03-msp430f5525-wiring-004.md](./r03-msp430f5525-wiring-004.md) | 模块接线 | msp430f5525 | CAN：CAN 隔离收发器与隔离电源接线 | MSP430F5525 模块接线速查表：CAN 隔离收发器与隔离电源接线（MSP430F5528 · R03-004） |
| [r03-msp430f5525-wiring-005.md](./r03-msp430f5525-wiring-005.md) | 模块接线 | msp430f5525 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | MSP430F5525 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（MSP430F5525 最小系统板 · R03-005） |
| [r03-msp430f5525-toolchain-001.md](./r03-msp430f5525-toolchain-001.md) | 工具链命令 | msp430f5525 | CAN：CAN 固件烧录与回环测试命令 | MSP430F5525 工具链命令速查表：CAN 固件烧录与回环测试命令（MSP430F5525（LQFP-64） · R03-001） |
| [r03-msp430f5525-toolchain-002.md](./r03-msp430f5525-toolchain-002.md) | 工具链命令 | msp430f5525 | I2C：I2C 扫描与寄存器读写命令 | MSP430F5525 工具链命令速查表：I2C 扫描与寄存器读写命令（MSP430F552x 系列 · R03-002） |
| [r03-msp430f5525-toolchain-003.md](./r03-msp430f5525-toolchain-003.md) | 工具链命令 | msp430f5525 | I2C：I2C SDK 初始化与设备探测命令 | MSP430F5525 工具链命令速查表：I2C SDK 初始化与设备探测命令（MSP430F5524 · R03-003） |
| [r03-msp430f5525-toolchain-004.md](./r03-msp430f5525-toolchain-004.md) | 工具链命令 | msp430f5525 | I2C：I2C 时钟/上拉测量与波形捕获 | MSP430F5525 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（MSP430F5528 · R03-004） |
| [r03-msp430f5525-toolchain-005.md](./r03-msp430f5525-toolchain-005.md) | 工具链命令 | msp430f5525 | I2C：I2C 总线恢复 9 时钟命令与脚本 | MSP430F5525 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（MSP430F5525 最小系统板 · R03-005） |
| [r03-msp430f5525-error-001.md](./r03-msp430f5525-error-001.md) | 错误码 | msp430f5525 | I2C：I2C 电平/ESD 导致的随机错误 | MSP430F5525 错误码速查表：I2C 电平/ESD 导致的随机错误（MSP430F5525（LQFP-64） · R03-001） |
| [r03-msp430f5525-error-002.md](./r03-msp430f5525-error-002.md) | 错误码 | msp430f5525 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | MSP430F5525 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（MSP430F552x 系列 · R03-002） |
| [r03-msp430f5525-error-003.md](./r03-msp430f5525-error-003.md) | 错误码 | msp430f5525 | SPI：SPI 片选 CS 错误与 MODF | MSP430F5525 错误码速查表：SPI 片选 CS 错误与 MODF（MSP430F5524 · R03-003） |
| [r03-msp430f5525-error-004.md](./r03-msp430f5525-error-004.md) | 错误码 | msp430f5525 | SPI：SPI 时钟过高/走线导致的误码 | MSP430F5525 错误码速查表：SPI 时钟过高/走线导致的误码（MSP430F5528 · R03-004） |
| [r03-msp430f5525-error-005.md](./r03-msp430f5525-error-005.md) | 错误码 | msp430f5525 | SPI：SPI 接收溢出 OVR 与数据丢失 | MSP430F5525 错误码速查表：SPI 接收溢出 OVR 与数据丢失（MSP430F5525 最小系统板 · R03-005） |
| [r03-msp430f5525-api-001.md](./r03-msp430f5525-api-001.md) | API 对照 | msp430f5525 | SPI：SPI 不同 SDK 版本 API 差异 | MSP430F5525 API 对照速查表：SPI 不同 SDK 版本 API 差异（MSP430F5525（LQFP-64） · R03-001） |
| [r03-msp430f5525-api-002.md](./r03-msp430f5525-api-002.md) | API 对照 | msp430f5525 | UART：UART 初始化与引脚配置 API | MSP430F5525 API 对照速查表：UART 初始化与引脚配置 API（MSP430F552x 系列 · R03-002） |
| [r03-msp430f5525-api-003.md](./r03-msp430f5525-api-003.md) | API 对照 | msp430f5525 | UART：UART 轮询/中断收发 API | MSP430F5525 API 对照速查表：UART 轮询/中断收发 API（MSP430F5524 · R03-003） |
| [r03-msp430f5525-api-004.md](./r03-msp430f5525-api-004.md) | API 对照 | msp430f5525 | UART：UART DMA 收发与空闲检测 API | MSP430F5525 API 对照速查表：UART DMA 收发与空闲检测 API（MSP430F5528 · R03-004） |
| [r03-msp430f5525-api-005.md](./r03-msp430f5525-api-005.md) | API 对照 | msp430f5525 | UART：UART 流控/RS485 方向 API | MSP430F5525 API 对照速查表：UART 流控/RS485 方向 API（MSP430F5525 最小系统板 · R03-005） |
| [r03-msp430f5525-porting-001.md](./r03-msp430f5525-porting-001.md) | 移植/验证 | msp430f5525 | UART：UART 低功耗/LPUART 迁移 | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5525——UART 低功耗/LPUART 迁移（MSP430G2 LaunchPad → MSP430F5525 · R03-001） |
| [r03-msp430f5525-porting-002.md](./r03-msp430f5525-porting-002.md) | 移植/验证 | msp430f5525 | CAN：CAN 控制器/BTR 位定时迁移 | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5525——CAN 控制器/BTR 位定时迁移（MSP430G2 LaunchPad → MSP430F5525 · R03-002） |
| [r03-msp430f5525-porting-003.md](./r03-msp430f5525-porting-003.md) | 移植/验证 | msp430f5525 | CAN：CAN 过滤器/邮箱/FIFO 迁移 | MSP430F5525 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5525——CAN 过滤器/邮箱/FIFO 迁移（STM32L4/L4+ → MSP430F5525 · R03-003） |
| [r03-msp430f5525-porting-004.md](./r03-msp430f5525-porting-004.md) | 移植/验证 | msp430f5525 | CAN：CAN 收发器/终端/隔离迁移 | MSP430F5525 移植/验证速查表：从 ATmega328P 迁到 MSP430F5525——CAN 收发器/终端/隔离迁移（ATmega328P → MSP430F5525 · R03-004） |
| [r03-msp430f5529-pinout-001.md](./r03-msp430f5529-pinout-001.md) | 引脚映射 | msp430f5529 | I2C：I2C 总线电容与上拉电阻核算 | MSP430F5529 引脚映射速查表：I2C 总线电容与上拉电阻核算（MSP-EXP430F5529LP LaunchPad · R03-001） |
| [r03-msp430f5529-pinout-002.md](./r03-msp430f5529-pinout-002.md) | 引脚映射 | msp430f5529 | I2C：I2C 400kHz/1MHz 模式引脚电气 | MSP430F5529 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（MSP430F5529（80-pin LQFP） · R03-002） |
| [r03-msp430f5529-pinout-003.md](./r03-msp430f5529-pinout-003.md) | 引脚映射 | msp430f5529 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | MSP430F5529 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（MSP430F5528 · R03-003） |
| [r03-msp430f5529-pinout-004.md](./r03-msp430f5529-pinout-004.md) | 引脚映射 | msp430f5529 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | MSP430F5529 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（MSP430F5529 LaunchPad 侧排针 · R03-004） |
| [r03-msp430f5529-pinout-005.md](./r03-msp430f5529-pinout-005.md) | 引脚映射 | msp430f5529 | SPI：SPI 多从机 CS 引脚与片选扩展 | MSP430F5529 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（MSP430F5529 USB 板 · R03-005） |
| [r03-msp430f5529-pinout-006.md](./r03-msp430f5529-pinout-006.md) | 引脚映射 | msp430f5529 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | MSP430F5529 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（MSP-EXP430F5529LP LaunchPad · R03-006） |
| [r03-msp430f5529-pinout-007.md](./r03-msp430f5529-pinout-007.md) | 引脚映射 | msp430f5529 | SPI：SPI DMA 通道与引脚复用 | MSP430F5529 引脚映射速查表：SPI DMA 通道与引脚复用（MSP430F5529（80-pin LQFP） · R03-007） |
| [r03-msp430f5529-pinout-008.md](./r03-msp430f5529-pinout-008.md) | 引脚映射 | msp430f5529 | SPI：SPI Flash/存储启动占用引脚避让 | MSP430F5529 引脚映射速查表：SPI Flash/存储启动占用引脚避让（MSP430F5528 · R03-008） |
| [r03-msp430f5529-pinout-009.md](./r03-msp430f5529-pinout-009.md) | 引脚映射 | msp430f5529 | SPI：SPI 串联电阻与电平转换引脚 | MSP430F5529 引脚映射速查表：SPI 串联电阻与电平转换引脚（MSP430F5529 LaunchPad 侧排针 · R03-009） |
| [r03-msp430f5529-periph-001.md](./r03-msp430f5529-periph-001.md) | 外设/寄存器 | msp430f5529 | SPI：SPI CRC/校验与错误标志寄存器 | MSP430F5529 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（MSP-EXP430F5529LP LaunchPad · R03-001） |
| [r03-msp430f5529-periph-002.md](./r03-msp430f5529-periph-002.md) | 外设/寄存器 | msp430f5529 | SPI：SPI 四线 QSPI 控制与地址模式 | MSP430F5529 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（MSP430F5529（80-pin LQFP） · R03-002） |
| [r03-msp430f5529-periph-003.md](./r03-msp430f5529-periph-003.md) | 外设/寄存器 | msp430f5529 | UART：UART 控制寄存器与使能位配置 | MSP430F5529 外设/寄存器速查表：UART 控制寄存器与使能位配置（MSP430F5528 · R03-003） |
| [r03-msp430f5529-periph-004.md](./r03-msp430f5529-periph-004.md) | 外设/寄存器 | msp430f5529 | UART：UART 波特率寄存器与误差计算 | MSP430F5529 外设/寄存器速查表：UART 波特率寄存器与误差计算（MSP430F5529 LaunchPad 侧排针 · R03-004） |
| [r03-msp430f5529-periph-005.md](./r03-msp430f5529-periph-005.md) | 外设/寄存器 | msp430f5529 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | MSP430F5529 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（MSP430F5529 USB 板 · R03-005） |
| [r03-msp430f5529-periph-006.md](./r03-msp430f5529-periph-006.md) | 外设/寄存器 | msp430f5529 | UART：UART 中断使能与接收/发送中断 | MSP430F5529 外设/寄存器速查表：UART 中断使能与接收/发送中断（MSP-EXP430F5529LP LaunchPad · R03-006） |
| [r03-msp430f5529-periph-007.md](./r03-msp430f5529-periph-007.md) | 外设/寄存器 | msp430f5529 | UART：UART DMA 与 IDLE 断帧寄存器 | MSP430F5529 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（MSP430F5529（80-pin LQFP） · R03-007） |
| [r03-msp430f5529-periph-008.md](./r03-msp430f5529-periph-008.md) | 外设/寄存器 | msp430f5529 | UART：UART 硬件流控 RTS/CTS 寄存器 | MSP430F5529 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（MSP430F5528 · R03-008） |
| [r03-msp430f5529-periph-009.md](./r03-msp430f5529-periph-009.md) | 外设/寄存器 | msp430f5529 | UART：UART RS485 方向控制寄存器 | MSP430F5529 外设/寄存器速查表：UART RS485 方向控制寄存器（MSP430F5529 LaunchPad 侧排针 · R03-009） |
| [r03-msp430f5529-wiring-001.md](./r03-msp430f5529-wiring-001.md) | 模块接线 | msp430f5529 | UART：UART 逻辑分析仪解码接线 | MSP430F5529 模块接线速查表：UART 逻辑分析仪解码接线（MSP-EXP430F5529LP LaunchPad · R03-001） |
| [r03-msp430f5529-wiring-002.md](./r03-msp430f5529-wiring-002.md) | 模块接线 | msp430f5529 | UART：UART 多机通信与地址接线 | MSP430F5529 模块接线速查表：UART 多机通信与地址接线（MSP430F5529（80-pin LQFP） · R03-002） |
| [r03-msp430f5529-wiring-003.md](./r03-msp430f5529-wiring-003.md) | 模块接线 | msp430f5529 | CAN：CAN 收发器模块与 120Ω 终端 | MSP430F5529 模块接线速查表：CAN 收发器模块与 120Ω 终端（MSP430F5528 · R03-003） |
| [r03-msp430f5529-wiring-004.md](./r03-msp430f5529-wiring-004.md) | 模块接线 | msp430f5529 | CAN：CAN 2.0B 收发器与分裂终端接线 | MSP430F5529 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（MSP430F5529 LaunchPad 侧排针 · R03-004） |
| [r03-msp430f5529-wiring-005.md](./r03-msp430f5529-wiring-005.md) | 模块接线 | msp430f5529 | CAN：CAN 隔离收发器与隔离电源接线 | MSP430F5529 模块接线速查表：CAN 隔离收发器与隔离电源接线（MSP430F5529 USB 板 · R03-005） |
| [r03-msp430f5529-toolchain-001.md](./r03-msp430f5529-toolchain-001.md) | 工具链命令 | msp430f5529 | CAN：CAN 日志回放与总线负载测试 | MSP430F5529 工具链命令速查表：CAN 日志回放与总线负载测试（MSP-EXP430F5529LP LaunchPad · R03-001） |
| [r03-msp430f5529-toolchain-002.md](./r03-msp430f5529-toolchain-002.md) | 工具链命令 | msp430f5529 | CAN：CAN 固件烧录与回环测试命令 | MSP430F5529 工具链命令速查表：CAN 固件烧录与回环测试命令（MSP430F5529（80-pin LQFP） · R03-002） |
| [r03-msp430f5529-toolchain-003.md](./r03-msp430f5529-toolchain-003.md) | 工具链命令 | msp430f5529 | I2C：I2C 扫描与寄存器读写命令 | MSP430F5529 工具链命令速查表：I2C 扫描与寄存器读写命令（MSP430F5528 · R03-003） |
| [r03-msp430f5529-toolchain-004.md](./r03-msp430f5529-toolchain-004.md) | 工具链命令 | msp430f5529 | I2C：I2C SDK 初始化与设备探测命令 | MSP430F5529 工具链命令速查表：I2C SDK 初始化与设备探测命令（MSP430F5529 LaunchPad 侧排针 · R03-004） |
| [r03-msp430f5529-toolchain-005.md](./r03-msp430f5529-toolchain-005.md) | 工具链命令 | msp430f5529 | I2C：I2C 时钟/上拉测量与波形捕获 | MSP430F5529 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（MSP430F5529 USB 板 · R03-005） |
| [r03-msp430f5529-toolchain-006.md](./r03-msp430f5529-toolchain-006.md) | 工具链命令 | msp430f5529 | I2C：I2C 总线恢复 9 时钟命令与脚本 | MSP430F5529 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（MSP-EXP430F5529LP LaunchPad · R03-006） |
| [r03-msp430f5529-error-001.md](./r03-msp430f5529-error-001.md) | 错误码 | msp430f5529 | I2C：I2C DMA/中断标志未清错误 | MSP430F5529 错误码速查表：I2C DMA/中断标志未清错误（MSP-EXP430F5529LP LaunchPad · R03-001） |
| [r03-msp430f5529-error-002.md](./r03-msp430f5529-error-002.md) | 错误码 | msp430f5529 | I2C：I2C 电平/ESD 导致的随机错误 | MSP430F5529 错误码速查表：I2C 电平/ESD 导致的随机错误（MSP430F5529（80-pin LQFP） · R03-002） |
| [r03-msp430f5529-error-003.md](./r03-msp430f5529-error-003.md) | 错误码 | msp430f5529 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | MSP430F5529 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（MSP430F5528 · R03-003） |
| [r03-msp430f5529-error-004.md](./r03-msp430f5529-error-004.md) | 错误码 | msp430f5529 | SPI：SPI 片选 CS 错误与 MODF | MSP430F5529 错误码速查表：SPI 片选 CS 错误与 MODF（MSP430F5529 LaunchPad 侧排针 · R03-004） |
| [r03-msp430f5529-error-005.md](./r03-msp430f5529-error-005.md) | 错误码 | msp430f5529 | SPI：SPI 时钟过高/走线导致的误码 | MSP430F5529 错误码速查表：SPI 时钟过高/走线导致的误码（MSP430F5529 USB 板 · R03-005） |
| [r03-msp430f5529-api-001.md](./r03-msp430f5529-api-001.md) | API 对照 | msp430f5529 | SPI：SPI 从机模式 API | MSP430F5529 API 对照速查表：SPI 从机模式 API（MSP-EXP430F5529LP LaunchPad · R03-001） |
| [r03-msp430f5529-api-002.md](./r03-msp430f5529-api-002.md) | API 对照 | msp430f5529 | SPI：SPI 不同 SDK 版本 API 差异 | MSP430F5529 API 对照速查表：SPI 不同 SDK 版本 API 差异（MSP430F5529（80-pin LQFP） · R03-002） |
| [r03-msp430f5529-api-003.md](./r03-msp430f5529-api-003.md) | API 对照 | msp430f5529 | UART：UART 初始化与引脚配置 API | MSP430F5529 API 对照速查表：UART 初始化与引脚配置 API（MSP430F5528 · R03-003） |
| [r03-msp430f5529-api-004.md](./r03-msp430f5529-api-004.md) | API 对照 | msp430f5529 | UART：UART 轮询/中断收发 API | MSP430F5529 API 对照速查表：UART 轮询/中断收发 API（MSP430F5529 LaunchPad 侧排针 · R03-004） |
| [r03-msp430f5529-api-005.md](./r03-msp430f5529-api-005.md) | API 对照 | msp430f5529 | UART：UART DMA 收发与空闲检测 API | MSP430F5529 API 对照速查表：UART DMA 收发与空闲检测 API（MSP430F5529 USB 板 · R03-005） |
| [r03-msp430f5529-api-006.md](./r03-msp430f5529-api-006.md) | API 对照 | msp430f5529 | UART：UART 流控/RS485 方向 API | MSP430F5529 API 对照速查表：UART 流控/RS485 方向 API（MSP-EXP430F5529LP LaunchPad · R03-006） |
| [r03-msp430f5529-porting-001.md](./r03-msp430f5529-porting-001.md) | 移植/验证 | msp430f5529 | UART：UART 自动下载/调试口迁移 | MSP430F5529 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5529——UART 自动下载/调试口迁移（MSP430F6xx → MSP430F5529 · R03-001） |
| [r03-msp430f5529-porting-002.md](./r03-msp430f5529-porting-002.md) | 移植/验证 | msp430f5529 | UART：UART 低功耗/LPUART 迁移 | MSP430F5529 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5529——UART 低功耗/LPUART 迁移（MSP430F6xx → MSP430F5529 · R03-002） |
| [r03-msp430f5529-porting-003.md](./r03-msp430f5529-porting-003.md) | 移植/验证 | msp430f5529 | CAN：CAN 控制器/BTR 位定时迁移 | MSP430F5529 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5529——CAN 控制器/BTR 位定时迁移（STM32L4/L4+ → MSP430F5529 · R03-003） |
| [r03-msp430f5529-porting-004.md](./r03-msp430f5529-porting-004.md) | 移植/验证 | msp430f5529 | CAN：CAN 过滤器/邮箱/FIFO 迁移 | MSP430F5529 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5529——CAN 过滤器/邮箱/FIFO 迁移（STM32L4/L4+ → MSP430F5529 · R03-004） |
| [r03-msp430f5529-porting-005.md](./r03-msp430f5529-porting-005.md) | 移植/验证 | msp430f5529 | CAN：CAN 收发器/终端/隔离迁移 | MSP430F5529 移植/验证速查表：从 MSP430F5525 迁到 MSP430F5529——CAN 收发器/终端/隔离迁移（MSP430F5525 → MSP430F5529 · R03-005） |
| [r03-msp430f6xx-pinout-001.md](./r03-msp430f6xx-pinout-001.md) | 引脚映射 | msp430f6xx | SPI：SPI 菊花链与移位寄存器接线引脚 | MSP430F6xx 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（MSP430F6736（100-pin） · R03-001） |
| [r03-msp430f6xx-pinout-002.md](./r03-msp430f6xx-pinout-002.md) | 引脚映射 | msp430f6xx | UART：UART TX/RX 交叉与调试串口引脚 | MSP430F6xx 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（MSP430F6726 · R03-002） |
| [r03-msp430f6xx-pinout-003.md](./r03-msp430f6xx-pinout-003.md) | 引脚映射 | msp430f6xx | UART：UART RTS/CTS 硬件流控引脚 | MSP430F6xx 引脚映射速查表：UART RTS/CTS 硬件流控引脚（MSP430F67641 · R03-003） |
| [r03-msp430f6xx-pinout-004.md](./r03-msp430f6xx-pinout-004.md) | 引脚映射 | msp430f6xx | UART：UART RS232/RS485 收发器与方向引脚 | MSP430F6xx 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（MSP430F6779 · R03-004） |
| [r03-msp430f6xx-pinout-005.md](./r03-msp430f6xx-pinout-005.md) | 引脚映射 | msp430f6xx | UART：UART 自动下载与 BOOT 控制引脚 | MSP430F6xx 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（MSP430F6xx 评估板 · R03-005） |
| [r03-msp430f6xx-pinout-006.md](./r03-msp430f6xx-pinout-006.md) | 引脚映射 | msp430f6xx | UART：LPUART/低功耗串口引脚与唤醒 | MSP430F6xx 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（MSP430F6736（100-pin） · R03-006） |
| [r03-msp430f6xx-pinout-007.md](./r03-msp430f6xx-pinout-007.md) | 引脚映射 | msp430f6xx | UART：UART 多实例复用与引脚重映射 | MSP430F6xx 引脚映射速查表：UART 多实例复用与引脚重映射（MSP430F6726 · R03-007） |
| [r03-msp430f6xx-pinout-008.md](./r03-msp430f6xx-pinout-008.md) | 引脚映射 | msp430f6xx | UART：UART 隔离/浪涌保护与共地引脚 | MSP430F6xx 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（MSP430F67641 · R03-008） |
| [r03-msp430f6xx-pinout-009.md](./r03-msp430f6xx-pinout-009.md) | 引脚映射 | msp430f6xx | UART：UART 波特率误差与晶振时钟引脚 | MSP430F6xx 引脚映射速查表：UART 波特率误差与晶振时钟引脚（MSP430F6779 · R03-009） |
| [r03-msp430f6xx-pinout-010.md](./r03-msp430f6xx-pinout-010.md) | 引脚映射 | msp430f6xx | CAN：CAN TX/RX 收发器引脚与终端电阻 | MSP430F6xx 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP430F6xx 评估板 · R03-010） |
| [r03-msp430f6xx-pinout-011.md](./r03-msp430f6xx-pinout-011.md) | 引脚映射 | msp430f6xx | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | MSP430F6xx 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（MSP430F6736（100-pin） · R03-011） |
| [r03-msp430f6xx-periph-001.md](./r03-msp430f6xx-periph-001.md) | 外设/寄存器 | msp430f6xx | UART：LPUART 低功耗时钟与唤醒寄存器 | MSP430F6xx 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（MSP430F6736（100-pin） · R03-001） |
| [r03-msp430f6xx-periph-002.md](./r03-msp430f6xx-periph-002.md) | 外设/寄存器 | msp430f6xx | CAN：CAN 模式寄存器与初始化/正常模式 | MSP430F6xx 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（MSP430F6726 · R03-002） |
| [r03-msp430f6xx-periph-003.md](./r03-msp430f6xx-periph-003.md) | 外设/寄存器 | msp430f6xx | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | MSP430F6xx 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（MSP430F67641 · R03-003） |
| [r03-msp430f6xx-periph-004.md](./r03-msp430f6xx-periph-004.md) | 外设/寄存器 | msp430f6xx | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | MSP430F6xx 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（MSP430F6779 · R03-004） |
| [r03-msp430f6xx-periph-005.md](./r03-msp430f6xx-periph-005.md) | 外设/寄存器 | msp430f6xx | CAN：CAN 接收过滤器与 FIFO 寄存器 | MSP430F6xx 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（MSP430F6xx 评估板 · R03-005） |
| [r03-msp430f6xx-periph-006.md](./r03-msp430f6xx-periph-006.md) | 外设/寄存器 | msp430f6xx | CAN：CAN 中断使能与错误状态寄存器 | MSP430F6xx 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（MSP430F6736（100-pin） · R03-006） |
| [r03-msp430f6xx-periph-007.md](./r03-msp430f6xx-periph-007.md) | 外设/寄存器 | msp430f6xx | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | MSP430F6xx 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（MSP430F6726 · R03-007） |
| [r03-msp430f6xx-periph-008.md](./r03-msp430f6xx-periph-008.md) | 外设/寄存器 | msp430f6xx | CAN：CAN 2.0B 位定时与帧格式 | MSP430F6xx 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（MSP430F67641 · R03-008） |
| [r03-msp430f6xx-periph-009.md](./r03-msp430f6xx-periph-009.md) | 外设/寄存器 | msp430f6xx | CAN：CAN 收发器待机/使能与唤醒寄存器 | MSP430F6xx 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（MSP430F6779 · R03-009） |
| [r03-msp430f6xx-periph-010.md](./r03-msp430f6xx-periph-010.md) | 外设/寄存器 | msp430f6xx | I2C：I2C 控制寄存器与 START/STOP 命令序列 | MSP430F6xx 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（MSP430F6xx 评估板 · R03-010） |
| [r03-msp430f6xx-periph-011.md](./r03-msp430f6xx-periph-011.md) | 外设/寄存器 | msp430f6xx | I2C：I2C 地址寄存器与读写位配置 | MSP430F6xx 外设/寄存器速查表：I2C 地址寄存器与读写位配置（MSP430F6736（100-pin） · R03-011） |
| [r03-msp430f6xx-wiring-001.md](./r03-msp430f6xx-wiring-001.md) | 模块接线 | msp430f6xx | CAN：CAN 唤醒/待机控制脚接线 | MSP430F6xx 模块接线速查表：CAN 唤醒/待机控制脚接线（MSP430F6736（100-pin） · R03-001） |
| [r03-msp430f6xx-wiring-002.md](./r03-msp430f6xx-wiring-002.md) | 模块接线 | msp430f6xx | I2C：I2C OLED/传感器模块接线与上拉 | MSP430F6xx 模块接线速查表：I2C OLED/传感器模块接线与上拉（MSP430F6726 · R03-002） |
| [r03-msp430f6xx-wiring-003.md](./r03-msp430f6xx-wiring-003.md) | 模块接线 | msp430f6xx | I2C：I2C 多从机并联与地址冲突 | MSP430F6xx 模块接线速查表：I2C 多从机并联与地址冲突（MSP430F67641 · R03-003） |
| [r03-msp430f6xx-wiring-004.md](./r03-msp430f6xx-wiring-004.md) | 模块接线 | msp430f6xx | I2C：I2C 电平转换模块 3.3V/5V 接线 | MSP430F6xx 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（MSP430F6779 · R03-004） |
| [r03-msp430f6xx-wiring-005.md](./r03-msp430f6xx-wiring-005.md) | 模块接线 | msp430f6xx | I2C：I2C 长线延长器/缓冲器接线 | MSP430F6xx 模块接线速查表：I2C 长线延长器/缓冲器接线（MSP430F6xx 评估板 · R03-005） |
| [r03-msp430f6xx-wiring-006.md](./r03-msp430f6xx-wiring-006.md) | 模块接线 | msp430f6xx | I2C：I2C 隔离器与共地处理 | MSP430F6xx 模块接线速查表：I2C 隔离器与共地处理（MSP430F6736（100-pin） · R03-006） |
| [r03-msp430f6xx-wiring-007.md](./r03-msp430f6xx-wiring-007.md) | 模块接线 | msp430f6xx | I2C：I2C 时钟拉伸模块与挂死恢复 | MSP430F6xx 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（MSP430F6726 · R03-007） |
| [r03-msp430f6xx-toolchain-001.md](./r03-msp430f6xx-toolchain-001.md) | 工具链命令 | msp430f6xx | I2C：I2C 超时/错误码回归测试命令 | MSP430F6xx 工具链命令速查表：I2C 超时/错误码回归测试命令（MSP430F6736（100-pin） · R03-001） |
| [r03-msp430f6xx-toolchain-002.md](./r03-msp430f6xx-toolchain-002.md) | 工具链命令 | msp430f6xx | SPI：SPI 回环/读写测试命令 | MSP430F6xx 工具链命令速查表：SPI 回环/读写测试命令（MSP430F6726 · R03-002） |
| [r03-msp430f6xx-toolchain-003.md](./r03-msp430f6xx-toolchain-003.md) | 工具链命令 | msp430f6xx | SPI：SPI SDK 主机初始化与传输命令 | MSP430F6xx 工具链命令速查表：SPI SDK 主机初始化与传输命令（MSP430F67641 · R03-003） |
| [r03-msp430f6xx-toolchain-004.md](./r03-msp430f6xx-toolchain-004.md) | 工具链命令 | msp430f6xx | SPI：SPI 逻辑分析仪模式解码命令 | MSP430F6xx 工具链命令速查表：SPI 逻辑分析仪模式解码命令（MSP430F6779 · R03-004） |
| [r03-msp430f6xx-toolchain-005.md](./r03-msp430f6xx-toolchain-005.md) | 工具链命令 | msp430f6xx | SPI：SPI Flash ID/读写擦除命令 | MSP430F6xx 工具链命令速查表：SPI Flash ID/读写擦除命令（MSP430F6xx 评估板 · R03-005） |
| [r03-msp430f6xx-toolchain-006.md](./r03-msp430f6xx-toolchain-006.md) | 工具链命令 | msp430f6xx | SPI：SPI 时钟/CS 波形与示波器测量 | MSP430F6xx 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（MSP430F6736（100-pin） · R03-006） |
| [r03-msp430f6xx-toolchain-007.md](./r03-msp430f6xx-toolchain-007.md) | 工具链命令 | msp430f6xx | SPI：SPI DMA 吞吐测试与性能命令 | MSP430F6xx 工具链命令速查表：SPI DMA 吞吐测试与性能命令（MSP430F6726 · R03-007） |
| [r03-msp430f6xx-toolchain-008.md](./r03-msp430f6xx-toolchain-008.md) | 工具链命令 | msp430f6xx | SPI：SPI 设备树/spidev 测试命令 | MSP430F6xx 工具链命令速查表：SPI 设备树/spidev 测试命令（MSP430F67641 · R03-008） |
| [r03-msp430f6xx-error-001.md](./r03-msp430f6xx-error-001.md) | 错误码 | msp430f6xx | SPI：SPI 电平转换/供电导致读回 0xFF | MSP430F6xx 错误码速查表：SPI 电平转换/供电导致读回 0xFF（MSP430F6736（100-pin） · R03-001） |
| [r03-msp430f6xx-error-002.md](./r03-msp430f6xx-error-002.md) | 错误码 | msp430f6xx | UART：UART 帧错误 FE/噪声 NE 错误 | MSP430F6xx 错误码速查表：UART 帧错误 FE/噪声 NE 错误（MSP430F6726 · R03-002） |
| [r03-msp430f6xx-error-003.md](./r03-msp430f6xx-error-003.md) | 错误码 | msp430f6xx | UART：UART 溢出 ORE/接收丢失 | MSP430F6xx 错误码速查表：UART 溢出 ORE/接收丢失（MSP430F67641 · R03-003） |
| [r03-msp430f6xx-error-004.md](./r03-msp430f6xx-error-004.md) | 错误码 | msp430f6xx | UART：UART 校验错误 PE 与配置不匹配 | MSP430F6xx 错误码速查表：UART 校验错误 PE 与配置不匹配（MSP430F6779 · R03-004） |
| [r03-msp430f6xx-error-005.md](./r03-msp430f6xx-error-005.md) | 错误码 | msp430f6xx | UART：UART 波特率误差/乱码错误 | MSP430F6xx 错误码速查表：UART 波特率误差/乱码错误（MSP430F6xx 评估板 · R03-005） |
| [r03-msp430f6xx-error-006.md](./r03-msp430f6xx-error-006.md) | 错误码 | msp430f6xx | UART：UART TX/RX 接反/未共地错误 | MSP430F6xx 错误码速查表：UART TX/RX 接反/未共地错误（MSP430F6736（100-pin） · R03-006） |
| [r03-msp430f6xx-error-007.md](./r03-msp430f6xx-error-007.md) | 错误码 | msp430f6xx | UART：UART 流控 CTS 阻塞/死锁 | MSP430F6xx 错误码速查表：UART 流控 CTS 阻塞/死锁（MSP430F6726 · R03-007） |
| [r03-msp430f6xx-api-001.md](./r03-msp430f6xx-api-001.md) | API 对照 | msp430f6xx | UART：UART 不同 SDK 版本 API 差异 | MSP430F6xx API 对照速查表：UART 不同 SDK 版本 API 差异（MSP430F6736（100-pin） · R03-001） |
| [r03-msp430f6xx-api-002.md](./r03-msp430f6xx-api-002.md) | API 对照 | msp430f6xx | CAN：CAN 控制器初始化与位定时 API | MSP430F6xx API 对照速查表：CAN 控制器初始化与位定时 API（MSP430F6726 · R03-002） |
| [r03-msp430f6xx-api-003.md](./r03-msp430f6xx-api-003.md) | API 对照 | msp430f6xx | CAN：CAN 报文发送 API | MSP430F6xx API 对照速查表：CAN 报文发送 API（MSP430F67641 · R03-003） |
| [r03-msp430f6xx-api-004.md](./r03-msp430f6xx-api-004.md) | API 对照 | msp430f6xx | CAN：CAN 报文接收与过滤器 API | MSP430F6xx API 对照速查表：CAN 报文接收与过滤器 API（MSP430F6779 · R03-004） |
| [r03-msp430f6xx-api-005.md](./r03-msp430f6xx-api-005.md) | API 对照 | msp430f6xx | CAN：CAN 中断/回调与错误处理 API | MSP430F6xx API 对照速查表：CAN 中断/回调与错误处理 API（MSP430F6xx 评估板 · R03-005） |
| [r03-msp430f6xx-api-006.md](./r03-msp430f6xx-api-006.md) | API 对照 | msp430f6xx | CAN：CAN 错误状态/恢复 API | MSP430F6xx API 对照速查表：CAN 错误状态/恢复 API（MSP430F6736（100-pin） · R03-006） |
| [r03-msp430f6xx-porting-001.md](./r03-msp430f6xx-porting-001.md) | 移植/验证 | msp430f6xx | CAN：CAN 错误恢复/总线关闭迁移 | MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——CAN 错误恢复/总线关闭迁移（ATmega328P → MSP430F6xx · R03-001） |
| [r03-msp430f6xx-porting-002.md](./r03-msp430f6xx-porting-002.md) | 移植/验证 | msp430f6xx | I2C：I2C 主机 API/寄存器迁移 | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——I2C 主机 API/寄存器迁移（MSP430F5529 → MSP430F6xx · R03-002） |
| [r03-msp430f6xx-porting-003.md](./r03-msp430f6xx-porting-003.md) | 移植/验证 | msp430f6xx | I2C：I2C 引脚/上拉/电平迁移 | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——I2C 引脚/上拉/电平迁移（MSP430F5529 → MSP430F6xx · R03-003） |
| [r03-msp430f6xx-porting-004.md](./r03-msp430f6xx-porting-004.md) | 移植/验证 | msp430f6xx | I2C：I2C 时钟/时序与地址迁移 | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——I2C 时钟/时序与地址迁移（MSP430F5529 → MSP430F6xx · R03-004） |
| [r03-msp430f6xx-porting-005.md](./r03-msp430f6xx-porting-005.md) | 移植/验证 | msp430f6xx | I2C：I2C 中断/DMA 迁移 | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——I2C 中断/DMA 迁移（MSP430FR59xx → MSP430F6xx · R03-005） |
| [r03-msp430fr59-pinout-001.md](./r03-msp430fr59-pinout-001.md) | 引脚映射 | msp430fr59 | CAN：CAN 过滤器与接收引脚复用 | MSP430FR59xx 引脚映射速查表：CAN 过滤器与接收引脚复用（MSP430FR5969 · R03-001） |
| [r03-msp430fr59-pinout-002.md](./r03-msp430fr59-pinout-002.md) | 引脚映射 | msp430fr59 | CAN：CAN 低功耗唤醒与待机控制引脚 | MSP430FR59xx 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（MSP430FR5994 · R03-002） |
| [r03-msp430fr59-pinout-003.md](./r03-msp430fr59-pinout-003.md) | 引脚映射 | msp430fr59 | CAN：CAN 总线拓扑、分支长度与终端测量 | MSP430FR59xx 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（MSP-EXP430FR5969 LaunchPad · R03-003） |
| [r03-msp430fr59-pinout-004.md](./r03-msp430fr59-pinout-004.md) | 引脚映射 | msp430fr59 | CAN：CAN 错误帧与总线故障引脚排查 | MSP430FR59xx 引脚映射速查表：CAN 错误帧与总线故障引脚排查（MSP430FR59691 · R03-004） |
| [r03-msp430fr59-pinout-005.md](./r03-msp430fr59-pinout-005.md) | 引脚映射 | msp430fr59 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | MSP430FR59xx 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（MSP430FR58xx · R03-005） |
| [r03-msp430fr59-periph-001.md](./r03-msp430fr59-periph-001.md) | 外设/寄存器 | msp430fr59 | I2C：I2C 中断使能、标志清除与服务函数 | MSP430FR59xx 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（MSP430FR5969 · R03-001） |
| [r03-msp430fr59-periph-002.md](./r03-msp430fr59-periph-002.md) | 外设/寄存器 | msp430fr59 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | MSP430FR59xx 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（MSP430FR5994 · R03-002） |
| [r03-msp430fr59-periph-003.md](./r03-msp430fr59-periph-003.md) | 外设/寄存器 | msp430fr59 | I2C：I2C 时钟拉伸与超时恢复寄存器 | MSP430FR59xx 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（MSP-EXP430FR5969 LaunchPad · R03-003） |
| [r03-msp430fr59-periph-004.md](./r03-msp430fr59-periph-004.md) | 外设/寄存器 | msp430fr59 | I2C：I2C 从机地址过滤与双地址配置 | MSP430FR59xx 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（MSP430FR59691 · R03-004） |
| [r03-msp430fr59-periph-005.md](./r03-msp430fr59-periph-005.md) | 外设/寄存器 | msp430fr59 | SPI：SPI 控制寄存器 CR1/CR2 配置 | MSP430FR59xx 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（MSP430FR58xx · R03-005） |
| [r03-msp430fr59-wiring-001.md](./r03-msp430fr59-wiring-001.md) | 模块接线 | msp430fr59 | SPI：SPI 逻辑分析仪与示波器接线 | MSP430FR59xx 模块接线速查表：SPI 逻辑分析仪与示波器接线（MSP430FR5969 · R03-001） |
| [r03-msp430fr59-wiring-002.md](./r03-msp430fr59-wiring-002.md) | 模块接线 | msp430fr59 | SPI：SPI 长线/背板与时钟完整性 | MSP430FR59xx 模块接线速查表：SPI 长线/背板与时钟完整性（MSP430FR5994 · R03-002） |
| [r03-msp430fr59-wiring-003.md](./r03-msp430fr59-wiring-003.md) | 模块接线 | msp430fr59 | SPI：SPI 移位寄存器/数码管扩展接线 | MSP430FR59xx 模块接线速查表：SPI 移位寄存器/数码管扩展接线（MSP-EXP430FR5969 LaunchPad · R03-003） |
| [r03-msp430fr59-toolchain-001.md](./r03-msp430fr59-toolchain-001.md) | 工具链命令 | msp430fr59 | UART：UART DMA/中断吞吐测试命令 | MSP430FR59xx 工具链命令速查表：UART DMA/中断吞吐测试命令（MSP430FR5969 · R03-001） |
| [r03-msp430fr59-toolchain-002.md](./r03-msp430fr59-toolchain-002.md) | 工具链命令 | msp430fr59 | UART：UART 固件烧录与自动下载命令 | MSP430FR59xx 工具链命令速查表：UART 固件烧录与自动下载命令（MSP430FR5994 · R03-002） |
| [r03-msp430fr59-toolchain-003.md](./r03-msp430fr59-toolchain-003.md) | 工具链命令 | msp430fr59 | UART：UART 线序/电平测量命令 | MSP430FR59xx 工具链命令速查表：UART 线序/电平测量命令（MSP-EXP430FR5969 LaunchPad · R03-003） |
| [r03-msp430fr59-error-001.md](./r03-msp430fr59-error-001.md) | 错误码 | msp430fr59 | CAN：CAN 过滤器/FIFO 溢出丢帧 | MSP430FR59xx 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（MSP430FR5969 · R03-001） |
| [r03-msp430fr59-error-002.md](./r03-msp430fr59-error-002.md) | 错误码 | msp430fr59 | CAN：CAN 仲裁丢失与优先级反转 | MSP430FR59xx 错误码速查表：CAN 仲裁丢失与优先级反转（MSP430FR5994 · R03-002） |
| [r03-msp430fr59-error-003.md](./r03-msp430fr59-error-003.md) | 错误码 | msp430fr59 | CAN：CAN 收发器待机/电平错误 | MSP430FR59xx 错误码速查表：CAN 收发器待机/电平错误（MSP-EXP430FR5969 LaunchPad · R03-003） |
| [r03-msp430fr59-api-001.md](./r03-msp430fr59-api-001.md) | API 对照 | msp430fr59 | I2C：I2C DMA 传输与超时 API | MSP430FR59xx API 对照速查表：I2C DMA 传输与超时 API（MSP430FR5969 · R03-001） |
| [r03-msp430fr59-api-002.md](./r03-msp430fr59-api-002.md) | API 对照 | msp430fr59 | I2C：I2C 从机模式与回调 API | MSP430FR59xx API 对照速查表：I2C 从机模式与回调 API（MSP430FR5994 · R03-002） |
| [r03-msp430fr59-api-003.md](./r03-msp430fr59-api-003.md) | API 对照 | msp430fr59 | I2C：I2C 总线复位/错误恢复 API | MSP430FR59xx API 对照速查表：I2C 总线复位/错误恢复 API（MSP-EXP430FR5969 LaunchPad · R03-003） |
| [r03-msp430fr59-porting-001.md](./r03-msp430fr59-porting-001.md) | 移植/验证 | msp430fr59 | SPI：SPI 多从机/设备模型迁移 | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——SPI 多从机/设备模型迁移（MSP430F5525 → MSP430FR59xx · R03-001） |
| [r03-msp430fr59-porting-002.md](./r03-msp430fr59-porting-002.md) | 移植/验证 | msp430fr59 | SPI：SPI FRAM/存储/屏驱动迁移 | MSP430FR59xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430FR59xx——SPI FRAM/存储/屏驱动迁移（STM32L4/L4+ → MSP430FR59xx · R03-002） |
| [r03-msp430fr59-porting-003.md](./r03-msp430fr59-porting-003.md) | 移植/验证 | msp430fr59 | SPI：SPI 错误处理与重试迁移 | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——SPI 错误处理与重试迁移（MSP430F5525 → MSP430FR59xx · R03-003） |
| [r03-msp430g2-pinout-001.md](./r03-msp430g2-pinout-001.md) | 引脚映射 | msp430g2 | UART：UART 波特率误差与晶振时钟引脚 | MSP430G2 LaunchPad 引脚映射速查表：UART 波特率误差与晶振时钟引脚（MSP-EXP430G2ET（MSP430G2553） · R03-001） |
| [r03-msp430g2-pinout-002.md](./r03-msp430g2-pinout-002.md) | 引脚映射 | msp430g2 | CAN：CAN TX/RX 收发器引脚与终端电阻 | MSP430G2 LaunchPad 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP430G2553（DIP-20） · R03-002） |
| [r03-msp430g2-pinout-003.md](./r03-msp430g2-pinout-003.md) | 引脚映射 | msp430g2 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | MSP430G2 LaunchPad 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（MSP430G2452 · R03-003） |
| [r03-msp430g2-pinout-004.md](./r03-msp430g2-pinout-004.md) | 引脚映射 | msp430g2 | CAN：CAN 隔离收发器与共模电感引脚 | MSP430G2 LaunchPad 引脚映射速查表：CAN 隔离收发器与共模电感引脚（MSP430G2231 · R03-004） |
| [r03-msp430g2-pinout-005.md](./r03-msp430g2-pinout-005.md) | 引脚映射 | msp430g2 | CAN：CAN 位定时与采样点时钟源引脚 | MSP430G2 LaunchPad 引脚映射速查表：CAN 位定时与采样点时钟源引脚（MSP430G2955 · R03-005） |
| [r03-msp430g2-pinout-006.md](./r03-msp430g2-pinout-006.md) | 引脚映射 | msp430g2 | CAN：CAN 过滤器与接收引脚复用 | MSP430G2 LaunchPad 引脚映射速查表：CAN 过滤器与接收引脚复用（MSP-EXP430G2ET（MSP430G2553） · R03-006） |
| [r03-msp430g2-pinout-007.md](./r03-msp430g2-pinout-007.md) | 引脚映射 | msp430g2 | CAN：CAN 低功耗唤醒与待机控制引脚 | MSP430G2 LaunchPad 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（MSP430G2553（DIP-20） · R03-007） |
| [r03-msp430g2-pinout-008.md](./r03-msp430g2-pinout-008.md) | 引脚映射 | msp430g2 | CAN：CAN 总线拓扑、分支长度与终端测量 | MSP430G2 LaunchPad 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（MSP430G2452 · R03-008） |
| [r03-msp430g2-pinout-009.md](./r03-msp430g2-pinout-009.md) | 引脚映射 | msp430g2 | CAN：CAN 错误帧与总线故障引脚排查 | MSP430G2 LaunchPad 引脚映射速查表：CAN 错误帧与总线故障引脚排查（MSP430G2231 · R03-009） |
| [r03-msp430g2-pinout-010.md](./r03-msp430g2-pinout-010.md) | 引脚映射 | msp430g2 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | MSP430G2 LaunchPad 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（MSP430G2955 · R03-010） |
| [r03-msp430g2-pinout-011.md](./r03-msp430g2-pinout-011.md) | 引脚映射 | msp430g2 | I2C：I2C 多实例引脚复用与重映射 | MSP430G2 LaunchPad 引脚映射速查表：I2C 多实例引脚复用与重映射（MSP-EXP430G2ET（MSP430G2553） · R03-011） |
| [r03-msp430g2-periph-001.md](./r03-msp430g2-periph-001.md) | 外设/寄存器 | msp430g2 | CAN：CAN 收发器待机/使能与唤醒寄存器 | MSP430G2 LaunchPad 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（MSP-EXP430G2ET（MSP430G2553） · R03-001） |
| [r03-msp430g2-periph-002.md](./r03-msp430g2-periph-002.md) | 外设/寄存器 | msp430g2 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（MSP430G2553（DIP-20） · R03-002） |
| [r03-msp430g2-periph-003.md](./r03-msp430g2-periph-003.md) | 外设/寄存器 | msp430g2 | I2C：I2C 地址寄存器与读写位配置 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C 地址寄存器与读写位配置（MSP430G2452 · R03-003） |
| [r03-msp430g2-periph-004.md](./r03-msp430g2-periph-004.md) | 外设/寄存器 | msp430g2 | I2C：I2C 时钟分频/时序寄存器计算 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（MSP430G2231 · R03-004） |
| [r03-msp430g2-periph-005.md](./r03-msp430g2-periph-005.md) | 外设/寄存器 | msp430g2 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（MSP430G2955 · R03-005） |
| [r03-msp430g2-periph-006.md](./r03-msp430g2-periph-006.md) | 外设/寄存器 | msp430g2 | I2C：I2C 中断使能、标志清除与服务函数 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（MSP-EXP430G2ET（MSP430G2553） · R03-006） |
| [r03-msp430g2-periph-007.md](./r03-msp430g2-periph-007.md) | 外设/寄存器 | msp430g2 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（MSP430G2553（DIP-20） · R03-007） |
| [r03-msp430g2-periph-008.md](./r03-msp430g2-periph-008.md) | 外设/寄存器 | msp430g2 | I2C：I2C 时钟拉伸与超时恢复寄存器 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（MSP430G2452 · R03-008） |
| [r03-msp430g2-periph-009.md](./r03-msp430g2-periph-009.md) | 外设/寄存器 | msp430g2 | I2C：I2C 从机地址过滤与双地址配置 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（MSP430G2231 · R03-009） |
| [r03-msp430g2-periph-010.md](./r03-msp430g2-periph-010.md) | 外设/寄存器 | msp430g2 | SPI：SPI 控制寄存器 CR1/CR2 配置 | MSP430G2 LaunchPad 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（MSP430G2955 · R03-010） |
| [r03-msp430g2-periph-011.md](./r03-msp430g2-periph-011.md) | 外设/寄存器 | msp430g2 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | MSP430G2 LaunchPad 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（MSP-EXP430G2ET（MSP430G2553） · R03-011） |
| [r03-msp430g2-wiring-001.md](./r03-msp430g2-wiring-001.md) | 模块接线 | msp430g2 | I2C：I2C 逻辑分析仪抓包接线 | MSP430G2 LaunchPad 模块接线速查表：I2C 逻辑分析仪抓包接线（MSP-EXP430G2ET（MSP430G2553） · R03-001） |
| [r03-msp430g2-wiring-002.md](./r03-msp430g2-wiring-002.md) | 模块接线 | msp430g2 | SPI：SPI TFT/OLED 屏模块接线 | MSP430G2 LaunchPad 模块接线速查表：SPI TFT/OLED 屏模块接线（MSP430G2553（DIP-20） · R03-002） |
| [r03-msp430g2-wiring-003.md](./r03-msp430g2-wiring-003.md) | 模块接线 | msp430g2 | SPI：SPI Flash/EEPROM 模块接线 | MSP430G2 LaunchPad 模块接线速查表：SPI Flash/EEPROM 模块接线（MSP430G2452 · R03-003） |
| [r03-msp430g2-wiring-004.md](./r03-msp430g2-wiring-004.md) | 模块接线 | msp430g2 | SPI：SPI 多从机片选与共用总线 | MSP430G2 LaunchPad 模块接线速查表：SPI 多从机片选与共用总线（MSP430G2231 · R03-004） |
| [r03-msp430g2-wiring-005.md](./r03-msp430g2-wiring-005.md) | 模块接线 | msp430g2 | SPI：SPI 电平转换与串联电阻接线 | MSP430G2 LaunchPad 模块接线速查表：SPI 电平转换与串联电阻接线（MSP430G2955 · R03-005） |
| [r03-msp430g2-wiring-006.md](./r03-msp430g2-wiring-006.md) | 模块接线 | msp430g2 | SPI：SPI 逻辑分析仪与示波器接线 | MSP430G2 LaunchPad 模块接线速查表：SPI 逻辑分析仪与示波器接线（MSP-EXP430G2ET（MSP430G2553） · R03-006） |
| [r03-msp430g2-wiring-007.md](./r03-msp430g2-wiring-007.md) | 模块接线 | msp430g2 | SPI：SPI 长线/背板与时钟完整性 | MSP430G2 LaunchPad 模块接线速查表：SPI 长线/背板与时钟完整性（MSP430G2553（DIP-20） · R03-007） |
| [r03-msp430g2-toolchain-001.md](./r03-msp430g2-toolchain-001.md) | 工具链命令 | msp430g2 | SPI：SPI 错误日志与寄存器 dump 命令 | MSP430G2 LaunchPad 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（MSP-EXP430G2ET（MSP430G2553） · R03-001） |
| [r03-msp430g2-toolchain-002.md](./r03-msp430g2-toolchain-002.md) | 工具链命令 | msp430g2 | UART：UART 串口工具与波特率测试命令 | MSP430G2 LaunchPad 工具链命令速查表：UART 串口工具与波特率测试命令（MSP430G2553（DIP-20） · R03-002） |
| [r03-msp430g2-toolchain-003.md](./r03-msp430g2-toolchain-003.md) | 工具链命令 | msp430g2 | UART：UART 日志捕获与时间戳命令 | MSP430G2 LaunchPad 工具链命令速查表：UART 日志捕获与时间戳命令（MSP430G2452 · R03-003） |
| [r03-msp430g2-toolchain-004.md](./r03-msp430g2-toolchain-004.md) | 工具链命令 | msp430g2 | UART：UART 回环/收发压力测试命令 | MSP430G2 LaunchPad 工具链命令速查表：UART 回环/收发压力测试命令（MSP430G2231 · R03-004） |
| [r03-msp430g2-toolchain-005.md](./r03-msp430g2-toolchain-005.md) | 工具链命令 | msp430g2 | UART：UART RS485 方向切换测试命令 | MSP430G2 LaunchPad 工具链命令速查表：UART RS485 方向切换测试命令（MSP430G2955 · R03-005） |
| [r03-msp430g2-toolchain-006.md](./r03-msp430g2-toolchain-006.md) | 工具链命令 | msp430g2 | UART：UART DMA/中断吞吐测试命令 | MSP430G2 LaunchPad 工具链命令速查表：UART DMA/中断吞吐测试命令（MSP-EXP430G2ET（MSP430G2553） · R03-006） |
| [r03-msp430g2-toolchain-007.md](./r03-msp430g2-toolchain-007.md) | 工具链命令 | msp430g2 | UART：UART 固件烧录与自动下载命令 | MSP430G2 LaunchPad 工具链命令速查表：UART 固件烧录与自动下载命令（MSP430G2553（DIP-20） · R03-007） |
| [r03-msp430g2-toolchain-008.md](./r03-msp430g2-toolchain-008.md) | 工具链命令 | msp430g2 | UART：UART 线序/电平测量命令 | MSP430G2 LaunchPad 工具链命令速查表：UART 线序/电平测量命令（MSP430G2452 · R03-008） |
| [r03-msp430g2-error-001.md](./r03-msp430g2-error-001.md) | 错误码 | msp430g2 | UART：UART RS485 方向切换丢包错误 | MSP430G2 LaunchPad 错误码速查表：UART RS485 方向切换丢包错误（MSP-EXP430G2ET（MSP430G2553） · R03-001） |
| [r03-msp430g2-error-002.md](./r03-msp430g2-error-002.md) | 错误码 | msp430g2 | CAN：CAN 无 ACK/错误帧与总线关闭 | MSP430G2 LaunchPad 错误码速查表：CAN 无 ACK/错误帧与总线关闭（MSP430G2553（DIP-20） · R03-002） |
| [r03-msp430g2-error-003.md](./r03-msp430g2-error-003.md) | 错误码 | msp430g2 | CAN：CAN 终端缺失与反射错误 | MSP430G2 LaunchPad 错误码速查表：CAN 终端缺失与反射错误（MSP430G2452 · R03-003） |
| [r03-msp430g2-error-004.md](./r03-msp430g2-error-004.md) | 错误码 | msp430g2 | CAN：CAN 位定时/采样点不匹配错误 | MSP430G2 LaunchPad 错误码速查表：CAN 位定时/采样点不匹配错误（MSP430G2231 · R03-004） |
| [r03-msp430g2-error-005.md](./r03-msp430g2-error-005.md) | 错误码 | msp430g2 | CAN：CAN 波特率不匹配与错误被动 | MSP430G2 LaunchPad 错误码速查表：CAN 波特率不匹配与错误被动（MSP430G2955 · R03-005） |
| [r03-msp430g2-error-006.md](./r03-msp430g2-error-006.md) | 错误码 | msp430g2 | CAN：CAN 过滤器/FIFO 溢出丢帧 | MSP430G2 LaunchPad 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（MSP-EXP430G2ET（MSP430G2553） · R03-006） |
| [r03-msp430g2-error-007.md](./r03-msp430g2-error-007.md) | 错误码 | msp430g2 | CAN：CAN 仲裁丢失与优先级反转 | MSP430G2 LaunchPad 错误码速查表：CAN 仲裁丢失与优先级反转（MSP430G2553（DIP-20） · R03-007） |
| [r03-msp430g2-api-001.md](./r03-msp430g2-api-001.md) | API 对照 | msp430g2 | CAN：CAN 不同 SDK/协议栈 API 差异 | MSP430G2 LaunchPad API 对照速查表：CAN 不同 SDK/协议栈 API 差异（MSP-EXP430G2ET（MSP430G2553） · R03-001） |
| [r03-msp430g2-api-002.md](./r03-msp430g2-api-002.md) | API 对照 | msp430g2 | I2C：I2C 主机初始化与写寄存器 API | MSP430G2 LaunchPad API 对照速查表：I2C 主机初始化与写寄存器 API（MSP430G2553（DIP-20） · R03-002） |
| [r03-msp430g2-api-003.md](./r03-msp430g2-api-003.md) | API 对照 | msp430g2 | I2C：I2C 读寄存器/批量读写 API | MSP430G2 LaunchPad API 对照速查表：I2C 读寄存器/批量读写 API（MSP430G2452 · R03-003） |
| [r03-msp430g2-api-004.md](./r03-msp430g2-api-004.md) | API 对照 | msp430g2 | I2C：I2C 设备探测/地址扫描 API | MSP430G2 LaunchPad API 对照速查表：I2C 设备探测/地址扫描 API（MSP430G2231 · R03-004） |
| [r03-msp430g2-api-005.md](./r03-msp430g2-api-005.md) | API 对照 | msp430g2 | I2C：I2C 中断/回调与异步传输 API | MSP430G2 LaunchPad API 对照速查表：I2C 中断/回调与异步传输 API（MSP430G2955 · R03-005） |
| [r03-msp430g2-api-006.md](./r03-msp430g2-api-006.md) | API 对照 | msp430g2 | I2C：I2C DMA 传输与超时 API | MSP430G2 LaunchPad API 对照速查表：I2C DMA 传输与超时 API（MSP-EXP430G2ET（MSP430G2553） · R03-006） |
| [r03-msp430g2-porting-001.md](./r03-msp430g2-porting-001.md) | 移植/验证 | msp430g2 | I2C：I2C 多从机/总线拓扑迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——I2C 多从机/总线拓扑迁移（STM32L4/L4+ → MSP430G2 LaunchPad · R03-001） |
| [r03-msp430g2-porting-002.md](./r03-msp430g2-porting-002.md) | 移植/验证 | msp430g2 | SPI：SPI 主机/模式配置迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——SPI 主机/模式配置迁移（MSP430F5529 → MSP430G2 LaunchPad · R03-002） |
| [r03-msp430g2-porting-003.md](./r03-msp430g2-porting-003.md) | 移植/验证 | msp430g2 | SPI：SPI 引脚/CS/电平迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——SPI 引脚/CS/电平迁移（ATmega328P → MSP430G2 LaunchPad · R03-003） |
| [r03-msp430g2-porting-004.md](./r03-msp430g2-porting-004.md) | 移植/验证 | msp430g2 | SPI：SPI 时钟/CPOL/CPHA 迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——SPI 时钟/CPOL/CPHA 迁移（ATmega328P → MSP430G2 LaunchPad · R03-004） |
| [r03-msp430g2-porting-005.md](./r03-msp430g2-porting-005.md) | 移植/验证 | msp430g2 | SPI：SPI DMA/中断迁移 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——SPI DMA/中断迁移（MSP430FR59xx → MSP430G2 LaunchPad · R03-005） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 250 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 6 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 48 |
| PWM/定时输出 | 57 |
| 电源/低功耗 | 43 |
| 电机/执行器 | 48 |
| 电池/充电管理 | 54 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| msp430g2 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430f5529 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 5、API 对照 6、移植/验证 5 |
| msp430f5525 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 5、错误码 5、API 对照 5、移植/验证 4 |
| msp430f6xx | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430fr59 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 3、错误码 3、API 对照 3、移植/验证 3 |
| msp430-tools | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 3、API 对照 4、移植/验证 3 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-msp430-tools-pinout-001.md](./r04-msp430-tools-pinout-001.md) | 引脚映射 | msp430-tools | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | MSP430 工具与低功耗 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（MSP430 GCC 14.2 + mspdebug · R04-001） |
| [r04-msp430-tools-pinout-002.md](./r04-msp430-tools-pinout-002.md) | 引脚映射 | msp430-tools | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | MSP430 工具与低功耗 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（TI CCS 20.x + MSP430Ware · R04-002） |
| [r04-msp430-tools-pinout-003.md](./r04-msp430-tools-pinout-003.md) | 引脚映射 | msp430-tools | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | MSP430 工具与低功耗 引脚映射速查表：ADC 校准与线性化（引脚与电气）（MSP-FET / eZ-FET · R04-003） |
| [r04-msp430-tools-pinout-004.md](./r04-msp430-tools-pinout-004.md) | 引脚映射 | msp430-tools | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | MSP430 工具与低功耗 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R04-004） |
| [r04-msp430-tools-pinout-005.md](./r04-msp430-tools-pinout-005.md) | 引脚映射 | msp430-tools | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | MSP430 工具与低功耗 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（EnergyTrace 功耗测量 · R04-005） |
| [r04-msp430-tools-pinout-006.md](./r04-msp430-tools-pinout-006.md) | 引脚映射 | msp430-tools | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | MSP430 工具与低功耗 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（MSP430 GCC 14.2 + mspdebug · R04-006） |
| [r04-msp430-tools-periph-001.md](./r04-msp430-tools-periph-001.md) | 外设/寄存器 | msp430-tools | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | MSP430 工具与低功耗 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（MSP430 GCC 14.2 + mspdebug · R04-001） |
| [r04-msp430-tools-periph-002.md](./r04-msp430-tools-periph-002.md) | 外设/寄存器 | msp430-tools | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | MSP430 工具与低功耗 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（TI CCS 20.x + MSP430Ware · R04-002） |
| [r04-msp430-tools-periph-003.md](./r04-msp430-tools-periph-003.md) | 外设/寄存器 | msp430-tools | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | MSP430 工具与低功耗 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（MSP-FET / eZ-FET · R04-003） |
| [r04-msp430-tools-periph-004.md](./r04-msp430-tools-periph-004.md) | 外设/寄存器 | msp430-tools | PWM/定时输出：PWM 调光与限流（寄存器与配置） | MSP430 工具与低功耗 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R04-004） |
| [r04-msp430-tools-periph-005.md](./r04-msp430-tools-periph-005.md) | 外设/寄存器 | msp430-tools | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | MSP430 工具与低功耗 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（EnergyTrace 功耗测量 · R04-005） |
| [r04-msp430-tools-periph-006.md](./r04-msp430-tools-periph-006.md) | 外设/寄存器 | msp430-tools | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | MSP430 工具与低功耗 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（MSP430 GCC 14.2 + mspdebug · R04-006） |
| [r04-msp430-tools-wiring-001.md](./r04-msp430-tools-wiring-001.md) | 模块接线 | msp430-tools | ADC/模拟采样：ADC 采样时间与输入阻抗（接线与保护） | MSP430 工具与低功耗 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（MSP430 GCC 14.2 + mspdebug · R04-001） |
| [r04-msp430-tools-wiring-002.md](./r04-msp430-tools-wiring-002.md) | 模块接线 | msp430-tools | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | MSP430 工具与低功耗 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（TI CCS 20.x + MSP430Ware · R04-002） |
| [r04-msp430-tools-wiring-003.md](./r04-msp430-tools-wiring-003.md) | 模块接线 | msp430-tools | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | MSP430 工具与低功耗 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（MSP-FET / eZ-FET · R04-003） |
| [r04-msp430-tools-toolchain-001.md](./r04-msp430-tools-toolchain-001.md) | 工具链命令 | msp430-tools | PWM/定时输出：PWM 互补输出与死区（命令与验证） | MSP430 工具与低功耗 工具链命令速查表：PWM 互补输出与死区（命令与验证）（MSP430 GCC 14.2 + mspdebug · R04-001） |
| [r04-msp430-tools-toolchain-002.md](./r04-msp430-tools-toolchain-002.md) | 工具链命令 | msp430-tools | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | MSP430 工具与低功耗 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（TI CCS 20.x + MSP430Ware · R04-002） |
| [r04-msp430-tools-toolchain-003.md](./r04-msp430-tools-toolchain-003.md) | 工具链命令 | msp430-tools | PWM/定时输出：PWM 调光与限流（命令与验证） | MSP430 工具与低功耗 工具链命令速查表：PWM 调光与限流（命令与验证）（MSP-FET / eZ-FET · R04-003） |
| [r04-msp430-tools-toolchain-004.md](./r04-msp430-tools-toolchain-004.md) | 工具链命令 | msp430-tools | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | MSP430 工具与低功耗 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R04-004） |
| [r04-msp430-tools-toolchain-005.md](./r04-msp430-tools-toolchain-005.md) | 工具链命令 | msp430-tools | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | MSP430 工具与低功耗 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（EnergyTrace 功耗测量 · R04-005） |
| [r04-msp430-tools-error-001.md](./r04-msp430-tools-error-001.md) | 错误码 | msp430-tools | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | MSP430 工具与低功耗 错误码速查表：PWM 频率与占空比计算（定位与恢复）（MSP430 GCC 14.2 + mspdebug · R04-001） |
| [r04-msp430-tools-error-002.md](./r04-msp430-tools-error-002.md) | 错误码 | msp430-tools | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | MSP430 工具与低功耗 错误码速查表：PWM 互补输出与死区（定位与恢复）（TI CCS 20.x + MSP430Ware · R04-002） |
| [r04-msp430-tools-error-003.md](./r04-msp430-tools-error-003.md) | 错误码 | msp430-tools | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | MSP430 工具与低功耗 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（MSP-FET / eZ-FET · R04-003） |
| [r04-msp430-tools-api-001.md](./r04-msp430-tools-api-001.md) | API 对照 | msp430-tools | 电池/充电管理：欠压与过流保护（API 与寄存器） | MSP430 工具与低功耗 API 对照速查表：欠压与过流保护（API 与寄存器）（MSP430 GCC 14.2 + mspdebug · R04-001） |
| [r04-msp430-tools-api-002.md](./r04-msp430-tools-api-002.md) | API 对照 | msp430-tools | 电池/充电管理：电池保护板与均衡（API 与寄存器） | MSP430 工具与低功耗 API 对照速查表：电池保护板与均衡（API 与寄存器）（TI CCS 20.x + MSP430Ware · R04-002） |
| [r04-msp430-tools-api-003.md](./r04-msp430-tools-api-003.md) | API 对照 | msp430-tools | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | MSP430 工具与低功耗 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（MSP-FET / eZ-FET · R04-003） |
| [r04-msp430-tools-api-004.md](./r04-msp430-tools-api-004.md) | API 对照 | msp430-tools | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | MSP430 工具与低功耗 API 对照速查表：低功耗续航与休眠（API 与寄存器）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R04-004） |
| [r04-msp430-tools-porting-001.md](./r04-msp430-tools-porting-001.md) | 移植/验证 | msp430-tools | 电源/低功耗：电源去耦与地回流（迁移与回归） | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——电源去耦与地回流（迁移与回归）（MSP430F6xx → MSP430 工具与低功耗 · R04-001） |
| [r04-msp430-tools-porting-002.md](./r04-msp430-tools-porting-002.md) | 移植/验证 | msp430-tools | 电源/低功耗：复位与上电时序（迁移与回归） | MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——复位与上电时序（迁移与回归）（STM32L4/L4+ → MSP430 工具与低功耗 · R04-002） |
| [r04-msp430-tools-porting-003.md](./r04-msp430-tools-porting-003.md) | 移植/验证 | msp430-tools | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——模拟电源 AVCC/VDDA 与参考（迁移与回归）（MSP430F6xx → MSP430 工具与低功耗 · R04-003） |
| [r04-msp430f5525-pinout-001.md](./r04-msp430f5525-pinout-001.md) | 引脚映射 | msp430f5525 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | MSP430F5525 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（MSP430F5525（LQFP-64） · R04-001） |
| [r04-msp430f5525-pinout-002.md](./r04-msp430f5525-pinout-002.md) | 引脚映射 | msp430f5525 | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | MSP430F5525 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（MSP430F552x 系列 · R04-002） |
| [r04-msp430f5525-pinout-003.md](./r04-msp430f5525-pinout-003.md) | 引脚映射 | msp430f5525 | PWM/定时输出：PWM 调光与限流（引脚与电气） | MSP430F5525 引脚映射速查表：PWM 调光与限流（引脚与电气）（MSP430F5524 · R04-003） |
| [r04-msp430f5525-pinout-004.md](./r04-msp430f5525-pinout-004.md) | 引脚映射 | msp430f5525 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | MSP430F5525 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（MSP430F5528 · R04-004） |
| [r04-msp430f5525-pinout-005.md](./r04-msp430f5525-pinout-005.md) | 引脚映射 | msp430f5525 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | MSP430F5525 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（MSP430F5525 最小系统板 · R04-005） |
| [r04-msp430f5525-pinout-006.md](./r04-msp430f5525-pinout-006.md) | 引脚映射 | msp430f5525 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | MSP430F5525 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（MSP430F5525（LQFP-64） · R04-006） |
| [r04-msp430f5525-pinout-007.md](./r04-msp430f5525-pinout-007.md) | 引脚映射 | msp430f5525 | 电源/低功耗：主电源输入与稳压（引脚与电气） | MSP430F5525 引脚映射速查表：主电源输入与稳压（引脚与电气）（MSP430F552x 系列 · R04-007） |
| [r04-msp430f5525-pinout-008.md](./r04-msp430f5525-pinout-008.md) | 引脚映射 | msp430f5525 | 电源/低功耗：电源去耦与地回流（引脚与电气） | MSP430F5525 引脚映射速查表：电源去耦与地回流（引脚与电气）（MSP430F5524 · R04-008） |
| [r04-msp430f5525-periph-001.md](./r04-msp430f5525-periph-001.md) | 外设/寄存器 | msp430f5525 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | MSP430F5525 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（MSP430F5525（LQFP-64） · R04-001） |
| [r04-msp430f5525-periph-002.md](./r04-msp430f5525-periph-002.md) | 外设/寄存器 | msp430f5525 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | MSP430F5525 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（MSP430F552x 系列 · R04-002） |
| [r04-msp430f5525-periph-003.md](./r04-msp430f5525-periph-003.md) | 外设/寄存器 | msp430f5525 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | MSP430F5525 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（MSP430F5524 · R04-003） |
| [r04-msp430f5525-periph-004.md](./r04-msp430f5525-periph-004.md) | 外设/寄存器 | msp430f5525 | 电池/充电管理：NTC 温度采样（寄存器与配置） | MSP430F5525 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（MSP430F5528 · R04-004） |
| [r04-msp430f5525-periph-005.md](./r04-msp430f5525-periph-005.md) | 外设/寄存器 | msp430f5525 | 电池/充电管理：欠压与过流保护（寄存器与配置） | MSP430F5525 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（MSP430F5525 最小系统板 · R04-005） |
| [r04-msp430f5525-periph-006.md](./r04-msp430f5525-periph-006.md) | 外设/寄存器 | msp430f5525 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | MSP430F5525 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（MSP430F5525（LQFP-64） · R04-006） |
| [r04-msp430f5525-periph-007.md](./r04-msp430f5525-periph-007.md) | 外设/寄存器 | msp430f5525 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | MSP430F5525 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（MSP430F552x 系列 · R04-007） |
| [r04-msp430f5525-periph-008.md](./r04-msp430f5525-periph-008.md) | 外设/寄存器 | msp430f5525 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | MSP430F5525 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（MSP430F5524 · R04-008） |
| [r04-msp430f5525-wiring-001.md](./r04-msp430f5525-wiring-001.md) | 模块接线 | msp430f5525 | 电池/充电管理：电池电压采样与分压（接线与保护） | MSP430F5525 模块接线速查表：电池电压采样与分压（接线与保护）（MSP430F5525（LQFP-64） · R04-001） |
| [r04-msp430f5525-wiring-002.md](./r04-msp430f5525-wiring-002.md) | 模块接线 | msp430f5525 | 电池/充电管理：充电芯片使能与状态（接线与保护） | MSP430F5525 模块接线速查表：充电芯片使能与状态（接线与保护）（MSP430F552x 系列 · R04-002） |
| [r04-msp430f5525-wiring-003.md](./r04-msp430f5525-wiring-003.md) | 模块接线 | msp430f5525 | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | MSP430F5525 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（MSP430F5524 · R04-003） |
| [r04-msp430f5525-wiring-004.md](./r04-msp430f5525-wiring-004.md) | 模块接线 | msp430f5525 | 电池/充电管理：NTC 温度采样（接线与保护） | MSP430F5525 模块接线速查表：NTC 温度采样（接线与保护）（MSP430F5528 · R04-004） |
| [r04-msp430f5525-wiring-005.md](./r04-msp430f5525-wiring-005.md) | 模块接线 | msp430f5525 | 电池/充电管理：欠压与过流保护（接线与保护） | MSP430F5525 模块接线速查表：欠压与过流保护（接线与保护）（MSP430F5525 最小系统板 · R04-005） |
| [r04-msp430f5525-toolchain-001.md](./r04-msp430f5525-toolchain-001.md) | 工具链命令 | msp430f5525 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | MSP430F5525 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（MSP430F5525（LQFP-64） · R04-001） |
| [r04-msp430f5525-toolchain-002.md](./r04-msp430f5525-toolchain-002.md) | 工具链命令 | msp430f5525 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | MSP430F5525 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（MSP430F552x 系列 · R04-002） |
| [r04-msp430f5525-toolchain-003.md](./r04-msp430f5525-toolchain-003.md) | 工具链命令 | msp430f5525 | 电源/低功耗：主电源输入与稳压（命令与验证） | MSP430F5525 工具链命令速查表：主电源输入与稳压（命令与验证）（MSP430F5524 · R04-003） |
| [r04-msp430f5525-toolchain-004.md](./r04-msp430f5525-toolchain-004.md) | 工具链命令 | msp430f5525 | 电源/低功耗：电源去耦与地回流（命令与验证） | MSP430F5525 工具链命令速查表：电源去耦与地回流（命令与验证）（MSP430F5528 · R04-004） |
| [r04-msp430f5525-toolchain-005.md](./r04-msp430f5525-toolchain-005.md) | 工具链命令 | msp430f5525 | 电源/低功耗：复位与上电时序（命令与验证） | MSP430F5525 工具链命令速查表：复位与上电时序（命令与验证）（MSP430F5525 最小系统板 · R04-005） |
| [r04-msp430f5525-error-001.md](./r04-msp430f5525-error-001.md) | 错误码 | msp430f5525 | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | MSP430F5525 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（MSP430F5525（LQFP-64） · R04-001） |
| [r04-msp430f5525-error-002.md](./r04-msp430f5525-error-002.md) | 错误码 | msp430f5525 | 电池/充电管理：低功耗续航与休眠（定位与恢复） | MSP430F5525 错误码速查表：低功耗续航与休眠（定位与恢复）（MSP430F552x 系列 · R04-002） |
| [r04-msp430f5525-error-003.md](./r04-msp430f5525-error-003.md) | 错误码 | msp430f5525 | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | MSP430F5525 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（MSP430F5524 · R04-003） |
| [r04-msp430f5525-error-004.md](./r04-msp430f5525-error-004.md) | 错误码 | msp430f5525 | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | MSP430F5525 错误码速查表：ADC 参考电压与去耦（定位与恢复）（MSP430F5528 · R04-004） |
| [r04-msp430f5525-error-005.md](./r04-msp430f5525-error-005.md) | 错误码 | msp430f5525 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | MSP430F5525 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（MSP430F5525 最小系统板 · R04-005） |
| [r04-msp430f5525-api-001.md](./r04-msp430f5525-api-001.md) | API 对照 | msp430f5525 | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | MSP430F5525 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（MSP430F5525（LQFP-64） · R04-001） |
| [r04-msp430f5525-api-002.md](./r04-msp430f5525-api-002.md) | API 对照 | msp430f5525 | 电机/执行器：电机电流采样（API 与寄存器） | MSP430F5525 API 对照速查表：电机电流采样（API 与寄存器）（MSP430F552x 系列 · R04-002） |
| [r04-msp430f5525-api-003.md](./r04-msp430f5525-api-003.md) | API 对照 | msp430f5525 | 电机/执行器：限位开关与急停输入（API 与寄存器） | MSP430F5525 API 对照速查表：限位开关与急停输入（API 与寄存器）（MSP430F5524 · R04-003） |
| [r04-msp430f5525-api-004.md](./r04-msp430f5525-api-004.md) | API 对照 | msp430f5525 | 电机/执行器：舵机供电与 PWM（API 与寄存器） | MSP430F5525 API 对照速查表：舵机供电与 PWM（API 与寄存器）（MSP430F5528 · R04-004） |
| [r04-msp430f5525-api-005.md](./r04-msp430f5525-api-005.md) | API 对照 | msp430f5525 | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | MSP430F5525 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（MSP430F5525 最小系统板 · R04-005） |
| [r04-msp430f5525-porting-001.md](./r04-msp430f5525-porting-001.md) | 移植/验证 | msp430f5525 | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5525——直流电机 PWM/DIR 驱动（迁移与回归）（MSP430G2 LaunchPad → MSP430F5525 · R04-001） |
| [r04-msp430f5525-porting-002.md](./r04-msp430f5525-porting-002.md) | 移植/验证 | msp430f5525 | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | MSP430F5525 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5525——H 桥互补 PWM 与死区（迁移与回归）（MSP430F6xx → MSP430F5525 · R04-002） |
| [r04-msp430f5525-porting-003.md](./r04-msp430f5525-porting-003.md) | 移植/验证 | msp430f5525 | 电机/执行器：步进电机脉冲与方向（迁移与回归） | MSP430F5525 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F5525——步进电机脉冲与方向（迁移与回归）（MSP430FR59xx → MSP430F5525 · R04-003） |
| [r04-msp430f5525-porting-004.md](./r04-msp430f5525-porting-004.md) | 移植/验证 | msp430f5525 | 电机/执行器：编码器 A/B 相输入（迁移与回归） | MSP430F5525 移植/验证速查表：从 MSP430F5529 迁到 MSP430F5525——编码器 A/B 相输入（迁移与回归）（MSP430F5529 → MSP430F5525 · R04-004） |
| [r04-msp430f5529-pinout-001.md](./r04-msp430f5529-pinout-001.md) | 引脚映射 | msp430f5529 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | MSP430F5529 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（MSP-EXP430F5529LP LaunchPad · R04-001） |
| [r04-msp430f5529-pinout-002.md](./r04-msp430f5529-pinout-002.md) | 引脚映射 | msp430f5529 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | MSP430F5529 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（MSP430F5529（80-pin LQFP） · R04-002） |
| [r04-msp430f5529-pinout-003.md](./r04-msp430f5529-pinout-003.md) | 引脚映射 | msp430f5529 | 电源/低功耗：核心电压与电源域（引脚与电气） | MSP430F5529 引脚映射速查表：核心电压与电源域（引脚与电气）（MSP430F5528 · R04-003） |
| [r04-msp430f5529-pinout-004.md](./r04-msp430f5529-pinout-004.md) | 引脚映射 | msp430f5529 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | MSP430F5529 引脚映射速查表：电流采样与功耗测量（引脚与电气）（MSP430F5529 LaunchPad 侧排针 · R04-004） |
| [r04-msp430f5529-pinout-005.md](./r04-msp430f5529-pinout-005.md) | 引脚映射 | msp430f5529 | 电源/低功耗：保险丝与反接保护（引脚与电气） | MSP430F5529 引脚映射速查表：保险丝与反接保护（引脚与电气）（MSP430F5529 USB 板 · R04-005） |
| [r04-msp430f5529-pinout-006.md](./r04-msp430f5529-pinout-006.md) | 引脚映射 | msp430f5529 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | MSP430F5529 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（MSP-EXP430F5529LP LaunchPad · R04-006） |
| [r04-msp430f5529-pinout-007.md](./r04-msp430f5529-pinout-007.md) | 引脚映射 | msp430f5529 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | MSP430F5529 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（MSP430F5529（80-pin LQFP） · R04-007） |
| [r04-msp430f5529-pinout-008.md](./r04-msp430f5529-pinout-008.md) | 引脚映射 | msp430f5529 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | MSP430F5529 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（MSP430F5528 · R04-008） |
| [r04-msp430f5529-pinout-009.md](./r04-msp430f5529-pinout-009.md) | 引脚映射 | msp430f5529 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | MSP430F5529 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（MSP430F5529 LaunchPad 侧排针 · R04-009） |
| [r04-msp430f5529-periph-001.md](./r04-msp430f5529-periph-001.md) | 外设/寄存器 | msp430f5529 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | MSP430F5529 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（MSP-EXP430F5529LP LaunchPad · R04-001） |
| [r04-msp430f5529-periph-002.md](./r04-msp430f5529-periph-002.md) | 外设/寄存器 | msp430f5529 | 电池/充电管理：NTC 温度采样（寄存器与配置） | MSP430F5529 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（MSP430F5529（80-pin LQFP） · R04-002） |
| [r04-msp430f5529-periph-003.md](./r04-msp430f5529-periph-003.md) | 外设/寄存器 | msp430f5529 | 电池/充电管理：欠压与过流保护（寄存器与配置） | MSP430F5529 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（MSP430F5528 · R04-003） |
| [r04-msp430f5529-periph-004.md](./r04-msp430f5529-periph-004.md) | 外设/寄存器 | msp430f5529 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | MSP430F5529 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（MSP430F5529 LaunchPad 侧排针 · R04-004） |
| [r04-msp430f5529-periph-005.md](./r04-msp430f5529-periph-005.md) | 外设/寄存器 | msp430f5529 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | MSP430F5529 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（MSP430F5529 USB 板 · R04-005） |
| [r04-msp430f5529-periph-006.md](./r04-msp430f5529-periph-006.md) | 外设/寄存器 | msp430f5529 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | MSP430F5529 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（MSP-EXP430F5529LP LaunchPad · R04-006） |
| [r04-msp430f5529-periph-007.md](./r04-msp430f5529-periph-007.md) | 外设/寄存器 | msp430f5529 | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | MSP430F5529 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（MSP430F5529（80-pin LQFP） · R04-007） |
| [r04-msp430f5529-periph-008.md](./r04-msp430f5529-periph-008.md) | 外设/寄存器 | msp430f5529 | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | MSP430F5529 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（MSP430F5528 · R04-008） |
| [r04-msp430f5529-periph-009.md](./r04-msp430f5529-periph-009.md) | 外设/寄存器 | msp430f5529 | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | MSP430F5529 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（MSP430F5529 LaunchPad 侧排针 · R04-009） |
| [r04-msp430f5529-wiring-001.md](./r04-msp430f5529-wiring-001.md) | 模块接线 | msp430f5529 | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | MSP430F5529 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（MSP-EXP430F5529LP LaunchPad · R04-001） |
| [r04-msp430f5529-wiring-002.md](./r04-msp430f5529-wiring-002.md) | 模块接线 | msp430f5529 | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | MSP430F5529 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（MSP430F5529（80-pin LQFP） · R04-002） |
| [r04-msp430f5529-wiring-003.md](./r04-msp430f5529-wiring-003.md) | 模块接线 | msp430f5529 | ADC/模拟采样：ADC 校准与线性化（接线与保护） | MSP430F5529 模块接线速查表：ADC 校准与线性化（接线与保护）（MSP430F5528 · R04-003） |
| [r04-msp430f5529-wiring-004.md](./r04-msp430f5529-wiring-004.md) | 模块接线 | msp430f5529 | ADC/模拟采样：ADC 噪声滤波与平均值（接线与保护） | MSP430F5529 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（MSP430F5529 LaunchPad 侧排针 · R04-004） |
| [r04-msp430f5529-wiring-005.md](./r04-msp430f5529-wiring-005.md) | 模块接线 | msp430f5529 | ADC/模拟采样：ADC 过压保护与误差预算（接线与保护） | MSP430F5529 模块接线速查表：ADC 过压保护与误差预算（接线与保护）（MSP430F5529 USB 板 · R04-005） |
| [r04-msp430f5529-toolchain-001.md](./r04-msp430f5529-toolchain-001.md) | 工具链命令 | msp430f5529 | 电源/低功耗：保险丝与反接保护（命令与验证） | MSP430F5529 工具链命令速查表：保险丝与反接保护（命令与验证）（MSP-EXP430F5529LP LaunchPad · R04-001） |
| [r04-msp430f5529-toolchain-002.md](./r04-msp430f5529-toolchain-002.md) | 工具链命令 | msp430f5529 | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | MSP430F5529 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（MSP430F5529（80-pin LQFP） · R04-002） |
| [r04-msp430f5529-toolchain-003.md](./r04-msp430f5529-toolchain-003.md) | 工具链命令 | msp430f5529 | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | MSP430F5529 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（MSP430F5528 · R04-003） |
| [r04-msp430f5529-toolchain-004.md](./r04-msp430f5529-toolchain-004.md) | 工具链命令 | msp430f5529 | 电机/执行器：步进电机脉冲与方向（命令与验证） | MSP430F5529 工具链命令速查表：步进电机脉冲与方向（命令与验证）（MSP430F5529 LaunchPad 侧排针 · R04-004） |
| [r04-msp430f5529-toolchain-005.md](./r04-msp430f5529-toolchain-005.md) | 工具链命令 | msp430f5529 | 电机/执行器：编码器 A/B 相输入（命令与验证） | MSP430F5529 工具链命令速查表：编码器 A/B 相输入（命令与验证）（MSP430F5529 USB 板 · R04-005） |
| [r04-msp430f5529-toolchain-006.md](./r04-msp430f5529-toolchain-006.md) | 工具链命令 | msp430f5529 | 电机/执行器：电机电流采样（命令与验证） | MSP430F5529 工具链命令速查表：电机电流采样（命令与验证）（MSP-EXP430F5529LP LaunchPad · R04-006） |
| [r04-msp430f5529-error-001.md](./r04-msp430f5529-error-001.md) | 错误码 | msp430f5529 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | MSP430F5529 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（MSP-EXP430F5529LP LaunchPad · R04-001） |
| [r04-msp430f5529-error-002.md](./r04-msp430f5529-error-002.md) | 错误码 | msp430f5529 | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | MSP430F5529 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（MSP430F5529（80-pin LQFP） · R04-002） |
| [r04-msp430f5529-error-003.md](./r04-msp430f5529-error-003.md) | 错误码 | msp430f5529 | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | MSP430F5529 错误码速查表：ADC 校准与线性化（定位与恢复）（MSP430F5528 · R04-003） |
| [r04-msp430f5529-error-004.md](./r04-msp430f5529-error-004.md) | 错误码 | msp430f5529 | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | MSP430F5529 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（MSP430F5529 LaunchPad 侧排针 · R04-004） |
| [r04-msp430f5529-error-005.md](./r04-msp430f5529-error-005.md) | 错误码 | msp430f5529 | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | MSP430F5529 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（MSP430F5529 USB 板 · R04-005） |
| [r04-msp430f5529-api-001.md](./r04-msp430f5529-api-001.md) | API 对照 | msp430f5529 | 电源/低功耗：复位与上电时序（API 与寄存器） | MSP430F5529 API 对照速查表：复位与上电时序（API 与寄存器）（MSP-EXP430F5529LP LaunchPad · R04-001） |
| [r04-msp430f5529-api-002.md](./r04-msp430f5529-api-002.md) | API 对照 | msp430f5529 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | MSP430F5529 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（MSP430F5529（80-pin LQFP） · R04-002） |
| [r04-msp430f5529-api-003.md](./r04-msp430f5529-api-003.md) | API 对照 | msp430f5529 | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | MSP430F5529 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（MSP430F5528 · R04-003） |
| [r04-msp430f5529-api-004.md](./r04-msp430f5529-api-004.md) | API 对照 | msp430f5529 | 电源/低功耗：核心电压与电源域（API 与寄存器） | MSP430F5529 API 对照速查表：核心电压与电源域（API 与寄存器）（MSP430F5529 LaunchPad 侧排针 · R04-004） |
| [r04-msp430f5529-api-005.md](./r04-msp430f5529-api-005.md) | API 对照 | msp430f5529 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | MSP430F5529 API 对照速查表：电流采样与功耗测量（API 与寄存器）（MSP430F5529 USB 板 · R04-005） |
| [r04-msp430f5529-api-006.md](./r04-msp430f5529-api-006.md) | API 对照 | msp430f5529 | 电源/低功耗：保险丝与反接保护（API 与寄存器） | MSP430F5529 API 对照速查表：保险丝与反接保护（API 与寄存器）（MSP-EXP430F5529LP LaunchPad · R04-006） |
| [r04-msp430f5529-porting-001.md](./r04-msp430f5529-porting-001.md) | 移植/验证 | msp430f5529 | 电池/充电管理：电池保护板与均衡（迁移与回归） | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529——电池保护板与均衡（迁移与回归）（MSP430G2 LaunchPad → MSP430F5529 · R04-001） |
| [r04-msp430f5529-porting-002.md](./r04-msp430f5529-porting-002.md) | 移植/验证 | msp430f5529 | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | MSP430F5529 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5529——电源路径与 USB 电池切换（迁移与回归）（STM32L4/L4+ → MSP430F5529 · R04-002） |
| [r04-msp430f5529-porting-003.md](./r04-msp430f5529-porting-003.md) | 移植/验证 | msp430f5529 | 电池/充电管理：低功耗续航与休眠（迁移与回归） | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529——低功耗续航与休眠（迁移与回归）（MSP430G2 LaunchPad → MSP430F5529 · R04-003） |
| [r04-msp430f5529-porting-004.md](./r04-msp430f5529-porting-004.md) | 移植/验证 | msp430f5529 | ADC/模拟采样：ADC 通道分配与输入引脚（迁移与回归） | MSP430F5529 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5529——ADC 通道分配与输入引脚（迁移与回归）（MSP430F6xx → MSP430F5529 · R04-004） |
| [r04-msp430f5529-porting-005.md](./r04-msp430f5529-porting-005.md) | 移植/验证 | msp430f5529 | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529——ADC 参考电压与去耦（迁移与回归）（MSP430G2 LaunchPad → MSP430F5529 · R04-005） |
| [r04-msp430f6xx-pinout-001.md](./r04-msp430f6xx-pinout-001.md) | 引脚映射 | msp430f6xx | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | MSP430F6xx 引脚映射速查表：ADC 校准与线性化（引脚与电气）（MSP430F6736（100-pin） · R04-001） |
| [r04-msp430f6xx-pinout-002.md](./r04-msp430f6xx-pinout-002.md) | 引脚映射 | msp430f6xx | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | MSP430F6xx 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（MSP430F6726 · R04-002） |
| [r04-msp430f6xx-pinout-003.md](./r04-msp430f6xx-pinout-003.md) | 引脚映射 | msp430f6xx | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | MSP430F6xx 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（MSP430F67641 · R04-003） |
| [r04-msp430f6xx-pinout-004.md](./r04-msp430f6xx-pinout-004.md) | 引脚映射 | msp430f6xx | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | MSP430F6xx 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（MSP430F6779 · R04-004） |
| [r04-msp430f6xx-pinout-005.md](./r04-msp430f6xx-pinout-005.md) | 引脚映射 | msp430f6xx | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | MSP430F6xx 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（MSP430F6xx 评估板 · R04-005） |
| [r04-msp430f6xx-pinout-006.md](./r04-msp430f6xx-pinout-006.md) | 引脚映射 | msp430f6xx | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | MSP430F6xx 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（MSP430F6736（100-pin） · R04-006） |
| [r04-msp430f6xx-pinout-007.md](./r04-msp430f6xx-pinout-007.md) | 引脚映射 | msp430f6xx | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | MSP430F6xx 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（MSP430F6726 · R04-007） |
| [r04-msp430f6xx-pinout-008.md](./r04-msp430f6xx-pinout-008.md) | 引脚映射 | msp430f6xx | PWM/定时输出：PWM 调光与限流（引脚与电气） | MSP430F6xx 引脚映射速查表：PWM 调光与限流（引脚与电气）（MSP430F67641 · R04-008） |
| [r04-msp430f6xx-pinout-009.md](./r04-msp430f6xx-pinout-009.md) | 引脚映射 | msp430f6xx | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | MSP430F6xx 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（MSP430F6779 · R04-009） |
| [r04-msp430f6xx-pinout-010.md](./r04-msp430f6xx-pinout-010.md) | 引脚映射 | msp430f6xx | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | MSP430F6xx 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（MSP430F6xx 评估板 · R04-010） |
| [r04-msp430f6xx-pinout-011.md](./r04-msp430f6xx-pinout-011.md) | 引脚映射 | msp430f6xx | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | MSP430F6xx 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（MSP430F6736（100-pin） · R04-011） |
| [r04-msp430f6xx-periph-001.md](./r04-msp430f6xx-periph-001.md) | 外设/寄存器 | msp430f6xx | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（MSP430F6736（100-pin） · R04-001） |
| [r04-msp430f6xx-periph-002.md](./r04-msp430f6xx-periph-002.md) | 外设/寄存器 | msp430f6xx | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（MSP430F6726 · R04-002） |
| [r04-msp430f6xx-periph-003.md](./r04-msp430f6xx-periph-003.md) | 外设/寄存器 | msp430f6xx | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（MSP430F67641 · R04-003） |
| [r04-msp430f6xx-periph-004.md](./r04-msp430f6xx-periph-004.md) | 外设/寄存器 | msp430f6xx | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（MSP430F6779 · R04-004） |
| [r04-msp430f6xx-periph-005.md](./r04-msp430f6xx-periph-005.md) | 外设/寄存器 | msp430f6xx | 电机/执行器：电机电流采样（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：电机电流采样（寄存器与配置）（MSP430F6xx 评估板 · R04-005） |
| [r04-msp430f6xx-periph-006.md](./r04-msp430f6xx-periph-006.md) | 外设/寄存器 | msp430f6xx | 电机/执行器：限位开关与急停输入（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（MSP430F6736（100-pin） · R04-006） |
| [r04-msp430f6xx-periph-007.md](./r04-msp430f6xx-periph-007.md) | 外设/寄存器 | msp430f6xx | 电机/执行器：舵机供电与 PWM（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（MSP430F6726 · R04-007） |
| [r04-msp430f6xx-periph-008.md](./r04-msp430f6xx-periph-008.md) | 外设/寄存器 | msp430f6xx | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（MSP430F67641 · R04-008） |
| [r04-msp430f6xx-periph-009.md](./r04-msp430f6xx-periph-009.md) | 外设/寄存器 | msp430f6xx | 电池/充电管理：电池电压采样与分压（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（MSP430F6779 · R04-009） |
| [r04-msp430f6xx-periph-010.md](./r04-msp430f6xx-periph-010.md) | 外设/寄存器 | msp430f6xx | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（MSP430F6xx 评估板 · R04-010） |
| [r04-msp430f6xx-periph-011.md](./r04-msp430f6xx-periph-011.md) | 外设/寄存器 | msp430f6xx | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | MSP430F6xx 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（MSP430F6736（100-pin） · R04-011） |
| [r04-msp430f6xx-wiring-001.md](./r04-msp430f6xx-wiring-001.md) | 模块接线 | msp430f6xx | 电池/充电管理：低功耗续航与休眠（接线与保护） | MSP430F6xx 模块接线速查表：低功耗续航与休眠（接线与保护）（MSP430F6736（100-pin） · R04-001） |
| [r04-msp430f6xx-wiring-002.md](./r04-msp430f6xx-wiring-002.md) | 模块接线 | msp430f6xx | ADC/模拟采样：ADC 通道分配与输入引脚（接线与保护） | MSP430F6xx 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（MSP430F6726 · R04-002） |
| [r04-msp430f6xx-wiring-003.md](./r04-msp430f6xx-wiring-003.md) | 模块接线 | msp430f6xx | ADC/模拟采样：ADC 参考电压与去耦（接线与保护） | MSP430F6xx 模块接线速查表：ADC 参考电压与去耦（接线与保护）（MSP430F67641 · R04-003） |
| [r04-msp430f6xx-wiring-004.md](./r04-msp430f6xx-wiring-004.md) | 模块接线 | msp430f6xx | ADC/模拟采样：ADC 采样时间与输入阻抗（接线与保护） | MSP430F6xx 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（MSP430F6779 · R04-004） |
| [r04-msp430f6xx-wiring-005.md](./r04-msp430f6xx-wiring-005.md) | 模块接线 | msp430f6xx | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | MSP430F6xx 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（MSP430F6xx 评估板 · R04-005） |
| [r04-msp430f6xx-wiring-006.md](./r04-msp430f6xx-wiring-006.md) | 模块接线 | msp430f6xx | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | MSP430F6xx 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（MSP430F6736（100-pin） · R04-006） |
| [r04-msp430f6xx-wiring-007.md](./r04-msp430f6xx-wiring-007.md) | 模块接线 | msp430f6xx | ADC/模拟采样：ADC 校准与线性化（接线与保护） | MSP430F6xx 模块接线速查表：ADC 校准与线性化（接线与保护）（MSP430F6726 · R04-007） |
| [r04-msp430f6xx-toolchain-001.md](./r04-msp430f6xx-toolchain-001.md) | 工具链命令 | msp430f6xx | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | MSP430F6xx 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（MSP430F6736（100-pin） · R04-001） |
| [r04-msp430f6xx-toolchain-002.md](./r04-msp430f6xx-toolchain-002.md) | 工具链命令 | msp430f6xx | 电源/低功耗：主电源输入与稳压（命令与验证） | MSP430F6xx 工具链命令速查表：主电源输入与稳压（命令与验证）（MSP430F6726 · R04-002） |
| [r04-msp430f6xx-toolchain-003.md](./r04-msp430f6xx-toolchain-003.md) | 工具链命令 | msp430f6xx | 电源/低功耗：电源去耦与地回流（命令与验证） | MSP430F6xx 工具链命令速查表：电源去耦与地回流（命令与验证）（MSP430F67641 · R04-003） |
| [r04-msp430f6xx-toolchain-004.md](./r04-msp430f6xx-toolchain-004.md) | 工具链命令 | msp430f6xx | 电源/低功耗：复位与上电时序（命令与验证） | MSP430F6xx 工具链命令速查表：复位与上电时序（命令与验证）（MSP430F6779 · R04-004） |
| [r04-msp430f6xx-toolchain-005.md](./r04-msp430f6xx-toolchain-005.md) | 工具链命令 | msp430f6xx | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | MSP430F6xx 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（MSP430F6xx 评估板 · R04-005） |
| [r04-msp430f6xx-toolchain-006.md](./r04-msp430f6xx-toolchain-006.md) | 工具链命令 | msp430f6xx | 电源/低功耗：低功耗模式与唤醒（命令与验证） | MSP430F6xx 工具链命令速查表：低功耗模式与唤醒（命令与验证）（MSP430F6736（100-pin） · R04-006） |
| [r04-msp430f6xx-toolchain-007.md](./r04-msp430f6xx-toolchain-007.md) | 工具链命令 | msp430f6xx | 电源/低功耗：核心电压与电源域（命令与验证） | MSP430F6xx 工具链命令速查表：核心电压与电源域（命令与验证）（MSP430F6726 · R04-007） |
| [r04-msp430f6xx-toolchain-008.md](./r04-msp430f6xx-toolchain-008.md) | 工具链命令 | msp430f6xx | 电源/低功耗：电流采样与功耗测量（命令与验证） | MSP430F6xx 工具链命令速查表：电流采样与功耗测量（命令与验证）（MSP430F67641 · R04-008） |
| [r04-msp430f6xx-error-001.md](./r04-msp430f6xx-error-001.md) | 错误码 | msp430f6xx | 电源/低功耗：电流采样与功耗测量（定位与恢复） | MSP430F6xx 错误码速查表：电流采样与功耗测量（定位与恢复）（MSP430F6736（100-pin） · R04-001） |
| [r04-msp430f6xx-error-002.md](./r04-msp430f6xx-error-002.md) | 错误码 | msp430f6xx | 电源/低功耗：保险丝与反接保护（定位与恢复） | MSP430F6xx 错误码速查表：保险丝与反接保护（定位与恢复）（MSP430F6726 · R04-002） |
| [r04-msp430f6xx-error-003.md](./r04-msp430f6xx-error-003.md) | 错误码 | msp430f6xx | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | MSP430F6xx 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（MSP430F67641 · R04-003） |
| [r04-msp430f6xx-error-004.md](./r04-msp430f6xx-error-004.md) | 错误码 | msp430f6xx | 电机/执行器：H 桥互补 PWM 与死区（定位与恢复） | MSP430F6xx 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（MSP430F6779 · R04-004） |
| [r04-msp430f6xx-error-005.md](./r04-msp430f6xx-error-005.md) | 错误码 | msp430f6xx | 电机/执行器：步进电机脉冲与方向（定位与恢复） | MSP430F6xx 错误码速查表：步进电机脉冲与方向（定位与恢复）（MSP430F6xx 评估板 · R04-005） |
| [r04-msp430f6xx-error-006.md](./r04-msp430f6xx-error-006.md) | 错误码 | msp430f6xx | 电机/执行器：编码器 A/B 相输入（定位与恢复） | MSP430F6xx 错误码速查表：编码器 A/B 相输入（定位与恢复）（MSP430F6736（100-pin） · R04-006） |
| [r04-msp430f6xx-error-007.md](./r04-msp430f6xx-error-007.md) | 错误码 | msp430f6xx | 电机/执行器：电机电流采样（定位与恢复） | MSP430F6xx 错误码速查表：电机电流采样（定位与恢复）（MSP430F6726 · R04-007） |
| [r04-msp430f6xx-api-001.md](./r04-msp430f6xx-api-001.md) | API 对照 | msp430f6xx | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | MSP430F6xx API 对照速查表：充电芯片使能与状态（API 与寄存器）（MSP430F6736（100-pin） · R04-001） |
| [r04-msp430f6xx-api-002.md](./r04-msp430f6xx-api-002.md) | API 对照 | msp430f6xx | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | MSP430F6xx API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（MSP430F6726 · R04-002） |
| [r04-msp430f6xx-api-003.md](./r04-msp430f6xx-api-003.md) | API 对照 | msp430f6xx | 电池/充电管理：NTC 温度采样（API 与寄存器） | MSP430F6xx API 对照速查表：NTC 温度采样（API 与寄存器）（MSP430F67641 · R04-003） |
| [r04-msp430f6xx-api-004.md](./r04-msp430f6xx-api-004.md) | API 对照 | msp430f6xx | 电池/充电管理：欠压与过流保护（API 与寄存器） | MSP430F6xx API 对照速查表：欠压与过流保护（API 与寄存器）（MSP430F6779 · R04-004） |
| [r04-msp430f6xx-api-005.md](./r04-msp430f6xx-api-005.md) | API 对照 | msp430f6xx | 电池/充电管理：电池保护板与均衡（API 与寄存器） | MSP430F6xx API 对照速查表：电池保护板与均衡（API 与寄存器）（MSP430F6xx 评估板 · R04-005） |
| [r04-msp430f6xx-api-006.md](./r04-msp430f6xx-api-006.md) | API 对照 | msp430f6xx | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | MSP430F6xx API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（MSP430F6736（100-pin） · R04-006） |
| [r04-msp430f6xx-porting-001.md](./r04-msp430f6xx-porting-001.md) | 移植/验证 | msp430f6xx | PWM/定时输出：PWM 高频驱动与走线（迁移与回归） | MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——PWM 高频驱动与走线（迁移与回归）（STM32L4/L4+ → MSP430F6xx · R04-001） |
| [r04-msp430f6xx-porting-002.md](./r04-msp430f6xx-porting-002.md) | 移植/验证 | msp430f6xx | 电源/低功耗：主电源输入与稳压（迁移与回归） | MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F6xx——主电源输入与稳压（迁移与回归）（MSP430G2 LaunchPad → MSP430F6xx · R04-002） |
| [r04-msp430f6xx-porting-003.md](./r04-msp430f6xx-porting-003.md) | 移植/验证 | msp430f6xx | 电源/低功耗：电源去耦与地回流（迁移与回归） | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——电源去耦与地回流（迁移与回归）（MSP430F5529 → MSP430F6xx · R04-003） |
| [r04-msp430f6xx-porting-004.md](./r04-msp430f6xx-porting-004.md) | 移植/验证 | msp430f6xx | 电源/低功耗：复位与上电时序（迁移与回归） | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——复位与上电时序（迁移与回归）（MSP430F5529 → MSP430F6xx · R04-004） |
| [r04-msp430f6xx-porting-005.md](./r04-msp430f6xx-porting-005.md) | 移植/验证 | msp430f6xx | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F6xx——模拟电源 AVCC/VDDA 与参考（迁移与回归）（MSP430G2 LaunchPad → MSP430F6xx · R04-005） |
| [r04-msp430fr59-pinout-001.md](./r04-msp430fr59-pinout-001.md) | 引脚映射 | msp430fr59 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | MSP430FR59xx 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（MSP430FR5969 · R04-001） |
| [r04-msp430fr59-pinout-002.md](./r04-msp430fr59-pinout-002.md) | 引脚映射 | msp430fr59 | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | MSP430FR59xx 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（MSP430FR5994 · R04-002） |
| [r04-msp430fr59-pinout-003.md](./r04-msp430fr59-pinout-003.md) | 引脚映射 | msp430fr59 | PWM/定时输出：PWM 调光与限流（引脚与电气） | MSP430FR59xx 引脚映射速查表：PWM 调光与限流（引脚与电气）（MSP-EXP430FR5969 LaunchPad · R04-003） |
| [r04-msp430fr59-pinout-004.md](./r04-msp430fr59-pinout-004.md) | 引脚映射 | msp430fr59 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | MSP430FR59xx 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（MSP430FR59691 · R04-004） |
| [r04-msp430fr59-pinout-005.md](./r04-msp430fr59-pinout-005.md) | 引脚映射 | msp430fr59 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | MSP430FR59xx 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（MSP430FR58xx · R04-005） |
| [r04-msp430fr59-periph-001.md](./r04-msp430fr59-periph-001.md) | 外设/寄存器 | msp430fr59 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | MSP430FR59xx 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（MSP430FR5969 · R04-001） |
| [r04-msp430fr59-periph-002.md](./r04-msp430fr59-periph-002.md) | 外设/寄存器 | msp430fr59 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | MSP430FR59xx 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（MSP430FR5994 · R04-002） |
| [r04-msp430fr59-periph-003.md](./r04-msp430fr59-periph-003.md) | 外设/寄存器 | msp430fr59 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | MSP430FR59xx 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（MSP-EXP430FR5969 LaunchPad · R04-003） |
| [r04-msp430fr59-periph-004.md](./r04-msp430fr59-periph-004.md) | 外设/寄存器 | msp430fr59 | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | MSP430FR59xx 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（MSP430FR59691 · R04-004） |
| [r04-msp430fr59-periph-005.md](./r04-msp430fr59-periph-005.md) | 外设/寄存器 | msp430fr59 | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | MSP430FR59xx 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（MSP430FR58xx · R04-005） |
| [r04-msp430fr59-wiring-001.md](./r04-msp430fr59-wiring-001.md) | 模块接线 | msp430fr59 | 电源/低功耗：主电源输入与稳压（接线与保护） | MSP430FR59xx 模块接线速查表：主电源输入与稳压（接线与保护）（MSP430FR5969 · R04-001） |
| [r04-msp430fr59-wiring-002.md](./r04-msp430fr59-wiring-002.md) | 模块接线 | msp430fr59 | 电源/低功耗：电源去耦与地回流（接线与保护） | MSP430FR59xx 模块接线速查表：电源去耦与地回流（接线与保护）（MSP430FR5994 · R04-002） |
| [r04-msp430fr59-wiring-003.md](./r04-msp430fr59-wiring-003.md) | 模块接线 | msp430fr59 | 电源/低功耗：复位与上电时序（接线与保护） | MSP430FR59xx 模块接线速查表：复位与上电时序（接线与保护）（MSP-EXP430FR5969 LaunchPad · R04-003） |
| [r04-msp430fr59-toolchain-001.md](./r04-msp430fr59-toolchain-001.md) | 工具链命令 | msp430fr59 | PWM/定时输出：PWM 调光与限流（命令与验证） | MSP430FR59xx 工具链命令速查表：PWM 调光与限流（命令与验证）（MSP430FR5969 · R04-001） |
| [r04-msp430fr59-toolchain-002.md](./r04-msp430fr59-toolchain-002.md) | 工具链命令 | msp430fr59 | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | MSP430FR59xx 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（MSP430FR5994 · R04-002） |
| [r04-msp430fr59-toolchain-003.md](./r04-msp430fr59-toolchain-003.md) | 工具链命令 | msp430fr59 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | MSP430FR59xx 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（MSP-EXP430FR5969 LaunchPad · R04-003） |
| [r04-msp430fr59-error-001.md](./r04-msp430fr59-error-001.md) | 错误码 | msp430fr59 | 电机/执行器：电机电流采样（定位与恢复） | MSP430FR59xx 错误码速查表：电机电流采样（定位与恢复）（MSP430FR5969 · R04-001） |
| [r04-msp430fr59-error-002.md](./r04-msp430fr59-error-002.md) | 错误码 | msp430fr59 | 电机/执行器：限位开关与急停输入（定位与恢复） | MSP430FR59xx 错误码速查表：限位开关与急停输入（定位与恢复）（MSP430FR5994 · R04-002） |
| [r04-msp430fr59-error-003.md](./r04-msp430fr59-error-003.md) | 错误码 | msp430fr59 | 电机/执行器：舵机供电与 PWM（定位与恢复） | MSP430FR59xx 错误码速查表：舵机供电与 PWM（定位与恢复）（MSP-EXP430FR5969 LaunchPad · R04-003） |
| [r04-msp430fr59-api-001.md](./r04-msp430fr59-api-001.md) | API 对照 | msp430fr59 | PWM/定时输出：PWM 频率与占空比计算（API 与寄存器） | MSP430FR59xx API 对照速查表：PWM 频率与占空比计算（API 与寄存器）（MSP430FR5969 · R04-001） |
| [r04-msp430fr59-api-002.md](./r04-msp430fr59-api-002.md) | API 对照 | msp430fr59 | PWM/定时输出：PWM 互补输出与死区（API 与寄存器） | MSP430FR59xx API 对照速查表：PWM 互补输出与死区（API 与寄存器）（MSP430FR5994 · R04-002） |
| [r04-msp430fr59-api-003.md](./r04-msp430fr59-api-003.md) | API 对照 | msp430fr59 | PWM/定时输出：PWM 舵机 50Hz 控制（API 与寄存器） | MSP430FR59xx API 对照速查表：PWM 舵机 50Hz 控制（API 与寄存器）（MSP-EXP430FR5969 LaunchPad · R04-003） |
| [r04-msp430fr59-porting-001.md](./r04-msp430fr59-porting-001.md) | 移植/验证 | msp430fr59 | 电池/充电管理：欠压与过流保护（迁移与回归） | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——欠压与过流保护（迁移与回归）（MSP430F5525 → MSP430FR59xx · R04-001） |
| [r04-msp430fr59-porting-002.md](./r04-msp430fr59-porting-002.md) | 移植/验证 | msp430fr59 | 电池/充电管理：电池保护板与均衡（迁移与回归） | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——电池保护板与均衡（迁移与回归）（MSP430F5525 → MSP430FR59xx · R04-002） |
| [r04-msp430fr59-porting-003.md](./r04-msp430fr59-porting-003.md) | 移植/验证 | msp430fr59 | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——电源路径与 USB 电池切换（迁移与回归）（MSP430F5525 → MSP430FR59xx · R04-003） |
| [r04-msp430g2-pinout-001.md](./r04-msp430g2-pinout-001.md) | 引脚映射 | msp430g2 | 电机/执行器：舵机供电与 PWM（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：舵机供电与 PWM（引脚与电气）（MSP-EXP430G2ET（MSP430G2553） · R04-001） |
| [r04-msp430g2-pinout-002.md](./r04-msp430g2-pinout-002.md) | 引脚映射 | msp430g2 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（MSP430G2553（DIP-20） · R04-002） |
| [r04-msp430g2-pinout-003.md](./r04-msp430g2-pinout-003.md) | 引脚映射 | msp430g2 | 电池/充电管理：电池电压采样与分压（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：电池电压采样与分压（引脚与电气）（MSP430G2452 · R04-003） |
| [r04-msp430g2-pinout-004.md](./r04-msp430g2-pinout-004.md) | 引脚映射 | msp430g2 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：充电芯片使能与状态（引脚与电气）（MSP430G2231 · R04-004） |
| [r04-msp430g2-pinout-005.md](./r04-msp430g2-pinout-005.md) | 引脚映射 | msp430g2 | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（MSP430G2955 · R04-005） |
| [r04-msp430g2-pinout-006.md](./r04-msp430g2-pinout-006.md) | 引脚映射 | msp430g2 | 电池/充电管理：NTC 温度采样（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：NTC 温度采样（引脚与电气）（MSP-EXP430G2ET（MSP430G2553） · R04-006） |
| [r04-msp430g2-pinout-007.md](./r04-msp430g2-pinout-007.md) | 引脚映射 | msp430g2 | 电池/充电管理：欠压与过流保护（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：欠压与过流保护（引脚与电气）（MSP430G2553（DIP-20） · R04-007） |
| [r04-msp430g2-pinout-008.md](./r04-msp430g2-pinout-008.md) | 引脚映射 | msp430g2 | 电池/充电管理：电池保护板与均衡（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：电池保护板与均衡（引脚与电气）（MSP430G2452 · R04-008） |
| [r04-msp430g2-pinout-009.md](./r04-msp430g2-pinout-009.md) | 引脚映射 | msp430g2 | 电池/充电管理：电源路径与 USB 电池切换（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（MSP430G2231 · R04-009） |
| [r04-msp430g2-pinout-010.md](./r04-msp430g2-pinout-010.md) | 引脚映射 | msp430g2 | 电池/充电管理：低功耗续航与休眠（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：低功耗续航与休眠（引脚与电气）（MSP430G2955 · R04-010） |
| [r04-msp430g2-pinout-011.md](./r04-msp430g2-pinout-011.md) | 引脚映射 | msp430g2 | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | MSP430G2 LaunchPad 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（MSP-EXP430G2ET（MSP430G2553） · R04-011） |
| [r04-msp430g2-periph-001.md](./r04-msp430g2-periph-001.md) | 外设/寄存器 | msp430g2 | 电源/低功耗：复位与上电时序（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：复位与上电时序（寄存器与配置）（MSP-EXP430G2ET（MSP430G2553） · R04-001） |
| [r04-msp430g2-periph-002.md](./r04-msp430g2-periph-002.md) | 外设/寄存器 | msp430g2 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（MSP430G2553（DIP-20） · R04-002） |
| [r04-msp430g2-periph-003.md](./r04-msp430g2-periph-003.md) | 外设/寄存器 | msp430g2 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（MSP430G2452 · R04-003） |
| [r04-msp430g2-periph-004.md](./r04-msp430g2-periph-004.md) | 外设/寄存器 | msp430g2 | 电源/低功耗：核心电压与电源域（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（MSP430G2231 · R04-004） |
| [r04-msp430g2-periph-005.md](./r04-msp430g2-periph-005.md) | 外设/寄存器 | msp430g2 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（MSP430G2955 · R04-005） |
| [r04-msp430g2-periph-006.md](./r04-msp430g2-periph-006.md) | 外设/寄存器 | msp430g2 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（MSP-EXP430G2ET（MSP430G2553） · R04-006） |
| [r04-msp430g2-periph-007.md](./r04-msp430g2-periph-007.md) | 外设/寄存器 | msp430g2 | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（MSP430G2553（DIP-20） · R04-007） |
| [r04-msp430g2-periph-008.md](./r04-msp430g2-periph-008.md) | 外设/寄存器 | msp430g2 | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（MSP430G2452 · R04-008） |
| [r04-msp430g2-periph-009.md](./r04-msp430g2-periph-009.md) | 外设/寄存器 | msp430g2 | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（MSP430G2231 · R04-009） |
| [r04-msp430g2-periph-010.md](./r04-msp430g2-periph-010.md) | 外设/寄存器 | msp430g2 | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（MSP430G2955 · R04-010） |
| [r04-msp430g2-periph-011.md](./r04-msp430g2-periph-011.md) | 外设/寄存器 | msp430g2 | 电机/执行器：电机电流采样（寄存器与配置） | MSP430G2 LaunchPad 外设/寄存器速查表：电机电流采样（寄存器与配置）（MSP-EXP430G2ET（MSP430G2553） · R04-011） |
| [r04-msp430g2-wiring-001.md](./r04-msp430g2-wiring-001.md) | 模块接线 | msp430g2 | PWM/定时输出：PWM 频率与占空比计算（接线与保护） | MSP430G2 LaunchPad 模块接线速查表：PWM 频率与占空比计算（接线与保护）（MSP-EXP430G2ET（MSP430G2553） · R04-001） |
| [r04-msp430g2-wiring-002.md](./r04-msp430g2-wiring-002.md) | 模块接线 | msp430g2 | PWM/定时输出：PWM 互补输出与死区（接线与保护） | MSP430G2 LaunchPad 模块接线速查表：PWM 互补输出与死区（接线与保护）（MSP430G2553（DIP-20） · R04-002） |
| [r04-msp430g2-wiring-003.md](./r04-msp430g2-wiring-003.md) | 模块接线 | msp430g2 | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | MSP430G2 LaunchPad 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（MSP430G2452 · R04-003） |
| [r04-msp430g2-wiring-004.md](./r04-msp430g2-wiring-004.md) | 模块接线 | msp430g2 | PWM/定时输出：PWM 调光与限流（接线与保护） | MSP430G2 LaunchPad 模块接线速查表：PWM 调光与限流（接线与保护）（MSP430G2231 · R04-004） |
| [r04-msp430g2-wiring-005.md](./r04-msp430g2-wiring-005.md) | 模块接线 | msp430g2 | PWM/定时输出：PWM 输入捕获与编码器（接线与保护） | MSP430G2 LaunchPad 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（MSP430G2955 · R04-005） |
| [r04-msp430g2-wiring-006.md](./r04-msp430g2-wiring-006.md) | 模块接线 | msp430g2 | PWM/定时输出：PWM 刹车与急停保护（接线与保护） | MSP430G2 LaunchPad 模块接线速查表：PWM 刹车与急停保护（接线与保护）（MSP-EXP430G2ET（MSP430G2553） · R04-006） |
| [r04-msp430g2-wiring-007.md](./r04-msp430g2-wiring-007.md) | 模块接线 | msp430g2 | PWM/定时输出：PWM 高频驱动与走线（接线与保护） | MSP430G2 LaunchPad 模块接线速查表：PWM 高频驱动与走线（接线与保护）（MSP430G2553（DIP-20） · R04-007） |
| [r04-msp430g2-toolchain-001.md](./r04-msp430g2-toolchain-001.md) | 工具链命令 | msp430g2 | 电源/低功耗：保险丝与反接保护（命令与验证） | MSP430G2 LaunchPad 工具链命令速查表：保险丝与反接保护（命令与验证）（MSP-EXP430G2ET（MSP430G2553） · R04-001） |
| [r04-msp430g2-toolchain-002.md](./r04-msp430g2-toolchain-002.md) | 工具链命令 | msp430g2 | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | MSP430G2 LaunchPad 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（MSP430G2553（DIP-20） · R04-002） |
| [r04-msp430g2-toolchain-003.md](./r04-msp430g2-toolchain-003.md) | 工具链命令 | msp430g2 | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | MSP430G2 LaunchPad 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（MSP430G2452 · R04-003） |
| [r04-msp430g2-toolchain-004.md](./r04-msp430g2-toolchain-004.md) | 工具链命令 | msp430g2 | 电机/执行器：步进电机脉冲与方向（命令与验证） | MSP430G2 LaunchPad 工具链命令速查表：步进电机脉冲与方向（命令与验证）（MSP430G2231 · R04-004） |
| [r04-msp430g2-toolchain-005.md](./r04-msp430g2-toolchain-005.md) | 工具链命令 | msp430g2 | 电机/执行器：编码器 A/B 相输入（命令与验证） | MSP430G2 LaunchPad 工具链命令速查表：编码器 A/B 相输入（命令与验证）（MSP430G2955 · R04-005） |
| [r04-msp430g2-toolchain-006.md](./r04-msp430g2-toolchain-006.md) | 工具链命令 | msp430g2 | 电机/执行器：电机电流采样（命令与验证） | MSP430G2 LaunchPad 工具链命令速查表：电机电流采样（命令与验证）（MSP-EXP430G2ET（MSP430G2553） · R04-006） |
| [r04-msp430g2-toolchain-007.md](./r04-msp430g2-toolchain-007.md) | 工具链命令 | msp430g2 | 电机/执行器：限位开关与急停输入（命令与验证） | MSP430G2 LaunchPad 工具链命令速查表：限位开关与急停输入（命令与验证）（MSP430G2553（DIP-20） · R04-007） |
| [r04-msp430g2-toolchain-008.md](./r04-msp430g2-toolchain-008.md) | 工具链命令 | msp430g2 | 电机/执行器：舵机供电与 PWM（命令与验证） | MSP430G2 LaunchPad 工具链命令速查表：舵机供电与 PWM（命令与验证）（MSP430G2452 · R04-008） |
| [r04-msp430g2-error-001.md](./r04-msp430g2-error-001.md) | 错误码 | msp430g2 | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | MSP430G2 LaunchPad 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（MSP-EXP430G2ET（MSP430G2553） · R04-001） |
| [r04-msp430g2-error-002.md](./r04-msp430g2-error-002.md) | 错误码 | msp430g2 | 电池/充电管理：低功耗续航与休眠（定位与恢复） | MSP430G2 LaunchPad 错误码速查表：低功耗续航与休眠（定位与恢复）（MSP430G2553（DIP-20） · R04-002） |
| [r04-msp430g2-error-003.md](./r04-msp430g2-error-003.md) | 错误码 | msp430g2 | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | MSP430G2 LaunchPad 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（MSP430G2452 · R04-003） |
| [r04-msp430g2-error-004.md](./r04-msp430g2-error-004.md) | 错误码 | msp430g2 | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | MSP430G2 LaunchPad 错误码速查表：ADC 参考电压与去耦（定位与恢复）（MSP430G2231 · R04-004） |
| [r04-msp430g2-error-005.md](./r04-msp430g2-error-005.md) | 错误码 | msp430g2 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | MSP430G2 LaunchPad 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（MSP430G2955 · R04-005） |
| [r04-msp430g2-error-006.md](./r04-msp430g2-error-006.md) | 错误码 | msp430g2 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | MSP430G2 LaunchPad 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（MSP-EXP430G2ET（MSP430G2553） · R04-006） |
| [r04-msp430g2-error-007.md](./r04-msp430g2-error-007.md) | 错误码 | msp430g2 | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | MSP430G2 LaunchPad 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（MSP430G2553（DIP-20） · R04-007） |
| [r04-msp430g2-api-001.md](./r04-msp430g2-api-001.md) | API 对照 | msp430g2 | PWM/定时输出：PWM 互补输出与死区（API 与寄存器） | MSP430G2 LaunchPad API 对照速查表：PWM 互补输出与死区（API 与寄存器）（MSP-EXP430G2ET（MSP430G2553） · R04-001） |
| [r04-msp430g2-api-002.md](./r04-msp430g2-api-002.md) | API 对照 | msp430g2 | PWM/定时输出：PWM 舵机 50Hz 控制（API 与寄存器） | MSP430G2 LaunchPad API 对照速查表：PWM 舵机 50Hz 控制（API 与寄存器）（MSP430G2553（DIP-20） · R04-002） |
| [r04-msp430g2-api-003.md](./r04-msp430g2-api-003.md) | API 对照 | msp430g2 | PWM/定时输出：PWM 调光与限流（API 与寄存器） | MSP430G2 LaunchPad API 对照速查表：PWM 调光与限流（API 与寄存器）（MSP430G2452 · R04-003） |
| [r04-msp430g2-api-004.md](./r04-msp430g2-api-004.md) | API 对照 | msp430g2 | PWM/定时输出：PWM 输入捕获与编码器（API 与寄存器） | MSP430G2 LaunchPad API 对照速查表：PWM 输入捕获与编码器（API 与寄存器）（MSP430G2231 · R04-004） |
| [r04-msp430g2-api-005.md](./r04-msp430g2-api-005.md) | API 对照 | msp430g2 | PWM/定时输出：PWM 刹车与急停保护（API 与寄存器） | MSP430G2 LaunchPad API 对照速查表：PWM 刹车与急停保护（API 与寄存器）（MSP430G2955 · R04-005） |
| [r04-msp430g2-api-006.md](./r04-msp430g2-api-006.md) | API 对照 | msp430g2 | PWM/定时输出：PWM 高频驱动与走线（API 与寄存器） | MSP430G2 LaunchPad API 对照速查表：PWM 高频驱动与走线（API 与寄存器）（MSP-EXP430G2ET（MSP430G2553） · R04-006） |
| [r04-msp430g2-porting-001.md](./r04-msp430g2-porting-001.md) | 移植/验证 | msp430g2 | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——ADC 分压采样与量程换算（迁移与回归）（MSP430F5529 → MSP430G2 LaunchPad · R04-001） |
| [r04-msp430g2-porting-002.md](./r04-msp430g2-porting-002.md) | 移植/验证 | msp430g2 | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——ADC 多通道扫描与 DMA（迁移与回归）（MSP430F5529 → MSP430G2 LaunchPad · R04-002） |
| [r04-msp430g2-porting-003.md](./r04-msp430g2-porting-003.md) | 移植/验证 | msp430g2 | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——ADC 校准与线性化（迁移与回归）（STM32L4/L4+ → MSP430G2 LaunchPad · R04-003） |
| [r04-msp430g2-porting-004.md](./r04-msp430g2-porting-004.md) | 移植/验证 | msp430g2 | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——ADC 噪声滤波与平均值（迁移与回归）（MSP430F6xx → MSP430G2 LaunchPad · R04-004） |
| [r04-msp430g2-porting-005.md](./r04-msp430g2-porting-005.md) | 移植/验证 | msp430g2 | ADC/模拟采样：ADC 过压保护与误差预算（迁移与回归） | MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——ADC 过压保护与误差预算（迁移与回归）（STM32L4/L4+ → MSP430G2 LaunchPad · R04-005） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 250 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 6 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 37 |
| BLE/蓝牙低功耗（`ble`） | 36 |
| 以太网/LwIP（`ethernet`） | 33 |
| Thread/Zigbee/802.15.4（`thread`） | 31 |
| LoRaWAN/Sub-GHz（`lorawan`） | 27 |
| MQTT/HTTP/应用协议（`mqtt`） | 27 |
| TLS/DTLS/安全连接（`tls`） | 27 |
| TCP/UDP/IP/网络调试（`network`） | 32 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| msp430g2 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430f5529 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 5、API 对照 6、移植/验证 5 |
| msp430f5525 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 5、错误码 5、API 对照 5、移植/验证 4 |
| msp430f6xx | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430fr59 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 3、错误码 3、API 对照 3、移植/验证 3 |
| msp430-tools | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 3、API 对照 4、移植/验证 3 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-msp430-tools-pinout-001.md](./r05-msp430-tools-pinout-001.md) | 引脚映射 | msp430-tools | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | MSP430 工具与低功耗 引脚映射速查表：外接 AT 网关：DTLS 与 UDP 安全（MSP430 GCC 14.2 + mspdebug · R05-001） |
| [r05-msp430-tools-pinout-002.md](./r05-msp430-tools-pinout-002.md) | 引脚映射 | msp430-tools | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | MSP430 工具与低功耗 引脚映射速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（TI CCS 20.x + MSP430Ware · R05-002） |
| [r05-msp430-tools-pinout-003.md](./r05-msp430-tools-pinout-003.md) | 引脚映射 | msp430-tools | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | MSP430 工具与低功耗 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（MSP-FET / eZ-FET · R05-003） |
| [r05-msp430-tools-pinout-004.md](./r05-msp430-tools-pinout-004.md) | 引脚映射 | msp430-tools | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | MSP430 工具与低功耗 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-004） |
| [r05-msp430-tools-pinout-005.md](./r05-msp430-tools-pinout-005.md) | 引脚映射 | msp430-tools | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | MSP430 工具与低功耗 引脚映射速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（EnergyTrace 功耗测量 · R05-005） |
| [r05-msp430-tools-pinout-006.md](./r05-msp430-tools-pinout-006.md) | 引脚映射 | msp430-tools | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | MSP430 工具与低功耗 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（MSP430 GCC 14.2 + mspdebug · R05-006） |
| [r05-msp430-tools-periph-001.md](./r05-msp430-tools-periph-001.md) | 外设/寄存器 | msp430-tools | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | MSP430 工具与低功耗 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（TI CCS 20.x + MSP430Ware · R05-001） |
| [r05-msp430-tools-periph-002.md](./r05-msp430-tools-periph-002.md) | 外设/寄存器 | msp430-tools | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | MSP430 工具与低功耗 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（MSP-FET / eZ-FET · R05-002） |
| [r05-msp430-tools-periph-003.md](./r05-msp430-tools-periph-003.md) | 外设/寄存器 | msp430-tools | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | MSP430 工具与低功耗 外设/寄存器速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-003） |
| [r05-msp430-tools-periph-004.md](./r05-msp430-tools-periph-004.md) | 外设/寄存器 | msp430-tools | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | MSP430 工具与低功耗 外设/寄存器速查表：外接模组 CA 证书与时间校验（EnergyTrace 功耗测量 · R05-004） |
| [r05-msp430-tools-periph-005.md](./r05-msp430-tools-periph-005.md) | 外设/寄存器 | msp430-tools | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | MSP430 工具与低功耗 外设/寄存器速查表：外接 AT 网关：DNS 解析与缓存（MSP430 GCC 14.2 + mspdebug · R05-005） |
| [r05-msp430-tools-periph-006.md](./r05-msp430-tools-periph-006.md) | 外设/寄存器 | msp430-tools | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | MSP430 工具与低功耗 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（TI CCS 20.x + MSP430Ware · R05-006） |
| [r05-msp430-tools-wiring-001.md](./r05-msp430-tools-wiring-001.md) | 模块接线 | msp430-tools | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | MSP430 工具与低功耗 模块接线速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（MSP-FET / eZ-FET · R05-001） |
| [r05-msp430-tools-wiring-002.md](./r05-msp430-tools-wiring-002.md) | 模块接线 | msp430-tools | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | MSP430 工具与低功耗 模块接线速查表：外接模组 TLS 内存与证书槽位优化（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-002） |
| [r05-msp430-tools-wiring-003.md](./r05-msp430-tools-wiring-003.md) | 模块接线 | msp430-tools | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | MSP430 工具与低功耗 模块接线速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（EnergyTrace 功耗测量 · R05-003） |
| [r05-msp430-tools-toolchain-001.md](./r05-msp430-tools-toolchain-001.md) | 工具链命令 | msp430-tools | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | MSP430 工具与低功耗 工具链命令速查表：外接 AT 网关：防火墙 nftables/iptables（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-001） |
| [r05-msp430-tools-toolchain-002.md](./r05-msp430-tools-toolchain-002.md) | 工具链命令 | msp430-tools | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | MSP430 工具与低功耗 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（EnergyTrace 功耗测量 · R05-002） |
| [r05-msp430-tools-toolchain-003.md](./r05-msp430-tools-toolchain-003.md) | 工具链命令 | msp430-tools | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | MSP430 工具与低功耗 工具链命令速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（MSP430 GCC 14.2 + mspdebug · R05-003） |
| [r05-msp430-tools-toolchain-004.md](./r05-msp430-tools-toolchain-004.md) | 工具链命令 | msp430-tools | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | MSP430 工具与低功耗 工具链命令速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（TI CCS 20.x + MSP430Ware · R05-004） |
| [r05-msp430-tools-toolchain-005.md](./r05-msp430-tools-toolchain-005.md) | 工具链命令 | msp430-tools | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | MSP430 工具与低功耗 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（MSP-FET / eZ-FET · R05-005） |
| [r05-msp430-tools-error-001.md](./r05-msp430-tools-error-001.md) | 错误码 | msp430-tools | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | MSP430 工具与低功耗 错误码速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（EnergyTrace 功耗测量 · R05-001） |
| [r05-msp430-tools-error-002.md](./r05-msp430-tools-error-002.md) | 错误码 | msp430-tools | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | MSP430 工具与低功耗 错误码速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（MSP430 GCC 14.2 + mspdebug · R05-002） |
| [r05-msp430-tools-error-003.md](./r05-msp430-tools-error-003.md) | 错误码 | msp430-tools | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | MSP430 工具与低功耗 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（TI CCS 20.x + MSP430Ware · R05-003） |
| [r05-msp430-tools-api-001.md](./r05-msp430-tools-api-001.md) | API 对照 | msp430-tools | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | MSP430 工具与低功耗 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（MSP430 GCC 14.2 + mspdebug · R05-001） |
| [r05-msp430-tools-api-002.md](./r05-msp430-tools-api-002.md) | API 对照 | msp430-tools | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | MSP430 工具与低功耗 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（TI CCS 20.x + MSP430Ware · R05-002） |
| [r05-msp430-tools-api-003.md](./r05-msp430-tools-api-003.md) | API 对照 | msp430-tools | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | MSP430 工具与低功耗 API 对照速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（MSP-FET / eZ-FET · R05-003） |
| [r05-msp430-tools-api-004.md](./r05-msp430-tools-api-004.md) | API 对照 | msp430-tools | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | MSP430 工具与低功耗 API 对照速查表：外接 AT 网关：随机数熵源与 RNG（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-004） |
| [r05-msp430-tools-porting-001.md](./r05-msp430-tools-porting-001.md) | 移植/验证 | msp430-tools | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430 工具与低功耗——外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（MSP430G2 LaunchPad → MSP430 工具与低功耗 · R05-001） |
| [r05-msp430-tools-porting-002.md](./r05-msp430-tools-porting-002.md) | 移植/验证 | msp430-tools | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（STM32L4/L4+ → MSP430 工具与低功耗 · R05-002） |
| [r05-msp430-tools-porting-003.md](./r05-msp430-tools-porting-003.md) | 移植/验证 | msp430-tools | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（MSP430F6xx → MSP430 工具与低功耗 · R05-003） |
| [r05-msp430f5525-pinout-001.md](./r05-msp430f5525-pinout-001.md) | 引脚映射 | msp430f5525 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | MSP430F5525 引脚映射速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（MSP430F5525（LQFP-64） · R05-001） |
| [r05-msp430f5525-pinout-002.md](./r05-msp430f5525-pinout-002.md) | 引脚映射 | msp430f5525 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | MSP430F5525 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（MSP430F552x 系列 · R05-002） |
| [r05-msp430f5525-pinout-003.md](./r05-msp430f5525-pinout-003.md) | 引脚映射 | msp430f5525 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | MSP430F5525 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（MSP430F5524 · R05-003） |
| [r05-msp430f5525-pinout-004.md](./r05-msp430f5525-pinout-004.md) | 引脚映射 | msp430f5525 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | MSP430F5525 引脚映射速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（MSP430F5528 · R05-004） |
| [r05-msp430f5525-pinout-005.md](./r05-msp430f5525-pinout-005.md) | 引脚映射 | msp430f5525 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | MSP430F5525 引脚映射速查表：外接 AT 网关：随机数熵源与 RNG（MSP430F5525 最小系统板 · R05-005） |
| [r05-msp430f5525-pinout-006.md](./r05-msp430f5525-pinout-006.md) | 引脚映射 | msp430f5525 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | MSP430F5525 引脚映射速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（MSP430F5525（LQFP-64） · R05-006） |
| [r05-msp430f5525-pinout-007.md](./r05-msp430f5525-pinout-007.md) | 引脚映射 | msp430f5525 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | MSP430F5525 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（MSP430F552x 系列 · R05-007） |
| [r05-msp430f5525-pinout-008.md](./r05-msp430f5525-pinout-008.md) | 引脚映射 | msp430f5525 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | MSP430F5525 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（MSP430F5524 · R05-008） |
| [r05-msp430f5525-periph-001.md](./r05-msp430f5525-periph-001.md) | 外设/寄存器 | msp430f5525 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | MSP430F5525 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（MSP430F552x 系列 · R05-001） |
| [r05-msp430f5525-periph-002.md](./r05-msp430f5525-periph-002.md) | 外设/寄存器 | msp430f5525 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | MSP430F5525 外设/寄存器速查表：外接 AT 网关：CoAP 请求/响应与 Observe（MSP430F5524 · R05-002） |
| [r05-msp430f5525-periph-003.md](./r05-msp430f5525-periph-003.md) | 外设/寄存器 | msp430f5525 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | MSP430F5525 外设/寄存器速查表：外接 AT 网关：MQTT over TLS 端口 8883（MSP430F5528 · R05-003） |
| [r05-msp430f5525-periph-004.md](./r05-msp430f5525-periph-004.md) | 外设/寄存器 | msp430f5525 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | MSP430F5525 外设/寄存器速查表：外接 AT 网关：防火墙 nftables/iptables（MSP430F5525 最小系统板 · R05-004） |
| [r05-msp430f5525-periph-005.md](./r05-msp430f5525-periph-005.md) | 外设/寄存器 | msp430f5525 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | MSP430F5525 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（MSP430F5525（LQFP-64） · R05-005） |
| [r05-msp430f5525-periph-006.md](./r05-msp430f5525-periph-006.md) | 外设/寄存器 | msp430f5525 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | MSP430F5525 外设/寄存器速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（MSP430F552x 系列 · R05-006） |
| [r05-msp430f5525-periph-007.md](./r05-msp430f5525-periph-007.md) | 外设/寄存器 | msp430f5525 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | MSP430F5525 外设/寄存器速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（MSP430F5524 · R05-007） |
| [r05-msp430f5525-periph-008.md](./r05-msp430f5525-periph-008.md) | 外设/寄存器 | msp430f5525 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | MSP430F5525 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（MSP430F5528 · R05-008） |
| [r05-msp430f5525-wiring-001.md](./r05-msp430f5525-wiring-001.md) | 模块接线 | msp430f5525 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | MSP430F5525 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（MSP430F5524 · R05-001） |
| [r05-msp430f5525-wiring-002.md](./r05-msp430f5525-wiring-002.md) | 模块接线 | msp430f5525 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | MSP430F5525 模块接线速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（MSP430F5528 · R05-002） |
| [r05-msp430f5525-wiring-003.md](./r05-msp430f5525-wiring-003.md) | 模块接线 | msp430f5525 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | MSP430F5525 模块接线速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（MSP430F5525 最小系统板 · R05-003） |
| [r05-msp430f5525-wiring-004.md](./r05-msp430f5525-wiring-004.md) | 模块接线 | msp430f5525 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | MSP430F5525 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（MSP430F5525（LQFP-64） · R05-004） |
| [r05-msp430f5525-wiring-005.md](./r05-msp430f5525-wiring-005.md) | 模块接线 | msp430f5525 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | MSP430F5525 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（MSP430F552x 系列 · R05-005） |
| [r05-msp430f5525-toolchain-001.md](./r05-msp430f5525-toolchain-001.md) | 工具链命令 | msp430f5525 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持） | MSP430F5525 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持）（MSP430F5528 · R05-001） |
| [r05-msp430f5525-toolchain-002.md](./r05-msp430f5525-toolchain-002.md) | 工具链命令 | msp430f5525 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值 | MSP430F5525 工具链命令速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值（MSP430F5525 最小系统板 · R05-002） |
| [r05-msp430f5525-toolchain-003.md](./r05-msp430f5525-toolchain-003.md) | 工具链命令 | msp430f5525 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | MSP430F5525 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（MSP430F5525（LQFP-64） · R05-003） |
| [r05-msp430f5525-toolchain-004.md](./r05-msp430f5525-toolchain-004.md) | 工具链命令 | msp430f5525 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | MSP430F5525 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（MSP430F552x 系列 · R05-004） |
| [r05-msp430f5525-toolchain-005.md](./r05-msp430f5525-toolchain-005.md) | 工具链命令 | msp430f5525 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | MSP430F5525 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（MSP430F5524 · R05-005） |
| [r05-msp430f5525-error-001.md](./r05-msp430f5525-error-001.md) | 错误码 | msp430f5525 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | MSP430F5525 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（MSP430F5525 最小系统板 · R05-001） |
| [r05-msp430f5525-error-002.md](./r05-msp430f5525-error-002.md) | 错误码 | msp430f5525 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | MSP430F5525 错误码速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（MSP430F5525（LQFP-64） · R05-002） |
| [r05-msp430f5525-error-003.md](./r05-msp430f5525-error-003.md) | 错误码 | msp430f5525 | TLS/DTLS/安全连接：外接 AT 网关：X.509 证书解析与过期 | MSP430F5525 错误码速查表：外接 AT 网关：X.509 证书解析与过期（MSP430F552x 系列 · R05-003） |
| [r05-msp430f5525-error-004.md](./r05-msp430f5525-error-004.md) | 错误码 | msp430f5525 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | MSP430F5525 错误码速查表：外接 AT 网关：NAT 与端口转发（MSP430F5524 · R05-004） |
| [r05-msp430f5525-error-005.md](./r05-msp430f5525-error-005.md) | 错误码 | msp430f5525 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | MSP430F5525 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（MSP430F5528 · R05-005） |
| [r05-msp430f5525-api-001.md](./r05-msp430f5525-api-001.md) | API 对照 | msp430f5525 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | MSP430F5525 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（MSP430F5525（LQFP-64） · R05-001） |
| [r05-msp430f5525-api-002.md](./r05-msp430f5525-api-002.md) | API 对照 | msp430f5525 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | MSP430F5525 API 对照速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（MSP430F552x 系列 · R05-002） |
| [r05-msp430f5525-api-003.md](./r05-msp430f5525-api-003.md) | API 对照 | msp430f5525 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | MSP430F5525 API 对照速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（MSP430F5524 · R05-003） |
| [r05-msp430f5525-api-004.md](./r05-msp430f5525-api-004.md) | API 对照 | msp430f5525 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | MSP430F5525 API 对照速查表：外接 AT 网关：DHCP 客户端与租约（MSP430F5528 · R05-004） |
| [r05-msp430f5525-api-005.md](./r05-msp430f5525-api-005.md) | API 对照 | msp430f5525 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | MSP430F5525 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（MSP430F5525 最小系统板 · R05-005） |
| [r05-msp430f5525-porting-001.md](./r05-msp430f5525-porting-001.md) | 移植/验证 | msp430f5525 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | MSP430F5525 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5525——外接 AT 网关：DNS 解析与缓存（STM32L4/L4+ → MSP430F5525 · R05-001） |
| [r05-msp430f5525-porting-002.md](./r05-msp430f5525-porting-002.md) | 移植/验证 | msp430f5525 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | MSP430F5525 移植/验证速查表：从 MSP430F5529 迁到 MSP430F5525——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（MSP430F5529 → MSP430F5525 · R05-002） |
| [r05-msp430f5525-porting-003.md](./r05-msp430f5525-porting-003.md) | 移植/验证 | msp430f5525 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | MSP430F5525 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5525——外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（MSP430F6xx → MSP430F5525 · R05-003） |
| [r05-msp430f5525-porting-004.md](./r05-msp430f5525-porting-004.md) | 移植/验证 | msp430f5525 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | MSP430F5525 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F5525——外接以太网控制器（SPI W5500）：LwIP UDP 与广播（MSP430FR59xx → MSP430F5525 · R05-004） |
| [r05-msp430f5529-pinout-001.md](./r05-msp430f5529-pinout-001.md) | 引脚映射 | msp430f5529 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | MSP430F5529 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（MSP-EXP430F5529LP LaunchPad · R05-001） |
| [r05-msp430f5529-pinout-002.md](./r05-msp430f5529-pinout-002.md) | 引脚映射 | msp430f5529 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | MSP430F5529 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（MSP430F5529（80-pin LQFP） · R05-002） |
| [r05-msp430f5529-pinout-003.md](./r05-msp430f5529-pinout-003.md) | 引脚映射 | msp430f5529 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | MSP430F5529 引脚映射速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（MSP430F5528 · R05-003） |
| [r05-msp430f5529-pinout-004.md](./r05-msp430f5529-pinout-004.md) | 引脚映射 | msp430f5529 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | MSP430F5529 引脚映射速查表：外接 AT 网关：随机数熵源与 RNG（MSP430F5529 LaunchPad 侧排针 · R05-004） |
| [r05-msp430f5529-pinout-005.md](./r05-msp430f5529-pinout-005.md) | 引脚映射 | msp430f5529 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | MSP430F5529 引脚映射速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（MSP430F5529 USB 板 · R05-005） |
| [r05-msp430f5529-pinout-006.md](./r05-msp430f5529-pinout-006.md) | 引脚映射 | msp430f5529 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | MSP430F5529 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（MSP-EXP430F5529LP LaunchPad · R05-006） |
| [r05-msp430f5529-pinout-007.md](./r05-msp430f5529-pinout-007.md) | 引脚映射 | msp430f5529 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | MSP430F5529 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（MSP430F5529（80-pin LQFP） · R05-007） |
| [r05-msp430f5529-pinout-008.md](./r05-msp430f5529-pinout-008.md) | 引脚映射 | msp430f5529 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | MSP430F5529 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（MSP430F5528 · R05-008） |
| [r05-msp430f5529-pinout-009.md](./r05-msp430f5529-pinout-009.md) | 引脚映射 | msp430f5529 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | MSP430F5529 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（MSP430F5529 LaunchPad 侧排针 · R05-009） |
| [r05-msp430f5529-periph-001.md](./r05-msp430f5529-periph-001.md) | 外设/寄存器 | msp430f5529 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | MSP430F5529 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（MSP430F5529（80-pin LQFP） · R05-001） |
| [r05-msp430f5529-periph-002.md](./r05-msp430f5529-periph-002.md) | 外设/寄存器 | msp430f5529 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | MSP430F5529 外设/寄存器速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（MSP430F5528 · R05-002） |
| [r05-msp430f5529-periph-003.md](./r05-msp430f5529-periph-003.md) | 外设/寄存器 | msp430f5529 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | MSP430F5529 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（MSP430F5529 LaunchPad 侧排针 · R05-003） |
| [r05-msp430f5529-periph-004.md](./r05-msp430f5529-periph-004.md) | 外设/寄存器 | msp430f5529 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | MSP430F5529 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（MSP430F5529 USB 板 · R05-004） |
| [r05-msp430f5529-periph-005.md](./r05-msp430f5529-periph-005.md) | 外设/寄存器 | msp430f5529 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | MSP430F5529 外设/寄存器速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain（MSP-EXP430F5529LP LaunchPad · R05-005） |
| [r05-msp430f5529-periph-006.md](./r05-msp430f5529-periph-006.md) | 外设/寄存器 | msp430f5529 | TLS/DTLS/安全连接：外接模组双向认证 mTLS 证书 | MSP430F5529 外设/寄存器速查表：外接模组双向认证 mTLS 证书（MSP430F5529（80-pin LQFP） · R05-006） |
| [r05-msp430f5529-periph-007.md](./r05-msp430f5529-periph-007.md) | 外设/寄存器 | msp430f5529 | TCP/UDP/IP/网络调试：外接 AT 网关：Socket 非阻塞与超时 | MSP430F5529 外设/寄存器速查表：外接 AT 网关：Socket 非阻塞与超时（MSP430F5528 · R05-007） |
| [r05-msp430f5529-periph-008.md](./r05-msp430f5529-periph-008.md) | 外设/寄存器 | msp430f5529 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | MSP430F5529 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（MSP430F5529 LaunchPad 侧排针 · R05-008） |
| [r05-msp430f5529-periph-009.md](./r05-msp430f5529-periph-009.md) | 外设/寄存器 | msp430f5529 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | MSP430F5529 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（MSP430F5529 USB 板 · R05-009） |
| [r05-msp430f5529-wiring-001.md](./r05-msp430f5529-wiring-001.md) | 模块接线 | msp430f5529 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | MSP430F5529 模块接线速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（MSP430F5528 · R05-001） |
| [r05-msp430f5529-wiring-002.md](./r05-msp430f5529-wiring-002.md) | 模块接线 | msp430f5529 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | MSP430F5529 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（MSP430F5529 LaunchPad 侧排针 · R05-002） |
| [r05-msp430f5529-wiring-003.md](./r05-msp430f5529-wiring-003.md) | 模块接线 | msp430f5529 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | MSP430F5529 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（MSP430F5529 USB 板 · R05-003） |
| [r05-msp430f5529-wiring-004.md](./r05-msp430f5529-wiring-004.md) | 模块接线 | msp430f5529 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | MSP430F5529 模块接线速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（MSP-EXP430F5529LP LaunchPad · R05-004） |
| [r05-msp430f5529-wiring-005.md](./r05-msp430f5529-wiring-005.md) | 模块接线 | msp430f5529 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | MSP430F5529 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（MSP430F5529（80-pin LQFP） · R05-005） |
| [r05-msp430f5529-toolchain-001.md](./r05-msp430f5529-toolchain-001.md) | 工具链命令 | msp430f5529 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | MSP430F5529 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（MSP430F5529 LaunchPad 侧排针 · R05-001） |
| [r05-msp430f5529-toolchain-002.md](./r05-msp430f5529-toolchain-002.md) | 工具链命令 | msp430f5529 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | MSP430F5529 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（MSP430F5529 USB 板 · R05-002） |
| [r05-msp430f5529-toolchain-003.md](./r05-msp430f5529-toolchain-003.md) | 工具链命令 | msp430f5529 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | MSP430F5529 工具链命令速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（MSP-EXP430F5529LP LaunchPad · R05-003） |
| [r05-msp430f5529-toolchain-004.md](./r05-msp430f5529-toolchain-004.md) | 工具链命令 | msp430f5529 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | MSP430F5529 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（MSP430F5529（80-pin LQFP） · R05-004） |
| [r05-msp430f5529-toolchain-005.md](./r05-msp430f5529-toolchain-005.md) | 工具链命令 | msp430f5529 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | MSP430F5529 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（MSP430F5528 · R05-005） |
| [r05-msp430f5529-toolchain-006.md](./r05-msp430f5529-toolchain-006.md) | 工具链命令 | msp430f5529 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | MSP430F5529 工具链命令速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（MSP430F5529 LaunchPad 侧排针 · R05-006） |
| [r05-msp430f5529-error-001.md](./r05-msp430f5529-error-001.md) | 错误码 | msp430f5529 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | MSP430F5529 错误码速查表：外接 AT 网关：随机数熵源与 RNG（MSP430F5529 USB 板 · R05-001） |
| [r05-msp430f5529-error-002.md](./r05-msp430f5529-error-002.md) | 错误码 | msp430f5529 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | MSP430F5529 错误码速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（MSP-EXP430F5529LP LaunchPad · R05-002） |
| [r05-msp430f5529-error-003.md](./r05-msp430f5529-error-003.md) | 错误码 | msp430f5529 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | MSP430F5529 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（MSP430F5529（80-pin LQFP） · R05-003） |
| [r05-msp430f5529-error-004.md](./r05-msp430f5529-error-004.md) | 错误码 | msp430f5529 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | MSP430F5529 错误码速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（MSP430F5528 · R05-004） |
| [r05-msp430f5529-error-005.md](./r05-msp430f5529-error-005.md) | 错误码 | msp430f5529 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | MSP430F5529 错误码速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（MSP430F5529 LaunchPad 侧排针 · R05-005） |
| [r05-msp430f5529-api-001.md](./r05-msp430f5529-api-001.md) | API 对照 | msp430f5529 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | MSP430F5529 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（MSP-EXP430F5529LP LaunchPad · R05-001） |
| [r05-msp430f5529-api-002.md](./r05-msp430f5529-api-002.md) | API 对照 | msp430f5529 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | MSP430F5529 API 对照速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（MSP430F5529（80-pin LQFP） · R05-002） |
| [r05-msp430f5529-api-003.md](./r05-msp430f5529-api-003.md) | API 对照 | msp430f5529 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | MSP430F5529 API 对照速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（MSP430F5528 · R05-003） |
| [r05-msp430f5529-api-004.md](./r05-msp430f5529-api-004.md) | API 对照 | msp430f5529 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | MSP430F5529 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（MSP430F5529 LaunchPad 侧排针 · R05-004） |
| [r05-msp430f5529-api-005.md](./r05-msp430f5529-api-005.md) | API 对照 | msp430f5529 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | MSP430F5529 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（MSP430F5529 USB 板 · R05-005） |
| [r05-msp430f5529-api-006.md](./r05-msp430f5529-api-006.md) | API 对照 | msp430f5529 | MQTT/HTTP/应用协议：外接 AT 网关：WebSocket 与即时消息 | MSP430F5529 API 对照速查表：外接 AT 网关：WebSocket 与即时消息（MSP-EXP430F5529LP LaunchPad · R05-006） |
| [r05-msp430f5529-porting-001.md](./r05-msp430f5529-porting-001.md) | 移植/验证 | msp430f5529 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | MSP430F5529 移植/验证速查表：从 ATmega328P 迁到 MSP430F5529——外接 AT 网关：MQTT 吞吐与内存预算（ATmega328P → MSP430F5529 · R05-001） |
| [r05-msp430f5529-porting-002.md](./r05-msp430f5529-porting-002.md) | 移植/验证 | msp430f5529 | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | MSP430F5529 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5529——外接 AT 网关 TLS 1.2/1.3 握手与证书链（STM32L4/L4+ → MSP430F5529 · R05-002） |
| [r05-msp430f5529-porting-003.md](./r05-msp430f5529-porting-003.md) | 移植/验证 | msp430f5529 | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | MSP430F5529 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5529——外接 AT 网关：UDP 广播与单播（MSP430F6xx → MSP430F5529 · R05-003） |
| [r05-msp430f5529-porting-004.md](./r05-msp430f5529-porting-004.md) | 移植/验证 | msp430f5529 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | MSP430F5529 移植/验证速查表：从 MSP430F5525 迁到 MSP430F5529——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（MSP430F5525 → MSP430F5529 · R05-004） |
| [r05-msp430f5529-porting-005.md](./r05-msp430f5529-porting-005.md) | 移植/验证 | msp430f5529 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529——外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（MSP430G2 LaunchPad → MSP430F5529 · R05-005） |
| [r05-msp430f6xx-pinout-001.md](./r05-msp430f6xx-pinout-001.md) | 引脚映射 | msp430f6xx | TCP/UDP/IP/网络调试：外接 AT 网关：iperf3 吞吐与丢包 | MSP430F6xx 引脚映射速查表：外接 AT 网关：iperf3 吞吐与丢包（MSP430F6736（100-pin） · R05-001） |
| [r05-msp430f6xx-pinout-002.md](./r05-msp430f6xx-pinout-002.md) | 引脚映射 | msp430f6xx | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | MSP430F6xx 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（MSP430F6726 · R05-002） |
| [r05-msp430f6xx-pinout-003.md](./r05-msp430f6xx-pinout-003.md) | 引脚映射 | msp430f6xx | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | MSP430F6xx 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（MSP430F67641 · R05-003） |
| [r05-msp430f6xx-pinout-004.md](./r05-msp430f6xx-pinout-004.md) | 引脚映射 | msp430f6xx | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | MSP430F6xx 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（MSP430F6779 · R05-004） |
| [r05-msp430f6xx-pinout-005.md](./r05-msp430f6xx-pinout-005.md) | 引脚映射 | msp430f6xx | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | MSP430F6xx 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（MSP430F6xx 评估板 · R05-005） |
| [r05-msp430f6xx-pinout-006.md](./r05-msp430f6xx-pinout-006.md) | 引脚映射 | msp430f6xx | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | MSP430F6xx 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（MSP430F6736（100-pin） · R05-006） |
| [r05-msp430f6xx-pinout-007.md](./r05-msp430f6xx-pinout-007.md) | 引脚映射 | msp430f6xx | MQTT/HTTP/应用协议：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符 | MSP430F6xx 引脚映射速查表：外接 AT 网关：MQTT SUBSCRIBE 与主题通配符（MSP430F6726 · R05-007） |
| [r05-msp430f6xx-pinout-008.md](./r05-msp430f6xx-pinout-008.md) | 引脚映射 | msp430f6xx | TLS/DTLS/安全连接：外接模组 SNI 与主机名校验 | MSP430F6xx 引脚映射速查表：外接模组 SNI 与主机名校验（MSP430F67641 · R05-008） |
| [r05-msp430f6xx-pinout-009.md](./r05-msp430f6xx-pinout-009.md) | 引脚映射 | msp430f6xx | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | MSP430F6xx 引脚映射速查表：外接 AT 网关：ICMP ping 与连通性（MSP430F6779 · R05-009） |
| [r05-msp430f6xx-pinout-010.md](./r05-msp430f6xx-pinout-010.md) | 引脚映射 | msp430f6xx | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | MSP430F6xx 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（MSP430F6xx 评估板 · R05-010） |
| [r05-msp430f6xx-pinout-011.md](./r05-msp430f6xx-pinout-011.md) | 引脚映射 | msp430f6xx | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | MSP430F6xx 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（MSP430F6736（100-pin） · R05-011） |
| [r05-msp430f6xx-periph-001.md](./r05-msp430f6xx-periph-001.md) | 外设/寄存器 | msp430f6xx | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | MSP430F6xx 外设/寄存器速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（MSP430F6726 · R05-001） |
| [r05-msp430f6xx-periph-002.md](./r05-msp430f6xx-periph-002.md) | 外设/寄存器 | msp430f6xx | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | MSP430F6xx 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（MSP430F67641 · R05-002） |
| [r05-msp430f6xx-periph-003.md](./r05-msp430f6xx-periph-003.md) | 外设/寄存器 | msp430f6xx | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | MSP430F6xx 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（MSP430F6779 · R05-003） |
| [r05-msp430f6xx-periph-004.md](./r05-msp430f6xx-periph-004.md) | 外设/寄存器 | msp430f6xx | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | MSP430F6xx 外设/寄存器速查表：外接 AT 网关：MQTT 吞吐与内存预算（MSP430F6xx 评估板 · R05-004） |
| [r05-msp430f6xx-periph-005.md](./r05-msp430f6xx-periph-005.md) | 外设/寄存器 | msp430f6xx | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | MSP430F6xx 外设/寄存器速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（MSP430F6736（100-pin） · R05-005） |
| [r05-msp430f6xx-periph-006.md](./r05-msp430f6xx-periph-006.md) | 外设/寄存器 | msp430f6xx | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | MSP430F6xx 外设/寄存器速查表：外接 AT 网关：UDP 广播与单播（MSP430F6726 · R05-006） |
| [r05-msp430f6xx-periph-007.md](./r05-msp430f6xx-periph-007.md) | 外设/寄存器 | msp430f6xx | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | MSP430F6xx 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（MSP430F67641 · R05-007） |
| [r05-msp430f6xx-periph-008.md](./r05-msp430f6xx-periph-008.md) | 外设/寄存器 | msp430f6xx | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | MSP430F6xx 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（MSP430F6779 · R05-008） |
| [r05-msp430f6xx-periph-009.md](./r05-msp430f6xx-periph-009.md) | 外设/寄存器 | msp430f6xx | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | MSP430F6xx 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（MSP430F6xx 评估板 · R05-009） |
| [r05-msp430f6xx-periph-010.md](./r05-msp430f6xx-periph-010.md) | 外设/寄存器 | msp430f6xx | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | MSP430F6xx 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（MSP430F6736（100-pin） · R05-010） |
| [r05-msp430f6xx-periph-011.md](./r05-msp430f6xx-periph-011.md) | 外设/寄存器 | msp430f6xx | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | MSP430F6xx 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（MSP430F6726 · R05-011） |
| [r05-msp430f6xx-wiring-001.md](./r05-msp430f6xx-wiring-001.md) | 模块接线 | msp430f6xx | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | MSP430F6xx 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（MSP430F67641 · R05-001） |
| [r05-msp430f6xx-wiring-002.md](./r05-msp430f6xx-wiring-002.md) | 模块接线 | msp430f6xx | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | MSP430F6xx 模块接线速查表：外接 AT 网关：MQTT 断线重连与退避（MSP430F6779 · R05-002） |
| [r05-msp430f6xx-wiring-003.md](./r05-msp430f6xx-wiring-003.md) | 模块接线 | msp430f6xx | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | MSP430F6xx 模块接线速查表：外接 AT 网关：DTLS 与 UDP 安全（MSP430F6xx 评估板 · R05-003） |
| [r05-msp430f6xx-wiring-004.md](./r05-msp430f6xx-wiring-004.md) | 模块接线 | msp430f6xx | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | MSP430F6xx 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（MSP430F6736（100-pin） · R05-004） |
| [r05-msp430f6xx-wiring-005.md](./r05-msp430f6xx-wiring-005.md) | 模块接线 | msp430f6xx | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | MSP430F6xx 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（MSP430F6726 · R05-005） |
| [r05-msp430f6xx-wiring-006.md](./r05-msp430f6xx-wiring-006.md) | 模块接线 | msp430f6xx | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | MSP430F6xx 模块接线速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（MSP430F67641 · R05-006） |
| [r05-msp430f6xx-wiring-007.md](./r05-msp430f6xx-wiring-007.md) | 模块接线 | msp430f6xx | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | MSP430F6xx 模块接线速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（MSP430F6779 · R05-007） |
| [r05-msp430f6xx-toolchain-001.md](./r05-msp430f6xx-toolchain-001.md) | 工具链命令 | msp430f6xx | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | MSP430F6xx 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（MSP430F6779 · R05-001） |
| [r05-msp430f6xx-toolchain-002.md](./r05-msp430f6xx-toolchain-002.md) | 工具链命令 | msp430f6xx | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | MSP430F6xx 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（MSP430F6xx 评估板 · R05-002） |
| [r05-msp430f6xx-toolchain-003.md](./r05-msp430f6xx-toolchain-003.md) | 工具链命令 | msp430f6xx | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | MSP430F6xx 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（MSP430F6736（100-pin） · R05-003） |
| [r05-msp430f6xx-toolchain-004.md](./r05-msp430f6xx-toolchain-004.md) | 工具链命令 | msp430f6xx | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | MSP430F6xx 工具链命令速查表：AT 模组 MQTT 指令（MSP430F6726 · R05-004） |
| [r05-msp430f6xx-toolchain-005.md](./r05-msp430f6xx-toolchain-005.md) | 工具链命令 | msp430f6xx | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | MSP430F6xx 工具链命令速查表：外接 AT 网关 TLS 抓包与日志（MSP430F67641 · R05-005） |
| [r05-msp430f6xx-toolchain-006.md](./r05-msp430f6xx-toolchain-006.md) | 工具链命令 | msp430f6xx | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | MSP430F6xx 工具链命令速查表：外接 AT 网关：网络命名空间/容器网络（MSP430F6779 · R05-006） |
| [r05-msp430f6xx-toolchain-007.md](./r05-msp430f6xx-toolchain-007.md) | 工具链命令 | msp430f6xx | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | MSP430F6xx 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（MSP430F6xx 评估板 · R05-007） |
| [r05-msp430f6xx-toolchain-008.md](./r05-msp430f6xx-toolchain-008.md) | 工具链命令 | msp430f6xx | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | MSP430F6xx 工具链命令速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（MSP430F6736（100-pin） · R05-008） |
| [r05-msp430f6xx-error-001.md](./r05-msp430f6xx-error-001.md) | 错误码 | msp430f6xx | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | MSP430F6xx 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（MSP430F6xx 评估板 · R05-001） |
| [r05-msp430f6xx-error-002.md](./r05-msp430f6xx-error-002.md) | 错误码 | msp430f6xx | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | MSP430F6xx 错误码速查表：外接 AT 网关：MQTT 断线重连与退避（MSP430F6736（100-pin） · R05-002） |
| [r05-msp430f6xx-error-003.md](./r05-msp430f6xx-error-003.md) | 错误码 | msp430f6xx | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | MSP430F6xx 错误码速查表：外接 AT 网关：DTLS 与 UDP 安全（MSP430F6726 · R05-003） |
| [r05-msp430f6xx-error-004.md](./r05-msp430f6xx-error-004.md) | 错误码 | msp430f6xx | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | MSP430F6xx 错误码速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（MSP430F67641 · R05-004） |
| [r05-msp430f6xx-error-005.md](./r05-msp430f6xx-error-005.md) | 错误码 | msp430f6xx | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | MSP430F6xx 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（MSP430F6779 · R05-005） |
| [r05-msp430f6xx-error-006.md](./r05-msp430f6xx-error-006.md) | 错误码 | msp430f6xx | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | MSP430F6xx 错误码速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（MSP430F6xx 评估板 · R05-006） |
| [r05-msp430f6xx-error-007.md](./r05-msp430f6xx-error-007.md) | 错误码 | msp430f6xx | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | MSP430F6xx 错误码速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（MSP430F6736（100-pin） · R05-007） |
| [r05-msp430f6xx-api-001.md](./r05-msp430f6xx-api-001.md) | API 对照 | msp430f6xx | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | MSP430F6xx API 对照速查表：外接 AT 网关：CoAP 请求/响应与 Observe（MSP430F6736（100-pin） · R05-001） |
| [r05-msp430f6xx-api-002.md](./r05-msp430f6xx-api-002.md) | API 对照 | msp430f6xx | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | MSP430F6xx API 对照速查表：外接 AT 网关：MQTT over TLS 端口 8883（MSP430F6726 · R05-002） |
| [r05-msp430f6xx-api-003.md](./r05-msp430f6xx-api-003.md) | API 对照 | msp430f6xx | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | MSP430F6xx API 对照速查表：外接 AT 网关：防火墙 nftables/iptables（MSP430F67641 · R05-003） |
| [r05-msp430f6xx-api-004.md](./r05-msp430f6xx-api-004.md) | API 对照 | msp430f6xx | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | MSP430F6xx API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（MSP430F6779 · R05-004） |
| [r05-msp430f6xx-api-005.md](./r05-msp430f6xx-api-005.md) | API 对照 | msp430f6xx | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | MSP430F6xx API 对照速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（MSP430F6xx 评估板 · R05-005） |
| [r05-msp430f6xx-api-006.md](./r05-msp430f6xx-api-006.md) | API 对照 | msp430f6xx | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | MSP430F6xx API 对照速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（MSP430F6736（100-pin） · R05-006） |
| [r05-msp430f6xx-porting-001.md](./r05-msp430f6xx-porting-001.md) | 移植/验证 | msp430f6xx | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（MSP430FR59xx → MSP430F6xx · R05-001） |
| [r05-msp430f6xx-porting-002.md](./r05-msp430f6xx-porting-002.md) | 移植/验证 | msp430f6xx | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（ATmega328P → MSP430F6xx · R05-002） |
| [r05-msp430f6xx-porting-003.md](./r05-msp430f6xx-porting-003.md) | 移植/验证 | msp430f6xx | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（MSP430F5529 → MSP430F6xx · R05-003） |
| [r05-msp430f6xx-porting-004.md](./r05-msp430f6xx-porting-004.md) | 移植/验证 | msp430f6xx | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——外接 AT 网关：MQTT over TLS 与 8883（MSP430FR59xx → MSP430F6xx · R05-004） |
| [r05-msp430f6xx-porting-005.md](./r05-msp430f6xx-porting-005.md) | 移植/验证 | msp430f6xx | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——外接模组加密能力与主控硬件加密（按型号）（MSP430FR59xx → MSP430F6xx · R05-005） |
| [r05-msp430fr59-pinout-001.md](./r05-msp430fr59-pinout-001.md) | 引脚映射 | msp430fr59 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | MSP430FR59xx 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（MSP430FR5969 · R05-001） |
| [r05-msp430fr59-pinout-002.md](./r05-msp430fr59-pinout-002.md) | 引脚映射 | msp430fr59 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | MSP430FR59xx 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（MSP430FR5994 · R05-002） |
| [r05-msp430fr59-pinout-003.md](./r05-msp430fr59-pinout-003.md) | 引脚映射 | msp430fr59 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | MSP430FR59xx 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（MSP-EXP430FR5969 LaunchPad · R05-003） |
| [r05-msp430fr59-pinout-004.md](./r05-msp430fr59-pinout-004.md) | 引脚映射 | msp430fr59 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | MSP430FR59xx 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（MSP430FR59691 · R05-004） |
| [r05-msp430fr59-pinout-005.md](./r05-msp430fr59-pinout-005.md) | 引脚映射 | msp430fr59 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | MSP430FR59xx 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（MSP430FR58xx · R05-005） |
| [r05-msp430fr59-periph-001.md](./r05-msp430fr59-periph-001.md) | 外设/寄存器 | msp430fr59 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | MSP430FR59xx 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（MSP430FR5994 · R05-001） |
| [r05-msp430fr59-periph-002.md](./r05-msp430fr59-periph-002.md) | 外设/寄存器 | msp430fr59 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | MSP430FR59xx 外设/寄存器速查表：外接 AT 网关：MQTT 客户端 ID 冲突（MSP-EXP430FR5969 LaunchPad · R05-002） |
| [r05-msp430fr59-periph-003.md](./r05-msp430fr59-periph-003.md) | 外设/寄存器 | msp430fr59 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | MSP430FR59xx 外设/寄存器速查表：AT 模组 SSL 配置（AT+CIPSSL）（MSP430FR59691 · R05-003） |
| [r05-msp430fr59-periph-004.md](./r05-msp430fr59-periph-004.md) | 外设/寄存器 | msp430fr59 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | MSP430FR59xx 外设/寄存器速查表：外接 AT 网关：路由与默认网关（MSP430FR58xx · R05-004） |
| [r05-msp430fr59-periph-005.md](./r05-msp430fr59-periph-005.md) | 外设/寄存器 | msp430fr59 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | MSP430FR59xx 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（MSP430FR5969 · R05-005） |
| [r05-msp430fr59-wiring-001.md](./r05-msp430fr59-wiring-001.md) | 模块接线 | msp430fr59 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | MSP430FR59xx 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（MSP-EXP430FR5969 LaunchPad · R05-001） |
| [r05-msp430fr59-wiring-002.md](./r05-msp430fr59-wiring-002.md) | 模块接线 | msp430fr59 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | MSP430FR59xx 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（MSP430FR59691 · R05-002） |
| [r05-msp430fr59-wiring-003.md](./r05-msp430fr59-wiring-003.md) | 模块接线 | msp430fr59 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | MSP430FR59xx 模块接线速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain（MSP430FR58xx · R05-003） |
| [r05-msp430fr59-toolchain-001.md](./r05-msp430fr59-toolchain-001.md) | 工具链命令 | msp430fr59 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | MSP430FR59xx 工具链命令速查表：外接 AT 网关：TCP Keepalive 与重连（MSP430FR59691 · R05-001） |
| [r05-msp430fr59-toolchain-002.md](./r05-msp430fr59-toolchain-002.md) | 工具链命令 | msp430fr59 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | MSP430FR59xx 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（MSP430FR58xx · R05-002） |
| [r05-msp430fr59-toolchain-003.md](./r05-msp430fr59-toolchain-003.md) | 工具链命令 | msp430fr59 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | MSP430FR59xx 工具链命令速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（MSP430FR5969 · R05-003） |
| [r05-msp430fr59-error-001.md](./r05-msp430fr59-error-001.md) | 错误码 | msp430fr59 | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | MSP430FR59xx 错误码速查表：外接 AT 网关：网络命名空间/容器网络（MSP430FR58xx · R05-001） |
| [r05-msp430fr59-error-002.md](./r05-msp430fr59-error-002.md) | 错误码 | msp430fr59 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | MSP430FR59xx 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（MSP430FR5969 · R05-002） |
| [r05-msp430fr59-error-003.md](./r05-msp430fr59-error-003.md) | 错误码 | msp430fr59 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | MSP430FR59xx 错误码速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（MSP430FR5994 · R05-003） |
| [r05-msp430fr59-api-001.md](./r05-msp430fr59-api-001.md) | API 对照 | msp430fr59 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | MSP430FR59xx API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（MSP430FR5969 · R05-001） |
| [r05-msp430fr59-api-002.md](./r05-msp430fr59-api-002.md) | API 对照 | msp430fr59 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | MSP430FR59xx API 对照速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（MSP430FR5994 · R05-002） |
| [r05-msp430fr59-api-003.md](./r05-msp430fr59-api-003.md) | API 对照 | msp430fr59 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | MSP430FR59xx API 对照速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（MSP-EXP430FR5969 LaunchPad · R05-003） |
| [r05-msp430fr59-porting-001.md](./r05-msp430fr59-porting-001.md) | 移植/验证 | msp430fr59 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（MSP430F5525 → MSP430FR59xx · R05-001） |
| [r05-msp430fr59-porting-002.md](./r05-msp430fr59-porting-002.md) | 移植/验证 | msp430fr59 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（MSP430F6xx → MSP430FR59xx · R05-002） |
| [r05-msp430fr59-porting-003.md](./r05-msp430fr59-porting-003.md) | 移植/验证 | msp430fr59 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——外接以太网控制器（SPI W5500）：PoE 供电与隔离（MSP430F6xx → MSP430FR59xx · R05-003） |
| [r05-msp430g2-pinout-001.md](./r05-msp430g2-pinout-001.md) | 引脚映射 | msp430g2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | MSP430G2 LaunchPad 引脚映射速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（MSP-EXP430G2ET（MSP430G2553） · R05-001） |
| [r05-msp430g2-pinout-002.md](./r05-msp430g2-pinout-002.md) | 引脚映射 | msp430g2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | MSP430G2 LaunchPad 引脚映射速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（MSP430G2553（DIP-20） · R05-002） |
| [r05-msp430g2-pinout-003.md](./r05-msp430g2-pinout-003.md) | 引脚映射 | msp430g2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | MSP430G2 LaunchPad 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（MSP430G2452 · R05-003） |
| [r05-msp430g2-pinout-004.md](./r05-msp430g2-pinout-004.md) | 引脚映射 | msp430g2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | MSP430G2 LaunchPad 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（MSP430G2231 · R05-004） |
| [r05-msp430g2-pinout-005.md](./r05-msp430g2-pinout-005.md) | 引脚映射 | msp430g2 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | MSP430G2 LaunchPad 引脚映射速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（MSP430G2955 · R05-005） |
| [r05-msp430g2-pinout-006.md](./r05-msp430g2-pinout-006.md) | 引脚映射 | msp430g2 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | MSP430G2 LaunchPad 引脚映射速查表：外接模组 CA 证书与时间校验（MSP-EXP430G2ET（MSP430G2553） · R05-006） |
| [r05-msp430g2-pinout-007.md](./r05-msp430g2-pinout-007.md) | 引脚映射 | msp430g2 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | MSP430G2 LaunchPad 引脚映射速查表：外接 AT 网关：DNS 解析与缓存（MSP430G2553（DIP-20） · R05-007） |
| [r05-msp430g2-pinout-008.md](./r05-msp430g2-pinout-008.md) | 引脚映射 | msp430g2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | MSP430G2 LaunchPad 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（MSP430G2452 · R05-008） |
| [r05-msp430g2-pinout-009.md](./r05-msp430g2-pinout-009.md) | 引脚映射 | msp430g2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | MSP430G2 LaunchPad 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（MSP430G2231 · R05-009） |
| [r05-msp430g2-pinout-010.md](./r05-msp430g2-pinout-010.md) | 引脚映射 | msp430g2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | MSP430G2 LaunchPad 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（MSP430G2955 · R05-010） |
| [r05-msp430g2-pinout-011.md](./r05-msp430g2-pinout-011.md) | 引脚映射 | msp430g2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | MSP430G2 LaunchPad 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（MSP-EXP430G2ET（MSP430G2553） · R05-011） |
| [r05-msp430g2-periph-001.md](./r05-msp430g2-periph-001.md) | 外设/寄存器 | msp430g2 | TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存 | MSP430G2 LaunchPad 外设/寄存器速查表：外接模组 TLS 会话槽位与内存（MSP430G2553（DIP-20） · R05-001） |
| [r05-msp430g2-periph-002.md](./r05-msp430g2-periph-002.md) | 外设/寄存器 | msp430g2 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | MSP430G2 LaunchPad 外设/寄存器速查表：外接 AT 网关：TCP Keepalive 与重连（MSP430G2452 · R05-002） |
| [r05-msp430g2-periph-003.md](./r05-msp430g2-periph-003.md) | 外设/寄存器 | msp430g2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | MSP430G2 LaunchPad 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（MSP430G2231 · R05-003） |
| [r05-msp430g2-periph-004.md](./r05-msp430g2-periph-004.md) | 外设/寄存器 | msp430g2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | MSP430G2 LaunchPad 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（MSP430G2955 · R05-004） |
| [r05-msp430g2-periph-005.md](./r05-msp430g2-periph-005.md) | 外设/寄存器 | msp430g2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | MSP430G2 LaunchPad 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（MSP-EXP430G2ET（MSP430G2553） · R05-005） |
| [r05-msp430g2-periph-006.md](./r05-msp430g2-periph-006.md) | 外设/寄存器 | msp430g2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | MSP430G2 LaunchPad 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（MSP430G2553（DIP-20） · R05-006） |
| [r05-msp430g2-periph-007.md](./r05-msp430g2-periph-007.md) | 外设/寄存器 | msp430g2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | MSP430G2 LaunchPad 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（MSP430G2452 · R05-007） |
| [r05-msp430g2-periph-008.md](./r05-msp430g2-periph-008.md) | 外设/寄存器 | msp430g2 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | MSP430G2 LaunchPad 外设/寄存器速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（MSP430G2231 · R05-008） |
| [r05-msp430g2-periph-009.md](./r05-msp430g2-periph-009.md) | 外设/寄存器 | msp430g2 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | MSP430G2 LaunchPad 外设/寄存器速查表：外接模组 TLS 内存与证书槽位优化（MSP430G2955 · R05-009） |
| [r05-msp430g2-periph-010.md](./r05-msp430g2-periph-010.md) | 外设/寄存器 | msp430g2 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | MSP430G2 LaunchPad 外设/寄存器速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（MSP-EXP430G2ET（MSP430G2553） · R05-010） |
| [r05-msp430g2-periph-011.md](./r05-msp430g2-periph-011.md) | 外设/寄存器 | msp430g2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | MSP430G2 LaunchPad 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（MSP430G2553（DIP-20） · R05-011） |
| [r05-msp430g2-wiring-001.md](./r05-msp430g2-wiring-001.md) | 模块接线 | msp430g2 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | MSP430G2 LaunchPad 模块接线速查表：外接 AT 网关：MQTT over TLS 与 8883（MSP430G2452 · R05-001） |
| [r05-msp430g2-wiring-002.md](./r05-msp430g2-wiring-002.md) | 模块接线 | msp430g2 | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | MSP430G2 LaunchPad 模块接线速查表：外接模组加密能力与主控硬件加密（按型号）（MSP430G2231 · R05-002） |
| [r05-msp430g2-wiring-003.md](./r05-msp430g2-wiring-003.md) | 模块接线 | msp430g2 | TCP/UDP/IP/网络调试：外接 AT 网关：网络抓包 tcpdump/Wireshark | MSP430G2 LaunchPad 模块接线速查表：外接 AT 网关：网络抓包 tcpdump/Wireshark（MSP430G2955 · R05-003） |
| [r05-msp430g2-wiring-004.md](./r05-msp430g2-wiring-004.md) | 模块接线 | msp430g2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | MSP430G2 LaunchPad 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（MSP-EXP430G2ET（MSP430G2553） · R05-004） |
| [r05-msp430g2-wiring-005.md](./r05-msp430g2-wiring-005.md) | 模块接线 | msp430g2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组固件升级（按型号） | MSP430G2 LaunchPad 模块接线速查表：外接 BLE 模组（UART AT）：模组固件升级（按型号）（MSP430G2553（DIP-20） · R05-005） |
| [r05-msp430g2-wiring-006.md](./r05-msp430g2-wiring-006.md) | 模块接线 | msp430g2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | MSP430G2 LaunchPad 模块接线速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（MSP430G2452 · R05-006） |
| [r05-msp430g2-wiring-007.md](./r05-msp430g2-wiring-007.md) | 模块接线 | msp430g2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | MSP430G2 LaunchPad 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（MSP430G2231 · R05-007） |
| [r05-msp430g2-toolchain-001.md](./r05-msp430g2-toolchain-001.md) | 工具链命令 | msp430g2 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | MSP430G2 LaunchPad 工具链命令速查表：外接 AT 网关：NAT 与端口转发（MSP430G2231 · R05-001） |
| [r05-msp430g2-toolchain-002.md](./r05-msp430g2-toolchain-002.md) | 工具链命令 | msp430g2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | MSP430G2 LaunchPad 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（MSP430G2955 · R05-002） |
| [r05-msp430g2-toolchain-003.md](./r05-msp430g2-toolchain-003.md) | 工具链命令 | msp430g2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | MSP430G2 LaunchPad 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（MSP-EXP430G2ET（MSP430G2553） · R05-003） |
| [r05-msp430g2-toolchain-004.md](./r05-msp430g2-toolchain-004.md) | 工具链命令 | msp430g2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | MSP430G2 LaunchPad 工具链命令速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（MSP430G2553（DIP-20） · R05-004） |
| [r05-msp430g2-toolchain-005.md](./r05-msp430g2-toolchain-005.md) | 工具链命令 | msp430g2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | MSP430G2 LaunchPad 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（MSP430G2452 · R05-005） |
| [r05-msp430g2-toolchain-006.md](./r05-msp430g2-toolchain-006.md) | 工具链命令 | msp430g2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | MSP430G2 LaunchPad 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（MSP430G2231 · R05-006） |
| [r05-msp430g2-toolchain-007.md](./r05-msp430g2-toolchain-007.md) | 工具链命令 | msp430g2 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | MSP430G2 LaunchPad 工具链命令速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（MSP430G2955 · R05-007） |
| [r05-msp430g2-toolchain-008.md](./r05-msp430g2-toolchain-008.md) | 工具链命令 | msp430g2 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | MSP430G2 LaunchPad 工具链命令速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（MSP-EXP430G2ET（MSP430G2553） · R05-008） |
| [r05-msp430g2-error-001.md](./r05-msp430g2-error-001.md) | 错误码 | msp430g2 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | MSP430G2 LaunchPad 错误码速查表：外接 AT 网关：MQTT 客户端 ID 冲突（MSP430G2955 · R05-001） |
| [r05-msp430g2-error-002.md](./r05-msp430g2-error-002.md) | 错误码 | msp430g2 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | MSP430G2 LaunchPad 错误码速查表：AT 模组 SSL 配置（AT+CIPSSL）（MSP-EXP430G2ET（MSP430G2553） · R05-002） |
| [r05-msp430g2-error-003.md](./r05-msp430g2-error-003.md) | 错误码 | msp430g2 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | MSP430G2 LaunchPad 错误码速查表：外接 AT 网关：路由与默认网关（MSP430G2553（DIP-20） · R05-003） |
| [r05-msp430g2-error-004.md](./r05-msp430g2-error-004.md) | 错误码 | msp430g2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | MSP430G2 LaunchPad 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（MSP430G2452 · R05-004） |
| [r05-msp430g2-error-005.md](./r05-msp430g2-error-005.md) | 错误码 | msp430g2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | MSP430G2 LaunchPad 错误码速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（MSP430G2231 · R05-005） |
| [r05-msp430g2-error-006.md](./r05-msp430g2-error-006.md) | 错误码 | msp430g2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | MSP430G2 LaunchPad 错误码速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（MSP430G2955 · R05-006） |
| [r05-msp430g2-error-007.md](./r05-msp430g2-error-007.md) | 错误码 | msp430g2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | MSP430G2 LaunchPad 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（MSP-EXP430G2ET（MSP430G2553） · R05-007） |
| [r05-msp430g2-api-001.md](./r05-msp430g2-api-001.md) | API 对照 | msp430g2 | TCP/UDP/IP/网络调试：外接 AT 网关：Socket 非阻塞与超时 | MSP430G2 LaunchPad API 对照速查表：外接 AT 网关：Socket 非阻塞与超时（MSP-EXP430G2ET（MSP430G2553） · R05-001） |
| [r05-msp430g2-api-002.md](./r05-msp430g2-api-002.md) | API 对照 | msp430g2 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | MSP430G2 LaunchPad API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（MSP430G2553（DIP-20） · R05-002） |
| [r05-msp430g2-api-003.md](./r05-msp430g2-api-003.md) | API 对照 | msp430g2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | MSP430G2 LaunchPad API 对照速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（MSP430G2452 · R05-003） |
| [r05-msp430g2-api-004.md](./r05-msp430g2-api-004.md) | API 对照 | msp430g2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | MSP430G2 LaunchPad API 对照速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（MSP430G2231 · R05-004） |
| [r05-msp430g2-api-005.md](./r05-msp430g2-api-005.md) | API 对照 | msp430g2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | MSP430G2 LaunchPad API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（MSP430G2955 · R05-005） |
| [r05-msp430g2-api-006.md](./r05-msp430g2-api-006.md) | API 对照 | msp430g2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | MSP430G2 LaunchPad API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（MSP-EXP430G2ET（MSP430G2553） · R05-006） |
| [r05-msp430g2-porting-001.md](./r05-msp430g2-porting-001.md) | 移植/验证 | msp430g2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（MSP430FR59xx → MSP430G2 LaunchPad · R05-001） |
| [r05-msp430g2-porting-002.md](./r05-msp430g2-porting-002.md) | 移植/验证 | msp430g2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（MSP430FR59xx → MSP430G2 LaunchPad · R05-002） |
| [r05-msp430g2-porting-003.md](./r05-msp430g2-porting-003.md) | 移植/验证 | msp430g2 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——外接 AT 网关：MQTT 遗嘱消息与 Retain（MSP430F5529 → MSP430G2 LaunchPad · R05-003） |
| [r05-msp430g2-porting-004.md](./r05-msp430g2-porting-004.md) | 移植/验证 | msp430g2 | TLS/DTLS/安全连接：外接模组双向认证 mTLS 证书 | MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——外接模组双向认证 mTLS 证书（STM32L4/L4+ → MSP430G2 LaunchPad · R05-004） |
| [r05-msp430g2-porting-005.md](./r05-msp430g2-porting-005.md) | 移植/验证 | msp430g2 | TCP/UDP/IP/网络调试：外接 AT 网关：Socket 非阻塞与超时 | MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——外接 AT 网关：Socket 非阻塞与超时（ATmega328P → MSP430G2 LaunchPad · R05-005） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 250 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 6 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 50 |
| 中断优先级与响应（`interrupt`） | 50 |
| 时钟树与定时源（`clock`） | 47 |
| 看门狗与复位安全（`watchdog`） | 49 |
| 调度与实时性（`scheduling`） | 54 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| msp430g2 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430f5529 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 5、API 对照 6、移植/验证 5 |
| msp430f5525 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 5、错误码 5、API 对照 5、移植/验证 4 |
| msp430f6xx | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430fr59 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 3、错误码 3、API 对照 3、移植/验证 3 |
| msp430-tools | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 3、API 对照 4、移植/验证 3 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-msp430-tools-pinout-001.md](./r06-msp430-tools-pinout-001.md) | 引脚映射 | msp430-tools | 中断优先级与响应：全局中断屏蔽与临界区保护 | MSP430 工具与低功耗 引脚映射速查表：全局中断屏蔽与临界区保护（MSP430 GCC 14.2 + mspdebug · R06-001） |
| [r06-msp430-tools-pinout-002.md](./r06-msp430-tools-pinout-002.md) | 引脚映射 | msp430-tools | 时钟树与定时源：内部 RC 时钟源配置 | MSP430 工具与低功耗 引脚映射速查表：内部 RC 时钟源配置（TI CCS 20.x + MSP430Ware · R06-002） |
| [r06-msp430-tools-pinout-003.md](./r06-msp430-tools-pinout-003.md) | 引脚映射 | msp430-tools | 看门狗与复位安全：看门狗预警中断 | MSP430 工具与低功耗 引脚映射速查表：看门狗预警中断（MSP-FET / eZ-FET · R06-003） |
| [r06-msp430-tools-pinout-004.md](./r06-msp430-tools-pinout-004.md) | 引脚映射 | msp430-tools | 调度与实时性：任务周期与截止时间 | MSP430 工具与低功耗 引脚映射速查表：任务周期与截止时间（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-004） |
| [r06-msp430-tools-pinout-005.md](./r06-msp430-tools-pinout-005.md) | 引脚映射 | msp430-tools | RTOS 内核与并发：任务通知替代队列 | MSP430 工具与低功耗 引脚映射速查表：任务通知替代队列（EnergyTrace 功耗测量 · R06-005） |
| [r06-msp430-tools-pinout-006.md](./r06-msp430-tools-pinout-006.md) | 引脚映射 | msp430-tools | 中断优先级与响应：中断标志清除与重复进入 | MSP430 工具与低功耗 引脚映射速查表：中断标志清除与重复进入（MSP430 GCC 14.2 + mspdebug · R06-006） |
| [r06-msp430-tools-periph-001.md](./r06-msp430-tools-periph-001.md) | 外设/寄存器 | msp430-tools | 时钟树与定时源：内部 RC 时钟校准 | MSP430 工具与低功耗 外设/寄存器速查表：内部 RC 时钟校准（TI CCS 20.x + MSP430Ware · R06-001） |
| [r06-msp430-tools-periph-002.md](./r06-msp430-tools-periph-002.md) | 外设/寄存器 | msp430-tools | 看门狗与复位安全：看门狗复位后的状态恢复 | MSP430 工具与低功耗 外设/寄存器速查表：看门狗复位后的状态恢复（MSP-FET / eZ-FET · R06-002） |
| [r06-msp430-tools-periph-003.md](./r06-msp430-tools-periph-003.md) | 外设/寄存器 | msp430-tools | 调度与实时性：调度追踪与运行统计 | MSP430 工具与低功耗 外设/寄存器速查表：调度追踪与运行统计（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-003） |
| [r06-msp430-tools-periph-004.md](./r06-msp430-tools-periph-004.md) | 外设/寄存器 | msp430-tools | RTOS 内核与并发：FreeRTOS 任务创建与优先级（按 RAM 裁剪） | MSP430 工具与低功耗 外设/寄存器速查表：FreeRTOS 任务创建与优先级（按 RAM 裁剪）（EnergyTrace 功耗测量 · R06-004） |
| [r06-msp430-tools-periph-005.md](./r06-msp430-tools-periph-005.md) | 外设/寄存器 | msp430-tools | 中断优先级与响应：中断优先级与自然顺序 | MSP430 工具与低功耗 外设/寄存器速查表：中断优先级与自然顺序（MSP430 GCC 14.2 + mspdebug · R06-005） |
| [r06-msp430-tools-periph-006.md](./r06-msp430-tools-periph-006.md) | 外设/寄存器 | msp430-tools | 时钟树与定时源：分频与定时器时钟换算 | MSP430 工具与低功耗 外设/寄存器速查表：分频与定时器时钟换算（TI CCS 20.x + MSP430Ware · R06-006） |
| [r06-msp430-tools-wiring-001.md](./r06-msp430-tools-wiring-001.md) | 模块接线 | msp430-tools | 调度与实时性：优先级调度与就绪队列 | MSP430 工具与低功耗 模块接线速查表：优先级调度与就绪队列（MSP-FET / eZ-FET · R06-001） |
| [r06-msp430-tools-wiring-002.md](./r06-msp430-tools-wiring-002.md) | 模块接线 | msp430-tools | RTOS 内核与并发：任务栈大小与高水位线 | MSP430 工具与低功耗 模块接线速查表：任务栈大小与高水位线（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-002） |
| [r06-msp430-tools-wiring-003.md](./r06-msp430-tools-wiring-003.md) | 模块接线 | msp430-tools | 中断优先级与响应：中断嵌套与全局中断屏蔽 | MSP430 工具与低功耗 模块接线速查表：中断嵌套与全局中断屏蔽（EnergyTrace 功耗测量 · R06-003） |
| [r06-msp430-tools-toolchain-001.md](./r06-msp430-tools-toolchain-001.md) | 工具链命令 | msp430-tools | 看门狗与复位安全：看门狗启动与关闭顺序 | MSP430 工具与低功耗 工具链命令速查表：看门狗启动与关闭顺序（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-001） |
| [r06-msp430-tools-toolchain-002.md](./r06-msp430-tools-toolchain-002.md) | 工具链命令 | msp430-tools | 调度与实时性：死锁与锁顺序 | MSP430 工具与低功耗 工具链命令速查表：死锁与锁顺序（EnergyTrace 功耗测量 · R06-002） |
| [r06-msp430-tools-toolchain-003.md](./r06-msp430-tools-toolchain-003.md) | 工具链命令 | msp430-tools | RTOS 内核与并发：RTOS 运行统计与追踪 | MSP430 工具与低功耗 工具链命令速查表：RTOS 运行统计与追踪（MSP430 GCC 14.2 + mspdebug · R06-003） |
| [r06-msp430-tools-toolchain-004.md](./r06-msp430-tools-toolchain-004.md) | 工具链命令 | msp430-tools | 中断优先级与响应：中断向量命名与启动文件 | MSP430 工具与低功耗 工具链命令速查表：中断向量命名与启动文件（TI CCS 20.x + MSP430Ware · R06-004） |
| [r06-msp430-tools-toolchain-005.md](./r06-msp430-tools-toolchain-005.md) | 工具链命令 | msp430-tools | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | MSP430 工具与低功耗 工具链命令速查表：外部晶振与内部 RC 时钟切换（MSP-FET / eZ-FET · R06-005） |
| [r06-msp430-tools-error-001.md](./r06-msp430-tools-error-001.md) | 错误码 | msp430-tools | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | MSP430 工具与低功耗 错误码速查表：RTOS 启动顺序与调度器启动（EnergyTrace 功耗测量 · R06-001） |
| [r06-msp430-tools-error-002.md](./r06-msp430-tools-error-002.md) | 错误码 | msp430-tools | 中断优先级与响应：串口接收中断与环形缓冲 | MSP430 工具与低功耗 错误码速查表：串口接收中断与环形缓冲（MSP430 GCC 14.2 + mspdebug · R06-002） |
| [r06-msp430-tools-error-003.md](./r06-msp430-tools-error-003.md) | 错误码 | msp430-tools | 时钟树与定时源：内部 RC 时钟校准 | MSP430 工具与低功耗 错误码速查表：内部 RC 时钟校准（TI CCS 20.x + MSP430Ware · R06-003） |
| [r06-msp430-tools-api-001.md](./r06-msp430-tools-api-001.md) | API 对照 | msp430-tools | RTOS 内核与并发：RTOS 任务看门狗集成 | MSP430 工具与低功耗 API 对照速查表：RTOS 任务看门狗集成（MSP430 GCC 14.2 + mspdebug · R06-001） |
| [r06-msp430-tools-api-002.md](./r06-msp430-tools-api-002.md) | API 对照 | msp430-tools | 中断优先级与响应：按键中断与任务通知 | MSP430 工具与低功耗 API 对照速查表：按键中断与任务通知（TI CCS 20.x + MSP430Ware · R06-002） |
| [r06-msp430-tools-api-003.md](./r06-msp430-tools-api-003.md) | API 对照 | msp430-tools | 时钟树与定时源：时钟故障与复位标志 | MSP430 工具与低功耗 API 对照速查表：时钟故障与复位标志（MSP-FET / eZ-FET · R06-003） |
| [r06-msp430-tools-api-004.md](./r06-msp430-tools-api-004.md) | API 对照 | msp430-tools | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | MSP430 工具与低功耗 API 对照速查表：独立看门狗 IWDG 超时计算（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-004） |
| [r06-msp430-tools-porting-001.md](./r06-msp430-tools-porting-001.md) | 移植/验证 | msp430-tools | RTOS 内核与并发：二值信号量与计数信号量 | MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——二值信号量与计数信号量（STM32L4/L4+ → MSP430 工具与低功耗 · R06-001） |
| [r06-msp430-tools-porting-002.md](./r06-msp430-tools-porting-002.md) | 移植/验证 | msp430-tools | 中断优先级与响应：向量表重定位与 Bootloader | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——向量表重定位与 Bootloader（MSP430F6xx → MSP430 工具与低功耗 · R06-002） |
| [r06-msp430-tools-porting-003.md](./r06-msp430-tools-porting-003.md) | 移植/验证 | msp430-tools | 时钟树与定时源：时钟失效检测与安全切换 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——时钟失效检测与安全切换（MSP430F5525 → MSP430 工具与低功耗 · R06-003） |
| [r06-msp430f5525-pinout-001.md](./r06-msp430f5525-pinout-001.md) | 引脚映射 | msp430f5525 | 看门狗与复位安全：看门狗预警中断 | MSP430F5525 引脚映射速查表：看门狗预警中断（MSP430F5525（LQFP-64） · R06-001） |
| [r06-msp430f5525-pinout-002.md](./r06-msp430f5525-pinout-002.md) | 引脚映射 | msp430f5525 | 调度与实时性：任务周期与截止时间 | MSP430F5525 引脚映射速查表：任务周期与截止时间（MSP430F552x 系列 · R06-002） |
| [r06-msp430f5525-pinout-003.md](./r06-msp430f5525-pinout-003.md) | 引脚映射 | msp430f5525 | RTOS 内核与并发：任务通知替代队列 | MSP430F5525 引脚映射速查表：任务通知替代队列（MSP430F5524 · R06-003） |
| [r06-msp430f5525-pinout-004.md](./r06-msp430f5525-pinout-004.md) | 引脚映射 | msp430f5525 | 中断优先级与响应：中断标志清除与重复进入 | MSP430F5525 引脚映射速查表：中断标志清除与重复进入（MSP430F5528 · R06-004） |
| [r06-msp430f5525-pinout-005.md](./r06-msp430f5525-pinout-005.md) | 引脚映射 | msp430f5525 | 时钟树与定时源：定时器预分频与计数周期 | MSP430F5525 引脚映射速查表：定时器预分频与计数周期（MSP430F5525 最小系统板 · R06-005） |
| [r06-msp430f5525-pinout-006.md](./r06-msp430f5525-pinout-006.md) | 引脚映射 | msp430f5525 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | MSP430F5525 引脚映射速查表：看门狗在 Tickless 下的处理（MSP430F5525（LQFP-64） · R06-006） |
| [r06-msp430f5525-pinout-007.md](./r06-msp430f5525-pinout-007.md) | 引脚映射 | msp430f5525 | 调度与实时性：单核负载与任务优先级规划 | MSP430F5525 引脚映射速查表：单核负载与任务优先级规划（MSP430F552x 系列 · R06-007） |
| [r06-msp430f5525-pinout-008.md](./r06-msp430f5525-pinout-008.md) | 引脚映射 | msp430f5525 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | MSP430F5525 引脚映射速查表：RTOS 堆方案 heap_1 至 heap_5（MSP430F5524 · R06-008） |
| [r06-msp430f5525-periph-001.md](./r06-msp430f5525-periph-001.md) | 外设/寄存器 | msp430f5525 | 时钟树与定时源：分频与定时器时钟换算 | MSP430F5525 外设/寄存器速查表：分频与定时器时钟换算（MSP430F552x 系列 · R06-001） |
| [r06-msp430f5525-periph-002.md](./r06-msp430f5525-periph-002.md) | 外设/寄存器 | msp430f5525 | 看门狗与复位安全：中断看门狗 IWDT | MSP430F5525 外设/寄存器速查表：中断看门狗 IWDT（MSP430F5524 · R06-002） |
| [r06-msp430f5525-periph-003.md](./r06-msp430f5525-periph-003.md) | 外设/寄存器 | msp430f5525 | 调度与实时性：优先级反转与继承 | MSP430F5525 外设/寄存器速查表：优先级反转与继承（MSP430F5528 · R06-003） |
| [r06-msp430f5525-periph-004.md](./r06-msp430f5525-periph-004.md) | 外设/寄存器 | msp430f5525 | RTOS 内核与并发：互斥量与优先级继承 | MSP430F5525 外设/寄存器速查表：互斥量与优先级继承（MSP430F5525 最小系统板 · R06-004） |
| [r06-msp430f5525-periph-005.md](./r06-msp430f5525-periph-005.md) | 外设/寄存器 | msp430f5525 | 中断优先级与响应：外部中断引脚与触发沿 | MSP430F5525 外设/寄存器速查表：外部中断引脚与触发沿（MSP430F5525（LQFP-64） · R06-005） |
| [r06-msp430f5525-periph-006.md](./r06-msp430f5525-periph-006.md) | 外设/寄存器 | msp430f5525 | 时钟树与定时源：时钟输出与频率测量 | MSP430F5525 外设/寄存器速查表：时钟输出与频率测量（MSP430F552x 系列 · R06-006） |
| [r06-msp430f5525-periph-007.md](./r06-msp430f5525-periph-007.md) | 外设/寄存器 | msp430f5525 | 看门狗与复位安全：低优先级任务喂狗风险 | MSP430F5525 外设/寄存器速查表：低优先级任务喂狗风险（MSP430F5524 · R06-007） |
| [r06-msp430f5525-periph-008.md](./r06-msp430f5525-periph-008.md) | 外设/寄存器 | msp430f5525 | 调度与实时性：协同式调度与状态机 | MSP430F5525 外设/寄存器速查表：协同式调度与状态机（MSP430F5528 · R06-008） |
| [r06-msp430f5525-wiring-001.md](./r06-msp430f5525-wiring-001.md) | 模块接线 | msp430f5525 | RTOS 内核与并发：递归互斥量与临界区 | MSP430F5525 模块接线速查表：递归互斥量与临界区（MSP430F5524 · R06-001） |
| [r06-msp430f5525-wiring-002.md](./r06-msp430f5525-wiring-002.md) | 模块接线 | msp430f5525 | 中断优先级与响应：GPIO 中断去抖与清除 | MSP430F5525 模块接线速查表：GPIO 中断去抖与清除（MSP430F5528 · R06-002） |
| [r06-msp430f5525-wiring-003.md](./r06-msp430f5525-wiring-003.md) | 模块接线 | msp430f5525 | 时钟树与定时源：低功耗定时器/唤醒时钟 | MSP430F5525 模块接线速查表：低功耗定时器/唤醒时钟（MSP430F5525 最小系统板 · R06-003） |
| [r06-msp430f5525-wiring-004.md](./r06-msp430f5525-wiring-004.md) | 模块接线 | msp430f5525 | 看门狗与复位安全：外部看门狗监控芯片 | MSP430F5525 模块接线速查表：外部看门狗监控芯片（MSP430F5525（LQFP-64） · R06-004） |
| [r06-msp430f5525-wiring-005.md](./r06-msp430f5525-wiring-005.md) | 模块接线 | msp430f5525 | 调度与实时性：事件驱动任务拆分 | MSP430F5525 模块接线速查表：事件驱动任务拆分（MSP430F552x 系列 · R06-005） |
| [r06-msp430f5525-toolchain-001.md](./r06-msp430f5525-toolchain-001.md) | 工具链命令 | msp430f5525 | 时钟树与定时源：时钟分频与睡眠功耗权衡 | MSP430F5525 工具链命令速查表：时钟分频与睡眠功耗权衡（MSP430F5528 · R06-001） |
| [r06-msp430f5525-toolchain-002.md](./r06-msp430f5525-toolchain-002.md) | 工具链命令 | msp430f5525 | 看门狗与复位安全：看门狗控制寄存器喂狗 | MSP430F5525 工具链命令速查表：看门狗控制寄存器喂狗（MSP430F5525 最小系统板 · R06-002） |
| [r06-msp430f5525-toolchain-003.md](./r06-msp430f5525-toolchain-003.md) | 工具链命令 | msp430f5525 | 调度与实时性：中断优先级与负载分配 | MSP430F5525 工具链命令速查表：中断优先级与负载分配（MSP430F5525（LQFP-64） · R06-003） |
| [r06-msp430f5525-toolchain-004.md](./r06-msp430f5525-toolchain-004.md) | 工具链命令 | msp430f5525 | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | MSP430F5525 工具链命令速查表：RTOS 启动顺序与调度器启动（MSP430F552x 系列 · R06-004） |
| [r06-msp430f5525-toolchain-005.md](./r06-msp430f5525-toolchain-005.md) | 工具链命令 | msp430f5525 | 中断优先级与响应：串口接收中断与环形缓冲 | MSP430F5525 工具链命令速查表：串口接收中断与环形缓冲（MSP430F5524 · R06-005） |
| [r06-msp430f5525-error-001.md](./r06-msp430f5525-error-001.md) | 错误码 | msp430f5525 | 调度与实时性：固定优先级抢占与时间片 | MSP430F5525 错误码速查表：固定优先级抢占与时间片（MSP430F5525 最小系统板 · R06-001） |
| [r06-msp430f5525-error-002.md](./r06-msp430f5525-error-002.md) | 错误码 | msp430f5525 | RTOS 内核与并发：单核任务优先级与抢占配置 | MSP430F5525 错误码速查表：单核任务优先级与抢占配置（MSP430F5525（LQFP-64） · R06-002） |
| [r06-msp430f5525-error-003.md](./r06-msp430f5525-error-003.md) | 错误码 | msp430f5525 | 中断优先级与响应：中断分发与优先级规划 | MSP430F5525 错误码速查表：中断分发与优先级规划（MSP430F552x 系列 · R06-003） |
| [r06-msp430f5525-error-004.md](./r06-msp430f5525-error-004.md) | 错误码 | msp430f5525 | 时钟树与定时源：时钟分频与睡眠功耗权衡 | MSP430F5525 错误码速查表：时钟分频与睡眠功耗权衡（MSP430F5524 · R06-004） |
| [r06-msp430f5525-error-005.md](./r06-msp430f5525-error-005.md) | 错误码 | msp430f5525 | 看门狗与复位安全：看门狗控制寄存器喂狗 | MSP430F5525 错误码速查表：看门狗控制寄存器喂狗（MSP430F5528 · R06-005） |
| [r06-msp430f5525-api-001.md](./r06-msp430f5525-api-001.md) | API 对照 | msp430f5525 | 时钟树与定时源：定时器节拍源与精度对照 | MSP430F5525 API 对照速查表：定时器节拍源与精度对照（MSP430F5525（LQFP-64） · R06-001） |
| [r06-msp430f5525-api-002.md](./r06-msp430f5525-api-002.md) | API 对照 | msp430f5525 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | MSP430F5525 API 对照速查表：MSP430 WDT_A 间隔模式（MSP430F552x 系列 · R06-002） |
| [r06-msp430f5525-api-003.md](./r06-msp430f5525-api-003.md) | API 对照 | msp430f5525 | 调度与实时性：调度延迟与抖动测量方法 | MSP430F5525 API 对照速查表：调度延迟与抖动测量方法（MSP430F5524 · R06-003） |
| [r06-msp430f5525-api-004.md](./r06-msp430f5525-api-004.md) | API 对照 | msp430f5525 | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | MSP430F5525 API 对照速查表：FreeRTOS 消息缓冲与 IPC 对照（MSP430F5528 · R06-004） |
| [r06-msp430f5525-api-005.md](./r06-msp430f5525-api-005.md) | API 对照 | msp430f5525 | 中断优先级与响应：异常/复位与故障现场定位 | MSP430F5525 API 对照速查表：异常/复位与故障现场定位（MSP430F5525 最小系统板 · R06-005） |
| [r06-msp430f5525-porting-001.md](./r06-msp430f5525-porting-001.md) | 移植/验证 | msp430f5525 | RTOS 内核与并发：RTOS 运行统计与追踪 | MSP430F5525 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5525——RTOS 运行统计与追踪（STM32L4/L4+ → MSP430F5525 · R06-001） |
| [r06-msp430f5525-porting-002.md](./r06-msp430f5525-porting-002.md) | 移植/验证 | msp430f5525 | 中断优先级与响应：中断向量命名与启动文件 | MSP430F5525 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5525——中断向量命名与启动文件（STM32L4/L4+ → MSP430F5525 · R06-002） |
| [r06-msp430f5525-porting-003.md](./r06-msp430f5525-porting-003.md) | 移植/验证 | msp430f5525 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | MSP430F5525 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5525——外部晶振与内部 RC 时钟切换（MSP430F6xx → MSP430F5525 · R06-003） |
| [r06-msp430f5525-porting-004.md](./r06-msp430f5525-porting-004.md) | 移植/验证 | msp430f5525 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | MSP430F5525 移植/验证速查表：从 MSP430F5529 迁到 MSP430F5525——窗口看门狗 WWDG 窗口（MSP430F5529 → MSP430F5525 · R06-004） |
| [r06-msp430f5529-pinout-001.md](./r06-msp430f5529-pinout-001.md) | 引脚映射 | msp430f5529 | 时钟树与定时源：定时器时钟与 PWM 频率 | MSP430F5529 引脚映射速查表：定时器时钟与 PWM 频率（MSP-EXP430F5529LP LaunchPad · R06-001） |
| [r06-msp430f5529-pinout-002.md](./r06-msp430f5529-pinout-002.md) | 引脚映射 | msp430f5529 | 看门狗与复位安全：看门狗熔丝/选项配置 | MSP430F5529 引脚映射速查表：看门狗熔丝/选项配置（MSP430F5529（80-pin LQFP） · R06-002） |
| [r06-msp430f5529-pinout-003.md](./r06-msp430f5529-pinout-003.md) | 引脚映射 | msp430f5529 | 调度与实时性：抢占式调度与时间片 | MSP430F5529 引脚映射速查表：抢占式调度与时间片（MSP430F5528 · R06-003） |
| [r06-msp430f5529-pinout-004.md](./r06-msp430f5529-pinout-004.md) | 引脚映射 | msp430f5529 | RTOS 内核与并发：静态创建任务与内存预算 | MSP430F5529 引脚映射速查表：静态创建任务与内存预算（MSP430F5529 LaunchPad 侧排针 · R06-004） |
| [r06-msp430f5529-pinout-005.md](./r06-msp430f5529-pinout-005.md) | 引脚映射 | msp430f5529 | 中断优先级与响应：中断延迟测量与抖动 | MSP430F5529 引脚映射速查表：中断延迟测量与抖动（MSP430F5529 USB 板 · R06-005） |
| [r06-msp430f5529-pinout-006.md](./r06-msp430f5529-pinout-006.md) | 引脚映射 | msp430f5529 | 时钟树与定时源：定时器节拍与比较值 | MSP430F5529 引脚映射速查表：定时器节拍与比较值（MSP-EXP430F5529LP LaunchPad · R06-006） |
| [r06-msp430f5529-pinout-007.md](./r06-msp430f5529-pinout-007.md) | 引脚映射 | msp430f5529 | 看门狗与复位安全：RTC 看门狗与深睡 | MSP430F5529 引脚映射速查表：RTC 看门狗与深睡（MSP430F5529（80-pin LQFP） · R06-007） |
| [r06-msp430f5529-pinout-008.md](./r06-msp430f5529-pinout-008.md) | 引脚映射 | msp430f5529 | 调度与实时性：上下文切换时间测量 | MSP430F5529 引脚映射速查表：上下文切换时间测量（MSP430F5528 · R06-008） |
| [r06-msp430f5529-pinout-009.md](./r06-msp430f5529-pinout-009.md) | 引脚映射 | msp430f5529 | RTOS 内核与并发：递归互斥量与临界区 | MSP430F5529 引脚映射速查表：递归互斥量与临界区（MSP430F5529 LaunchPad 侧排针 · R06-009） |
| [r06-msp430f5529-periph-001.md](./r06-msp430f5529-periph-001.md) | 外设/寄存器 | msp430f5529 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | MSP430F5529 外设/寄存器速查表：窗口看门狗 WWDG 窗口（MSP430F5529（80-pin LQFP） · R06-001） |
| [r06-msp430f5529-periph-002.md](./r06-msp430f5529-periph-002.md) | 外设/寄存器 | msp430f5529 | 调度与实时性：速率单调调度 RMS | MSP430F5529 外设/寄存器速查表：速率单调调度 RMS（MSP430F5528 · R06-002） |
| [r06-msp430f5529-periph-003.md](./r06-msp430f5529-periph-003.md) | 外设/寄存器 | msp430f5529 | RTOS 内核与并发：队列长度与阻塞超时 | MSP430F5529 外设/寄存器速查表：队列长度与阻塞超时（MSP430F5529 LaunchPad 侧排针 · R06-003） |
| [r06-msp430f5529-periph-004.md](./r06-msp430f5529-periph-004.md) | 外设/寄存器 | msp430f5529 | 中断优先级与响应：全局中断屏蔽与临界区保护 | MSP430F5529 外设/寄存器速查表：全局中断屏蔽与临界区保护（MSP430F5529 USB 板 · R06-004） |
| [r06-msp430f5529-periph-005.md](./r06-msp430f5529-periph-005.md) | 外设/寄存器 | msp430f5529 | 时钟树与定时源：内部 RC 时钟源配置 | MSP430F5529 外设/寄存器速查表：内部 RC 时钟源配置（MSP-EXP430F5529LP LaunchPad · R06-005） |
| [r06-msp430f5529-periph-006.md](./r06-msp430f5529-periph-006.md) | 外设/寄存器 | msp430f5529 | 看门狗与复位安全：看门狗预警中断 | MSP430F5529 外设/寄存器速查表：看门狗预警中断（MSP430F5529（80-pin LQFP） · R06-006） |
| [r06-msp430f5529-periph-007.md](./r06-msp430f5529-periph-007.md) | 外设/寄存器 | msp430f5529 | 调度与实时性：任务周期与截止时间 | MSP430F5529 外设/寄存器速查表：任务周期与截止时间（MSP430F5528 · R06-007） |
| [r06-msp430f5529-periph-008.md](./r06-msp430f5529-periph-008.md) | 外设/寄存器 | msp430f5529 | RTOS 内核与并发：任务通知替代队列 | MSP430F5529 外设/寄存器速查表：任务通知替代队列（MSP430F5529 LaunchPad 侧排针 · R06-008） |
| [r06-msp430f5529-periph-009.md](./r06-msp430f5529-periph-009.md) | 外设/寄存器 | msp430f5529 | 中断优先级与响应：中断标志清除与重复进入 | MSP430F5529 外设/寄存器速查表：中断标志清除与重复进入（MSP430F5529 USB 板 · R06-009） |
| [r06-msp430f5529-wiring-001.md](./r06-msp430f5529-wiring-001.md) | 模块接线 | msp430f5529 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | MSP430F5529 模块接线速查表：时钟精度与 RTOS tick 漂移（MSP430F5528 · R06-001） |
| [r06-msp430f5529-wiring-002.md](./r06-msp430f5529-wiring-002.md) | 模块接线 | msp430f5529 | 看门狗与复位安全：看门狗重载与配置寄存器 | MSP430F5529 模块接线速查表：看门狗重载与配置寄存器（MSP430F5529 LaunchPad 侧排针 · R06-002） |
| [r06-msp430f5529-wiring-003.md](./r06-msp430f5529-wiring-003.md) | 模块接线 | msp430f5529 | 调度与实时性：抢占式配置与临界区保护 | MSP430F5529 模块接线速查表：抢占式配置与临界区保护（MSP430F5529 USB 板 · R06-003） |
| [r06-msp430f5529-wiring-004.md](./r06-msp430f5529-wiring-004.md) | 模块接线 | msp430f5529 | RTOS 内核与并发：RTOS 钩子与断言配置 | MSP430F5529 模块接线速查表：RTOS 钩子与断言配置（MSP-EXP430F5529LP LaunchPad · R06-004） |
| [r06-msp430f5529-wiring-005.md](./r06-msp430f5529-wiring-005.md) | 模块接线 | msp430f5529 | 中断优先级与响应：DMA 完成中断与半传输 | MSP430F5529 模块接线速查表：DMA 完成中断与半传输（MSP430F5529（80-pin LQFP） · R06-005） |
| [r06-msp430f5529-toolchain-001.md](./r06-msp430f5529-toolchain-001.md) | 工具链命令 | msp430f5529 | 调度与实时性：优先级天花板协议 | MSP430F5529 工具链命令速查表：优先级天花板协议（MSP430F5529 LaunchPad 侧排针 · R06-001） |
| [r06-msp430f5529-toolchain-002.md](./r06-msp430f5529-toolchain-002.md) | 工具链命令 | msp430f5529 | RTOS 内核与并发：RTOS 中断安全 API 规则 | MSP430F5529 工具链命令速查表：RTOS 中断安全 API 规则（MSP430F5529 USB 板 · R06-002） |
| [r06-msp430f5529-toolchain-003.md](./r06-msp430f5529-toolchain-003.md) | 工具链命令 | msp430f5529 | 中断优先级与响应：中断优先级与向量顺序 | MSP430F5529 工具链命令速查表：中断优先级与向量顺序（MSP-EXP430F5529LP LaunchPad · R06-003） |
| [r06-msp430f5529-toolchain-004.md](./r06-msp430f5529-toolchain-004.md) | 工具链命令 | msp430f5529 | 时钟树与定时源：PLL 倍频与分频配置 | MSP430F5529 工具链命令速查表：PLL 倍频与分频配置（MSP430F5529（80-pin LQFP） · R06-004） |
| [r06-msp430f5529-toolchain-005.md](./r06-msp430f5529-toolchain-005.md) | 工具链命令 | msp430f5529 | 看门狗与复位安全：主循环看门狗与喂狗策略 | MSP430F5529 工具链命令速查表：主循环看门狗与喂狗策略（MSP430F5528 · R06-005） |
| [r06-msp430f5529-toolchain-006.md](./r06-msp430f5529-toolchain-006.md) | 工具链命令 | msp430f5529 | 调度与实时性：最早截止优先 EDF | MSP430F5529 工具链命令速查表：最早截止优先 EDF（MSP430F5529 LaunchPad 侧排针 · R06-006） |
| [r06-msp430f5529-error-001.md](./r06-msp430f5529-error-001.md) | 错误码 | msp430f5529 | 中断优先级与响应：中断向量命名与启动文件 | MSP430F5529 错误码速查表：中断向量命名与启动文件（MSP430F5529 USB 板 · R06-001） |
| [r06-msp430f5529-error-002.md](./r06-msp430f5529-error-002.md) | 错误码 | msp430f5529 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | MSP430F5529 错误码速查表：外部晶振与内部 RC 时钟切换（MSP-EXP430F5529LP LaunchPad · R06-002） |
| [r06-msp430f5529-error-003.md](./r06-msp430f5529-error-003.md) | 错误码 | msp430f5529 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | MSP430F5529 错误码速查表：窗口看门狗 WWDG 窗口（MSP430F5529（80-pin LQFP） · R06-003） |
| [r06-msp430f5529-error-004.md](./r06-msp430f5529-error-004.md) | 错误码 | msp430f5529 | 调度与实时性：速率单调调度 RMS | MSP430F5529 错误码速查表：速率单调调度 RMS（MSP430F5528 · R06-004） |
| [r06-msp430f5529-error-005.md](./r06-msp430f5529-error-005.md) | 错误码 | msp430f5529 | RTOS 内核与并发：队列长度与阻塞超时 | MSP430F5529 错误码速查表：队列长度与阻塞超时（MSP430F5529 LaunchPad 侧排针 · R06-005） |
| [r06-msp430f5529-api-001.md](./r06-msp430f5529-api-001.md) | API 对照 | msp430f5529 | 中断优先级与响应：看门狗与唤醒中断 | MSP430F5529 API 对照速查表：看门狗与唤醒中断（MSP-EXP430F5529LP LaunchPad · R06-001） |
| [r06-msp430f5529-api-002.md](./r06-msp430f5529-api-002.md) | API 对照 | msp430f5529 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | MSP430F5529 API 对照速查表：时钟精度与 RTOS tick 漂移（MSP430F5529（80-pin LQFP） · R06-002） |
| [r06-msp430f5529-api-003.md](./r06-msp430f5529-api-003.md) | API 对照 | msp430f5529 | 看门狗与复位安全：看门狗重载与配置寄存器 | MSP430F5529 API 对照速查表：看门狗重载与配置寄存器（MSP430F5528 · R06-003） |
| [r06-msp430f5529-api-004.md](./r06-msp430f5529-api-004.md) | API 对照 | msp430f5529 | 调度与实时性：抢占式配置与临界区保护 | MSP430F5529 API 对照速查表：抢占式配置与临界区保护（MSP430F5529 LaunchPad 侧排针 · R06-004） |
| [r06-msp430f5529-api-005.md](./r06-msp430f5529-api-005.md) | API 对照 | msp430f5529 | RTOS 内核与并发：RTOS 钩子与断言配置 | MSP430F5529 API 对照速查表：RTOS 钩子与断言配置（MSP430F5529 USB 板 · R06-005） |
| [r06-msp430f5529-api-006.md](./r06-msp430f5529-api-006.md) | API 对照 | msp430f5529 | 中断优先级与响应：DMA 完成中断与半传输 | MSP430F5529 API 对照速查表：DMA 完成中断与半传输（MSP-EXP430F5529LP LaunchPad · R06-006） |
| [r06-msp430f5529-porting-001.md](./r06-msp430f5529-porting-001.md) | 移植/验证 | msp430f5529 | 调度与实时性：死锁与锁顺序 | MSP430F5529 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529——死锁与锁顺序（MSP430G2 LaunchPad → MSP430F5529 · R06-001） |
| [r06-msp430f5529-porting-002.md](./r06-msp430f5529-porting-002.md) | 移植/验证 | msp430f5529 | RTOS 内核与并发：RTOS 运行统计与追踪 | MSP430F5529 移植/验证速查表：从 ATmega328P 迁到 MSP430F5529——RTOS 运行统计与追踪（ATmega328P → MSP430F5529 · R06-002） |
| [r06-msp430f5529-porting-003.md](./r06-msp430f5529-porting-003.md) | 移植/验证 | msp430f5529 | 中断优先级与响应：中断向量命名与启动文件 | MSP430F5529 移植/验证速查表：从 ATmega328P 迁到 MSP430F5529——中断向量命名与启动文件（ATmega328P → MSP430F5529 · R06-003） |
| [r06-msp430f5529-porting-004.md](./r06-msp430f5529-porting-004.md) | 移植/验证 | msp430f5529 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | MSP430F5529 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5529——外部晶振与内部 RC 时钟切换（STM32L4/L4+ → MSP430F5529 · R06-004） |
| [r06-msp430f5529-porting-005.md](./r06-msp430f5529-porting-005.md) | 移植/验证 | msp430f5529 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | MSP430F5529 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F5529——窗口看门狗 WWDG 窗口（MSP430FR59xx → MSP430F5529 · R06-005） |
| [r06-msp430f6xx-pinout-001.md](./r06-msp430f6xx-pinout-001.md) | 引脚映射 | msp430f6xx | 看门狗与复位安全：看门狗复位标志与原因 | MSP430F6xx 引脚映射速查表：看门狗复位标志与原因（MSP430F6736（100-pin） · R06-001） |
| [r06-msp430f6xx-pinout-002.md](./r06-msp430f6xx-pinout-002.md) | 引脚映射 | msp430f6xx | 调度与实时性：CPU 负载与空闲任务统计 | MSP430F6xx 引脚映射速查表：CPU 负载与空闲任务统计（MSP430F6726 · R06-002） |
| [r06-msp430f6xx-pinout-003.md](./r06-msp430f6xx-pinout-003.md) | 引脚映射 | msp430f6xx | RTOS 内核与并发：事件组与多任务同步 | MSP430F6xx 引脚映射速查表：事件组与多任务同步（MSP430F67641 · R06-003） |
| [r06-msp430f6xx-pinout-004.md](./r06-msp430f6xx-pinout-004.md) | 引脚映射 | msp430f6xx | 中断优先级与响应：定时器更新与比较中断 | MSP430F6xx 引脚映射速查表：定时器更新与比较中断（MSP430F6779 · R06-004） |
| [r06-msp430f6xx-pinout-005.md](./r06-msp430f6xx-pinout-005.md) | 引脚映射 | msp430f6xx | 时钟树与定时源：看门狗独立时钟偏差 | MSP430F6xx 引脚映射速查表：看门狗独立时钟偏差（MSP430F6xx 评估板 · R06-005） |
| [r06-msp430f6xx-pinout-006.md](./r06-msp430f6xx-pinout-006.md) | 引脚映射 | msp430f6xx | 看门狗与复位安全：看门狗超时与低频时钟公差 | MSP430F6xx 引脚映射速查表：看门狗超时与低频时钟公差（MSP430F6736（100-pin） · R06-006） |
| [r06-msp430f6xx-pinout-007.md](./r06-msp430f6xx-pinout-007.md) | 引脚映射 | msp430f6xx | 调度与实时性：看门狗与调度健康监控 | MSP430F6xx 引脚映射速查表：看门狗与调度健康监控（MSP430F6726 · R06-007） |
| [r06-msp430f6xx-pinout-008.md](./r06-msp430f6xx-pinout-008.md) | 引脚映射 | msp430f6xx | RTOS 内核与并发：Tickless Idle 低功耗节拍 | MSP430F6xx 引脚映射速查表：Tickless Idle 低功耗节拍（MSP430F67641 · R06-008） |
| [r06-msp430f6xx-pinout-009.md](./r06-msp430f6xx-pinout-009.md) | 引脚映射 | msp430f6xx | 中断优先级与响应：中断优先级与事件分发 | MSP430F6xx 引脚映射速查表：中断优先级与事件分发（MSP430F6779 · R06-009） |
| [r06-msp430f6xx-pinout-010.md](./r06-msp430f6xx-pinout-010.md) | 引脚映射 | msp430f6xx | 时钟树与定时源：时钟门控与外设使能 | MSP430F6xx 引脚映射速查表：时钟门控与外设使能（MSP430F6xx 评估板 · R06-010） |
| [r06-msp430f6xx-pinout-011.md](./r06-msp430f6xx-pinout-011.md) | 引脚映射 | msp430f6xx | 看门狗与复位安全：看门狗超时与睡眠唤醒 | MSP430F6xx 引脚映射速查表：看门狗超时与睡眠唤醒（MSP430F6736（100-pin） · R06-011） |
| [r06-msp430f6xx-periph-001.md](./r06-msp430f6xx-periph-001.md) | 外设/寄存器 | msp430f6xx | 调度与实时性：优先级反转与继承 | MSP430F6xx 外设/寄存器速查表：优先级反转与继承（MSP430F6726 · R06-001） |
| [r06-msp430f6xx-periph-002.md](./r06-msp430f6xx-periph-002.md) | 外设/寄存器 | msp430f6xx | RTOS 内核与并发：互斥量与优先级继承 | MSP430F6xx 外设/寄存器速查表：互斥量与优先级继承（MSP430F67641 · R06-002） |
| [r06-msp430f6xx-periph-003.md](./r06-msp430f6xx-periph-003.md) | 外设/寄存器 | msp430f6xx | 中断优先级与响应：外部中断引脚与触发沿 | MSP430F6xx 外设/寄存器速查表：外部中断引脚与触发沿（MSP430F6779 · R06-003） |
| [r06-msp430f6xx-periph-004.md](./r06-msp430f6xx-periph-004.md) | 外设/寄存器 | msp430f6xx | 时钟树与定时源：时钟输出与频率测量 | MSP430F6xx 外设/寄存器速查表：时钟输出与频率测量（MSP430F6xx 评估板 · R06-004） |
| [r06-msp430f6xx-periph-005.md](./r06-msp430f6xx-periph-005.md) | 外设/寄存器 | msp430f6xx | 看门狗与复位安全：低优先级任务喂狗风险 | MSP430F6xx 外设/寄存器速查表：低优先级任务喂狗风险（MSP430F6736（100-pin） · R06-005） |
| [r06-msp430f6xx-periph-006.md](./r06-msp430f6xx-periph-006.md) | 外设/寄存器 | msp430f6xx | 调度与实时性：协同式调度与状态机 | MSP430F6xx 外设/寄存器速查表：协同式调度与状态机（MSP430F6726 · R06-006） |
| [r06-msp430f6xx-periph-007.md](./r06-msp430f6xx-periph-007.md) | 外设/寄存器 | msp430f6xx | RTOS 内核与并发：软件定时器与定时器服务任务 | MSP430F6xx 外设/寄存器速查表：软件定时器与定时器服务任务（MSP430F67641 · R06-007） |
| [r06-msp430f6xx-periph-008.md](./r06-msp430f6xx-periph-008.md) | 外设/寄存器 | msp430f6xx | 中断优先级与响应：RTOS 中断优先级上限 | MSP430F6xx 外设/寄存器速查表：RTOS 中断优先级上限（MSP430F6779 · R06-008） |
| [r06-msp430f6xx-periph-009.md](./r06-msp430f6xx-periph-009.md) | 外设/寄存器 | msp430f6xx | 时钟树与定时源：低功耗模式时钟切换 | MSP430F6xx 外设/寄存器速查表：低功耗模式时钟切换（MSP430F6xx 评估板 · R06-009） |
| [r06-msp430f6xx-periph-010.md](./r06-msp430f6xx-periph-010.md) | 外设/寄存器 | msp430f6xx | 看门狗与复位安全：运行时看门狗托管 | MSP430F6xx 外设/寄存器速查表：运行时看门狗托管（MSP430F6736（100-pin） · R06-010） |
| [r06-msp430f6xx-periph-011.md](./r06-msp430f6xx-periph-011.md) | 外设/寄存器 | msp430f6xx | 调度与实时性：截止时间调度与可调度性分析 | MSP430F6xx 外设/寄存器速查表：截止时间调度与可调度性分析（MSP430F6726 · R06-011） |
| [r06-msp430f6xx-wiring-001.md](./r06-msp430f6xx-wiring-001.md) | 模块接线 | msp430f6xx | 调度与实时性：优先级调度与就绪队列 | MSP430F6xx 模块接线速查表：优先级调度与就绪队列（MSP430F67641 · R06-001） |
| [r06-msp430f6xx-wiring-002.md](./r06-msp430f6xx-wiring-002.md) | 模块接线 | msp430f6xx | RTOS 内核与并发：任务栈大小与高水位线 | MSP430F6xx 模块接线速查表：任务栈大小与高水位线（MSP430F6779 · R06-002） |
| [r06-msp430f6xx-wiring-003.md](./r06-msp430f6xx-wiring-003.md) | 模块接线 | msp430f6xx | 中断优先级与响应：中断嵌套与全局中断屏蔽 | MSP430F6xx 模块接线速查表：中断嵌套与全局中断屏蔽（MSP430F6xx 评估板 · R06-003） |
| [r06-msp430f6xx-wiring-004.md](./r06-msp430f6xx-wiring-004.md) | 模块接线 | msp430f6xx | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | MSP430F6xx 模块接线速查表：RTC 时钟源 LSE 与 LSI 校准（MSP430F6736（100-pin） · R06-004） |
| [r06-msp430f6xx-wiring-005.md](./r06-msp430f6xx-wiring-005.md) | 模块接线 | msp430f6xx | 看门狗与复位安全：看门狗复位标志与原因 | MSP430F6xx 模块接线速查表：看门狗复位标志与原因（MSP430F6726 · R06-005） |
| [r06-msp430f6xx-wiring-006.md](./r06-msp430f6xx-wiring-006.md) | 模块接线 | msp430f6xx | 调度与实时性：CPU 负载与空闲任务统计 | MSP430F6xx 模块接线速查表：CPU 负载与空闲任务统计（MSP430F67641 · R06-006） |
| [r06-msp430f6xx-wiring-007.md](./r06-msp430f6xx-wiring-007.md) | 模块接线 | msp430f6xx | RTOS 内核与并发：事件组与多任务同步 | MSP430F6xx 模块接线速查表：事件组与多任务同步（MSP430F6779 · R06-007） |
| [r06-msp430f6xx-toolchain-001.md](./r06-msp430f6xx-toolchain-001.md) | 工具链命令 | msp430f6xx | 时钟树与定时源：看门狗独立时钟偏差 | MSP430F6xx 工具链命令速查表：看门狗独立时钟偏差（MSP430F6779 · R06-001） |
| [r06-msp430f6xx-toolchain-002.md](./r06-msp430f6xx-toolchain-002.md) | 工具链命令 | msp430f6xx | 看门狗与复位安全：看门狗超时与低频时钟公差 | MSP430F6xx 工具链命令速查表：看门狗超时与低频时钟公差（MSP430F6xx 评估板 · R06-002） |
| [r06-msp430f6xx-toolchain-003.md](./r06-msp430f6xx-toolchain-003.md) | 工具链命令 | msp430f6xx | 调度与实时性：看门狗与调度健康监控 | MSP430F6xx 工具链命令速查表：看门狗与调度健康监控（MSP430F6736（100-pin） · R06-003） |
| [r06-msp430f6xx-toolchain-004.md](./r06-msp430f6xx-toolchain-004.md) | 工具链命令 | msp430f6xx | RTOS 内核与并发：Tickless Idle 低功耗节拍 | MSP430F6xx 工具链命令速查表：Tickless Idle 低功耗节拍（MSP430F6726 · R06-004） |
| [r06-msp430f6xx-toolchain-005.md](./r06-msp430f6xx-toolchain-005.md) | 工具链命令 | msp430f6xx | 中断优先级与响应：中断优先级与事件分发 | MSP430F6xx 工具链命令速查表：中断优先级与事件分发（MSP430F67641 · R06-005） |
| [r06-msp430f6xx-toolchain-006.md](./r06-msp430f6xx-toolchain-006.md) | 工具链命令 | msp430f6xx | 时钟树与定时源：时钟门控与外设使能 | MSP430F6xx 工具链命令速查表：时钟门控与外设使能（MSP430F6779 · R06-006） |
| [r06-msp430f6xx-toolchain-007.md](./r06-msp430f6xx-toolchain-007.md) | 工具链命令 | msp430f6xx | 看门狗与复位安全：看门狗超时与睡眠唤醒 | MSP430F6xx 工具链命令速查表：看门狗超时与睡眠唤醒（MSP430F6xx 评估板 · R06-007） |
| [r06-msp430f6xx-toolchain-008.md](./r06-msp430f6xx-toolchain-008.md) | 工具链命令 | msp430f6xx | 调度与实时性：优先级与节拍实验方法 | MSP430F6xx 工具链命令速查表：优先级与节拍实验方法（MSP430F6736（100-pin） · R06-008） |
| [r06-msp430f6xx-error-001.md](./r06-msp430f6xx-error-001.md) | 错误码 | msp430f6xx | 调度与实时性：CPU 负载与空闲任务统计 | MSP430F6xx 错误码速查表：CPU 负载与空闲任务统计（MSP430F6xx 评估板 · R06-001） |
| [r06-msp430f6xx-error-002.md](./r06-msp430f6xx-error-002.md) | 错误码 | msp430f6xx | RTOS 内核与并发：事件组与多任务同步 | MSP430F6xx 错误码速查表：事件组与多任务同步（MSP430F6736（100-pin） · R06-002） |
| [r06-msp430f6xx-error-003.md](./r06-msp430f6xx-error-003.md) | 错误码 | msp430f6xx | 中断优先级与响应：定时器更新与比较中断 | MSP430F6xx 错误码速查表：定时器更新与比较中断（MSP430F6726 · R06-003） |
| [r06-msp430f6xx-error-004.md](./r06-msp430f6xx-error-004.md) | 错误码 | msp430f6xx | 时钟树与定时源：看门狗独立时钟偏差 | MSP430F6xx 错误码速查表：看门狗独立时钟偏差（MSP430F67641 · R06-004） |
| [r06-msp430f6xx-error-005.md](./r06-msp430f6xx-error-005.md) | 错误码 | msp430f6xx | 看门狗与复位安全：看门狗超时与低频时钟公差 | MSP430F6xx 错误码速查表：看门狗超时与低频时钟公差（MSP430F6779 · R06-005） |
| [r06-msp430f6xx-error-006.md](./r06-msp430f6xx-error-006.md) | 错误码 | msp430f6xx | 调度与实时性：看门狗与调度健康监控 | MSP430F6xx 错误码速查表：看门狗与调度健康监控（MSP430F6xx 评估板 · R06-006） |
| [r06-msp430f6xx-error-007.md](./r06-msp430f6xx-error-007.md) | 错误码 | msp430f6xx | RTOS 内核与并发：Tickless Idle 低功耗节拍 | MSP430F6xx 错误码速查表：Tickless Idle 低功耗节拍（MSP430F6736（100-pin） · R06-007） |
| [r06-msp430f6xx-api-001.md](./r06-msp430f6xx-api-001.md) | API 对照 | msp430f6xx | 中断优先级与响应：中断分发与优先级规划 | MSP430F6xx API 对照速查表：中断分发与优先级规划（MSP430F6736（100-pin） · R06-001） |
| [r06-msp430f6xx-api-002.md](./r06-msp430f6xx-api-002.md) | API 对照 | msp430f6xx | 时钟树与定时源：时钟分频与睡眠功耗权衡 | MSP430F6xx API 对照速查表：时钟分频与睡眠功耗权衡（MSP430F6726 · R06-002） |
| [r06-msp430f6xx-api-003.md](./r06-msp430f6xx-api-003.md) | API 对照 | msp430f6xx | 看门狗与复位安全：看门狗控制寄存器喂狗 | MSP430F6xx API 对照速查表：看门狗控制寄存器喂狗（MSP430F67641 · R06-003） |
| [r06-msp430f6xx-api-004.md](./r06-msp430f6xx-api-004.md) | API 对照 | msp430f6xx | 调度与实时性：中断优先级与负载分配 | MSP430F6xx API 对照速查表：中断优先级与负载分配（MSP430F6779 · R06-004） |
| [r06-msp430f6xx-api-005.md](./r06-msp430f6xx-api-005.md) | API 对照 | msp430f6xx | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | MSP430F6xx API 对照速查表：RTOS 启动顺序与调度器启动（MSP430F6xx 评估板 · R06-005） |
| [r06-msp430f6xx-api-006.md](./r06-msp430f6xx-api-006.md) | API 对照 | msp430f6xx | 中断优先级与响应：串口接收中断与环形缓冲 | MSP430F6xx API 对照速查表：串口接收中断与环形缓冲（MSP430F6736（100-pin） · R06-006） |
| [r06-msp430f6xx-porting-001.md](./r06-msp430f6xx-porting-001.md) | 移植/验证 | msp430f6xx | 时钟树与定时源：时钟树初始化顺序与回读 | MSP430F6xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430F6xx——时钟树初始化顺序与回读（MSP430F5525 → MSP430F6xx · R06-001） |
| [r06-msp430f6xx-porting-002.md](./r06-msp430f6xx-porting-002.md) | 移植/验证 | msp430f6xx | 看门狗与复位安全：看门狗启动与关闭顺序 | MSP430F6xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430F6xx——看门狗启动与关闭顺序（MSP430F5525 → MSP430F6xx · R06-002） |
| [r06-msp430f6xx-porting-003.md](./r06-msp430f6xx-porting-003.md) | 移植/验证 | msp430f6xx | 调度与实时性：死锁与锁顺序 | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——死锁与锁顺序（MSP430FR59xx → MSP430F6xx · R06-003） |
| [r06-msp430f6xx-porting-004.md](./r06-msp430f6xx-porting-004.md) | 移植/验证 | msp430f6xx | RTOS 内核与并发：RTOS 运行统计与追踪 | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——RTOS 运行统计与追踪（MSP430F5529 → MSP430F6xx · R06-004） |
| [r06-msp430f6xx-porting-005.md](./r06-msp430f6xx-porting-005.md) | 移植/验证 | msp430f6xx | 中断优先级与响应：中断向量命名与启动文件 | MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——中断向量命名与启动文件（STM32L4/L4+ → MSP430F6xx · R06-005） |
| [r06-msp430fr59-pinout-001.md](./r06-msp430fr59-pinout-001.md) | 引脚映射 | msp430fr59 | 调度与实时性：协同式调度与状态机 | MSP430FR59xx 引脚映射速查表：协同式调度与状态机（MSP430FR5969 · R06-001） |
| [r06-msp430fr59-pinout-002.md](./r06-msp430fr59-pinout-002.md) | 引脚映射 | msp430fr59 | RTOS 内核与并发：软件定时器与定时器服务任务 | MSP430FR59xx 引脚映射速查表：软件定时器与定时器服务任务（MSP430FR5994 · R06-002） |
| [r06-msp430fr59-pinout-003.md](./r06-msp430fr59-pinout-003.md) | 引脚映射 | msp430fr59 | 中断优先级与响应：RTOS 中断优先级上限 | MSP430FR59xx 引脚映射速查表：RTOS 中断优先级上限（MSP-EXP430FR5969 LaunchPad · R06-003） |
| [r06-msp430fr59-pinout-004.md](./r06-msp430fr59-pinout-004.md) | 引脚映射 | msp430fr59 | 时钟树与定时源：低功耗模式时钟切换 | MSP430FR59xx 引脚映射速查表：低功耗模式时钟切换（MSP430FR59691 · R06-004） |
| [r06-msp430fr59-pinout-005.md](./r06-msp430fr59-pinout-005.md) | 引脚映射 | msp430fr59 | 看门狗与复位安全：运行时看门狗托管 | MSP430FR59xx 引脚映射速查表：运行时看门狗托管（MSP430FR58xx · R06-005） |
| [r06-msp430fr59-periph-001.md](./r06-msp430fr59-periph-001.md) | 外设/寄存器 | msp430fr59 | RTOS 内核与并发：FreeRTOS 队列与信号量对照 | MSP430FR59xx 外设/寄存器速查表：FreeRTOS 队列与信号量对照（MSP430FR5994 · R06-001） |
| [r06-msp430fr59-periph-002.md](./r06-msp430fr59-periph-002.md) | 外设/寄存器 | msp430fr59 | 中断优先级与响应：中断优先级反转与屏蔽 | MSP430FR59xx 外设/寄存器速查表：中断优先级反转与屏蔽（MSP-EXP430FR5969 LaunchPad · R06-002） |
| [r06-msp430fr59-periph-003.md](./r06-msp430fr59-periph-003.md) | 外设/寄存器 | msp430fr59 | 时钟树与定时源：RTC 日历与闹钟唤醒 | MSP430FR59xx 外设/寄存器速查表：RTC 日历与闹钟唤醒（MSP430FR59691 · R06-003） |
| [r06-msp430fr59-periph-004.md](./r06-msp430fr59-periph-004.md) | 外设/寄存器 | msp430fr59 | 看门狗与复位安全：看门狗控制/重载寄存器 | MSP430FR59xx 外设/寄存器速查表：看门狗控制/重载寄存器（MSP430FR58xx · R06-004） |
| [r06-msp430fr59-periph-005.md](./r06-msp430fr59-periph-005.md) | 外设/寄存器 | msp430fr59 | 调度与实时性：栈水位与任务栈规划 | MSP430FR59xx 外设/寄存器速查表：栈水位与任务栈规划（MSP430FR5969 · R06-005） |
| [r06-msp430fr59-wiring-001.md](./r06-msp430fr59-wiring-001.md) | 模块接线 | msp430fr59 | 调度与实时性：单核负载与任务优先级规划 | MSP430FR59xx 模块接线速查表：单核负载与任务优先级规划（MSP-EXP430FR5969 LaunchPad · R06-001） |
| [r06-msp430fr59-wiring-002.md](./r06-msp430fr59-wiring-002.md) | 模块接线 | msp430fr59 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | MSP430FR59xx 模块接线速查表：RTOS 堆方案 heap_1 至 heap_5（MSP430FR59691 · R06-002） |
| [r06-msp430fr59-wiring-003.md](./r06-msp430fr59-wiring-003.md) | 模块接线 | msp430fr59 | 中断优先级与响应：中断控制器与向量表 | MSP430FR59xx 模块接线速查表：中断控制器与向量表（MSP430FR58xx · R06-003） |
| [r06-msp430fr59-toolchain-001.md](./r06-msp430fr59-toolchain-001.md) | 工具链命令 | msp430fr59 | 中断优先级与响应：串口接收中断与环形缓冲 | MSP430FR59xx 工具链命令速查表：串口接收中断与环形缓冲（MSP430FR59691 · R06-001） |
| [r06-msp430fr59-toolchain-002.md](./r06-msp430fr59-toolchain-002.md) | 工具链命令 | msp430fr59 | 时钟树与定时源：内部 RC 时钟校准 | MSP430FR59xx 工具链命令速查表：内部 RC 时钟校准（MSP430FR58xx · R06-002） |
| [r06-msp430fr59-toolchain-003.md](./r06-msp430fr59-toolchain-003.md) | 工具链命令 | msp430fr59 | 看门狗与复位安全：看门狗复位后的状态恢复 | MSP430FR59xx 工具链命令速查表：看门狗复位后的状态恢复（MSP430FR5969 · R06-003） |
| [r06-msp430fr59-error-001.md](./r06-msp430fr59-error-001.md) | 错误码 | msp430fr59 | 调度与实时性：优先级调度与就绪队列 | MSP430FR59xx 错误码速查表：优先级调度与就绪队列（MSP430FR58xx · R06-001） |
| [r06-msp430fr59-error-002.md](./r06-msp430fr59-error-002.md) | 错误码 | msp430fr59 | RTOS 内核与并发：任务栈大小与高水位线 | MSP430FR59xx 错误码速查表：任务栈大小与高水位线（MSP430FR5969 · R06-002） |
| [r06-msp430fr59-error-003.md](./r06-msp430fr59-error-003.md) | 错误码 | msp430fr59 | 中断优先级与响应：中断嵌套与全局中断屏蔽 | MSP430FR59xx 错误码速查表：中断嵌套与全局中断屏蔽（MSP430FR5994 · R06-003） |
| [r06-msp430fr59-api-001.md](./r06-msp430fr59-api-001.md) | API 对照 | msp430fr59 | 看门狗与复位安全：看门狗与 Bootloader 交接 | MSP430FR59xx API 对照速查表：看门狗与 Bootloader 交接（MSP430FR5969 · R06-001） |
| [r06-msp430fr59-api-002.md](./r06-msp430fr59-api-002.md) | API 对照 | msp430fr59 | 调度与实时性：优先级天花板协议 | MSP430FR59xx API 对照速查表：优先级天花板协议（MSP430FR5994 · R06-002） |
| [r06-msp430fr59-api-003.md](./r06-msp430fr59-api-003.md) | API 对照 | msp430fr59 | RTOS 内核与并发：RTOS 中断安全 API 规则 | MSP430FR59xx API 对照速查表：RTOS 中断安全 API 规则（MSP-EXP430FR5969 LaunchPad · R06-003） |
| [r06-msp430fr59-porting-001.md](./r06-msp430fr59-porting-001.md) | 移植/验证 | msp430fr59 | 中断优先级与响应：串口接收中断与环形缓冲 | MSP430FR59xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430FR59xx——串口接收中断与环形缓冲（STM32L4/L4+ → MSP430FR59xx · R06-001） |
| [r06-msp430fr59-porting-002.md](./r06-msp430fr59-porting-002.md) | 移植/验证 | msp430fr59 | 时钟树与定时源：内部 RC 时钟校准 | MSP430FR59xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430FR59xx——内部 RC 时钟校准（STM32L4/L4+ → MSP430FR59xx · R06-002） |
| [r06-msp430fr59-porting-003.md](./r06-msp430fr59-porting-003.md) | 移植/验证 | msp430fr59 | 看门狗与复位安全：看门狗复位后的状态恢复 | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——看门狗复位后的状态恢复（MSP430F5525 → MSP430FR59xx · R06-003） |
| [r06-msp430g2-pinout-001.md](./r06-msp430g2-pinout-001.md) | 引脚映射 | msp430g2 | 调度与实时性：栈水位与任务栈规划 | MSP430G2 LaunchPad 引脚映射速查表：栈水位与任务栈规划（MSP-EXP430G2ET（MSP430G2553） · R06-001） |
| [r06-msp430g2-pinout-002.md](./r06-msp430g2-pinout-002.md) | 引脚映射 | msp430g2 | RTOS 内核与并发：RTOS 任务看门狗集成 | MSP430G2 LaunchPad 引脚映射速查表：RTOS 任务看门狗集成（MSP430G2553（DIP-20） · R06-002） |
| [r06-msp430g2-pinout-003.md](./r06-msp430g2-pinout-003.md) | 引脚映射 | msp430g2 | 中断优先级与响应：按键中断与任务通知 | MSP430G2 LaunchPad 引脚映射速查表：按键中断与任务通知（MSP430G2452 · R06-003） |
| [r06-msp430g2-pinout-004.md](./r06-msp430g2-pinout-004.md) | 引脚映射 | msp430g2 | 时钟树与定时源：时钟故障与复位标志 | MSP430G2 LaunchPad 引脚映射速查表：时钟故障与复位标志（MSP430G2231 · R06-004） |
| [r06-msp430g2-pinout-005.md](./r06-msp430g2-pinout-005.md) | 引脚映射 | msp430g2 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | MSP430G2 LaunchPad 引脚映射速查表：独立看门狗 IWDG 超时计算（MSP430G2955 · R06-005） |
| [r06-msp430g2-pinout-006.md](./r06-msp430g2-pinout-006.md) | 引脚映射 | msp430g2 | 调度与实时性：优先级调度与就绪队列 | MSP430G2 LaunchPad 引脚映射速查表：优先级调度与就绪队列（MSP-EXP430G2ET（MSP430G2553） · R06-006） |
| [r06-msp430g2-pinout-007.md](./r06-msp430g2-pinout-007.md) | 引脚映射 | msp430g2 | RTOS 内核与并发：任务栈大小与高水位线 | MSP430G2 LaunchPad 引脚映射速查表：任务栈大小与高水位线（MSP430G2553（DIP-20） · R06-007） |
| [r06-msp430g2-pinout-008.md](./r06-msp430g2-pinout-008.md) | 引脚映射 | msp430g2 | 中断优先级与响应：中断嵌套与全局中断屏蔽 | MSP430G2 LaunchPad 引脚映射速查表：中断嵌套与全局中断屏蔽（MSP430G2452 · R06-008） |
| [r06-msp430g2-pinout-009.md](./r06-msp430g2-pinout-009.md) | 引脚映射 | msp430g2 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | MSP430G2 LaunchPad 引脚映射速查表：RTC 时钟源 LSE 与 LSI 校准（MSP430G2231 · R06-009） |
| [r06-msp430g2-pinout-010.md](./r06-msp430g2-pinout-010.md) | 引脚映射 | msp430g2 | 看门狗与复位安全：看门狗复位标志与原因 | MSP430G2 LaunchPad 引脚映射速查表：看门狗复位标志与原因（MSP430G2955 · R06-010） |
| [r06-msp430g2-pinout-011.md](./r06-msp430g2-pinout-011.md) | 引脚映射 | msp430g2 | 调度与实时性：CPU 负载与空闲任务统计 | MSP430G2 LaunchPad 引脚映射速查表：CPU 负载与空闲任务统计（MSP-EXP430G2ET（MSP430G2553） · R06-011） |
| [r06-msp430g2-periph-001.md](./r06-msp430g2-periph-001.md) | 外设/寄存器 | msp430g2 | 调度与实时性：单核负载与任务优先级规划 | MSP430G2 LaunchPad 外设/寄存器速查表：单核负载与任务优先级规划（MSP430G2553（DIP-20） · R06-001） |
| [r06-msp430g2-periph-002.md](./r06-msp430g2-periph-002.md) | 外设/寄存器 | msp430g2 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | MSP430G2 LaunchPad 外设/寄存器速查表：RTOS 堆方案 heap_1 至 heap_5（MSP430G2452 · R06-002） |
| [r06-msp430g2-periph-003.md](./r06-msp430g2-periph-003.md) | 外设/寄存器 | msp430g2 | 中断优先级与响应：中断控制器与向量表 | MSP430G2 LaunchPad 外设/寄存器速查表：中断控制器与向量表（MSP430G2231 · R06-003） |
| [r06-msp430g2-periph-004.md](./r06-msp430g2-periph-004.md) | 外设/寄存器 | msp430g2 | 时钟树与定时源：定时器节拍源与精度对照 | MSP430G2 LaunchPad 外设/寄存器速查表：定时器节拍源与精度对照（MSP430G2955 · R06-004） |
| [r06-msp430g2-periph-005.md](./r06-msp430g2-periph-005.md) | 外设/寄存器 | msp430g2 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | MSP430G2 LaunchPad 外设/寄存器速查表：MSP430 WDT_A 间隔模式（MSP-EXP430G2ET（MSP430G2553） · R06-005） |
| [r06-msp430g2-periph-006.md](./r06-msp430g2-periph-006.md) | 外设/寄存器 | msp430g2 | 调度与实时性：调度延迟与抖动测量方法 | MSP430G2 LaunchPad 外设/寄存器速查表：调度延迟与抖动测量方法（MSP430G2553（DIP-20） · R06-006） |
| [r06-msp430g2-periph-007.md](./r06-msp430g2-periph-007.md) | 外设/寄存器 | msp430g2 | RTOS 内核与并发：FreeRTOS 消息缓冲与 IPC 对照 | MSP430G2 LaunchPad 外设/寄存器速查表：FreeRTOS 消息缓冲与 IPC 对照（MSP430G2452 · R06-007） |
| [r06-msp430g2-periph-008.md](./r06-msp430g2-periph-008.md) | 外设/寄存器 | msp430g2 | 中断优先级与响应：异常/复位与故障现场定位 | MSP430G2 LaunchPad 外设/寄存器速查表：异常/复位与故障现场定位（MSP430G2231 · R06-008） |
| [r06-msp430g2-periph-009.md](./r06-msp430g2-periph-009.md) | 外设/寄存器 | msp430g2 | 时钟树与定时源：外部 32.768 kHz 晶振 | MSP430G2 LaunchPad 外设/寄存器速查表：外部 32.768 kHz 晶振（MSP430G2955 · R06-009） |
| [r06-msp430g2-periph-010.md](./r06-msp430g2-periph-010.md) | 外设/寄存器 | msp430g2 | 看门狗与复位安全：看门狗与 Bootloader 交接 | MSP430G2 LaunchPad 外设/寄存器速查表：看门狗与 Bootloader 交接（MSP-EXP430G2ET（MSP430G2553） · R06-010） |
| [r06-msp430g2-periph-011.md](./r06-msp430g2-periph-011.md) | 外设/寄存器 | msp430g2 | 调度与实时性：优先级天花板协议 | MSP430G2 LaunchPad 外设/寄存器速查表：优先级天花板协议（MSP430G2553（DIP-20） · R06-011） |
| [r06-msp430g2-wiring-001.md](./r06-msp430g2-wiring-001.md) | 模块接线 | msp430g2 | 看门狗与复位安全：看门狗复位后的状态恢复 | MSP430G2 LaunchPad 模块接线速查表：看门狗复位后的状态恢复（MSP430G2452 · R06-001） |
| [r06-msp430g2-wiring-002.md](./r06-msp430g2-wiring-002.md) | 模块接线 | msp430g2 | 调度与实时性：调度追踪与运行统计 | MSP430G2 LaunchPad 模块接线速查表：调度追踪与运行统计（MSP430G2231 · R06-002） |
| [r06-msp430g2-wiring-003.md](./r06-msp430g2-wiring-003.md) | 模块接线 | msp430g2 | RTOS 内核与并发：FreeRTOS 任务创建与优先级（按 RAM 裁剪） | MSP430G2 LaunchPad 模块接线速查表：FreeRTOS 任务创建与优先级（按 RAM 裁剪）（MSP430G2955 · R06-003） |
| [r06-msp430g2-wiring-004.md](./r06-msp430g2-wiring-004.md) | 模块接线 | msp430g2 | 中断优先级与响应：中断优先级与自然顺序 | MSP430G2 LaunchPad 模块接线速查表：中断优先级与自然顺序（MSP-EXP430G2ET（MSP430G2553） · R06-004） |
| [r06-msp430g2-wiring-005.md](./r06-msp430g2-wiring-005.md) | 模块接线 | msp430g2 | 时钟树与定时源：分频与定时器时钟换算 | MSP430G2 LaunchPad 模块接线速查表：分频与定时器时钟换算（MSP430G2553（DIP-20） · R06-005） |
| [r06-msp430g2-wiring-006.md](./r06-msp430g2-wiring-006.md) | 模块接线 | msp430g2 | 看门狗与复位安全：中断看门狗 IWDT | MSP430G2 LaunchPad 模块接线速查表：中断看门狗 IWDT（MSP430G2452 · R06-006） |
| [r06-msp430g2-wiring-007.md](./r06-msp430g2-wiring-007.md) | 模块接线 | msp430g2 | 调度与实时性：优先级反转与继承 | MSP430G2 LaunchPad 模块接线速查表：优先级反转与继承（MSP430G2231 · R06-007） |
| [r06-msp430g2-toolchain-001.md](./r06-msp430g2-toolchain-001.md) | 工具链命令 | msp430g2 | RTOS 内核与并发：RTOS 钩子与断言配置 | MSP430G2 LaunchPad 工具链命令速查表：RTOS 钩子与断言配置（MSP430G2231 · R06-001） |
| [r06-msp430g2-toolchain-002.md](./r06-msp430g2-toolchain-002.md) | 工具链命令 | msp430g2 | 中断优先级与响应：DMA 完成中断与半传输 | MSP430G2 LaunchPad 工具链命令速查表：DMA 完成中断与半传输（MSP430G2955 · R06-002） |
| [r06-msp430g2-toolchain-003.md](./r06-msp430g2-toolchain-003.md) | 工具链命令 | msp430g2 | 时钟树与定时源：定时器时钟与 PWM 频率 | MSP430G2 LaunchPad 工具链命令速查表：定时器时钟与 PWM 频率（MSP-EXP430G2ET（MSP430G2553） · R06-003） |
| [r06-msp430g2-toolchain-004.md](./r06-msp430g2-toolchain-004.md) | 工具链命令 | msp430g2 | 看门狗与复位安全：看门狗熔丝/选项配置 | MSP430G2 LaunchPad 工具链命令速查表：看门狗熔丝/选项配置（MSP430G2553（DIP-20） · R06-004） |
| [r06-msp430g2-toolchain-005.md](./r06-msp430g2-toolchain-005.md) | 工具链命令 | msp430g2 | 调度与实时性：抢占式调度与时间片 | MSP430G2 LaunchPad 工具链命令速查表：抢占式调度与时间片（MSP430G2452 · R06-005） |
| [r06-msp430g2-toolchain-006.md](./r06-msp430g2-toolchain-006.md) | 工具链命令 | msp430g2 | RTOS 内核与并发：静态创建任务与内存预算 | MSP430G2 LaunchPad 工具链命令速查表：静态创建任务与内存预算（MSP430G2231 · R06-006） |
| [r06-msp430g2-toolchain-007.md](./r06-msp430g2-toolchain-007.md) | 工具链命令 | msp430g2 | 中断优先级与响应：中断延迟测量与抖动 | MSP430G2 LaunchPad 工具链命令速查表：中断延迟测量与抖动（MSP430G2955 · R06-007） |
| [r06-msp430g2-toolchain-008.md](./r06-msp430g2-toolchain-008.md) | 工具链命令 | msp430g2 | 时钟树与定时源：定时器节拍与比较值 | MSP430G2 LaunchPad 工具链命令速查表：定时器节拍与比较值（MSP-EXP430G2ET（MSP430G2553） · R06-008） |
| [r06-msp430g2-error-001.md](./r06-msp430g2-error-001.md) | 错误码 | msp430g2 | 看门狗与复位安全：看门狗预警中断 | MSP430G2 LaunchPad 错误码速查表：看门狗预警中断（MSP430G2955 · R06-001） |
| [r06-msp430g2-error-002.md](./r06-msp430g2-error-002.md) | 错误码 | msp430g2 | 调度与实时性：任务周期与截止时间 | MSP430G2 LaunchPad 错误码速查表：任务周期与截止时间（MSP-EXP430G2ET（MSP430G2553） · R06-002） |
| [r06-msp430g2-error-003.md](./r06-msp430g2-error-003.md) | 错误码 | msp430g2 | RTOS 内核与并发：任务通知替代队列 | MSP430G2 LaunchPad 错误码速查表：任务通知替代队列（MSP430G2553（DIP-20） · R06-003） |
| [r06-msp430g2-error-004.md](./r06-msp430g2-error-004.md) | 错误码 | msp430g2 | 中断优先级与响应：中断标志清除与重复进入 | MSP430G2 LaunchPad 错误码速查表：中断标志清除与重复进入（MSP430G2452 · R06-004） |
| [r06-msp430g2-error-005.md](./r06-msp430g2-error-005.md) | 错误码 | msp430g2 | 时钟树与定时源：定时器预分频与计数周期 | MSP430G2 LaunchPad 错误码速查表：定时器预分频与计数周期（MSP430G2231 · R06-005） |
| [r06-msp430g2-error-006.md](./r06-msp430g2-error-006.md) | 错误码 | msp430g2 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | MSP430G2 LaunchPad 错误码速查表：看门狗在 Tickless 下的处理（MSP430G2955 · R06-006） |
| [r06-msp430g2-error-007.md](./r06-msp430g2-error-007.md) | 错误码 | msp430g2 | 调度与实时性：单核负载与任务优先级规划 | MSP430G2 LaunchPad 错误码速查表：单核负载与任务优先级规划（MSP-EXP430G2ET（MSP430G2553） · R06-007） |
| [r06-msp430g2-api-001.md](./r06-msp430g2-api-001.md) | API 对照 | msp430g2 | 调度与实时性：看门狗与调度健康监控 | MSP430G2 LaunchPad API 对照速查表：看门狗与调度健康监控（MSP-EXP430G2ET（MSP430G2553） · R06-001） |
| [r06-msp430g2-api-002.md](./r06-msp430g2-api-002.md) | API 对照 | msp430g2 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | MSP430G2 LaunchPad API 对照速查表：Tickless Idle 低功耗节拍（MSP430G2553（DIP-20） · R06-002） |
| [r06-msp430g2-api-003.md](./r06-msp430g2-api-003.md) | API 对照 | msp430g2 | 中断优先级与响应：中断优先级与事件分发 | MSP430G2 LaunchPad API 对照速查表：中断优先级与事件分发（MSP430G2452 · R06-003） |
| [r06-msp430g2-api-004.md](./r06-msp430g2-api-004.md) | API 对照 | msp430g2 | 时钟树与定时源：时钟门控与外设使能 | MSP430G2 LaunchPad API 对照速查表：时钟门控与外设使能（MSP430G2231 · R06-004） |
| [r06-msp430g2-api-005.md](./r06-msp430g2-api-005.md) | API 对照 | msp430g2 | 看门狗与复位安全：看门狗超时与睡眠唤醒 | MSP430G2 LaunchPad API 对照速查表：看门狗超时与睡眠唤醒（MSP430G2955 · R06-005） |
| [r06-msp430g2-api-006.md](./r06-msp430g2-api-006.md) | API 对照 | msp430g2 | 调度与实时性：优先级与节拍实验方法 | MSP430G2 LaunchPad API 对照速查表：优先级与节拍实验方法（MSP-EXP430G2ET（MSP430G2553） · R06-006） |
| [r06-msp430g2-porting-001.md](./r06-msp430g2-porting-001.md) | 移植/验证 | msp430g2 | 中断优先级与响应：中断向量命名与启动文件 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——中断向量命名与启动文件（MSP430FR59xx → MSP430G2 LaunchPad · R06-001） |
| [r06-msp430g2-porting-002.md](./r06-msp430g2-porting-002.md) | 移植/验证 | msp430g2 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——外部晶振与内部 RC 时钟切换（MSP430F6xx → MSP430G2 LaunchPad · R06-002） |
| [r06-msp430g2-porting-003.md](./r06-msp430g2-porting-003.md) | 移植/验证 | msp430g2 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——窗口看门狗 WWDG 窗口（MSP430F6xx → MSP430G2 LaunchPad · R06-003） |
| [r06-msp430g2-porting-004.md](./r06-msp430g2-porting-004.md) | 移植/验证 | msp430g2 | 调度与实时性：速率单调调度 RMS | MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——速率单调调度 RMS（STM32L4/L4+ → MSP430G2 LaunchPad · R06-004） |
| [r06-msp430g2-porting-005.md](./r06-msp430g2-porting-005.md) | 移植/验证 | msp430g2 | RTOS 内核与并发：队列长度与阻塞超时 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5525 迁到 MSP430G2 LaunchPad——队列长度与阻塞超时（MSP430F5525 → MSP430G2 LaunchPad · R06-005） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 250 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 6 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 54 |
| EEPROM/NVS 配置存储（`eeprom`） | 46 |
| OTA/DFU/IAP 固件升级（`ota`） | 51 |
| 分区表与启动布局（`partition`） | 50 |
| 文件系统与掉电一致性（`filesystem`） | 49 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| msp430g2 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430f5529 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 5、API 对照 6、移植/验证 5 |
| msp430f5525 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 5、错误码 5、API 对照 5、移植/验证 4 |
| msp430f6xx | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430fr59 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 3、错误码 3、API 对照 3、移植/验证 3 |
| msp430-tools | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 3、API 对照 4、移植/验证 3 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-msp430-tools-pinout-001.md](./r07-msp430-tools-pinout-001.md) | 引脚映射 | msp430-tools | Flash 读写与擦除：SPI NOR 读 JEDEC ID | MSP430 工具与低功耗 引脚映射速查表：SPI NOR 读 JEDEC ID（MSP430 GCC 14.2 + mspdebug · R07-001） |
| [r07-msp430-tools-pinout-002.md](./r07-msp430-tools-pinout-002.md) | 引脚映射 | msp430-tools | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | MSP430 工具与低功耗 引脚映射速查表：AT24C 外置 EEPROM 页写（TI CCS 20.x + MSP430Ware · R07-002） |
| [r07-msp430-tools-pinout-003.md](./r07-msp430-tools-pinout-003.md) | 引脚映射 | msp430-tools | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | MSP430 工具与低功耗 引脚映射速查表：A/B 双分区 OTA（MSP-FET / eZ-FET · R07-003） |
| [r07-msp430-tools-pinout-004.md](./r07-msp430-tools-pinout-004.md) | 引脚映射 | msp430-tools | 分区表与启动布局：非易失存储起始与向量表 | MSP430 工具与低功耗 引脚映射速查表：非易失存储起始与向量表（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-004） |
| [r07-msp430-tools-pinout-005.md](./r07-msp430-tools-pinout-005.md) | 引脚映射 | msp430-tools | 文件系统与掉电一致性：LittleFS 挂载与恢复 | MSP430 工具与低功耗 引脚映射速查表：LittleFS 挂载与恢复（EnergyTrace 功耗测量 · R07-005） |
| [r07-msp430-tools-pinout-006.md](./r07-msp430-tools-pinout-006.md) | 引脚映射 | msp430-tools | Flash 读写与擦除：QSPI 四线模式与模式位 | MSP430 工具与低功耗 引脚映射速查表：QSPI 四线模式与模式位（MSP430 GCC 14.2 + mspdebug · R07-006） |
| [r07-msp430-tools-periph-001.md](./r07-msp430-tools-periph-001.md) | 外设/寄存器 | msp430-tools | OTA/DFU/IAP 固件升级：USB DFU 升级 | MSP430 工具与低功耗 外设/寄存器速查表：USB DFU 升级（TI CCS 20.x + MSP430Ware · R07-001） |
| [r07-msp430-tools-periph-002.md](./r07-msp430-tools-periph-002.md) | 外设/寄存器 | msp430-tools | 分区表与启动布局：复位向量与 BSL 入口 | MSP430 工具与低功耗 外设/寄存器速查表：复位向量与 BSL 入口（MSP-FET / eZ-FET · R07-002） |
| [r07-msp430-tools-periph-003.md](./r07-msp430-tools-periph-003.md) | 外设/寄存器 | msp430-tools | 文件系统与掉电一致性：无片内文件系统与外置存储 | MSP430 工具与低功耗 外设/寄存器速查表：无片内文件系统与外置存储（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-003） |
| [r07-msp430-tools-periph-004.md](./r07-msp430-tools-periph-004.md) | 外设/寄存器 | msp430-tools | Flash 读写与擦除：写保护与状态寄存器 | MSP430 工具与低功耗 外设/寄存器速查表：写保护与状态寄存器（EnergyTrace 功耗测量 · R07-004） |
| [r07-msp430-tools-periph-005.md](./r07-msp430-tools-periph-005.md) | 外设/寄存器 | msp430-tools | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | MSP430 工具与低功耗 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430 GCC 14.2 + mspdebug · R07-005） |
| [r07-msp430-tools-periph-006.md](./r07-msp430-tools-periph-006.md) | 外设/寄存器 | msp430-tools | OTA/DFU/IAP 固件升级：UART IAP 升级 | MSP430 工具与低功耗 外设/寄存器速查表：UART IAP 升级（TI CCS 20.x + MSP430Ware · R07-006） |
| [r07-msp430-tools-wiring-001.md](./r07-msp430-tools-wiring-001.md) | 模块接线 | msp430-tools | 文件系统与掉电一致性：临时文件写后替换 | MSP430 工具与低功耗 模块接线速查表：临时文件写后替换（MSP-FET / eZ-FET · R07-001） |
| [r07-msp430-tools-wiring-002.md](./r07-msp430-tools-wiring-002.md) | 模块接线 | msp430-tools | Flash 读写与擦除：双 Bank 交换与回滚 | MSP430 工具与低功耗 模块接线速查表：双 Bank 交换与回滚（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-002） |
| [r07-msp430-tools-wiring-003.md](./r07-msp430-tools-wiring-003.md) | 模块接线 | msp430-tools | EEPROM/NVS 配置存储：配置区双备份与轮换 | MSP430 工具与低功耗 模块接线速查表：配置区双备份与轮换（EnergyTrace 功耗测量 · R07-003） |
| [r07-msp430-tools-toolchain-001.md](./r07-msp430-tools-toolchain-001.md) | 工具链命令 | msp430-tools | EEPROM/NVS 配置存储：非易失配置写入策略 | MSP430 工具与低功耗 工具链命令速查表：非易失配置写入策略（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-001） |
| [r07-msp430-tools-toolchain-002.md](./r07-msp430-tools-toolchain-002.md) | 工具链命令 | msp430-tools | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | MSP430 工具与低功耗 工具链命令速查表：Bootloader 自身升级（EnergyTrace 功耗测量 · R07-002） |
| [r07-msp430-tools-toolchain-003.md](./r07-msp430-tools-toolchain-003.md) | 工具链命令 | msp430-tools | 分区表与启动布局：参数页双备份 | MSP430 工具与低功耗 工具链命令速查表：参数页双备份（MSP430 GCC 14.2 + mspdebug · R07-003） |
| [r07-msp430-tools-toolchain-004.md](./r07-msp430-tools-toolchain-004.md) | 工具链命令 | msp430-tools | 文件系统与掉电一致性：外置存储初始化排查 | MSP430 工具与低功耗 工具链命令速查表：外置存储初始化排查（TI CCS 20.x + MSP430Ware · R07-004） |
| [r07-msp430-tools-toolchain-005.md](./r07-msp430-tools-toolchain-005.md) | 工具链命令 | msp430-tools | Flash 读写与擦除：SPI 时序与上拉 | MSP430 工具与低功耗 工具链命令速查表：SPI 时序与上拉（MSP-FET / eZ-FET · R07-005） |
| [r07-msp430-tools-error-001.md](./r07-msp430-tools-error-001.md) | 错误码 | msp430-tools | 分区表与启动布局：分区标签命名 | MSP430 工具与低功耗 错误码速查表：分区标签命名（EnergyTrace 功耗测量 · R07-001） |
| [r07-msp430-tools-error-002.md](./r07-msp430-tools-error-002.md) | 错误码 | msp430-tools | 文件系统与掉电一致性：磨损均衡与块分配 | MSP430 工具与低功耗 错误码速查表：磨损均衡与块分配（MSP430 GCC 14.2 + mspdebug · R07-002） |
| [r07-msp430-tools-error-003.md](./r07-msp430-tools-error-003.md) | 错误码 | msp430-tools | Flash 读写与擦除：容量识别与 0x9F 命令 | MSP430 工具与低功耗 错误码速查表：容量识别与 0x9F 命令（TI CCS 20.x + MSP430Ware · R07-003） |
| [r07-msp430-tools-api-001.md](./r07-msp430-tools-api-001.md) | API 对照 | msp430-tools | Flash 读写与擦除：Flash 寿命与数据保持 | MSP430 工具与低功耗 API 对照速查表：Flash 寿命与数据保持（MSP430 GCC 14.2 + mspdebug · R07-001） |
| [r07-msp430-tools-api-002.md](./r07-msp430-tools-api-002.md) | API 对照 | msp430-tools | EEPROM/NVS 配置存储：配置区对齐与填充 | MSP430 工具与低功耗 API 对照速查表：配置区对齐与填充（TI CCS 20.x + MSP430Ware · R07-002） |
| [r07-msp430-tools-api-003.md](./r07-msp430-tools-api-003.md) | API 对照 | msp430-tools | OTA/DFU/IAP 固件升级：升级日志与上报 | MSP430 工具与低功耗 API 对照速查表：升级日志与上报（MSP-FET / eZ-FET · R07-003） |
| [r07-msp430-tools-api-004.md](./r07-msp430-tools-api-004.md) | API 对照 | msp430-tools | 分区表与启动布局：FATFS 分区对齐 | MSP430 工具与低功耗 API 对照速查表：FATFS 分区对齐（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-004） |
| [r07-msp430-tools-porting-001.md](./r07-msp430-tools-porting-001.md) | 移植/验证 | msp430-tools | OTA/DFU/IAP 固件升级：密文固件与解密 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5529 迁到 MSP430 工具与低功耗——密文固件与解密（MSP430F5529 → MSP430 工具与低功耗 · R07-001） |
| [r07-msp430-tools-porting-002.md](./r07-msp430-tools-porting-002.md) | 移植/验证 | msp430-tools | 分区表与启动布局：链接脚本与段布局 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——链接脚本与段布局（MSP430F6xx → MSP430 工具与低功耗 · R07-002） |
| [r07-msp430-tools-porting-003.md](./r07-msp430-tools-porting-003.md) | 移植/验证 | msp430-tools | 文件系统与掉电一致性：分区格式化 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——分区格式化（MSP430F5525 → MSP430 工具与低功耗 · R07-003） |
| [r07-msp430f5525-pinout-001.md](./r07-msp430f5525-pinout-001.md) | 引脚映射 | msp430f5525 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | MSP430F5525 引脚映射速查表：SPI NOR 读 JEDEC ID（MSP430F5525（LQFP-64） · R07-001） |
| [r07-msp430f5525-pinout-002.md](./r07-msp430f5525-pinout-002.md) | 引脚映射 | msp430f5525 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | MSP430F5525 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430F552x 系列 · R07-002） |
| [r07-msp430f5525-pinout-003.md](./r07-msp430f5525-pinout-003.md) | 引脚映射 | msp430f5525 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | MSP430F5525 引脚映射速查表：A/B 双分区 OTA（MSP430F5524 · R07-003） |
| [r07-msp430f5525-pinout-004.md](./r07-msp430f5525-pinout-004.md) | 引脚映射 | msp430f5525 | 分区表与启动布局：非易失存储起始与向量表 | MSP430F5525 引脚映射速查表：非易失存储起始与向量表（MSP430F5528 · R07-004） |
| [r07-msp430f5525-pinout-005.md](./r07-msp430f5525-pinout-005.md) | 引脚映射 | msp430f5525 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | MSP430F5525 引脚映射速查表：LittleFS 挂载与恢复（MSP430F5525 最小系统板 · R07-005） |
| [r07-msp430f5525-pinout-006.md](./r07-msp430f5525-pinout-006.md) | 引脚映射 | msp430f5525 | Flash 读写与擦除：QSPI 四线模式与模式位 | MSP430F5525 引脚映射速查表：QSPI 四线模式与模式位（MSP430F5525（LQFP-64） · R07-006） |
| [r07-msp430f5525-pinout-007.md](./r07-msp430f5525-pinout-007.md) | 引脚映射 | msp430f5525 | EEPROM/NVS 配置存储：ACK 轮询与超时 | MSP430F5525 引脚映射速查表：ACK 轮询与超时（MSP430F552x 系列 · R07-007） |
| [r07-msp430f5525-pinout-008.md](./r07-msp430f5525-pinout-008.md) | 引脚映射 | msp430f5525 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | MSP430F5525 引脚映射速查表：OTA 回滚与确认标志（MSP430F5524 · R07-008） |
| [r07-msp430f5525-periph-001.md](./r07-msp430f5525-periph-001.md) | 外设/寄存器 | msp430f5525 | OTA/DFU/IAP 固件升级：USB DFU 升级 | MSP430F5525 外设/寄存器速查表：USB DFU 升级（MSP430F552x 系列 · R07-001） |
| [r07-msp430f5525-periph-002.md](./r07-msp430f5525-periph-002.md) | 外设/寄存器 | msp430f5525 | 分区表与启动布局：复位向量与 BSL 入口 | MSP430F5525 外设/寄存器速查表：复位向量与 BSL 入口（MSP430F5524 · R07-002） |
| [r07-msp430f5525-periph-003.md](./r07-msp430f5525-periph-003.md) | 外设/寄存器 | msp430f5525 | 文件系统与掉电一致性：无片内文件系统与外置存储 | MSP430F5525 外设/寄存器速查表：无片内文件系统与外置存储（MSP430F5528 · R07-003） |
| [r07-msp430f5525-periph-004.md](./r07-msp430f5525-periph-004.md) | 外设/寄存器 | msp430f5525 | Flash 读写与擦除：写保护与状态寄存器 | MSP430F5525 外设/寄存器速查表：写保护与状态寄存器（MSP430F5525 最小系统板 · R07-004） |
| [r07-msp430f5525-periph-005.md](./r07-msp430f5525-periph-005.md) | 外设/寄存器 | msp430f5525 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | MSP430F5525 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430F5525（LQFP-64） · R07-005） |
| [r07-msp430f5525-periph-006.md](./r07-msp430f5525-periph-006.md) | 外设/寄存器 | msp430f5525 | OTA/DFU/IAP 固件升级：UART IAP 升级 | MSP430F5525 外设/寄存器速查表：UART IAP 升级（MSP430F552x 系列 · R07-006） |
| [r07-msp430f5525-periph-007.md](./r07-msp430f5525-periph-007.md) | 外设/寄存器 | msp430f5525 | 分区表与启动布局：A/B 应用分区 | MSP430F5525 外设/寄存器速查表：A/B 应用分区（MSP430F5524 · R07-007） |
| [r07-msp430f5525-periph-008.md](./r07-msp430f5525-periph-008.md) | 外设/寄存器 | msp430f5525 | 文件系统与掉电一致性：外置 Flash 坏块管理 | MSP430F5525 外设/寄存器速查表：外置 Flash 坏块管理（MSP430F5528 · R07-008） |
| [r07-msp430f5525-wiring-001.md](./r07-msp430f5525-wiring-001.md) | 模块接线 | msp430f5525 | 文件系统与掉电一致性：临时文件写后替换 | MSP430F5525 模块接线速查表：临时文件写后替换（MSP430F5524 · R07-001） |
| [r07-msp430f5525-wiring-002.md](./r07-msp430f5525-wiring-002.md) | 模块接线 | msp430f5525 | Flash 读写与擦除：双 Bank 交换与回滚 | MSP430F5525 模块接线速查表：双 Bank 交换与回滚（MSP430F5528 · R07-002） |
| [r07-msp430f5525-wiring-003.md](./r07-msp430f5525-wiring-003.md) | 模块接线 | msp430f5525 | EEPROM/NVS 配置存储：配置区双备份与轮换 | MSP430F5525 模块接线速查表：配置区双备份与轮换（MSP430F5525 最小系统板 · R07-003） |
| [r07-msp430f5525-wiring-004.md](./r07-msp430f5525-wiring-004.md) | 模块接线 | msp430f5525 | OTA/DFU/IAP 固件升级：BSL 串口/USB 升级 | MSP430F5525 模块接线速查表：BSL 串口/USB 升级（MSP430F5525（LQFP-64） · R07-004） |
| [r07-msp430f5525-wiring-005.md](./r07-msp430f5525-wiring-005.md) | 模块接线 | msp430f5525 | 分区表与启动布局：链接脚本与 Flash 偏移 | MSP430F5525 模块接线速查表：链接脚本与 Flash 偏移（MSP430F552x 系列 · R07-005） |
| [r07-msp430f5525-toolchain-001.md](./r07-msp430f5525-toolchain-001.md) | 工具链命令 | msp430f5525 | EEPROM/NVS 配置存储：非易失配置写入策略 | MSP430F5525 工具链命令速查表：非易失配置写入策略（MSP430F5528 · R07-001） |
| [r07-msp430f5525-toolchain-002.md](./r07-msp430f5525-toolchain-002.md) | 工具链命令 | msp430f5525 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | MSP430F5525 工具链命令速查表：Bootloader 自身升级（MSP430F5525 最小系统板 · R07-002） |
| [r07-msp430f5525-toolchain-003.md](./r07-msp430f5525-toolchain-003.md) | 工具链命令 | msp430f5525 | 分区表与启动布局：参数页双备份 | MSP430F5525 工具链命令速查表：参数页双备份（MSP430F5525（LQFP-64） · R07-003） |
| [r07-msp430f5525-toolchain-004.md](./r07-msp430f5525-toolchain-004.md) | 工具链命令 | msp430f5525 | 文件系统与掉电一致性：外置存储初始化排查 | MSP430F5525 工具链命令速查表：外置存储初始化排查（MSP430F552x 系列 · R07-004） |
| [r07-msp430f5525-toolchain-005.md](./r07-msp430f5525-toolchain-005.md) | 工具链命令 | msp430f5525 | Flash 读写与擦除：SPI 时序与上拉 | MSP430F5525 工具链命令速查表：SPI 时序与上拉（MSP430F5524 · R07-005） |
| [r07-msp430f5525-error-001.md](./r07-msp430f5525-error-001.md) | 错误码 | msp430f5525 | 分区表与启动布局：分区标签命名 | MSP430F5525 错误码速查表：分区标签命名（MSP430F5525 最小系统板 · R07-001） |
| [r07-msp430f5525-error-002.md](./r07-msp430f5525-error-002.md) | 错误码 | msp430f5525 | 文件系统与掉电一致性：磨损均衡与块分配 | MSP430F5525 错误码速查表：磨损均衡与块分配（MSP430F5525（LQFP-64） · R07-002） |
| [r07-msp430f5525-error-003.md](./r07-msp430f5525-error-003.md) | 错误码 | msp430f5525 | Flash 读写与擦除：容量识别与 0x9F 命令 | MSP430F5525 错误码速查表：容量识别与 0x9F 命令（MSP430F552x 系列 · R07-003） |
| [r07-msp430f5525-error-004.md](./r07-msp430f5525-error-004.md) | 错误码 | msp430f5525 | EEPROM/NVS 配置存储：配置版本迁移 | MSP430F5525 错误码速查表：配置版本迁移（MSP430F5524 · R07-004） |
| [r07-msp430f5525-error-005.md](./r07-msp430f5525-error-005.md) | 错误码 | msp430f5525 | OTA/DFU/IAP 固件升级：升级前后配置保留 | MSP430F5525 错误码速查表：升级前后配置保留（MSP430F5528 · R07-005） |
| [r07-msp430f5525-api-001.md](./r07-msp430f5525-api-001.md) | API 对照 | msp430f5525 | Flash 读写与擦除：Flash 寿命与数据保持 | MSP430F5525 API 对照速查表：Flash 寿命与数据保持（MSP430F5525（LQFP-64） · R07-001） |
| [r07-msp430f5525-api-002.md](./r07-msp430f5525-api-002.md) | API 对照 | msp430f5525 | EEPROM/NVS 配置存储：配置区对齐与填充 | MSP430F5525 API 对照速查表：配置区对齐与填充（MSP430F552x 系列 · R07-002） |
| [r07-msp430f5525-api-003.md](./r07-msp430f5525-api-003.md) | API 对照 | msp430f5525 | OTA/DFU/IAP 固件升级：升级日志与上报 | MSP430F5525 API 对照速查表：升级日志与上报（MSP430F5524 · R07-003） |
| [r07-msp430f5525-api-004.md](./r07-msp430f5525-api-004.md) | API 对照 | msp430f5525 | 分区表与启动布局：FATFS 分区对齐 | MSP430F5525 API 对照速查表：FATFS 分区对齐（MSP430F5528 · R07-004） |
| [r07-msp430f5525-api-005.md](./r07-msp430f5525-api-005.md) | API 对照 | msp430f5525 | 文件系统与掉电一致性：文件系统日志模式 | MSP430F5525 API 对照速查表：文件系统日志模式（MSP430F5525 最小系统板 · R07-005） |
| [r07-msp430f5525-porting-001.md](./r07-msp430f5525-porting-001.md) | 移植/验证 | msp430f5525 | OTA/DFU/IAP 固件升级：密文固件与解密 | MSP430F5525 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5525——密文固件与解密（STM32L4/L4+ → MSP430F5525 · R07-001） |
| [r07-msp430f5525-porting-002.md](./r07-msp430f5525-porting-002.md) | 移植/验证 | msp430f5525 | 分区表与启动布局：链接脚本与段布局 | MSP430F5525 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5525——链接脚本与段布局（MSP430F6xx → MSP430F5525 · R07-002） |
| [r07-msp430f5525-porting-003.md](./r07-msp430f5525-porting-003.md) | 移植/验证 | msp430f5525 | 文件系统与掉电一致性：分区格式化 | MSP430F5525 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5525——分区格式化（MSP430F6xx → MSP430F5525 · R07-003） |
| [r07-msp430f5525-porting-004.md](./r07-msp430f5525-porting-004.md) | 移植/验证 | msp430f5525 | Flash 读写与擦除：量产烧录与校验 | MSP430F5525 移植/验证速查表：从 MSP430F5529 迁到 MSP430F5525——量产烧录与校验（MSP430F5529 → MSP430F5525 · R07-004） |
| [r07-msp430f5529-pinout-001.md](./r07-msp430f5529-pinout-001.md) | 引脚映射 | msp430f5529 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | MSP430F5529 引脚映射速查表：SPI NOR 读 JEDEC ID（MSP-EXP430F5529LP LaunchPad · R07-001） |
| [r07-msp430f5529-pinout-002.md](./r07-msp430f5529-pinout-002.md) | 引脚映射 | msp430f5529 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | MSP430F5529 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430F5529（80-pin LQFP） · R07-002） |
| [r07-msp430f5529-pinout-003.md](./r07-msp430f5529-pinout-003.md) | 引脚映射 | msp430f5529 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | MSP430F5529 引脚映射速查表：A/B 双分区 OTA（MSP430F5528 · R07-003） |
| [r07-msp430f5529-pinout-004.md](./r07-msp430f5529-pinout-004.md) | 引脚映射 | msp430f5529 | 分区表与启动布局：非易失存储起始与向量表 | MSP430F5529 引脚映射速查表：非易失存储起始与向量表（MSP430F5529 LaunchPad 侧排针 · R07-004） |
| [r07-msp430f5529-pinout-005.md](./r07-msp430f5529-pinout-005.md) | 引脚映射 | msp430f5529 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | MSP430F5529 引脚映射速查表：LittleFS 挂载与恢复（MSP430F5529 USB 板 · R07-005） |
| [r07-msp430f5529-pinout-006.md](./r07-msp430f5529-pinout-006.md) | 引脚映射 | msp430f5529 | Flash 读写与擦除：QSPI 四线模式与模式位 | MSP430F5529 引脚映射速查表：QSPI 四线模式与模式位（MSP-EXP430F5529LP LaunchPad · R07-006） |
| [r07-msp430f5529-pinout-007.md](./r07-msp430f5529-pinout-007.md) | 引脚映射 | msp430f5529 | EEPROM/NVS 配置存储：ACK 轮询与超时 | MSP430F5529 引脚映射速查表：ACK 轮询与超时（MSP430F5529（80-pin LQFP） · R07-007） |
| [r07-msp430f5529-pinout-008.md](./r07-msp430f5529-pinout-008.md) | 引脚映射 | msp430f5529 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | MSP430F5529 引脚映射速查表：OTA 回滚与确认标志（MSP430F5528 · R07-008） |
| [r07-msp430f5529-pinout-009.md](./r07-msp430f5529-pinout-009.md) | 引脚映射 | msp430f5529 | 分区表与启动布局：Info/参数区布局 | MSP430F5529 引脚映射速查表：Info/参数区布局（MSP430F5529 LaunchPad 侧排针 · R07-009） |
| [r07-msp430f5529-periph-001.md](./r07-msp430f5529-periph-001.md) | 外设/寄存器 | msp430f5529 | OTA/DFU/IAP 固件升级：USB DFU 升级 | MSP430F5529 外设/寄存器速查表：USB DFU 升级（MSP430F5529（80-pin LQFP） · R07-001） |
| [r07-msp430f5529-periph-002.md](./r07-msp430f5529-periph-002.md) | 外设/寄存器 | msp430f5529 | 分区表与启动布局：复位向量与 BSL 入口 | MSP430F5529 外设/寄存器速查表：复位向量与 BSL 入口（MSP430F5528 · R07-002） |
| [r07-msp430f5529-periph-003.md](./r07-msp430f5529-periph-003.md) | 外设/寄存器 | msp430f5529 | 文件系统与掉电一致性：无片内文件系统与外置存储 | MSP430F5529 外设/寄存器速查表：无片内文件系统与外置存储（MSP430F5529 LaunchPad 侧排针 · R07-003） |
| [r07-msp430f5529-periph-004.md](./r07-msp430f5529-periph-004.md) | 外设/寄存器 | msp430f5529 | Flash 读写与擦除：写保护与状态寄存器 | MSP430F5529 外设/寄存器速查表：写保护与状态寄存器（MSP430F5529 USB 板 · R07-004） |
| [r07-msp430f5529-periph-005.md](./r07-msp430f5529-periph-005.md) | 外设/寄存器 | msp430f5529 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | MSP430F5529 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP-EXP430F5529LP LaunchPad · R07-005） |
| [r07-msp430f5529-periph-006.md](./r07-msp430f5529-periph-006.md) | 外设/寄存器 | msp430f5529 | OTA/DFU/IAP 固件升级：UART IAP 升级 | MSP430F5529 外设/寄存器速查表：UART IAP 升级（MSP430F5529（80-pin LQFP） · R07-006） |
| [r07-msp430f5529-periph-007.md](./r07-msp430f5529-periph-007.md) | 外设/寄存器 | msp430f5529 | 分区表与启动布局：A/B 应用分区 | MSP430F5529 外设/寄存器速查表：A/B 应用分区（MSP430F5528 · R07-007） |
| [r07-msp430f5529-periph-008.md](./r07-msp430f5529-periph-008.md) | 外设/寄存器 | msp430f5529 | 文件系统与掉电一致性：外置 Flash 坏块管理 | MSP430F5529 外设/寄存器速查表：外置 Flash 坏块管理（MSP430F5529 LaunchPad 侧排针 · R07-008） |
| [r07-msp430f5529-periph-009.md](./r07-msp430f5529-periph-009.md) | 外设/寄存器 | msp430f5529 | Flash 读写与擦除：XIP 与内存映射 | MSP430F5529 外设/寄存器速查表：XIP 与内存映射（MSP430F5529 USB 板 · R07-009） |
| [r07-msp430f5529-wiring-001.md](./r07-msp430f5529-wiring-001.md) | 模块接线 | msp430f5529 | 文件系统与掉电一致性：临时文件写后替换 | MSP430F5529 模块接线速查表：临时文件写后替换（MSP430F5528 · R07-001） |
| [r07-msp430f5529-wiring-002.md](./r07-msp430f5529-wiring-002.md) | 模块接线 | msp430f5529 | Flash 读写与擦除：双 Bank 交换与回滚 | MSP430F5529 模块接线速查表：双 Bank 交换与回滚（MSP430F5529 LaunchPad 侧排针 · R07-002） |
| [r07-msp430f5529-wiring-003.md](./r07-msp430f5529-wiring-003.md) | 模块接线 | msp430f5529 | EEPROM/NVS 配置存储：配置区双备份与轮换 | MSP430F5529 模块接线速查表：配置区双备份与轮换（MSP430F5529 USB 板 · R07-003） |
| [r07-msp430f5529-wiring-004.md](./r07-msp430f5529-wiring-004.md) | 模块接线 | msp430f5529 | OTA/DFU/IAP 固件升级：BSL 串口/USB 升级 | MSP430F5529 模块接线速查表：BSL 串口/USB 升级（MSP-EXP430F5529LP LaunchPad · R07-004） |
| [r07-msp430f5529-wiring-005.md](./r07-msp430f5529-wiring-005.md) | 模块接线 | msp430f5529 | 分区表与启动布局：链接脚本与 Flash 偏移 | MSP430F5529 模块接线速查表：链接脚本与 Flash 偏移（MSP430F5529（80-pin LQFP） · R07-005） |
| [r07-msp430f5529-toolchain-001.md](./r07-msp430f5529-toolchain-001.md) | 工具链命令 | msp430f5529 | EEPROM/NVS 配置存储：非易失配置写入策略 | MSP430F5529 工具链命令速查表：非易失配置写入策略（MSP430F5529 LaunchPad 侧排针 · R07-001） |
| [r07-msp430f5529-toolchain-002.md](./r07-msp430f5529-toolchain-002.md) | 工具链命令 | msp430f5529 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | MSP430F5529 工具链命令速查表：Bootloader 自身升级（MSP430F5529 USB 板 · R07-002） |
| [r07-msp430f5529-toolchain-003.md](./r07-msp430f5529-toolchain-003.md) | 工具链命令 | msp430f5529 | 分区表与启动布局：参数页双备份 | MSP430F5529 工具链命令速查表：参数页双备份（MSP-EXP430F5529LP LaunchPad · R07-003） |
| [r07-msp430f5529-toolchain-004.md](./r07-msp430f5529-toolchain-004.md) | 工具链命令 | msp430f5529 | 文件系统与掉电一致性：外置存储初始化排查 | MSP430F5529 工具链命令速查表：外置存储初始化排查（MSP430F5529（80-pin LQFP） · R07-004） |
| [r07-msp430f5529-toolchain-005.md](./r07-msp430f5529-toolchain-005.md) | 工具链命令 | msp430f5529 | Flash 读写与擦除：SPI 时序与上拉 | MSP430F5529 工具链命令速查表：SPI 时序与上拉（MSP430F5528 · R07-005） |
| [r07-msp430f5529-toolchain-006.md](./r07-msp430f5529-toolchain-006.md) | 工具链命令 | msp430f5529 | EEPROM/NVS 配置存储：掉电配置原子写 | MSP430F5529 工具链命令速查表：掉电配置原子写（MSP430F5529 LaunchPad 侧排针 · R07-006） |
| [r07-msp430f5529-error-001.md](./r07-msp430f5529-error-001.md) | 错误码 | msp430f5529 | 分区表与启动布局：分区标签命名 | MSP430F5529 错误码速查表：分区标签命名（MSP430F5529 USB 板 · R07-001） |
| [r07-msp430f5529-error-002.md](./r07-msp430f5529-error-002.md) | 错误码 | msp430f5529 | 文件系统与掉电一致性：磨损均衡与块分配 | MSP430F5529 错误码速查表：磨损均衡与块分配（MSP-EXP430F5529LP LaunchPad · R07-002） |
| [r07-msp430f5529-error-003.md](./r07-msp430f5529-error-003.md) | 错误码 | msp430f5529 | Flash 读写与擦除：容量识别与 0x9F 命令 | MSP430F5529 错误码速查表：容量识别与 0x9F 命令（MSP430F5529（80-pin LQFP） · R07-003） |
| [r07-msp430f5529-error-004.md](./r07-msp430f5529-error-004.md) | 错误码 | msp430f5529 | EEPROM/NVS 配置存储：配置版本迁移 | MSP430F5529 错误码速查表：配置版本迁移（MSP430F5528 · R07-004） |
| [r07-msp430f5529-error-005.md](./r07-msp430f5529-error-005.md) | 错误码 | msp430f5529 | OTA/DFU/IAP 固件升级：升级前后配置保留 | MSP430F5529 错误码速查表：升级前后配置保留（MSP430F5529 LaunchPad 侧排针 · R07-005） |
| [r07-msp430f5529-api-001.md](./r07-msp430f5529-api-001.md) | API 对照 | msp430f5529 | Flash 读写与擦除：Flash 寿命与数据保持 | MSP430F5529 API 对照速查表：Flash 寿命与数据保持（MSP-EXP430F5529LP LaunchPad · R07-001） |
| [r07-msp430f5529-api-002.md](./r07-msp430f5529-api-002.md) | API 对照 | msp430f5529 | EEPROM/NVS 配置存储：配置区对齐与填充 | MSP430F5529 API 对照速查表：配置区对齐与填充（MSP430F5529（80-pin LQFP） · R07-002） |
| [r07-msp430f5529-api-003.md](./r07-msp430f5529-api-003.md) | API 对照 | msp430f5529 | OTA/DFU/IAP 固件升级：升级日志与上报 | MSP430F5529 API 对照速查表：升级日志与上报（MSP430F5528 · R07-003） |
| [r07-msp430f5529-api-004.md](./r07-msp430f5529-api-004.md) | API 对照 | msp430f5529 | 分区表与启动布局：FATFS 分区对齐 | MSP430F5529 API 对照速查表：FATFS 分区对齐（MSP430F5529 LaunchPad 侧排针 · R07-004） |
| [r07-msp430f5529-api-005.md](./r07-msp430f5529-api-005.md) | API 对照 | msp430f5529 | 文件系统与掉电一致性：文件系统日志模式 | MSP430F5529 API 对照速查表：文件系统日志模式（MSP430F5529 USB 板 · R07-005） |
| [r07-msp430f5529-api-006.md](./r07-msp430f5529-api-006.md) | API 对照 | msp430f5529 | Flash 读写与擦除：外部 Flash 供电与去耦 | MSP430F5529 API 对照速查表：外部 Flash 供电与去耦（MSP-EXP430F5529LP LaunchPad · R07-006） |
| [r07-msp430f5529-porting-001.md](./r07-msp430f5529-porting-001.md) | 移植/验证 | msp430f5529 | OTA/DFU/IAP 固件升级：密文固件与解密 | MSP430F5529 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5529——密文固件与解密（STM32L4/L4+ → MSP430F5529 · R07-001） |
| [r07-msp430f5529-porting-002.md](./r07-msp430f5529-porting-002.md) | 移植/验证 | msp430f5529 | 分区表与启动布局：链接脚本与段布局 | MSP430F5529 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F5529——链接脚本与段布局（MSP430FR59xx → MSP430F5529 · R07-002） |
| [r07-msp430f5529-porting-003.md](./r07-msp430f5529-porting-003.md) | 移植/验证 | msp430f5529 | 文件系统与掉电一致性：分区格式化 | MSP430F5529 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F5529——分区格式化（MSP430 工具与低功耗 → MSP430F5529 · R07-003） |
| [r07-msp430f5529-porting-004.md](./r07-msp430f5529-porting-004.md) | 移植/验证 | msp430f5529 | Flash 读写与擦除：量产烧录与校验 | MSP430F5529 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F5529——量产烧录与校验（MSP430 工具与低功耗 → MSP430F5529 · R07-004） |
| [r07-msp430f5529-porting-005.md](./r07-msp430f5529-porting-005.md) | 移植/验证 | msp430f5529 | EEPROM/NVS 配置存储：配置回滚与默认值 | MSP430F5529 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F5529——配置回滚与默认值（STM32L4/L4+ → MSP430F5529 · R07-005） |
| [r07-msp430f6xx-pinout-001.md](./r07-msp430f6xx-pinout-001.md) | 引脚映射 | msp430f6xx | Flash 读写与擦除：SPI NOR 读 JEDEC ID | MSP430F6xx 引脚映射速查表：SPI NOR 读 JEDEC ID（MSP430F6736（100-pin） · R07-001） |
| [r07-msp430f6xx-pinout-002.md](./r07-msp430f6xx-pinout-002.md) | 引脚映射 | msp430f6xx | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | MSP430F6xx 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430F6726 · R07-002） |
| [r07-msp430f6xx-pinout-003.md](./r07-msp430f6xx-pinout-003.md) | 引脚映射 | msp430f6xx | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | MSP430F6xx 引脚映射速查表：A/B 双分区 OTA（MSP430F67641 · R07-003） |
| [r07-msp430f6xx-pinout-004.md](./r07-msp430f6xx-pinout-004.md) | 引脚映射 | msp430f6xx | 分区表与启动布局：非易失存储起始与向量表 | MSP430F6xx 引脚映射速查表：非易失存储起始与向量表（MSP430F6779 · R07-004） |
| [r07-msp430f6xx-pinout-005.md](./r07-msp430f6xx-pinout-005.md) | 引脚映射 | msp430f6xx | 文件系统与掉电一致性：LittleFS 挂载与恢复 | MSP430F6xx 引脚映射速查表：LittleFS 挂载与恢复（MSP430F6xx 评估板 · R07-005） |
| [r07-msp430f6xx-pinout-006.md](./r07-msp430f6xx-pinout-006.md) | 引脚映射 | msp430f6xx | Flash 读写与擦除：QSPI 四线模式与模式位 | MSP430F6xx 引脚映射速查表：QSPI 四线模式与模式位（MSP430F6736（100-pin） · R07-006） |
| [r07-msp430f6xx-pinout-007.md](./r07-msp430f6xx-pinout-007.md) | 引脚映射 | msp430f6xx | EEPROM/NVS 配置存储：ACK 轮询与超时 | MSP430F6xx 引脚映射速查表：ACK 轮询与超时（MSP430F6726 · R07-007） |
| [r07-msp430f6xx-pinout-008.md](./r07-msp430f6xx-pinout-008.md) | 引脚映射 | msp430f6xx | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | MSP430F6xx 引脚映射速查表：OTA 回滚与确认标志（MSP430F67641 · R07-008） |
| [r07-msp430f6xx-pinout-009.md](./r07-msp430f6xx-pinout-009.md) | 引脚映射 | msp430f6xx | 分区表与启动布局：Info/参数区布局 | MSP430F6xx 引脚映射速查表：Info/参数区布局（MSP430F6779 · R07-009） |
| [r07-msp430f6xx-pinout-010.md](./r07-msp430f6xx-pinout-010.md) | 引脚映射 | msp430f6xx | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | MSP430F6xx 引脚映射速查表：Petit FatFs 与 LittleFS 选型（MSP430F6xx 评估板 · R07-010） |
| [r07-msp430f6xx-pinout-011.md](./r07-msp430f6xx-pinout-011.md) | 引脚映射 | msp430f6xx | Flash 读写与擦除：擦除粒度与页编程 | MSP430F6xx 引脚映射速查表：擦除粒度与页编程（MSP430F6736（100-pin） · R07-011） |
| [r07-msp430f6xx-periph-001.md](./r07-msp430f6xx-periph-001.md) | 外设/寄存器 | msp430f6xx | OTA/DFU/IAP 固件升级：USB DFU 升级 | MSP430F6xx 外设/寄存器速查表：USB DFU 升级（MSP430F6726 · R07-001） |
| [r07-msp430f6xx-periph-002.md](./r07-msp430f6xx-periph-002.md) | 外设/寄存器 | msp430f6xx | 分区表与启动布局：复位向量与 BSL 入口 | MSP430F6xx 外设/寄存器速查表：复位向量与 BSL 入口（MSP430F67641 · R07-002） |
| [r07-msp430f6xx-periph-003.md](./r07-msp430f6xx-periph-003.md) | 外设/寄存器 | msp430f6xx | 文件系统与掉电一致性：无片内文件系统与外置存储 | MSP430F6xx 外设/寄存器速查表：无片内文件系统与外置存储（MSP430F6779 · R07-003） |
| [r07-msp430f6xx-periph-004.md](./r07-msp430f6xx-periph-004.md) | 外设/寄存器 | msp430f6xx | Flash 读写与擦除：写保护与状态寄存器 | MSP430F6xx 外设/寄存器速查表：写保护与状态寄存器（MSP430F6xx 评估板 · R07-004） |
| [r07-msp430f6xx-periph-005.md](./r07-msp430f6xx-periph-005.md) | 外设/寄存器 | msp430f6xx | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | MSP430F6xx 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430F6736（100-pin） · R07-005） |
| [r07-msp430f6xx-periph-006.md](./r07-msp430f6xx-periph-006.md) | 外设/寄存器 | msp430f6xx | OTA/DFU/IAP 固件升级：UART IAP 升级 | MSP430F6xx 外设/寄存器速查表：UART IAP 升级（MSP430F6726 · R07-006） |
| [r07-msp430f6xx-periph-007.md](./r07-msp430f6xx-periph-007.md) | 外设/寄存器 | msp430f6xx | 分区表与启动布局：A/B 应用分区 | MSP430F6xx 外设/寄存器速查表：A/B 应用分区（MSP430F67641 · R07-007） |
| [r07-msp430f6xx-periph-008.md](./r07-msp430f6xx-periph-008.md) | 外设/寄存器 | msp430f6xx | 文件系统与掉电一致性：外置 Flash 坏块管理 | MSP430F6xx 外设/寄存器速查表：外置 Flash 坏块管理（MSP430F6779 · R07-008） |
| [r07-msp430f6xx-periph-009.md](./r07-msp430f6xx-periph-009.md) | 外设/寄存器 | msp430f6xx | Flash 读写与擦除：XIP 与内存映射 | MSP430F6xx 外设/寄存器速查表：XIP 与内存映射（MSP430F6xx 评估板 · R07-009） |
| [r07-msp430f6xx-periph-010.md](./r07-msp430f6xx-periph-010.md) | 外设/寄存器 | msp430f6xx | EEPROM/NVS 配置存储：Info/配置区键值 | MSP430F6xx 外设/寄存器速查表：Info/配置区键值（MSP430F6736（100-pin） · R07-010） |
| [r07-msp430f6xx-periph-011.md](./r07-msp430f6xx-periph-011.md) | 外设/寄存器 | msp430f6xx | OTA/DFU/IAP 固件升级：BSL/双区 Bootloader | MSP430F6xx 外设/寄存器速查表：BSL/双区 Bootloader（MSP430F6726 · R07-011） |
| [r07-msp430f6xx-wiring-001.md](./r07-msp430f6xx-wiring-001.md) | 模块接线 | msp430f6xx | 文件系统与掉电一致性：临时文件写后替换 | MSP430F6xx 模块接线速查表：临时文件写后替换（MSP430F67641 · R07-001） |
| [r07-msp430f6xx-wiring-002.md](./r07-msp430f6xx-wiring-002.md) | 模块接线 | msp430f6xx | Flash 读写与擦除：双 Bank 交换与回滚 | MSP430F6xx 模块接线速查表：双 Bank 交换与回滚（MSP430F6779 · R07-002） |
| [r07-msp430f6xx-wiring-003.md](./r07-msp430f6xx-wiring-003.md) | 模块接线 | msp430f6xx | EEPROM/NVS 配置存储：配置区双备份与轮换 | MSP430F6xx 模块接线速查表：配置区双备份与轮换（MSP430F6xx 评估板 · R07-003） |
| [r07-msp430f6xx-wiring-004.md](./r07-msp430f6xx-wiring-004.md) | 模块接线 | msp430f6xx | OTA/DFU/IAP 固件升级：BSL 串口/USB 升级 | MSP430F6xx 模块接线速查表：BSL 串口/USB 升级（MSP430F6736（100-pin） · R07-004） |
| [r07-msp430f6xx-wiring-005.md](./r07-msp430f6xx-wiring-005.md) | 模块接线 | msp430f6xx | 分区表与启动布局：链接脚本与 Flash 偏移 | MSP430F6xx 模块接线速查表：链接脚本与 Flash 偏移（MSP430F6726 · R07-005） |
| [r07-msp430f6xx-wiring-006.md](./r07-msp430f6xx-wiring-006.md) | 模块接线 | msp430f6xx | 文件系统与掉电一致性：目录项与掉电恢复 | MSP430F6xx 模块接线速查表：目录项与掉电恢复（MSP430F67641 · R07-006） |
| [r07-msp430f6xx-wiring-007.md](./r07-msp430f6xx-wiring-007.md) | 模块接线 | msp430f6xx | Flash 读写与擦除：坏块与寿命管理 | MSP430F6xx 模块接线速查表：坏块与寿命管理（MSP430F6779 · R07-007） |
| [r07-msp430f6xx-toolchain-001.md](./r07-msp430f6xx-toolchain-001.md) | 工具链命令 | msp430f6xx | EEPROM/NVS 配置存储：非易失配置写入策略 | MSP430F6xx 工具链命令速查表：非易失配置写入策略（MSP430F6779 · R07-001） |
| [r07-msp430f6xx-toolchain-002.md](./r07-msp430f6xx-toolchain-002.md) | 工具链命令 | msp430f6xx | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | MSP430F6xx 工具链命令速查表：Bootloader 自身升级（MSP430F6xx 评估板 · R07-002） |
| [r07-msp430f6xx-toolchain-003.md](./r07-msp430f6xx-toolchain-003.md) | 工具链命令 | msp430f6xx | 分区表与启动布局：参数页双备份 | MSP430F6xx 工具链命令速查表：参数页双备份（MSP430F6736（100-pin） · R07-003） |
| [r07-msp430f6xx-toolchain-004.md](./r07-msp430f6xx-toolchain-004.md) | 工具链命令 | msp430f6xx | 文件系统与掉电一致性：外置存储初始化排查 | MSP430F6xx 工具链命令速查表：外置存储初始化排查（MSP430F6726 · R07-004） |
| [r07-msp430f6xx-toolchain-005.md](./r07-msp430f6xx-toolchain-005.md) | 工具链命令 | msp430f6xx | Flash 读写与擦除：SPI 时序与上拉 | MSP430F6xx 工具链命令速查表：SPI 时序与上拉（MSP430F67641 · R07-005） |
| [r07-msp430f6xx-toolchain-006.md](./r07-msp430f6xx-toolchain-006.md) | 工具链命令 | msp430f6xx | EEPROM/NVS 配置存储：掉电配置原子写 | MSP430F6xx 工具链命令速查表：掉电配置原子写（MSP430F6779 · R07-006） |
| [r07-msp430f6xx-toolchain-007.md](./r07-msp430f6xx-toolchain-007.md) | 工具链命令 | msp430f6xx | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | MSP430F6xx 工具链命令速查表：升级状态机与断电恢复（MSP430F6xx 评估板 · R07-007） |
| [r07-msp430f6xx-toolchain-008.md](./r07-msp430f6xx-toolchain-008.md) | 工具链命令 | msp430f6xx | 分区表与启动布局：扇区与分区边界对齐 | MSP430F6xx 工具链命令速查表：扇区与分区边界对齐（MSP430F6736（100-pin） · R07-008） |
| [r07-msp430f6xx-error-001.md](./r07-msp430f6xx-error-001.md) | 错误码 | msp430f6xx | 分区表与启动布局：分区标签命名 | MSP430F6xx 错误码速查表：分区标签命名（MSP430F6xx 评估板 · R07-001） |
| [r07-msp430f6xx-error-002.md](./r07-msp430f6xx-error-002.md) | 错误码 | msp430f6xx | 文件系统与掉电一致性：磨损均衡与块分配 | MSP430F6xx 错误码速查表：磨损均衡与块分配（MSP430F6736（100-pin） · R07-002） |
| [r07-msp430f6xx-error-003.md](./r07-msp430f6xx-error-003.md) | 错误码 | msp430f6xx | Flash 读写与擦除：容量识别与 0x9F 命令 | MSP430F6xx 错误码速查表：容量识别与 0x9F 命令（MSP430F6726 · R07-003） |
| [r07-msp430f6xx-error-004.md](./r07-msp430f6xx-error-004.md) | 错误码 | msp430f6xx | EEPROM/NVS 配置存储：配置版本迁移 | MSP430F6xx 错误码速查表：配置版本迁移（MSP430F67641 · R07-004） |
| [r07-msp430f6xx-error-005.md](./r07-msp430f6xx-error-005.md) | 错误码 | msp430f6xx | OTA/DFU/IAP 固件升级：升级前后配置保留 | MSP430F6xx 错误码速查表：升级前后配置保留（MSP430F6779 · R07-005） |
| [r07-msp430f6xx-error-006.md](./r07-msp430f6xx-error-006.md) | 错误码 | msp430f6xx | 分区表与启动布局：分区容量计算 | MSP430F6xx 错误码速查表：分区容量计算（MSP430F6xx 评估板 · R07-006） |
| [r07-msp430f6xx-error-007.md](./r07-msp430f6xx-error-007.md) | 错误码 | msp430f6xx | 文件系统与掉电一致性：文件系统块大小 | MSP430F6xx 错误码速查表：文件系统块大小（MSP430F6736（100-pin） · R07-007） |
| [r07-msp430f6xx-api-001.md](./r07-msp430f6xx-api-001.md) | API 对照 | msp430f6xx | Flash 读写与擦除：Flash 寿命与数据保持 | MSP430F6xx API 对照速查表：Flash 寿命与数据保持（MSP430F6736（100-pin） · R07-001） |
| [r07-msp430f6xx-api-002.md](./r07-msp430f6xx-api-002.md) | API 对照 | msp430f6xx | EEPROM/NVS 配置存储：配置区对齐与填充 | MSP430F6xx API 对照速查表：配置区对齐与填充（MSP430F6726 · R07-002） |
| [r07-msp430f6xx-api-003.md](./r07-msp430f6xx-api-003.md) | API 对照 | msp430f6xx | OTA/DFU/IAP 固件升级：升级日志与上报 | MSP430F6xx API 对照速查表：升级日志与上报（MSP430F67641 · R07-003） |
| [r07-msp430f6xx-api-004.md](./r07-msp430f6xx-api-004.md) | API 对照 | msp430f6xx | 分区表与启动布局：FATFS 分区对齐 | MSP430F6xx API 对照速查表：FATFS 分区对齐（MSP430F6779 · R07-004） |
| [r07-msp430f6xx-api-005.md](./r07-msp430f6xx-api-005.md) | API 对照 | msp430f6xx | 文件系统与掉电一致性：文件系统日志模式 | MSP430F6xx API 对照速查表：文件系统日志模式（MSP430F6xx 评估板 · R07-005） |
| [r07-msp430f6xx-api-006.md](./r07-msp430f6xx-api-006.md) | API 对照 | msp430f6xx | Flash 读写与擦除：外部 Flash 供电与去耦 | MSP430F6xx API 对照速查表：外部 Flash 供电与去耦（MSP430F6736（100-pin） · R07-006） |
| [r07-msp430f6xx-porting-001.md](./r07-msp430f6xx-porting-001.md) | 移植/验证 | msp430f6xx | OTA/DFU/IAP 固件升级：密文固件与解密 | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——密文固件与解密（MSP430FR59xx → MSP430F6xx · R07-001） |
| [r07-msp430f6xx-porting-002.md](./r07-msp430f6xx-porting-002.md) | 移植/验证 | msp430f6xx | 分区表与启动布局：链接脚本与段布局 | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——链接脚本与段布局（MSP430F5529 → MSP430F6xx · R07-002） |
| [r07-msp430f6xx-porting-003.md](./r07-msp430f6xx-porting-003.md) | 移植/验证 | msp430f6xx | 文件系统与掉电一致性：分区格式化 | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——分区格式化（MSP430FR59xx → MSP430F6xx · R07-003） |
| [r07-msp430f6xx-porting-004.md](./r07-msp430f6xx-porting-004.md) | 移植/验证 | msp430f6xx | Flash 读写与擦除：量产烧录与校验 | MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——量产烧录与校验（MSP430 工具与低功耗 → MSP430F6xx · R07-004） |
| [r07-msp430f6xx-porting-005.md](./r07-msp430f6xx-porting-005.md) | 移植/验证 | msp430f6xx | EEPROM/NVS 配置存储：配置回滚与默认值 | MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——配置回滚与默认值（MSP430 工具与低功耗 → MSP430F6xx · R07-005） |
| [r07-msp430fr59-pinout-001.md](./r07-msp430fr59-pinout-001.md) | 引脚映射 | msp430fr59 | Flash 读写与擦除：FRAM 读 JEDEC 兼容性核对 | MSP430FR59xx 引脚映射速查表：FRAM 读 JEDEC 兼容性核对（MSP430FR5969 · R07-001） |
| [r07-msp430fr59-pinout-002.md](./r07-msp430fr59-pinout-002.md) | 引脚映射 | msp430fr59 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | MSP430FR59xx 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430FR5994 · R07-002） |
| [r07-msp430fr59-pinout-003.md](./r07-msp430fr59-pinout-003.md) | 引脚映射 | msp430fr59 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | MSP430FR59xx 引脚映射速查表：A/B 双分区 OTA（MSP-EXP430FR5969 LaunchPad · R07-003） |
| [r07-msp430fr59-pinout-004.md](./r07-msp430fr59-pinout-004.md) | 引脚映射 | msp430fr59 | 分区表与启动布局：非易失存储起始与向量表 | MSP430FR59xx 引脚映射速查表：非易失存储起始与向量表（MSP430FR59691 · R07-004） |
| [r07-msp430fr59-pinout-005.md](./r07-msp430fr59-pinout-005.md) | 引脚映射 | msp430fr59 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | MSP430FR59xx 引脚映射速查表：LittleFS 挂载与恢复（MSP430FR58xx · R07-005） |
| [r07-msp430fr59-periph-001.md](./r07-msp430fr59-periph-001.md) | 外设/寄存器 | msp430fr59 | OTA/DFU/IAP 固件升级：USB DFU 升级 | MSP430FR59xx 外设/寄存器速查表：USB DFU 升级（MSP430FR5994 · R07-001） |
| [r07-msp430fr59-periph-002.md](./r07-msp430fr59-periph-002.md) | 外设/寄存器 | msp430fr59 | 分区表与启动布局：复位向量与 BSL 入口 | MSP430FR59xx 外设/寄存器速查表：复位向量与 BSL 入口（MSP-EXP430FR5969 LaunchPad · R07-002） |
| [r07-msp430fr59-periph-003.md](./r07-msp430fr59-periph-003.md) | 外设/寄存器 | msp430fr59 | 文件系统与掉电一致性：无片内文件系统与外置存储 | MSP430FR59xx 外设/寄存器速查表：无片内文件系统与外置存储（MSP430FR59691 · R07-003） |
| [r07-msp430fr59-periph-004.md](./r07-msp430fr59-periph-004.md) | 外设/寄存器 | msp430fr59 | Flash 读写与擦除：FRAM 等待周期配置 | MSP430FR59xx 外设/寄存器速查表：FRAM 等待周期配置（MSP430FR58xx · R07-004） |
| [r07-msp430fr59-periph-005.md](./r07-msp430fr59-periph-005.md) | 外设/寄存器 | msp430fr59 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | MSP430FR59xx 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430FR5969 · R07-005） |
| [r07-msp430fr59-wiring-001.md](./r07-msp430fr59-wiring-001.md) | 模块接线 | msp430fr59 | 文件系统与掉电一致性：临时文件写后替换 | MSP430FR59xx 模块接线速查表：临时文件写后替换（MSP-EXP430FR5969 LaunchPad · R07-001） |
| [r07-msp430fr59-wiring-002.md](./r07-msp430fr59-wiring-002.md) | 模块接线 | msp430fr59 | Flash 读写与擦除：FRAM 耐久与数据保持 | MSP430FR59xx 模块接线速查表：FRAM 耐久与数据保持（MSP430FR59691 · R07-002） |
| [r07-msp430fr59-wiring-003.md](./r07-msp430fr59-wiring-003.md) | 模块接线 | msp430fr59 | EEPROM/NVS 配置存储：配置区双备份与轮换 | MSP430FR59xx 模块接线速查表：配置区双备份与轮换（MSP430FR58xx · R07-003） |
| [r07-msp430fr59-toolchain-001.md](./r07-msp430fr59-toolchain-001.md) | 工具链命令 | msp430fr59 | EEPROM/NVS 配置存储：非易失配置写入策略 | MSP430FR59xx 工具链命令速查表：非易失配置写入策略（MSP430FR59691 · R07-001） |
| [r07-msp430fr59-toolchain-002.md](./r07-msp430fr59-toolchain-002.md) | 工具链命令 | msp430fr59 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | MSP430FR59xx 工具链命令速查表：Bootloader 自身升级（MSP430FR58xx · R07-002） |
| [r07-msp430fr59-toolchain-003.md](./r07-msp430fr59-toolchain-003.md) | 工具链命令 | msp430fr59 | 分区表与启动布局：参数页双备份 | MSP430FR59xx 工具链命令速查表：参数页双备份（MSP430FR5969 · R07-003） |
| [r07-msp430fr59-error-001.md](./r07-msp430fr59-error-001.md) | 错误码 | msp430fr59 | 分区表与启动布局：分区标签命名 | MSP430FR59xx 错误码速查表：分区标签命名（MSP430FR58xx · R07-001） |
| [r07-msp430fr59-error-002.md](./r07-msp430fr59-error-002.md) | 错误码 | msp430fr59 | 文件系统与掉电一致性：磨损均衡与块分配 | MSP430FR59xx 错误码速查表：磨损均衡与块分配（MSP430FR5969 · R07-002） |
| [r07-msp430fr59-error-003.md](./r07-msp430fr59-error-003.md) | 错误码 | msp430fr59 | Flash 读写与擦除：FRAM 写入对齐边界 | MSP430FR59xx 错误码速查表：FRAM 写入对齐边界（MSP430FR5994 · R07-003） |
| [r07-msp430fr59-api-001.md](./r07-msp430fr59-api-001.md) | API 对照 | msp430fr59 | Flash 读写与擦除：外部 SPI NOR 读 ID | MSP430FR59xx API 对照速查表：外部 SPI NOR 读 ID（MSP430FR5969 · R07-001） |
| [r07-msp430fr59-api-002.md](./r07-msp430fr59-api-002.md) | API 对照 | msp430fr59 | EEPROM/NVS 配置存储：配置区对齐与填充 | MSP430FR59xx API 对照速查表：配置区对齐与填充（MSP430FR5994 · R07-002） |
| [r07-msp430fr59-api-003.md](./r07-msp430fr59-api-003.md) | API 对照 | msp430fr59 | OTA/DFU/IAP 固件升级：升级日志与上报 | MSP430FR59xx API 对照速查表：升级日志与上报（MSP-EXP430FR5969 LaunchPad · R07-003） |
| [r07-msp430fr59-porting-001.md](./r07-msp430fr59-porting-001.md) | 移植/验证 | msp430fr59 | OTA/DFU/IAP 固件升级：密文固件与解密 | MSP430FR59xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx——密文固件与解密（MSP430G2 LaunchPad → MSP430FR59xx · R07-001） |
| [r07-msp430fr59-porting-002.md](./r07-msp430fr59-porting-002.md) | 移植/验证 | msp430fr59 | 分区表与启动布局：链接脚本与段布局 | MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——链接脚本与段布局（MSP430F5525 → MSP430FR59xx · R07-002） |
| [r07-msp430fr59-porting-003.md](./r07-msp430fr59-porting-003.md) | 移植/验证 | msp430fr59 | 文件系统与掉电一致性：分区格式化 | MSP430FR59xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430FR59xx——分区格式化（MSP430 工具与低功耗 → MSP430FR59xx · R07-003） |
| [r07-msp430g2-pinout-001.md](./r07-msp430g2-pinout-001.md) | 引脚映射 | msp430g2 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | MSP430G2 LaunchPad 引脚映射速查表：SPI NOR 读 JEDEC ID（MSP-EXP430G2ET（MSP430G2553） · R07-001） |
| [r07-msp430g2-pinout-002.md](./r07-msp430g2-pinout-002.md) | 引脚映射 | msp430g2 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | MSP430G2 LaunchPad 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430G2553（DIP-20） · R07-002） |
| [r07-msp430g2-pinout-003.md](./r07-msp430g2-pinout-003.md) | 引脚映射 | msp430g2 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | MSP430G2 LaunchPad 引脚映射速查表：A/B 双分区 OTA（MSP430G2452 · R07-003） |
| [r07-msp430g2-pinout-004.md](./r07-msp430g2-pinout-004.md) | 引脚映射 | msp430g2 | 分区表与启动布局：非易失存储起始与向量表 | MSP430G2 LaunchPad 引脚映射速查表：非易失存储起始与向量表（MSP430G2231 · R07-004） |
| [r07-msp430g2-pinout-005.md](./r07-msp430g2-pinout-005.md) | 引脚映射 | msp430g2 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | MSP430G2 LaunchPad 引脚映射速查表：LittleFS 挂载与恢复（MSP430G2955 · R07-005） |
| [r07-msp430g2-pinout-006.md](./r07-msp430g2-pinout-006.md) | 引脚映射 | msp430g2 | Flash 读写与擦除：QSPI 四线模式与模式位 | MSP430G2 LaunchPad 引脚映射速查表：QSPI 四线模式与模式位（MSP-EXP430G2ET（MSP430G2553） · R07-006） |
| [r07-msp430g2-pinout-007.md](./r07-msp430g2-pinout-007.md) | 引脚映射 | msp430g2 | EEPROM/NVS 配置存储：ACK 轮询与超时 | MSP430G2 LaunchPad 引脚映射速查表：ACK 轮询与超时（MSP430G2553（DIP-20） · R07-007） |
| [r07-msp430g2-pinout-008.md](./r07-msp430g2-pinout-008.md) | 引脚映射 | msp430g2 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | MSP430G2 LaunchPad 引脚映射速查表：OTA 回滚与确认标志（MSP430G2452 · R07-008） |
| [r07-msp430g2-pinout-009.md](./r07-msp430g2-pinout-009.md) | 引脚映射 | msp430g2 | 分区表与启动布局：Info/参数区布局 | MSP430G2 LaunchPad 引脚映射速查表：Info/参数区布局（MSP430G2231 · R07-009） |
| [r07-msp430g2-pinout-010.md](./r07-msp430g2-pinout-010.md) | 引脚映射 | msp430g2 | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | MSP430G2 LaunchPad 引脚映射速查表：Petit FatFs 与 LittleFS 选型（MSP430G2955 · R07-010） |
| [r07-msp430g2-pinout-011.md](./r07-msp430g2-pinout-011.md) | 引脚映射 | msp430g2 | Flash 读写与擦除：擦除粒度与页编程 | MSP430G2 LaunchPad 引脚映射速查表：擦除粒度与页编程（MSP-EXP430G2ET（MSP430G2553） · R07-011） |
| [r07-msp430g2-periph-001.md](./r07-msp430g2-periph-001.md) | 外设/寄存器 | msp430g2 | OTA/DFU/IAP 固件升级：USB DFU 升级 | MSP430G2 LaunchPad 外设/寄存器速查表：USB DFU 升级（MSP430G2553（DIP-20） · R07-001） |
| [r07-msp430g2-periph-002.md](./r07-msp430g2-periph-002.md) | 外设/寄存器 | msp430g2 | 分区表与启动布局：复位向量与 BSL 入口 | MSP430G2 LaunchPad 外设/寄存器速查表：复位向量与 BSL 入口（MSP430G2452 · R07-002） |
| [r07-msp430g2-periph-003.md](./r07-msp430g2-periph-003.md) | 外设/寄存器 | msp430g2 | 文件系统与掉电一致性：无片内文件系统与外置存储 | MSP430G2 LaunchPad 外设/寄存器速查表：无片内文件系统与外置存储（MSP430G2231 · R07-003） |
| [r07-msp430g2-periph-004.md](./r07-msp430g2-periph-004.md) | 外设/寄存器 | msp430g2 | Flash 读写与擦除：写保护与状态寄存器 | MSP430G2 LaunchPad 外设/寄存器速查表：写保护与状态寄存器（MSP430G2955 · R07-004） |
| [r07-msp430g2-periph-005.md](./r07-msp430g2-periph-005.md) | 外设/寄存器 | msp430g2 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | MSP430G2 LaunchPad 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP-EXP430G2ET（MSP430G2553） · R07-005） |
| [r07-msp430g2-periph-006.md](./r07-msp430g2-periph-006.md) | 外设/寄存器 | msp430g2 | OTA/DFU/IAP 固件升级：UART IAP 升级 | MSP430G2 LaunchPad 外设/寄存器速查表：UART IAP 升级（MSP430G2553（DIP-20） · R07-006） |
| [r07-msp430g2-periph-007.md](./r07-msp430g2-periph-007.md) | 外设/寄存器 | msp430g2 | 分区表与启动布局：A/B 应用分区 | MSP430G2 LaunchPad 外设/寄存器速查表：A/B 应用分区（MSP430G2452 · R07-007） |
| [r07-msp430g2-periph-008.md](./r07-msp430g2-periph-008.md) | 外设/寄存器 | msp430g2 | 文件系统与掉电一致性：外置 Flash 坏块管理 | MSP430G2 LaunchPad 外设/寄存器速查表：外置 Flash 坏块管理（MSP430G2231 · R07-008） |
| [r07-msp430g2-periph-009.md](./r07-msp430g2-periph-009.md) | 外设/寄存器 | msp430g2 | Flash 读写与擦除：XIP 与内存映射 | MSP430G2 LaunchPad 外设/寄存器速查表：XIP 与内存映射（MSP430G2955 · R07-009） |
| [r07-msp430g2-periph-010.md](./r07-msp430g2-periph-010.md) | 外设/寄存器 | msp430g2 | EEPROM/NVS 配置存储：Info/配置区键值 | MSP430G2 LaunchPad 外设/寄存器速查表：Info/配置区键值（MSP-EXP430G2ET（MSP430G2553） · R07-010） |
| [r07-msp430g2-periph-011.md](./r07-msp430g2-periph-011.md) | 外设/寄存器 | msp430g2 | OTA/DFU/IAP 固件升级：BSL/双区 Bootloader | MSP430G2 LaunchPad 外设/寄存器速查表：BSL/双区 Bootloader（MSP430G2553（DIP-20） · R07-011） |
| [r07-msp430g2-wiring-001.md](./r07-msp430g2-wiring-001.md) | 模块接线 | msp430g2 | 文件系统与掉电一致性：临时文件写后替换 | MSP430G2 LaunchPad 模块接线速查表：临时文件写后替换（MSP430G2452 · R07-001） |
| [r07-msp430g2-wiring-002.md](./r07-msp430g2-wiring-002.md) | 模块接线 | msp430g2 | Flash 读写与擦除：双 Bank 交换与回滚 | MSP430G2 LaunchPad 模块接线速查表：双 Bank 交换与回滚（MSP430G2231 · R07-002） |
| [r07-msp430g2-wiring-003.md](./r07-msp430g2-wiring-003.md) | 模块接线 | msp430g2 | EEPROM/NVS 配置存储：配置区双备份与轮换 | MSP430G2 LaunchPad 模块接线速查表：配置区双备份与轮换（MSP430G2955 · R07-003） |
| [r07-msp430g2-wiring-004.md](./r07-msp430g2-wiring-004.md) | 模块接线 | msp430g2 | OTA/DFU/IAP 固件升级：BSL 串口/USB 升级 | MSP430G2 LaunchPad 模块接线速查表：BSL 串口/USB 升级（MSP-EXP430G2ET（MSP430G2553） · R07-004） |
| [r07-msp430g2-wiring-005.md](./r07-msp430g2-wiring-005.md) | 模块接线 | msp430g2 | 分区表与启动布局：链接脚本与 Flash 偏移 | MSP430G2 LaunchPad 模块接线速查表：链接脚本与 Flash 偏移（MSP430G2553（DIP-20） · R07-005） |
| [r07-msp430g2-wiring-006.md](./r07-msp430g2-wiring-006.md) | 模块接线 | msp430g2 | 文件系统与掉电一致性：目录项与掉电恢复 | MSP430G2 LaunchPad 模块接线速查表：目录项与掉电恢复（MSP430G2452 · R07-006） |
| [r07-msp430g2-wiring-007.md](./r07-msp430g2-wiring-007.md) | 模块接线 | msp430g2 | Flash 读写与擦除：坏块与寿命管理 | MSP430G2 LaunchPad 模块接线速查表：坏块与寿命管理（MSP430G2231 · R07-007） |
| [r07-msp430g2-toolchain-001.md](./r07-msp430g2-toolchain-001.md) | 工具链命令 | msp430g2 | EEPROM/NVS 配置存储：非易失配置写入策略 | MSP430G2 LaunchPad 工具链命令速查表：非易失配置写入策略（MSP430G2231 · R07-001） |
| [r07-msp430g2-toolchain-002.md](./r07-msp430g2-toolchain-002.md) | 工具链命令 | msp430g2 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | MSP430G2 LaunchPad 工具链命令速查表：Bootloader 自身升级（MSP430G2955 · R07-002） |
| [r07-msp430g2-toolchain-003.md](./r07-msp430g2-toolchain-003.md) | 工具链命令 | msp430g2 | 分区表与启动布局：参数页双备份 | MSP430G2 LaunchPad 工具链命令速查表：参数页双备份（MSP-EXP430G2ET（MSP430G2553） · R07-003） |
| [r07-msp430g2-toolchain-004.md](./r07-msp430g2-toolchain-004.md) | 工具链命令 | msp430g2 | 文件系统与掉电一致性：外置存储初始化排查 | MSP430G2 LaunchPad 工具链命令速查表：外置存储初始化排查（MSP430G2553（DIP-20） · R07-004） |
| [r07-msp430g2-toolchain-005.md](./r07-msp430g2-toolchain-005.md) | 工具链命令 | msp430g2 | Flash 读写与擦除：SPI 时序与上拉 | MSP430G2 LaunchPad 工具链命令速查表：SPI 时序与上拉（MSP430G2452 · R07-005） |
| [r07-msp430g2-toolchain-006.md](./r07-msp430g2-toolchain-006.md) | 工具链命令 | msp430g2 | EEPROM/NVS 配置存储：掉电配置原子写 | MSP430G2 LaunchPad 工具链命令速查表：掉电配置原子写（MSP430G2231 · R07-006） |
| [r07-msp430g2-toolchain-007.md](./r07-msp430g2-toolchain-007.md) | 工具链命令 | msp430g2 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | MSP430G2 LaunchPad 工具链命令速查表：升级状态机与断电恢复（MSP430G2955 · R07-007） |
| [r07-msp430g2-toolchain-008.md](./r07-msp430g2-toolchain-008.md) | 工具链命令 | msp430g2 | 分区表与启动布局：扇区与分区边界对齐 | MSP430G2 LaunchPad 工具链命令速查表：扇区与分区边界对齐（MSP-EXP430G2ET（MSP430G2553） · R07-008） |
| [r07-msp430g2-error-001.md](./r07-msp430g2-error-001.md) | 错误码 | msp430g2 | 分区表与启动布局：分区标签命名 | MSP430G2 LaunchPad 错误码速查表：分区标签命名（MSP430G2955 · R07-001） |
| [r07-msp430g2-error-002.md](./r07-msp430g2-error-002.md) | 错误码 | msp430g2 | 文件系统与掉电一致性：磨损均衡与块分配 | MSP430G2 LaunchPad 错误码速查表：磨损均衡与块分配（MSP-EXP430G2ET（MSP430G2553） · R07-002） |
| [r07-msp430g2-error-003.md](./r07-msp430g2-error-003.md) | 错误码 | msp430g2 | Flash 读写与擦除：容量识别与 0x9F 命令 | MSP430G2 LaunchPad 错误码速查表：容量识别与 0x9F 命令（MSP430G2553（DIP-20） · R07-003） |
| [r07-msp430g2-error-004.md](./r07-msp430g2-error-004.md) | 错误码 | msp430g2 | EEPROM/NVS 配置存储：配置版本迁移 | MSP430G2 LaunchPad 错误码速查表：配置版本迁移（MSP430G2452 · R07-004） |
| [r07-msp430g2-error-005.md](./r07-msp430g2-error-005.md) | 错误码 | msp430g2 | OTA/DFU/IAP 固件升级：升级前后配置保留 | MSP430G2 LaunchPad 错误码速查表：升级前后配置保留（MSP430G2231 · R07-005） |
| [r07-msp430g2-error-006.md](./r07-msp430g2-error-006.md) | 错误码 | msp430g2 | 分区表与启动布局：分区容量计算 | MSP430G2 LaunchPad 错误码速查表：分区容量计算（MSP430G2955 · R07-006） |
| [r07-msp430g2-error-007.md](./r07-msp430g2-error-007.md) | 错误码 | msp430g2 | 文件系统与掉电一致性：文件系统块大小 | MSP430G2 LaunchPad 错误码速查表：文件系统块大小（MSP-EXP430G2ET（MSP430G2553） · R07-007） |
| [r07-msp430g2-api-001.md](./r07-msp430g2-api-001.md) | API 对照 | msp430g2 | Flash 读写与擦除：Flash 寿命与数据保持 | MSP430G2 LaunchPad API 对照速查表：Flash 寿命与数据保持（MSP-EXP430G2ET（MSP430G2553） · R07-001） |
| [r07-msp430g2-api-002.md](./r07-msp430g2-api-002.md) | API 对照 | msp430g2 | EEPROM/NVS 配置存储：配置区对齐与填充 | MSP430G2 LaunchPad API 对照速查表：配置区对齐与填充（MSP430G2553（DIP-20） · R07-002） |
| [r07-msp430g2-api-003.md](./r07-msp430g2-api-003.md) | API 对照 | msp430g2 | OTA/DFU/IAP 固件升级：升级日志与上报 | MSP430G2 LaunchPad API 对照速查表：升级日志与上报（MSP430G2452 · R07-003） |
| [r07-msp430g2-api-004.md](./r07-msp430g2-api-004.md) | API 对照 | msp430g2 | 分区表与启动布局：FATFS 分区对齐 | MSP430G2 LaunchPad API 对照速查表：FATFS 分区对齐（MSP430G2231 · R07-004） |
| [r07-msp430g2-api-005.md](./r07-msp430g2-api-005.md) | API 对照 | msp430g2 | 文件系统与掉电一致性：文件系统日志模式 | MSP430G2 LaunchPad API 对照速查表：文件系统日志模式（MSP430G2955 · R07-005） |
| [r07-msp430g2-api-006.md](./r07-msp430g2-api-006.md) | API 对照 | msp430g2 | Flash 读写与擦除：外部 Flash 供电与去耦 | MSP430G2 LaunchPad API 对照速查表：外部 Flash 供电与去耦（MSP-EXP430G2ET（MSP430G2553） · R07-006） |
| [r07-msp430g2-porting-001.md](./r07-msp430g2-porting-001.md) | 移植/验证 | msp430g2 | OTA/DFU/IAP 固件升级：密文固件与解密 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——密文固件与解密（MSP430FR59xx → MSP430G2 LaunchPad · R07-001） |
| [r07-msp430g2-porting-002.md](./r07-msp430g2-porting-002.md) | 移植/验证 | msp430g2 | 分区表与启动布局：链接脚本与段布局 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5525 迁到 MSP430G2 LaunchPad——链接脚本与段布局（MSP430F5525 → MSP430G2 LaunchPad · R07-002） |
| [r07-msp430g2-porting-003.md](./r07-msp430g2-porting-003.md) | 移植/验证 | msp430g2 | 文件系统与掉电一致性：分区格式化 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——分区格式化（MSP430F6xx → MSP430G2 LaunchPad · R07-003） |
| [r07-msp430g2-porting-004.md](./r07-msp430g2-porting-004.md) | 移植/验证 | msp430g2 | Flash 读写与擦除：量产烧录与校验 | MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——量产烧录与校验（STM32L4/L4+ → MSP430G2 LaunchPad · R07-004） |
| [r07-msp430g2-porting-005.md](./r07-msp430g2-porting-005.md) | 移植/验证 | msp430g2 | EEPROM/NVS 配置存储：配置回滚与默认值 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430G2 LaunchPad——配置回滚与默认值（MSP430 工具与低功耗 → MSP430G2 LaunchPad · R07-005） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 250 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 6 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 54 |
| 音频接口与采集（`i2s-audio`） | 46 |
| 摄像头采集与接口（`camera`） | 51 |
| 显示接口与图形（`display`） | 50 |
| 边缘 AI 推理与加速（`edge-ai`） | 49 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| msp430g2 | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430f5529 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 5、工具链命令 6、错误码 5、API 对照 6、移植/验证 5 |
| msp430f5525 | 40 | 引脚映射 8、外设/寄存器 8、模块接线 5、工具链命令 5、错误码 5、API 对照 5、移植/验证 4 |
| msp430f6xx | 55 | 引脚映射 11、外设/寄存器 11、模块接线 7、工具链命令 8、错误码 7、API 对照 6、移植/验证 5 |
| msp430fr59 | 25 | 引脚映射 5、外设/寄存器 5、模块接线 3、工具链命令 3、错误码 3、API 对照 3、移植/验证 3 |
| msp430-tools | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 3、API 对照 4、移植/验证 3 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-msp430-tools-pinout-001.md](./r08-msp430-tools-pinout-001.md) | 引脚映射 | msp430-tools | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | MSP430 工具与低功耗 引脚映射速查表：SPI 屏片选与 DC 时序（MSP430 GCC 14.2 + mspdebug · R08-001） |
| [r08-msp430-tools-pinout-002.md](./r08-msp430-tools-pinout-002.md) | 引脚映射 | msp430-tools | 音频接口与采集：定时器/PWM 音频时钟与采样率 | MSP430 工具与低功耗 引脚映射速查表：定时器/PWM 音频时钟与采样率（TI CCS 20.x + MSP430Ware · R08-002） |
| [r08-msp430-tools-pinout-003.md](./r08-msp430-tools-pinout-003.md) | 引脚映射 | msp430-tools | 摄像头采集与接口：SPI/UART 摄像头模块时序 | MSP430 工具与低功耗 引脚映射速查表：SPI/UART 摄像头模块时序（MSP-FET / eZ-FET · R08-003） |
| [r08-msp430-tools-pinout-004.md](./r08-msp430-tools-pinout-004.md) | 引脚映射 | msp430-tools | 显示接口与图形：小尺寸 SPI 屏行场同步 | MSP430 工具与低功耗 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-004） |
| [r08-msp430-tools-pinout-005.md](./r08-msp430-tools-pinout-005.md) | 引脚映射 | msp430-tools | 边缘 AI 推理与加速：TinyML 模型量化 int8 | MSP430 工具与低功耗 引脚映射速查表：TinyML 模型量化 int8（EnergyTrace 功耗测量 · R08-005） |
| [r08-msp430-tools-pinout-006.md](./r08-msp430-tools-pinout-006.md) | 引脚映射 | msp430-tools | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | MSP430 工具与低功耗 引脚映射速查表：SPI 时钟频率与刷新率（MSP430 GCC 14.2 + mspdebug · R08-006） |
| [r08-msp430-tools-periph-001.md](./r08-msp430-tools-periph-001.md) | 外设/寄存器 | msp430-tools | 摄像头采集与接口：摄像头模块时钟与帧同步 | MSP430 工具与低功耗 外设/寄存器速查表：摄像头模块时钟与帧同步（TI CCS 20.x + MSP430Ware · R08-001） |
| [r08-msp430-tools-periph-002.md](./r08-msp430-tools-periph-002.md) | 外设/寄存器 | msp430-tools | 显示接口与图形：小屏显示输出配置 | MSP430 工具与低功耗 外设/寄存器速查表：小屏显示输出配置（MSP-FET / eZ-FET · R08-002） |
| [r08-msp430-tools-periph-003.md](./r08-msp430-tools-periph-003.md) | 外设/寄存器 | msp430-tools | 边缘 AI 推理与加速：推理时延测量 | MSP430 工具与低功耗 外设/寄存器速查表：推理时延测量（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-003） |
| [r08-msp430-tools-periph-004.md](./r08-msp430-tools-periph-004.md) | 外设/寄存器 | msp430-tools | SPI/I2C 屏与触摸：字库与位图存储布局 | MSP430 工具与低功耗 外设/寄存器速查表：字库与位图存储布局（EnergyTrace 功耗测量 · R08-004） |
| [r08-msp430-tools-periph-005.md](./r08-msp430-tools-periph-005.md) | 外设/寄存器 | msp430-tools | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | MSP430 工具与低功耗 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430 GCC 14.2 + mspdebug · R08-005） |
| [r08-msp430-tools-periph-006.md](./r08-msp430-tools-periph-006.md) | 外设/寄存器 | msp430-tools | 摄像头采集与接口：帧缓冲与缓冲读取 | MSP430 工具与低功耗 外设/寄存器速查表：帧缓冲与缓冲读取（TI CCS 20.x + MSP430Ware · R08-006） |
| [r08-msp430-tools-wiring-001.md](./r08-msp430-tools-wiring-001.md) | 模块接线 | msp430-tools | 边缘 AI 推理与加速：CPU/TinyML 推理 | MSP430 工具与低功耗 模块接线速查表：CPU/TinyML 推理（MSP-FET / eZ-FET · R08-001） |
| [r08-msp430-tools-wiring-002.md](./r08-msp430-tools-wiring-002.md) | 模块接线 | msp430-tools | SPI/I2C 屏与触摸：背光 PWM 调光频率 | MSP430 工具与低功耗 模块接线速查表：背光 PWM 调光频率（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-002） |
| [r08-msp430-tools-wiring-003.md](./r08-msp430-tools-wiring-003.md) | 模块接线 | msp430-tools | 音频接口与采集：ADC 麦克风采样与偏置 | MSP430 工具与低功耗 模块接线速查表：ADC 麦克风采样与偏置（EnergyTrace 功耗测量 · R08-003） |
| [r08-msp430-tools-toolchain-001.md](./r08-msp430-tools-toolchain-001.md) | 工具链命令 | msp430-tools | 音频接口与采集：音频采样率换算 | MSP430 工具与低功耗 工具链命令速查表：音频采样率换算（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-001） |
| [r08-msp430-tools-toolchain-002.md](./r08-msp430-tools-toolchain-002.md) | 工具链命令 | msp430-tools | 摄像头采集与接口：摄像头供电与去耦 | MSP430 工具与低功耗 工具链命令速查表：摄像头供电与去耦（EnergyTrace 功耗测量 · R08-002） |
| [r08-msp430-tools-toolchain-003.md](./r08-msp430-tools-toolchain-003.md) | 工具链命令 | msp430-tools | 显示接口与图形：显示电源上电时序 | MSP430 工具与低功耗 工具链命令速查表：显示电源上电时序（MSP430 GCC 14.2 + mspdebug · R08-003） |
| [r08-msp430-tools-toolchain-004.md](./r08-msp430-tools-toolchain-004.md) | 工具链命令 | msp430-tools | 边缘 AI 推理与加速：关键词唤醒 KWS | MSP430 工具与低功耗 工具链命令速查表：关键词唤醒 KWS（TI CCS 20.x + MSP430Ware · R08-004） |
| [r08-msp430-tools-toolchain-005.md](./r08-msp430-tools-toolchain-005.md) | 工具链命令 | msp430-tools | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | MSP430 工具与低功耗 工具链命令速查表：SPI 屏 单字节轮询刷新（MSP-FET / eZ-FET · R08-005） |
| [r08-msp430-tools-error-001.md](./r08-msp430-tools-error-001.md) | 错误码 | msp430-tools | 显示接口与图形：窗口叠加与透明色 | MSP430 工具与低功耗 错误码速查表：窗口叠加与透明色（EnergyTrace 功耗测量 · R08-001） |
| [r08-msp430-tools-error-002.md](./r08-msp430-tools-error-002.md) | 错误码 | msp430-tools | 边缘 AI 推理与加速：内存带宽与推理 | MSP430 工具与低功耗 错误码速查表：内存带宽与推理（MSP430 GCC 14.2 + mspdebug · R08-002） |
| [r08-msp430-tools-error-003.md](./r08-msp430-tools-error-003.md) | 错误码 | msp430-tools | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | MSP430 工具与低功耗 错误码速查表：RGB565 颜色格式转换（TI CCS 20.x + MSP430Ware · R08-003） |
| [r08-msp430-tools-api-001.md](./r08-msp430-tools-api-001.md) | API 对照 | msp430-tools | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | MSP430 工具与低功耗 API 对照速查表：OLED 对比度与偏压设置（MSP430 GCC 14.2 + mspdebug · R08-001） |
| [r08-msp430-tools-api-002.md](./r08-msp430-tools-api-002.md) | API 对照 | msp430-tools | 音频接口与采集：麦克风增益与高通滤波 | MSP430 工具与低功耗 API 对照速查表：麦克风增益与高通滤波（TI CCS 20.x + MSP430Ware · R08-002） |
| [r08-msp430-tools-api-003.md](./r08-msp430-tools-api-003.md) | API 对照 | msp430-tools | 摄像头采集与接口：摄像头时钟干扰 | MSP430 工具与低功耗 API 对照速查表：摄像头时钟干扰（MSP-FET / eZ-FET · R08-003） |
| [r08-msp430-tools-api-004.md](./r08-msp430-tools-api-004.md) | API 对照 | msp430-tools | 显示接口与图形：图形显示管线 | MSP430 工具与低功耗 API 对照速查表：图形显示管线（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-004） |
| [r08-msp430-tools-porting-001.md](./r08-msp430-tools-porting-001.md) | 移植/验证 | msp430-tools | 摄像头采集与接口：摄像头待机功耗 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——摄像头待机功耗（MSP430FR59xx → MSP430 工具与低功耗 · R08-001） |
| [r08-msp430-tools-porting-002.md](./r08-msp430-tools-porting-002.md) | 移植/验证 | msp430-tools | 显示接口与图形：显示撕裂与刷新同步 | MSP430 工具与低功耗 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——显示撕裂与刷新同步（MSP430FR59xx → MSP430 工具与低功耗 · R08-002） |
| [r08-msp430-tools-porting-003.md](./r08-msp430-tools-porting-003.md) | 移植/验证 | msp430-tools | 边缘 AI 推理与加速：边缘模型存储与加载 | MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——边缘模型存储与加载（STM32L4/L4+ → MSP430 工具与低功耗 · R08-003） |
| [r08-msp430f5525-pinout-001.md](./r08-msp430f5525-pinout-001.md) | 引脚映射 | msp430f5525 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | MSP430F5525 引脚映射速查表：SPI 屏片选与 DC 时序（MSP430F5525（LQFP-64） · R08-001） |
| [r08-msp430f5525-pinout-002.md](./r08-msp430f5525-pinout-002.md) | 引脚映射 | msp430f5525 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | MSP430F5525 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430F552x 系列 · R08-002） |
| [r08-msp430f5525-pinout-003.md](./r08-msp430f5525-pinout-003.md) | 引脚映射 | msp430f5525 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | MSP430F5525 引脚映射速查表：SPI/UART 摄像头模块时序（MSP430F5524 · R08-003） |
| [r08-msp430f5525-pinout-004.md](./r08-msp430f5525-pinout-004.md) | 引脚映射 | msp430f5525 | 显示接口与图形：小尺寸 SPI 屏行场同步 | MSP430F5525 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP430F5528 · R08-004） |
| [r08-msp430f5525-pinout-005.md](./r08-msp430f5525-pinout-005.md) | 引脚映射 | msp430f5525 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | MSP430F5525 引脚映射速查表：TinyML 模型量化 int8（MSP430F5525 最小系统板 · R08-005） |
| [r08-msp430f5525-pinout-006.md](./r08-msp430f5525-pinout-006.md) | 引脚映射 | msp430f5525 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | MSP430F5525 引脚映射速查表：SPI 时钟频率与刷新率（MSP430F5525（LQFP-64） · R08-006） |
| [r08-msp430f5525-pinout-007.md](./r08-msp430f5525-pinout-007.md) | 引脚映射 | msp430f5525 | 音频接口与采集：PWM 音频位宽与占空比 | MSP430F5525 引脚映射速查表：PWM 音频位宽与占空比（MSP430F552x 系列 · R08-007） |
| [r08-msp430f5525-pinout-008.md](./r08-msp430f5525-pinout-008.md) | 引脚映射 | msp430f5525 | 摄像头采集与接口：摄像头串口链路 通道与速率 | MSP430F5525 引脚映射速查表：摄像头串口链路 通道与速率（MSP430F5524 · R08-008） |
| [r08-msp430f5525-periph-001.md](./r08-msp430f5525-periph-001.md) | 外设/寄存器 | msp430f5525 | 摄像头采集与接口：摄像头模块时钟与帧同步 | MSP430F5525 外设/寄存器速查表：摄像头模块时钟与帧同步（MSP430F552x 系列 · R08-001） |
| [r08-msp430f5525-periph-002.md](./r08-msp430f5525-periph-002.md) | 外设/寄存器 | msp430f5525 | 显示接口与图形：小屏显示输出配置 | MSP430F5525 外设/寄存器速查表：小屏显示输出配置（MSP430F5524 · R08-002） |
| [r08-msp430f5525-periph-003.md](./r08-msp430f5525-periph-003.md) | 外设/寄存器 | msp430f5525 | 边缘 AI 推理与加速：推理时延测量 | MSP430F5525 外设/寄存器速查表：推理时延测量（MSP430F5528 · R08-003） |
| [r08-msp430f5525-periph-004.md](./r08-msp430f5525-periph-004.md) | 外设/寄存器 | msp430f5525 | SPI/I2C 屏与触摸：字库与位图存储布局 | MSP430F5525 外设/寄存器速查表：字库与位图存储布局（MSP430F5525 最小系统板 · R08-004） |
| [r08-msp430f5525-periph-005.md](./r08-msp430f5525-periph-005.md) | 外设/寄存器 | msp430f5525 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | MSP430F5525 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430F5525（LQFP-64） · R08-005） |
| [r08-msp430f5525-periph-006.md](./r08-msp430f5525-periph-006.md) | 外设/寄存器 | msp430f5525 | 摄像头采集与接口：帧缓冲与 DMA 采集 | MSP430F5525 外设/寄存器速查表：帧缓冲与 DMA 采集（MSP430F552x 系列 · R08-006） |
| [r08-msp430f5525-periph-007.md](./r08-msp430f5525-periph-007.md) | 外设/寄存器 | msp430f5525 | 显示接口与图形：显示图层与窗口裁剪 | MSP430F5525 外设/寄存器速查表：显示图层与窗口裁剪（MSP430F5524 · R08-007） |
| [r08-msp430f5525-periph-008.md](./r08-msp430f5525-periph-008.md) | 外设/寄存器 | msp430f5525 | 边缘 AI 推理与加速：摄像头推理流水线 | MSP430F5525 外设/寄存器速查表：摄像头推理流水线（MSP430F5528 · R08-008） |
| [r08-msp430f5525-wiring-001.md](./r08-msp430f5525-wiring-001.md) | 模块接线 | msp430f5525 | 边缘 AI 推理与加速：CPU/TinyML 推理 | MSP430F5525 模块接线速查表：CPU/TinyML 推理（MSP430F5524 · R08-001） |
| [r08-msp430f5525-wiring-002.md](./r08-msp430f5525-wiring-002.md) | 模块接线 | msp430f5525 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | MSP430F5525 模块接线速查表：背光 PWM 调光频率（MSP430F5528 · R08-002） |
| [r08-msp430f5525-wiring-003.md](./r08-msp430f5525-wiring-003.md) | 模块接线 | msp430f5525 | 音频接口与采集：ADC 麦克风采样与偏置 | MSP430F5525 模块接线速查表：ADC 麦克风采样与偏置（MSP430F5525 最小系统板 · R08-003） |
| [r08-msp430f5525-wiring-004.md](./r08-msp430f5525-wiring-004.md) | 模块接线 | msp430f5525 | 摄像头采集与接口：自动曝光与白平衡 | MSP430F5525 模块接线速查表：自动曝光与白平衡（MSP430F5525（LQFP-64） · R08-004） |
| [r08-msp430f5525-wiring-005.md](./r08-msp430f5525-wiring-005.md) | 模块接线 | msp430f5525 | 显示接口与图形：帧缓冲双缓冲与撕裂 | MSP430F5525 模块接线速查表：帧缓冲双缓冲与撕裂（MSP430F552x 系列 · R08-005） |
| [r08-msp430f5525-toolchain-001.md](./r08-msp430f5525-toolchain-001.md) | 工具链命令 | msp430f5525 | 音频接口与采集：音频采样率换算 | MSP430F5525 工具链命令速查表：音频采样率换算（MSP430F5528 · R08-001） |
| [r08-msp430f5525-toolchain-002.md](./r08-msp430f5525-toolchain-002.md) | 工具链命令 | msp430f5525 | 摄像头采集与接口：摄像头供电与去耦 | MSP430F5525 工具链命令速查表：摄像头供电与去耦（MSP430F5525 最小系统板 · R08-002） |
| [r08-msp430f5525-toolchain-003.md](./r08-msp430f5525-toolchain-003.md) | 工具链命令 | msp430f5525 | 显示接口与图形：显示电源上电时序 | MSP430F5525 工具链命令速查表：显示电源上电时序（MSP430F5525（LQFP-64） · R08-003） |
| [r08-msp430f5525-toolchain-004.md](./r08-msp430f5525-toolchain-004.md) | 工具链命令 | msp430f5525 | 边缘 AI 推理与加速：关键词唤醒 KWS | MSP430F5525 工具链命令速查表：关键词唤醒 KWS（MSP430F552x 系列 · R08-004） |
| [r08-msp430f5525-toolchain-005.md](./r08-msp430f5525-toolchain-005.md) | 工具链命令 | msp430f5525 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | MSP430F5525 工具链命令速查表：SPI 屏 DMA 刷新（MSP430F5524 · R08-005） |
| [r08-msp430f5525-error-001.md](./r08-msp430f5525-error-001.md) | 错误码 | msp430f5525 | 显示接口与图形：窗口叠加与透明色 | MSP430F5525 错误码速查表：窗口叠加与透明色（MSP430F5525 最小系统板 · R08-001） |
| [r08-msp430f5525-error-002.md](./r08-msp430f5525-error-002.md) | 错误码 | msp430f5525 | 边缘 AI 推理与加速：内存带宽与推理 | MSP430F5525 错误码速查表：内存带宽与推理（MSP430F5525（LQFP-64） · R08-002） |
| [r08-msp430f5525-error-003.md](./r08-msp430f5525-error-003.md) | 错误码 | msp430f5525 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | MSP430F5525 错误码速查表：RGB565 颜色格式转换（MSP430F552x 系列 · R08-003） |
| [r08-msp430f5525-error-004.md](./r08-msp430f5525-error-004.md) | 错误码 | msp430f5525 | 音频接口与采集：音频回环测试方法 | MSP430F5525 错误码速查表：音频回环测试方法（MSP430F5524 · R08-004） |
| [r08-msp430f5525-error-005.md](./r08-msp430f5525-error-005.md) | 错误码 | msp430f5525 | 摄像头采集与接口：摄像头帧丢弃排查 | MSP430F5525 错误码速查表：摄像头帧丢弃排查（MSP430F5528 · R08-005） |
| [r08-msp430f5525-api-001.md](./r08-msp430f5525-api-001.md) | API 对照 | msp430f5525 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | MSP430F5525 API 对照速查表：OLED 对比度与偏压设置（MSP430F5525（LQFP-64） · R08-001） |
| [r08-msp430f5525-api-002.md](./r08-msp430f5525-api-002.md) | API 对照 | msp430f5525 | 音频接口与采集：麦克风增益与高通滤波 | MSP430F5525 API 对照速查表：麦克风增益与高通滤波（MSP430F552x 系列 · R08-002） |
| [r08-msp430f5525-api-003.md](./r08-msp430f5525-api-003.md) | API 对照 | msp430f5525 | 摄像头采集与接口：摄像头时钟干扰 | MSP430F5525 API 对照速查表：摄像头时钟干扰（MSP430F5524 · R08-003） |
| [r08-msp430f5525-api-004.md](./r08-msp430f5525-api-004.md) | API 对照 | msp430f5525 | 显示接口与图形：图形显示管线 | MSP430F5525 API 对照速查表：图形显示管线（MSP430F5528 · R08-004） |
| [r08-msp430f5525-api-005.md](./r08-msp430f5525-api-005.md) | API 对照 | msp430f5525 | 边缘 AI 推理与加速：推理功耗与散热 | MSP430F5525 API 对照速查表：推理功耗与散热（MSP430F5525 最小系统板 · R08-005） |
| [r08-msp430f5525-porting-001.md](./r08-msp430f5525-porting-001.md) | 移植/验证 | msp430f5525 | 摄像头采集与接口：摄像头待机功耗 | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5525——摄像头待机功耗（MSP430G2 LaunchPad → MSP430F5525 · R08-001） |
| [r08-msp430f5525-porting-002.md](./r08-msp430f5525-porting-002.md) | 移植/验证 | msp430f5525 | 显示接口与图形：显示撕裂与刷新同步 | MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5525——显示撕裂与刷新同步（MSP430G2 LaunchPad → MSP430F5525 · R08-002） |
| [r08-msp430f5525-porting-003.md](./r08-msp430f5525-porting-003.md) | 移植/验证 | msp430f5525 | 边缘 AI 推理与加速：边缘模型存储与加载 | MSP430F5525 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F5525——边缘模型存储与加载（MSP430 工具与低功耗 → MSP430F5525 · R08-003） |
| [r08-msp430f5525-porting-004.md](./r08-msp430f5525-porting-004.md) | 移植/验证 | msp430f5525 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | MSP430F5525 移植/验证速查表：从 MSP430F5529 迁到 MSP430F5525——低功耗显示刷新策略（MSP430F5529 → MSP430F5525 · R08-004） |
| [r08-msp430f5529-pinout-001.md](./r08-msp430f5529-pinout-001.md) | 引脚映射 | msp430f5529 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | MSP430F5529 引脚映射速查表：SPI 屏片选与 DC 时序（MSP-EXP430F5529LP LaunchPad · R08-001） |
| [r08-msp430f5529-pinout-002.md](./r08-msp430f5529-pinout-002.md) | 引脚映射 | msp430f5529 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | MSP430F5529 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430F5529（80-pin LQFP） · R08-002） |
| [r08-msp430f5529-pinout-003.md](./r08-msp430f5529-pinout-003.md) | 引脚映射 | msp430f5529 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | MSP430F5529 引脚映射速查表：SPI/UART 摄像头模块时序（MSP430F5528 · R08-003） |
| [r08-msp430f5529-pinout-004.md](./r08-msp430f5529-pinout-004.md) | 引脚映射 | msp430f5529 | 显示接口与图形：小尺寸 SPI 屏行场同步 | MSP430F5529 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP430F5529 LaunchPad 侧排针 · R08-004） |
| [r08-msp430f5529-pinout-005.md](./r08-msp430f5529-pinout-005.md) | 引脚映射 | msp430f5529 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | MSP430F5529 引脚映射速查表：TinyML 模型量化 int8（MSP430F5529 USB 板 · R08-005） |
| [r08-msp430f5529-pinout-006.md](./r08-msp430f5529-pinout-006.md) | 引脚映射 | msp430f5529 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | MSP430F5529 引脚映射速查表：SPI 时钟频率与刷新率（MSP-EXP430F5529LP LaunchPad · R08-006） |
| [r08-msp430f5529-pinout-007.md](./r08-msp430f5529-pinout-007.md) | 引脚映射 | msp430f5529 | 音频接口与采集：PWM 音频位宽与占空比 | MSP430F5529 引脚映射速查表：PWM 音频位宽与占空比（MSP430F5529（80-pin LQFP） · R08-007） |
| [r08-msp430f5529-pinout-008.md](./r08-msp430f5529-pinout-008.md) | 引脚映射 | msp430f5529 | 摄像头采集与接口：摄像头串口链路 通道与速率 | MSP430F5529 引脚映射速查表：摄像头串口链路 通道与速率（MSP430F5528 · R08-008） |
| [r08-msp430f5529-pinout-009.md](./r08-msp430f5529-pinout-009.md) | 引脚映射 | msp430f5529 | 显示接口与图形：SPI 屏初始化与通道核对 | MSP430F5529 引脚映射速查表：SPI 屏初始化与通道核对（MSP430F5529 LaunchPad 侧排针 · R08-009） |
| [r08-msp430f5529-periph-001.md](./r08-msp430f5529-periph-001.md) | 外设/寄存器 | msp430f5529 | 摄像头采集与接口：摄像头模块时钟与帧同步 | MSP430F5529 外设/寄存器速查表：摄像头模块时钟与帧同步（MSP430F5529（80-pin LQFP） · R08-001） |
| [r08-msp430f5529-periph-002.md](./r08-msp430f5529-periph-002.md) | 外设/寄存器 | msp430f5529 | 显示接口与图形：小屏显示输出配置 | MSP430F5529 外设/寄存器速查表：小屏显示输出配置（MSP430F5528 · R08-002） |
| [r08-msp430f5529-periph-003.md](./r08-msp430f5529-periph-003.md) | 外设/寄存器 | msp430f5529 | 边缘 AI 推理与加速：推理时延测量 | MSP430F5529 外设/寄存器速查表：推理时延测量（MSP430F5529 LaunchPad 侧排针 · R08-003） |
| [r08-msp430f5529-periph-004.md](./r08-msp430f5529-periph-004.md) | 外设/寄存器 | msp430f5529 | SPI/I2C 屏与触摸：字库与位图存储布局 | MSP430F5529 外设/寄存器速查表：字库与位图存储布局（MSP430F5529 USB 板 · R08-004） |
| [r08-msp430f5529-periph-005.md](./r08-msp430f5529-periph-005.md) | 外设/寄存器 | msp430f5529 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | MSP430F5529 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP-EXP430F5529LP LaunchPad · R08-005） |
| [r08-msp430f5529-periph-006.md](./r08-msp430f5529-periph-006.md) | 外设/寄存器 | msp430f5529 | 摄像头采集与接口：帧缓冲与 DMA 采集 | MSP430F5529 外设/寄存器速查表：帧缓冲与 DMA 采集（MSP430F5529（80-pin LQFP） · R08-006） |
| [r08-msp430f5529-periph-007.md](./r08-msp430f5529-periph-007.md) | 外设/寄存器 | msp430f5529 | 显示接口与图形：显示图层与窗口裁剪 | MSP430F5529 外设/寄存器速查表：显示图层与窗口裁剪（MSP430F5528 · R08-007） |
| [r08-msp430f5529-periph-008.md](./r08-msp430f5529-periph-008.md) | 外设/寄存器 | msp430f5529 | 边缘 AI 推理与加速：摄像头推理流水线 | MSP430F5529 外设/寄存器速查表：摄像头推理流水线（MSP430F5529 LaunchPad 侧排针 · R08-008） |
| [r08-msp430f5529-periph-009.md](./r08-msp430f5529-periph-009.md) | 外设/寄存器 | msp430f5529 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | MSP430F5529 外设/寄存器速查表：LVGL 缓冲与刷新区域（MSP430F5529 USB 板 · R08-009） |
| [r08-msp430f5529-wiring-001.md](./r08-msp430f5529-wiring-001.md) | 模块接线 | msp430f5529 | 边缘 AI 推理与加速：CPU/TinyML 推理 | MSP430F5529 模块接线速查表：CPU/TinyML 推理（MSP430F5528 · R08-001） |
| [r08-msp430f5529-wiring-002.md](./r08-msp430f5529-wiring-002.md) | 模块接线 | msp430f5529 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | MSP430F5529 模块接线速查表：背光 PWM 调光频率（MSP430F5529 LaunchPad 侧排针 · R08-002） |
| [r08-msp430f5529-wiring-003.md](./r08-msp430f5529-wiring-003.md) | 模块接线 | msp430f5529 | 音频接口与采集：ADC 麦克风采样与偏置 | MSP430F5529 模块接线速查表：ADC 麦克风采样与偏置（MSP430F5529 USB 板 · R08-003） |
| [r08-msp430f5529-wiring-004.md](./r08-msp430f5529-wiring-004.md) | 模块接线 | msp430f5529 | 摄像头采集与接口：自动曝光与白平衡 | MSP430F5529 模块接线速查表：自动曝光与白平衡（MSP-EXP430F5529LP LaunchPad · R08-004） |
| [r08-msp430f5529-wiring-005.md](./r08-msp430f5529-wiring-005.md) | 模块接线 | msp430f5529 | 显示接口与图形：帧缓冲双缓冲与撕裂 | MSP430F5529 模块接线速查表：帧缓冲双缓冲与撕裂（MSP430F5529（80-pin LQFP） · R08-005） |
| [r08-msp430f5529-toolchain-001.md](./r08-msp430f5529-toolchain-001.md) | 工具链命令 | msp430f5529 | 音频接口与采集：音频采样率换算 | MSP430F5529 工具链命令速查表：音频采样率换算（MSP430F5529 LaunchPad 侧排针 · R08-001） |
| [r08-msp430f5529-toolchain-002.md](./r08-msp430f5529-toolchain-002.md) | 工具链命令 | msp430f5529 | 摄像头采集与接口：摄像头供电与去耦 | MSP430F5529 工具链命令速查表：摄像头供电与去耦（MSP430F5529 USB 板 · R08-002） |
| [r08-msp430f5529-toolchain-003.md](./r08-msp430f5529-toolchain-003.md) | 工具链命令 | msp430f5529 | 显示接口与图形：显示电源上电时序 | MSP430F5529 工具链命令速查表：显示电源上电时序（MSP-EXP430F5529LP LaunchPad · R08-003） |
| [r08-msp430f5529-toolchain-004.md](./r08-msp430f5529-toolchain-004.md) | 工具链命令 | msp430f5529 | 边缘 AI 推理与加速：关键词唤醒 KWS | MSP430F5529 工具链命令速查表：关键词唤醒 KWS（MSP430F5529（80-pin LQFP） · R08-004） |
| [r08-msp430f5529-toolchain-005.md](./r08-msp430f5529-toolchain-005.md) | 工具链命令 | msp430f5529 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | MSP430F5529 工具链命令速查表：SPI 屏 DMA 刷新（MSP430F5528 · R08-005） |
| [r08-msp430f5529-toolchain-006.md](./r08-msp430f5529-toolchain-006.md) | 工具链命令 | msp430f5529 | 音频接口与采集：音频缓冲欠载处理 | MSP430F5529 工具链命令速查表：音频缓冲欠载处理（MSP430F5529 LaunchPad 侧排针 · R08-006） |
| [r08-msp430f5529-error-001.md](./r08-msp430f5529-error-001.md) | 错误码 | msp430f5529 | 显示接口与图形：窗口叠加与透明色 | MSP430F5529 错误码速查表：窗口叠加与透明色（MSP430F5529 USB 板 · R08-001） |
| [r08-msp430f5529-error-002.md](./r08-msp430f5529-error-002.md) | 错误码 | msp430f5529 | 边缘 AI 推理与加速：内存带宽与推理 | MSP430F5529 错误码速查表：内存带宽与推理（MSP-EXP430F5529LP LaunchPad · R08-002） |
| [r08-msp430f5529-error-003.md](./r08-msp430f5529-error-003.md) | 错误码 | msp430f5529 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | MSP430F5529 错误码速查表：RGB565 颜色格式转换（MSP430F5529（80-pin LQFP） · R08-003） |
| [r08-msp430f5529-error-004.md](./r08-msp430f5529-error-004.md) | 错误码 | msp430f5529 | 音频接口与采集：音频回环测试方法 | MSP430F5529 错误码速查表：音频回环测试方法（MSP430F5528 · R08-004） |
| [r08-msp430f5529-error-005.md](./r08-msp430f5529-error-005.md) | 错误码 | msp430f5529 | 摄像头采集与接口：摄像头帧丢弃排查 | MSP430F5529 错误码速查表：摄像头帧丢弃排查（MSP430F5529 LaunchPad 侧排针 · R08-005） |
| [r08-msp430f5529-api-001.md](./r08-msp430f5529-api-001.md) | API 对照 | msp430f5529 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | MSP430F5529 API 对照速查表：OLED 对比度与偏压设置（MSP-EXP430F5529LP LaunchPad · R08-001） |
| [r08-msp430f5529-api-002.md](./r08-msp430f5529-api-002.md) | API 对照 | msp430f5529 | 音频接口与采集：麦克风增益与高通滤波 | MSP430F5529 API 对照速查表：麦克风增益与高通滤波（MSP430F5529（80-pin LQFP） · R08-002） |
| [r08-msp430f5529-api-003.md](./r08-msp430f5529-api-003.md) | API 对照 | msp430f5529 | 摄像头采集与接口：摄像头时钟干扰 | MSP430F5529 API 对照速查表：摄像头时钟干扰（MSP430F5528 · R08-003） |
| [r08-msp430f5529-api-004.md](./r08-msp430f5529-api-004.md) | API 对照 | msp430f5529 | 显示接口与图形：图形显示管线 | MSP430F5529 API 对照速查表：图形显示管线（MSP430F5529 LaunchPad 侧排针 · R08-004） |
| [r08-msp430f5529-api-005.md](./r08-msp430f5529-api-005.md) | API 对照 | msp430f5529 | 边缘 AI 推理与加速：推理功耗与散热 | MSP430F5529 API 对照速查表：推理功耗与散热（MSP430F5529 USB 板 · R08-005） |
| [r08-msp430f5529-api-006.md](./r08-msp430f5529-api-006.md) | API 对照 | msp430f5529 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | MSP430F5529 API 对照速查表：TFT 复位与上电时序（MSP-EXP430F5529LP LaunchPad · R08-006） |
| [r08-msp430f5529-porting-001.md](./r08-msp430f5529-porting-001.md) | 移植/验证 | msp430f5529 | 摄像头采集与接口：摄像头待机功耗 | MSP430F5529 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5529——摄像头待机功耗（MSP430F6xx → MSP430F5529 · R08-001） |
| [r08-msp430f5529-porting-002.md](./r08-msp430f5529-porting-002.md) | 移植/验证 | msp430f5529 | 显示接口与图形：显示撕裂与刷新同步 | MSP430F5529 移植/验证速查表：从 MSP430F5525 迁到 MSP430F5529——显示撕裂与刷新同步（MSP430F5525 → MSP430F5529 · R08-002） |
| [r08-msp430f5529-porting-003.md](./r08-msp430f5529-porting-003.md) | 移植/验证 | msp430f5529 | 边缘 AI 推理与加速：边缘模型存储与加载 | MSP430F5529 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F5529——边缘模型存储与加载（MSP430FR59xx → MSP430F5529 · R08-003） |
| [r08-msp430f5529-porting-004.md](./r08-msp430f5529-porting-004.md) | 移植/验证 | msp430f5529 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | MSP430F5529 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F5529——低功耗显示刷新策略（MSP430FR59xx → MSP430F5529 · R08-004） |
| [r08-msp430f5529-porting-005.md](./r08-msp430f5529-porting-005.md) | 移植/验证 | msp430f5529 | 音频接口与采集：音频 THD 测量 | MSP430F5529 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5529——音频 THD 测量（MSP430F6xx → MSP430F5529 · R08-005） |
| [r08-msp430f6xx-pinout-001.md](./r08-msp430f6xx-pinout-001.md) | 引脚映射 | msp430f6xx | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | MSP430F6xx 引脚映射速查表：SPI 屏片选与 DC 时序（MSP430F6736（100-pin） · R08-001） |
| [r08-msp430f6xx-pinout-002.md](./r08-msp430f6xx-pinout-002.md) | 引脚映射 | msp430f6xx | 音频接口与采集：定时器/PWM 音频时钟与采样率 | MSP430F6xx 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430F6726 · R08-002） |
| [r08-msp430f6xx-pinout-003.md](./r08-msp430f6xx-pinout-003.md) | 引脚映射 | msp430f6xx | 摄像头采集与接口：SPI/UART 摄像头模块时序 | MSP430F6xx 引脚映射速查表：SPI/UART 摄像头模块时序（MSP430F67641 · R08-003） |
| [r08-msp430f6xx-pinout-004.md](./r08-msp430f6xx-pinout-004.md) | 引脚映射 | msp430f6xx | 显示接口与图形：小尺寸 SPI 屏行场同步 | MSP430F6xx 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP430F6779 · R08-004） |
| [r08-msp430f6xx-pinout-005.md](./r08-msp430f6xx-pinout-005.md) | 引脚映射 | msp430f6xx | 边缘 AI 推理与加速：TinyML 模型量化 int8 | MSP430F6xx 引脚映射速查表：TinyML 模型量化 int8（MSP430F6xx 评估板 · R08-005） |
| [r08-msp430f6xx-pinout-006.md](./r08-msp430f6xx-pinout-006.md) | 引脚映射 | msp430f6xx | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | MSP430F6xx 引脚映射速查表：SPI 时钟频率与刷新率（MSP430F6736（100-pin） · R08-006） |
| [r08-msp430f6xx-pinout-007.md](./r08-msp430f6xx-pinout-007.md) | 引脚映射 | msp430f6xx | 音频接口与采集：PWM 音频位宽与占空比 | MSP430F6xx 引脚映射速查表：PWM 音频位宽与占空比（MSP430F6726 · R08-007） |
| [r08-msp430f6xx-pinout-008.md](./r08-msp430f6xx-pinout-008.md) | 引脚映射 | msp430f6xx | 摄像头采集与接口：摄像头串口链路 通道与速率 | MSP430F6xx 引脚映射速查表：摄像头串口链路 通道与速率（MSP430F67641 · R08-008） |
| [r08-msp430f6xx-pinout-009.md](./r08-msp430f6xx-pinout-009.md) | 引脚映射 | msp430f6xx | 显示接口与图形：SPI 屏初始化与通道核对 | MSP430F6xx 引脚映射速查表：SPI 屏初始化与通道核对（MSP430F6779 · R08-009） |
| [r08-msp430f6xx-pinout-010.md](./r08-msp430f6xx-pinout-010.md) | 引脚映射 | msp430f6xx | 边缘 AI 推理与加速：模型算子与内存规划 | MSP430F6xx 引脚映射速查表：模型算子与内存规划（MSP430F6xx 评估板 · R08-010） |
| [r08-msp430f6xx-pinout-011.md](./r08-msp430f6xx-pinout-011.md) | 引脚映射 | msp430f6xx | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | MSP430F6xx 引脚映射速查表：I2C OLED 地址与页刷新（MSP430F6736（100-pin） · R08-011） |
| [r08-msp430f6xx-periph-001.md](./r08-msp430f6xx-periph-001.md) | 外设/寄存器 | msp430f6xx | 摄像头采集与接口：摄像头模块时钟与帧同步 | MSP430F6xx 外设/寄存器速查表：摄像头模块时钟与帧同步（MSP430F6726 · R08-001） |
| [r08-msp430f6xx-periph-002.md](./r08-msp430f6xx-periph-002.md) | 外设/寄存器 | msp430f6xx | 显示接口与图形：小屏显示输出配置 | MSP430F6xx 外设/寄存器速查表：小屏显示输出配置（MSP430F67641 · R08-002） |
| [r08-msp430f6xx-periph-003.md](./r08-msp430f6xx-periph-003.md) | 外设/寄存器 | msp430f6xx | 边缘 AI 推理与加速：推理时延测量 | MSP430F6xx 外设/寄存器速查表：推理时延测量（MSP430F6779 · R08-003） |
| [r08-msp430f6xx-periph-004.md](./r08-msp430f6xx-periph-004.md) | 外设/寄存器 | msp430f6xx | SPI/I2C 屏与触摸：字库与位图存储布局 | MSP430F6xx 外设/寄存器速查表：字库与位图存储布局（MSP430F6xx 评估板 · R08-004） |
| [r08-msp430f6xx-periph-005.md](./r08-msp430f6xx-periph-005.md) | 外设/寄存器 | msp430f6xx | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | MSP430F6xx 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430F6736（100-pin） · R08-005） |
| [r08-msp430f6xx-periph-006.md](./r08-msp430f6xx-periph-006.md) | 外设/寄存器 | msp430f6xx | 摄像头采集与接口：帧缓冲与 DMA 采集 | MSP430F6xx 外设/寄存器速查表：帧缓冲与 DMA 采集（MSP430F6726 · R08-006） |
| [r08-msp430f6xx-periph-007.md](./r08-msp430f6xx-periph-007.md) | 外设/寄存器 | msp430f6xx | 显示接口与图形：显示图层与窗口裁剪 | MSP430F6xx 外设/寄存器速查表：显示图层与窗口裁剪（MSP430F67641 · R08-007） |
| [r08-msp430f6xx-periph-008.md](./r08-msp430f6xx-periph-008.md) | 外设/寄存器 | msp430f6xx | 边缘 AI 推理与加速：摄像头推理流水线 | MSP430F6xx 外设/寄存器速查表：摄像头推理流水线（MSP430F6779 · R08-008） |
| [r08-msp430f6xx-periph-009.md](./r08-msp430f6xx-periph-009.md) | 外设/寄存器 | msp430f6xx | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | MSP430F6xx 外设/寄存器速查表：LVGL 缓冲与刷新区域（MSP430F6xx 评估板 · R08-009） |
| [r08-msp430f6xx-periph-010.md](./r08-msp430f6xx-periph-010.md) | 外设/寄存器 | msp430f6xx | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | MSP430F6xx 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（MSP430F6736（100-pin） · R08-010） |
| [r08-msp430f6xx-periph-011.md](./r08-msp430f6xx-periph-011.md) | 外设/寄存器 | msp430f6xx | 摄像头采集与接口：JPEG 帧获取与解码 | MSP430F6xx 外设/寄存器速查表：JPEG 帧获取与解码（MSP430F6726 · R08-011） |
| [r08-msp430f6xx-wiring-001.md](./r08-msp430f6xx-wiring-001.md) | 模块接线 | msp430f6xx | 边缘 AI 推理与加速：CPU/TinyML 推理 | MSP430F6xx 模块接线速查表：CPU/TinyML 推理（MSP430F67641 · R08-001） |
| [r08-msp430f6xx-wiring-002.md](./r08-msp430f6xx-wiring-002.md) | 模块接线 | msp430f6xx | SPI/I2C 屏与触摸：背光 PWM 调光频率 | MSP430F6xx 模块接线速查表：背光 PWM 调光频率（MSP430F6779 · R08-002） |
| [r08-msp430f6xx-wiring-003.md](./r08-msp430f6xx-wiring-003.md) | 模块接线 | msp430f6xx | 音频接口与采集：ADC 麦克风采样与偏置 | MSP430F6xx 模块接线速查表：ADC 麦克风采样与偏置（MSP430F6xx 评估板 · R08-003） |
| [r08-msp430f6xx-wiring-004.md](./r08-msp430f6xx-wiring-004.md) | 模块接线 | msp430f6xx | 摄像头采集与接口：自动曝光与白平衡 | MSP430F6xx 模块接线速查表：自动曝光与白平衡（MSP430F6736（100-pin） · R08-004） |
| [r08-msp430f6xx-wiring-005.md](./r08-msp430f6xx-wiring-005.md) | 模块接线 | msp430f6xx | 显示接口与图形：帧缓冲双缓冲与撕裂 | MSP430F6xx 模块接线速查表：帧缓冲双缓冲与撕裂（MSP430F6726 · R08-005） |
| [r08-msp430f6xx-wiring-006.md](./r08-msp430f6xx-wiring-006.md) | 模块接线 | msp430f6xx | 边缘 AI 推理与加速：模型转换与校准集 | MSP430F6xx 模块接线速查表：模型转换与校准集（MSP430F67641 · R08-006） |
| [r08-msp430f6xx-wiring-007.md](./r08-msp430f6xx-wiring-007.md) | 模块接线 | msp430f6xx | SPI/I2C 屏与触摸：SPI 屏初始化序列 | MSP430F6xx 模块接线速查表：SPI 屏初始化序列（MSP430F6779 · R08-007） |
| [r08-msp430f6xx-toolchain-001.md](./r08-msp430f6xx-toolchain-001.md) | 工具链命令 | msp430f6xx | 音频接口与采集：音频采样率换算 | MSP430F6xx 工具链命令速查表：音频采样率换算（MSP430F6779 · R08-001） |
| [r08-msp430f6xx-toolchain-002.md](./r08-msp430f6xx-toolchain-002.md) | 工具链命令 | msp430f6xx | 摄像头采集与接口：摄像头供电与去耦 | MSP430F6xx 工具链命令速查表：摄像头供电与去耦（MSP430F6xx 评估板 · R08-002） |
| [r08-msp430f6xx-toolchain-003.md](./r08-msp430f6xx-toolchain-003.md) | 工具链命令 | msp430f6xx | 显示接口与图形：显示电源上电时序 | MSP430F6xx 工具链命令速查表：显示电源上电时序（MSP430F6736（100-pin） · R08-003） |
| [r08-msp430f6xx-toolchain-004.md](./r08-msp430f6xx-toolchain-004.md) | 工具链命令 | msp430f6xx | 边缘 AI 推理与加速：关键词唤醒 KWS | MSP430F6xx 工具链命令速查表：关键词唤醒 KWS（MSP430F6726 · R08-004） |
| [r08-msp430f6xx-toolchain-005.md](./r08-msp430f6xx-toolchain-005.md) | 工具链命令 | msp430f6xx | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | MSP430F6xx 工具链命令速查表：SPI 屏 DMA 刷新（MSP430F67641 · R08-005） |
| [r08-msp430f6xx-toolchain-006.md](./r08-msp430f6xx-toolchain-006.md) | 工具链命令 | msp430f6xx | 音频接口与采集：音频缓冲欠载处理 | MSP430F6xx 工具链命令速查表：音频缓冲欠载处理（MSP430F6779 · R08-006） |
| [r08-msp430f6xx-toolchain-007.md](./r08-msp430f6xx-toolchain-007.md) | 工具链命令 | msp430f6xx | 摄像头采集与接口：排线长度与信号完整性 | MSP430F6xx 工具链命令速查表：排线长度与信号完整性（MSP430F6xx 评估板 · R08-007） |
| [r08-msp430f6xx-toolchain-008.md](./r08-msp430f6xx-toolchain-008.md) | 工具链命令 | msp430f6xx | 显示接口与图形：屏初始化命令序列 | MSP430F6xx 工具链命令速查表：屏初始化命令序列（MSP430F6736（100-pin） · R08-008） |
| [r08-msp430f6xx-error-001.md](./r08-msp430f6xx-error-001.md) | 错误码 | msp430f6xx | 显示接口与图形：窗口叠加与透明色 | MSP430F6xx 错误码速查表：窗口叠加与透明色（MSP430F6xx 评估板 · R08-001） |
| [r08-msp430f6xx-error-002.md](./r08-msp430f6xx-error-002.md) | 错误码 | msp430f6xx | 边缘 AI 推理与加速：内存带宽与推理 | MSP430F6xx 错误码速查表：内存带宽与推理（MSP430F6736（100-pin） · R08-002） |
| [r08-msp430f6xx-error-003.md](./r08-msp430f6xx-error-003.md) | 错误码 | msp430f6xx | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | MSP430F6xx 错误码速查表：RGB565 颜色格式转换（MSP430F6726 · R08-003） |
| [r08-msp430f6xx-error-004.md](./r08-msp430f6xx-error-004.md) | 错误码 | msp430f6xx | 音频接口与采集：音频回环测试方法 | MSP430F6xx 错误码速查表：音频回环测试方法（MSP430F67641 · R08-004） |
| [r08-msp430f6xx-error-005.md](./r08-msp430f6xx-error-005.md) | 错误码 | msp430f6xx | 摄像头采集与接口：摄像头帧丢弃排查 | MSP430F6xx 错误码速查表：摄像头帧丢弃排查（MSP430F6779 · R08-005） |
| [r08-msp430f6xx-error-006.md](./r08-msp430f6xx-error-006.md) | 错误码 | msp430f6xx | 显示接口与图形：显示色彩格式与色深 | MSP430F6xx 错误码速查表：显示色彩格式与色深（MSP430F6xx 评估板 · R08-006） |
| [r08-msp430f6xx-error-007.md](./r08-msp430f6xx-error-007.md) | 错误码 | msp430f6xx | 边缘 AI 推理与加速：双缓冲采集推理 | MSP430F6xx 错误码速查表：双缓冲采集推理（MSP430F6736（100-pin） · R08-007） |
| [r08-msp430f6xx-api-001.md](./r08-msp430f6xx-api-001.md) | API 对照 | msp430f6xx | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | MSP430F6xx API 对照速查表：OLED 对比度与偏压设置（MSP430F6736（100-pin） · R08-001） |
| [r08-msp430f6xx-api-002.md](./r08-msp430f6xx-api-002.md) | API 对照 | msp430f6xx | 音频接口与采集：麦克风增益与高通滤波 | MSP430F6xx API 对照速查表：麦克风增益与高通滤波（MSP430F6726 · R08-002） |
| [r08-msp430f6xx-api-003.md](./r08-msp430f6xx-api-003.md) | API 对照 | msp430f6xx | 摄像头采集与接口：摄像头时钟干扰 | MSP430F6xx API 对照速查表：摄像头时钟干扰（MSP430F67641 · R08-003） |
| [r08-msp430f6xx-api-004.md](./r08-msp430f6xx-api-004.md) | API 对照 | msp430f6xx | 显示接口与图形：图形显示管线 | MSP430F6xx API 对照速查表：图形显示管线（MSP430F6779 · R08-004） |
| [r08-msp430f6xx-api-005.md](./r08-msp430f6xx-api-005.md) | API 对照 | msp430f6xx | 边缘 AI 推理与加速：推理功耗与散热 | MSP430F6xx API 对照速查表：推理功耗与散热（MSP430F6xx 评估板 · R08-005） |
| [r08-msp430f6xx-api-006.md](./r08-msp430f6xx-api-006.md) | API 对照 | msp430f6xx | SPI/I2C 屏与触摸：TFT 复位与上电时序 | MSP430F6xx API 对照速查表：TFT 复位与上电时序（MSP430F6736（100-pin） · R08-006） |
| [r08-msp430f6xx-porting-001.md](./r08-msp430f6xx-porting-001.md) | 移植/验证 | msp430f6xx | 摄像头采集与接口：摄像头待机功耗 | MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——摄像头待机功耗（MSP430F5529 → MSP430F6xx · R08-001） |
| [r08-msp430f6xx-porting-002.md](./r08-msp430f6xx-porting-002.md) | 移植/验证 | msp430f6xx | 显示接口与图形：显示撕裂与刷新同步 | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——显示撕裂与刷新同步（MSP430FR59xx → MSP430F6xx · R08-002） |
| [r08-msp430f6xx-porting-003.md](./r08-msp430f6xx-porting-003.md) | 移植/验证 | msp430f6xx | 边缘 AI 推理与加速：边缘模型存储与加载 | MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——边缘模型存储与加载（MSP430 工具与低功耗 → MSP430F6xx · R08-003） |
| [r08-msp430f6xx-porting-004.md](./r08-msp430f6xx-porting-004.md) | 移植/验证 | msp430f6xx | SPI/I2C 屏与触摸：低功耗显示刷新策略 | MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——低功耗显示刷新策略（MSP430FR59xx → MSP430F6xx · R08-004） |
| [r08-msp430f6xx-porting-005.md](./r08-msp430f6xx-porting-005.md) | 移植/验证 | msp430f6xx | 音频接口与采集：音频 THD 测量 | MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F6xx——音频 THD 测量（MSP430G2 LaunchPad → MSP430F6xx · R08-005） |
| [r08-msp430fr59-pinout-001.md](./r08-msp430fr59-pinout-001.md) | 引脚映射 | msp430fr59 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | MSP430FR59xx 引脚映射速查表：SPI 屏片选与 DC 时序（MSP430FR5969 · R08-001） |
| [r08-msp430fr59-pinout-002.md](./r08-msp430fr59-pinout-002.md) | 引脚映射 | msp430fr59 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | MSP430FR59xx 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430FR5994 · R08-002） |
| [r08-msp430fr59-pinout-003.md](./r08-msp430fr59-pinout-003.md) | 引脚映射 | msp430fr59 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | MSP430FR59xx 引脚映射速查表：SPI/UART 摄像头模块时序（MSP-EXP430FR5969 LaunchPad · R08-003） |
| [r08-msp430fr59-pinout-004.md](./r08-msp430fr59-pinout-004.md) | 引脚映射 | msp430fr59 | 显示接口与图形：小尺寸 SPI 屏行场同步 | MSP430FR59xx 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP430FR59691 · R08-004） |
| [r08-msp430fr59-pinout-005.md](./r08-msp430fr59-pinout-005.md) | 引脚映射 | msp430fr59 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | MSP430FR59xx 引脚映射速查表：TinyML 模型量化 int8（MSP430FR58xx · R08-005） |
| [r08-msp430fr59-periph-001.md](./r08-msp430fr59-periph-001.md) | 外设/寄存器 | msp430fr59 | 摄像头采集与接口：摄像头模块时钟与帧同步 | MSP430FR59xx 外设/寄存器速查表：摄像头模块时钟与帧同步（MSP430FR5994 · R08-001） |
| [r08-msp430fr59-periph-002.md](./r08-msp430fr59-periph-002.md) | 外设/寄存器 | msp430fr59 | 显示接口与图形：小屏显示输出配置 | MSP430FR59xx 外设/寄存器速查表：小屏显示输出配置（MSP-EXP430FR5969 LaunchPad · R08-002） |
| [r08-msp430fr59-periph-003.md](./r08-msp430fr59-periph-003.md) | 外设/寄存器 | msp430fr59 | 边缘 AI 推理与加速：推理时延测量 | MSP430FR59xx 外设/寄存器速查表：推理时延测量（MSP430FR59691 · R08-003） |
| [r08-msp430fr59-periph-004.md](./r08-msp430fr59-periph-004.md) | 外设/寄存器 | msp430fr59 | SPI/I2C 屏与触摸：字库与位图存储布局 | MSP430FR59xx 外设/寄存器速查表：字库与位图存储布局（MSP430FR58xx · R08-004） |
| [r08-msp430fr59-periph-005.md](./r08-msp430fr59-periph-005.md) | 外设/寄存器 | msp430fr59 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | MSP430FR59xx 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430FR5969 · R08-005） |
| [r08-msp430fr59-wiring-001.md](./r08-msp430fr59-wiring-001.md) | 模块接线 | msp430fr59 | 边缘 AI 推理与加速：CPU/TinyML 推理 | MSP430FR59xx 模块接线速查表：CPU/TinyML 推理（MSP-EXP430FR5969 LaunchPad · R08-001） |
| [r08-msp430fr59-wiring-002.md](./r08-msp430fr59-wiring-002.md) | 模块接线 | msp430fr59 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | MSP430FR59xx 模块接线速查表：背光 PWM 调光频率（MSP430FR59691 · R08-002） |
| [r08-msp430fr59-wiring-003.md](./r08-msp430fr59-wiring-003.md) | 模块接线 | msp430fr59 | 音频接口与采集：ADC 麦克风采样与偏置 | MSP430FR59xx 模块接线速查表：ADC 麦克风采样与偏置（MSP430FR58xx · R08-003） |
| [r08-msp430fr59-toolchain-001.md](./r08-msp430fr59-toolchain-001.md) | 工具链命令 | msp430fr59 | 音频接口与采集：音频采样率换算 | MSP430FR59xx 工具链命令速查表：音频采样率换算（MSP430FR59691 · R08-001） |
| [r08-msp430fr59-toolchain-002.md](./r08-msp430fr59-toolchain-002.md) | 工具链命令 | msp430fr59 | 摄像头采集与接口：摄像头供电与去耦 | MSP430FR59xx 工具链命令速查表：摄像头供电与去耦（MSP430FR58xx · R08-002） |
| [r08-msp430fr59-toolchain-003.md](./r08-msp430fr59-toolchain-003.md) | 工具链命令 | msp430fr59 | 显示接口与图形：显示电源上电时序 | MSP430FR59xx 工具链命令速查表：显示电源上电时序（MSP430FR5969 · R08-003） |
| [r08-msp430fr59-error-001.md](./r08-msp430fr59-error-001.md) | 错误码 | msp430fr59 | 显示接口与图形：窗口叠加与透明色 | MSP430FR59xx 错误码速查表：窗口叠加与透明色（MSP430FR58xx · R08-001） |
| [r08-msp430fr59-error-002.md](./r08-msp430fr59-error-002.md) | 错误码 | msp430fr59 | 边缘 AI 推理与加速：内存带宽与推理 | MSP430FR59xx 错误码速查表：内存带宽与推理（MSP430FR5969 · R08-002） |
| [r08-msp430fr59-error-003.md](./r08-msp430fr59-error-003.md) | 错误码 | msp430fr59 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | MSP430FR59xx 错误码速查表：RGB565 颜色格式转换（MSP430FR5994 · R08-003） |
| [r08-msp430fr59-api-001.md](./r08-msp430fr59-api-001.md) | API 对照 | msp430fr59 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | MSP430FR59xx API 对照速查表：OLED 对比度与偏压设置（MSP430FR5969 · R08-001） |
| [r08-msp430fr59-api-002.md](./r08-msp430fr59-api-002.md) | API 对照 | msp430fr59 | 音频接口与采集：麦克风增益与高通滤波 | MSP430FR59xx API 对照速查表：麦克风增益与高通滤波（MSP430FR5994 · R08-002） |
| [r08-msp430fr59-api-003.md](./r08-msp430fr59-api-003.md) | API 对照 | msp430fr59 | 摄像头采集与接口：摄像头时钟干扰 | MSP430FR59xx API 对照速查表：摄像头时钟干扰（MSP-EXP430FR5969 LaunchPad · R08-003） |
| [r08-msp430fr59-porting-001.md](./r08-msp430fr59-porting-001.md) | 移植/验证 | msp430fr59 | 摄像头采集与接口：摄像头待机功耗 | MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——摄像头待机功耗（MSP430F6xx → MSP430FR59xx · R08-001） |
| [r08-msp430fr59-porting-002.md](./r08-msp430fr59-porting-002.md) | 移植/验证 | msp430fr59 | 显示接口与图形：显示撕裂与刷新同步 | MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——显示撕裂与刷新同步（MSP430F6xx → MSP430FR59xx · R08-002） |
| [r08-msp430fr59-porting-003.md](./r08-msp430fr59-porting-003.md) | 移植/验证 | msp430fr59 | 边缘 AI 推理与加速：边缘模型存储与加载 | MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——边缘模型存储与加载（MSP430F6xx → MSP430FR59xx · R08-003） |
| [r08-msp430g2-pinout-001.md](./r08-msp430g2-pinout-001.md) | 引脚映射 | msp430g2 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | MSP430G2 LaunchPad 引脚映射速查表：SPI 屏片选与 DC 时序（MSP-EXP430G2ET（MSP430G2553） · R08-001） |
| [r08-msp430g2-pinout-002.md](./r08-msp430g2-pinout-002.md) | 引脚映射 | msp430g2 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | MSP430G2 LaunchPad 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430G2553（DIP-20） · R08-002） |
| [r08-msp430g2-pinout-003.md](./r08-msp430g2-pinout-003.md) | 引脚映射 | msp430g2 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | MSP430G2 LaunchPad 引脚映射速查表：SPI/UART 摄像头模块时序（MSP430G2452 · R08-003） |
| [r08-msp430g2-pinout-004.md](./r08-msp430g2-pinout-004.md) | 引脚映射 | msp430g2 | 显示接口与图形：小尺寸 SPI 屏行场同步 | MSP430G2 LaunchPad 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP430G2231 · R08-004） |
| [r08-msp430g2-pinout-005.md](./r08-msp430g2-pinout-005.md) | 引脚映射 | msp430g2 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | MSP430G2 LaunchPad 引脚映射速查表：TinyML 模型量化 int8（MSP430G2955 · R08-005） |
| [r08-msp430g2-pinout-006.md](./r08-msp430g2-pinout-006.md) | 引脚映射 | msp430g2 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | MSP430G2 LaunchPad 引脚映射速查表：SPI 时钟频率与刷新率（MSP-EXP430G2ET（MSP430G2553） · R08-006） |
| [r08-msp430g2-pinout-007.md](./r08-msp430g2-pinout-007.md) | 引脚映射 | msp430g2 | 音频接口与采集：PWM 音频位宽与占空比 | MSP430G2 LaunchPad 引脚映射速查表：PWM 音频位宽与占空比（MSP430G2553（DIP-20） · R08-007） |
| [r08-msp430g2-pinout-008.md](./r08-msp430g2-pinout-008.md) | 引脚映射 | msp430g2 | 摄像头采集与接口：摄像头串口链路 通道与速率 | MSP430G2 LaunchPad 引脚映射速查表：摄像头串口链路 通道与速率（MSP430G2452 · R08-008） |
| [r08-msp430g2-pinout-009.md](./r08-msp430g2-pinout-009.md) | 引脚映射 | msp430g2 | 显示接口与图形：SPI 屏初始化与通道核对 | MSP430G2 LaunchPad 引脚映射速查表：SPI 屏初始化与通道核对（MSP430G2231 · R08-009） |
| [r08-msp430g2-pinout-010.md](./r08-msp430g2-pinout-010.md) | 引脚映射 | msp430g2 | 边缘 AI 推理与加速：模型算子与内存规划 | MSP430G2 LaunchPad 引脚映射速查表：模型算子与内存规划（MSP430G2955 · R08-010） |
| [r08-msp430g2-pinout-011.md](./r08-msp430g2-pinout-011.md) | 引脚映射 | msp430g2 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | MSP430G2 LaunchPad 引脚映射速查表：I2C OLED 地址与页刷新（MSP-EXP430G2ET（MSP430G2553） · R08-011） |
| [r08-msp430g2-periph-001.md](./r08-msp430g2-periph-001.md) | 外设/寄存器 | msp430g2 | 摄像头采集与接口：摄像头模块时钟与帧同步 | MSP430G2 LaunchPad 外设/寄存器速查表：摄像头模块时钟与帧同步（MSP430G2553（DIP-20） · R08-001） |
| [r08-msp430g2-periph-002.md](./r08-msp430g2-periph-002.md) | 外设/寄存器 | msp430g2 | 显示接口与图形：小屏显示输出配置 | MSP430G2 LaunchPad 外设/寄存器速查表：小屏显示输出配置（MSP430G2452 · R08-002） |
| [r08-msp430g2-periph-003.md](./r08-msp430g2-periph-003.md) | 外设/寄存器 | msp430g2 | 边缘 AI 推理与加速：推理时延测量 | MSP430G2 LaunchPad 外设/寄存器速查表：推理时延测量（MSP430G2231 · R08-003） |
| [r08-msp430g2-periph-004.md](./r08-msp430g2-periph-004.md) | 外设/寄存器 | msp430g2 | SPI/I2C 屏与触摸：字库与位图存储布局 | MSP430G2 LaunchPad 外设/寄存器速查表：字库与位图存储布局（MSP430G2955 · R08-004） |
| [r08-msp430g2-periph-005.md](./r08-msp430g2-periph-005.md) | 外设/寄存器 | msp430g2 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | MSP430G2 LaunchPad 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP-EXP430G2ET（MSP430G2553） · R08-005） |
| [r08-msp430g2-periph-006.md](./r08-msp430g2-periph-006.md) | 外设/寄存器 | msp430g2 | 摄像头采集与接口：帧缓冲与缓冲读取 | MSP430G2 LaunchPad 外设/寄存器速查表：帧缓冲与缓冲读取（MSP430G2553（DIP-20） · R08-006） |
| [r08-msp430g2-periph-007.md](./r08-msp430g2-periph-007.md) | 外设/寄存器 | msp430g2 | 显示接口与图形：显示图层与窗口裁剪 | MSP430G2 LaunchPad 外设/寄存器速查表：显示图层与窗口裁剪（MSP430G2452 · R08-007） |
| [r08-msp430g2-periph-008.md](./r08-msp430g2-periph-008.md) | 外设/寄存器 | msp430g2 | 边缘 AI 推理与加速：摄像头推理流水线 | MSP430G2 LaunchPad 外设/寄存器速查表：摄像头推理流水线（MSP430G2231 · R08-008） |
| [r08-msp430g2-periph-009.md](./r08-msp430g2-periph-009.md) | 外设/寄存器 | msp430g2 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | MSP430G2 LaunchPad 外设/寄存器速查表：LVGL 缓冲与刷新区域（MSP430G2955 · R08-009） |
| [r08-msp430g2-periph-010.md](./r08-msp430g2-periph-010.md) | 外设/寄存器 | msp430g2 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | MSP430G2 LaunchPad 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（MSP-EXP430G2ET（MSP430G2553） · R08-010） |
| [r08-msp430g2-periph-011.md](./r08-msp430g2-periph-011.md) | 外设/寄存器 | msp430g2 | 摄像头采集与接口：JPEG 帧获取与解码 | MSP430G2 LaunchPad 外设/寄存器速查表：JPEG 帧获取与解码（MSP430G2553（DIP-20） · R08-011） |
| [r08-msp430g2-wiring-001.md](./r08-msp430g2-wiring-001.md) | 模块接线 | msp430g2 | 边缘 AI 推理与加速：CPU/TinyML 推理 | MSP430G2 LaunchPad 模块接线速查表：CPU/TinyML 推理（MSP430G2452 · R08-001） |
| [r08-msp430g2-wiring-002.md](./r08-msp430g2-wiring-002.md) | 模块接线 | msp430g2 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | MSP430G2 LaunchPad 模块接线速查表：背光 PWM 调光频率（MSP430G2231 · R08-002） |
| [r08-msp430g2-wiring-003.md](./r08-msp430g2-wiring-003.md) | 模块接线 | msp430g2 | 音频接口与采集：ADC 麦克风采样与偏置 | MSP430G2 LaunchPad 模块接线速查表：ADC 麦克风采样与偏置（MSP430G2955 · R08-003） |
| [r08-msp430g2-wiring-004.md](./r08-msp430g2-wiring-004.md) | 模块接线 | msp430g2 | 摄像头采集与接口：自动曝光与白平衡 | MSP430G2 LaunchPad 模块接线速查表：自动曝光与白平衡（MSP-EXP430G2ET（MSP430G2553） · R08-004） |
| [r08-msp430g2-wiring-005.md](./r08-msp430g2-wiring-005.md) | 模块接线 | msp430g2 | 显示接口与图形：帧缓冲双缓冲与撕裂 | MSP430G2 LaunchPad 模块接线速查表：帧缓冲双缓冲与撕裂（MSP430G2553（DIP-20） · R08-005） |
| [r08-msp430g2-wiring-006.md](./r08-msp430g2-wiring-006.md) | 模块接线 | msp430g2 | 边缘 AI 推理与加速：模型转换与校准集 | MSP430G2 LaunchPad 模块接线速查表：模型转换与校准集（MSP430G2452 · R08-006） |
| [r08-msp430g2-wiring-007.md](./r08-msp430g2-wiring-007.md) | 模块接线 | msp430g2 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | MSP430G2 LaunchPad 模块接线速查表：SPI 屏初始化序列（MSP430G2231 · R08-007） |
| [r08-msp430g2-toolchain-001.md](./r08-msp430g2-toolchain-001.md) | 工具链命令 | msp430g2 | 音频接口与采集：音频采样率换算 | MSP430G2 LaunchPad 工具链命令速查表：音频采样率换算（MSP430G2231 · R08-001） |
| [r08-msp430g2-toolchain-002.md](./r08-msp430g2-toolchain-002.md) | 工具链命令 | msp430g2 | 摄像头采集与接口：摄像头供电与去耦 | MSP430G2 LaunchPad 工具链命令速查表：摄像头供电与去耦（MSP430G2955 · R08-002） |
| [r08-msp430g2-toolchain-003.md](./r08-msp430g2-toolchain-003.md) | 工具链命令 | msp430g2 | 显示接口与图形：显示电源上电时序 | MSP430G2 LaunchPad 工具链命令速查表：显示电源上电时序（MSP-EXP430G2ET（MSP430G2553） · R08-003） |
| [r08-msp430g2-toolchain-004.md](./r08-msp430g2-toolchain-004.md) | 工具链命令 | msp430g2 | 边缘 AI 推理与加速：关键词唤醒 KWS | MSP430G2 LaunchPad 工具链命令速查表：关键词唤醒 KWS（MSP430G2553（DIP-20） · R08-004） |
| [r08-msp430g2-toolchain-005.md](./r08-msp430g2-toolchain-005.md) | 工具链命令 | msp430g2 | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | MSP430G2 LaunchPad 工具链命令速查表：SPI 屏 单字节轮询刷新（MSP430G2452 · R08-005） |
| [r08-msp430g2-toolchain-006.md](./r08-msp430g2-toolchain-006.md) | 工具链命令 | msp430g2 | 音频接口与采集：音频缓冲欠载处理 | MSP430G2 LaunchPad 工具链命令速查表：音频缓冲欠载处理（MSP430G2231 · R08-006） |
| [r08-msp430g2-toolchain-007.md](./r08-msp430g2-toolchain-007.md) | 工具链命令 | msp430g2 | 摄像头采集与接口：排线长度与信号完整性 | MSP430G2 LaunchPad 工具链命令速查表：排线长度与信号完整性（MSP430G2955 · R08-007） |
| [r08-msp430g2-toolchain-008.md](./r08-msp430g2-toolchain-008.md) | 工具链命令 | msp430g2 | 显示接口与图形：屏初始化命令序列 | MSP430G2 LaunchPad 工具链命令速查表：屏初始化命令序列（MSP-EXP430G2ET（MSP430G2553） · R08-008） |
| [r08-msp430g2-error-001.md](./r08-msp430g2-error-001.md) | 错误码 | msp430g2 | 显示接口与图形：窗口叠加与透明色 | MSP430G2 LaunchPad 错误码速查表：窗口叠加与透明色（MSP430G2955 · R08-001） |
| [r08-msp430g2-error-002.md](./r08-msp430g2-error-002.md) | 错误码 | msp430g2 | 边缘 AI 推理与加速：内存带宽与推理 | MSP430G2 LaunchPad 错误码速查表：内存带宽与推理（MSP-EXP430G2ET（MSP430G2553） · R08-002） |
| [r08-msp430g2-error-003.md](./r08-msp430g2-error-003.md) | 错误码 | msp430g2 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | MSP430G2 LaunchPad 错误码速查表：RGB565 颜色格式转换（MSP430G2553（DIP-20） · R08-003） |
| [r08-msp430g2-error-004.md](./r08-msp430g2-error-004.md) | 错误码 | msp430g2 | 音频接口与采集：音频回环测试方法 | MSP430G2 LaunchPad 错误码速查表：音频回环测试方法（MSP430G2452 · R08-004） |
| [r08-msp430g2-error-005.md](./r08-msp430g2-error-005.md) | 错误码 | msp430g2 | 摄像头采集与接口：摄像头帧丢弃排查 | MSP430G2 LaunchPad 错误码速查表：摄像头帧丢弃排查（MSP430G2231 · R08-005） |
| [r08-msp430g2-error-006.md](./r08-msp430g2-error-006.md) | 错误码 | msp430g2 | 显示接口与图形：显示色彩格式与色深 | MSP430G2 LaunchPad 错误码速查表：显示色彩格式与色深（MSP430G2955 · R08-006） |
| [r08-msp430g2-error-007.md](./r08-msp430g2-error-007.md) | 错误码 | msp430g2 | 边缘 AI 推理与加速：双缓冲采集推理 | MSP430G2 LaunchPad 错误码速查表：双缓冲采集推理（MSP-EXP430G2ET（MSP430G2553） · R08-007） |
| [r08-msp430g2-api-001.md](./r08-msp430g2-api-001.md) | API 对照 | msp430g2 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | MSP430G2 LaunchPad API 对照速查表：OLED 对比度与偏压设置（MSP-EXP430G2ET（MSP430G2553） · R08-001） |
| [r08-msp430g2-api-002.md](./r08-msp430g2-api-002.md) | API 对照 | msp430g2 | 音频接口与采集：麦克风增益与高通滤波 | MSP430G2 LaunchPad API 对照速查表：麦克风增益与高通滤波（MSP430G2553（DIP-20） · R08-002） |
| [r08-msp430g2-api-003.md](./r08-msp430g2-api-003.md) | API 对照 | msp430g2 | 摄像头采集与接口：摄像头时钟干扰 | MSP430G2 LaunchPad API 对照速查表：摄像头时钟干扰（MSP430G2452 · R08-003） |
| [r08-msp430g2-api-004.md](./r08-msp430g2-api-004.md) | API 对照 | msp430g2 | 显示接口与图形：图形显示管线 | MSP430G2 LaunchPad API 对照速查表：图形显示管线（MSP430G2231 · R08-004） |
| [r08-msp430g2-api-005.md](./r08-msp430g2-api-005.md) | API 对照 | msp430g2 | 边缘 AI 推理与加速：推理功耗与散热 | MSP430G2 LaunchPad API 对照速查表：推理功耗与散热（MSP430G2955 · R08-005） |
| [r08-msp430g2-api-006.md](./r08-msp430g2-api-006.md) | API 对照 | msp430g2 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | MSP430G2 LaunchPad API 对照速查表：TFT 复位与上电时序（MSP-EXP430G2ET（MSP430G2553） · R08-006） |
| [r08-msp430g2-porting-001.md](./r08-msp430g2-porting-001.md) | 移植/验证 | msp430g2 | 摄像头采集与接口：摄像头待机功耗 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——摄像头待机功耗（MSP430F6xx → MSP430G2 LaunchPad · R08-001） |
| [r08-msp430g2-porting-002.md](./r08-msp430g2-porting-002.md) | 移植/验证 | msp430g2 | 显示接口与图形：显示撕裂与刷新同步 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——显示撕裂与刷新同步（MSP430FR59xx → MSP430G2 LaunchPad · R08-002） |
| [r08-msp430g2-porting-003.md](./r08-msp430g2-porting-003.md) | 移植/验证 | msp430g2 | 边缘 AI 推理与加速：边缘模型存储与加载 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——边缘模型存储与加载（MSP430FR59xx → MSP430G2 LaunchPad · R08-003） |
| [r08-msp430g2-porting-004.md](./r08-msp430g2-porting-004.md) | 移植/验证 | msp430g2 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——低功耗显示刷新策略（MSP430FR59xx → MSP430G2 LaunchPad · R08-004） |
| [r08-msp430g2-porting-005.md](./r08-msp430g2-porting-005.md) | 移植/验证 | msp430g2 | 音频接口与采集：音频 THD 测量 | MSP430G2 LaunchPad 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430G2 LaunchPad——音频 THD 测量（MSP430 工具与低功耗 → MSP430G2 LaunchPad · R08-005） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
