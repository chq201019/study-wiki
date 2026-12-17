---
title: "8051 硬件速查表（R01）"
sidebar_label: "8051"
---

# 8051 硬件速查表（R01）

> 本组共 250 张速查表，覆盖 5 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| classic51（经典 8051） | 45 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 7、错误码 5、API 对照 4、移植/验证 4 |
| stc89（STC89） | 55 | 引脚映射 12、外设/寄存器 12、模块接线 5、工具链命令 9、错误码 7、API 对照 6、移植/验证 4 |
| stc15（STC15） | 55 | 引脚映射 12、外设/寄存器 12、模块接线 6、工具链命令 9、错误码 7、API 对照 5、移植/验证 4 |
| stc8（STC8） | 65 | 引脚映射 15、外设/寄存器 15、模块接线 6、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| mcs51-toolchain（8051 工具链与下载） | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 3、移植/验证 3 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-classic51-api-001.md](./r01-classic51-api-001.md) | API 对照 | 经典 8051 | 经典 8051 API 对照速查表：UART 初始化/发送（AT89C51 · R01-001） |
| [r01-classic51-api-002.md](./r01-classic51-api-002.md) | API 对照 | 经典 8051 | 经典 8051 API 对照速查表：端口定义/输出（AT89S52 · R01-002） |
| [r01-classic51-api-003.md](./r01-classic51-api-003.md) | API 对照 | 经典 8051 | 经典 8051 API 对照速查表：UART 接收中断（STC89C52RC · R01-003） |
| [r01-classic51-api-004.md](./r01-classic51-api-004.md) | API 对照 | 经典 8051 | 经典 8051 API 对照速查表：EEPROM/IAP 读写（P89V51RD2 · R01-004） |
| [r01-classic51-error-001.md](./r01-classic51-error-001.md) | 错误码 | 经典 8051 | 经典 8051 错误码速查表：WARNING L1: UNRESOLVED EXTERNAL SY…（AT89C51 · R01-001） |
| [r01-classic51-error-002.md](./r01-classic51-error-002.md) | 错误码 | 经典 8051 | 经典 8051 错误码速查表：串口乱码/无法通信（AT89S52 · R01-002） |
| [r01-classic51-error-003.md](./r01-classic51-error-003.md) | 错误码 | 经典 8051 | 经典 8051 错误码速查表：定时器周期或波特率偏差很大（STC89C52RC · R01-003） |
| [r01-classic51-error-004.md](./r01-classic51-error-004.md) | 错误码 | 经典 8051 | 经典 8051 错误码速查表：Keil 错误 C129: missing ';' before .…（P89V51RD2 · R01-004） |
| [r01-classic51-error-005.md](./r01-classic51-error-005.md) | 错误码 | 经典 8051 | 经典 8051 错误码速查表：ADC 值不准/跳动（STC15/8）（AT89C51 · R01-005） |
| [r01-classic51-periph-001.md](./r01-classic51-periph-001.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：定时器 2（AT89C51 · R01-001） |
| [r01-classic51-periph-002.md](./r01-classic51-periph-002.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：电源管理 / 时钟（AT89S52 · R01-002） |
| [r01-classic51-periph-003.md](./r01-classic51-periph-003.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：ADC（STC15/8 等）（STC89C52RC · R01-003） |
| [r01-classic51-periph-004.md](./r01-classic51-periph-004.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：UART 串口（P89V51RD2 · R01-004） |
| [r01-classic51-periph-005.md](./r01-classic51-periph-005.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：PCA/PWM（AT89C51 · R01-005） |
| [r01-classic51-periph-006.md](./r01-classic51-periph-006.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：定时器 2（AT89S52 · R01-006） |
| [r01-classic51-periph-007.md](./r01-classic51-periph-007.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：ADC（STC15/STC8）（STC89C52RC · R01-007） |
| [r01-classic51-periph-008.md](./r01-classic51-periph-008.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：PCA/PWM（P89V51RD2 · R01-008） |
| [r01-classic51-periph-009.md](./r01-classic51-periph-009.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：ADC（STC15/STC8）（AT89C51 · R01-009） |
| [r01-classic51-periph-010.md](./r01-classic51-periph-010.md) | 外设/寄存器 | 经典 8051 | 经典 8051 外设/寄存器速查表：STC 下载与选项（AT89S52 · R01-010） |
| [r01-classic51-pinout-001.md](./r01-classic51-pinout-001.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：电源与去耦（经典 8051）（AT89C51 · R01-001） |
| [r01-classic51-pinout-002.md](./r01-classic51-pinout-002.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：P3.2（AT89S52 · R01-002） |
| [r01-classic51-pinout-003.md](./r01-classic51-pinout-003.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：ADC/PWM（型号差异）（STC89C52RC · R01-003） |
| [r01-classic51-pinout-004.md](./r01-classic51-pinout-004.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：P3.1（P89V51RD2 · R01-004） |
| [r01-classic51-pinout-005.md](./r01-classic51-pinout-005.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：ALE / PSEN（AT89C51 · R01-005） |
| [r01-classic51-pinout-006.md](./r01-classic51-pinout-006.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：P3.2（AT89S52 · R01-006） |
| [r01-classic51-pinout-007.md](./r01-classic51-pinout-007.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：PWM/定时器资源（经典 8051）（STC89C52RC · R01-007） |
| [r01-classic51-pinout-008.md](./r01-classic51-pinout-008.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：ADC/模拟输入（经典 8051）（P89V51RD2 · R01-008） |
| [r01-classic51-pinout-009.md](./r01-classic51-pinout-009.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：ADC/PWM（型号差异）（AT89C51 · R01-009） |
| [r01-classic51-pinout-010.md](./r01-classic51-pinout-010.md) | 引脚映射 | 经典 8051 | 经典 8051 引脚映射速查表：串口/总线默认引脚（经典 8051）（AT89S52 · R01-010） |
| [r01-classic51-porting-001.md](./r01-classic51-porting-001.md) | 移植/验证 | 经典 8051 | 经典 8051 移植/验证速查表：从 经典 8051 迁到 STC89：GPIO 与引脚映射（AT89C51 · R01-001） |
| [r01-classic51-porting-002.md](./r01-classic51-porting-002.md) | 移植/验证 | 经典 8051 | 经典 8051 移植/验证速查表：从 STC8 迁到 STM32F1：时钟与延时（AT89S52 · R01-002） |
| [r01-classic51-porting-003.md](./r01-classic51-porting-003.md) | 移植/验证 | 经典 8051 | 经典 8051 移植/验证速查表：从 经典 8051 迁到 STC89：UART/I2C/SPI 外设（STC89C52RC · R01-003） |
| [r01-classic51-porting-004.md](./r01-classic51-porting-004.md) | 移植/验证 | 经典 8051 | 经典 8051 移植/验证速查表：从 STC89 迁到 STC15：中断与定时器（P89V51RD2 · R01-004） |
| [r01-classic51-toolchain-001.md](./r01-classic51-toolchain-001.md) | 工具链命令 | 经典 8051 | 经典 8051 工具链命令速查表：串口监控（AT89C51 · R01-001） |
| [r01-classic51-toolchain-002.md](./r01-classic51-toolchain-002.md) | 工具链命令 | 经典 8051 | 经典 8051 工具链命令速查表：stcgal 下载（AT89S52 · R01-002） |
| [r01-classic51-toolchain-003.md](./r01-classic51-toolchain-003.md) | 工具链命令 | 经典 8051 | 经典 8051 工具链命令速查表：查看代码/RAM 使用（STC89C52RC · R01-003） |
| [r01-classic51-toolchain-004.md](./r01-classic51-toolchain-004.md) | 工具链命令 | 经典 8051 | 经典 8051 工具链命令速查表：固件下载排错流程（P89V51RD2 · R01-004） |
| [r01-classic51-toolchain-005.md](./r01-classic51-toolchain-005.md) | 工具链命令 | 经典 8051 | 经典 8051 工具链命令速查表：printf/串口调试（AT89C51 · R01-005） |
| [r01-classic51-toolchain-006.md](./r01-classic51-toolchain-006.md) | 工具链命令 | 经典 8051 | 经典 8051 工具链命令速查表：SDCC 编译选项（AT89S52 · R01-006） |
| [r01-classic51-toolchain-007.md](./r01-classic51-toolchain-007.md) | 工具链命令 | 经典 8051 | 经典 8051 工具链命令速查表：选项字节/熔丝（STC89C52RC · R01-007） |
| [r01-classic51-wiring-001.md](./r01-classic51-wiring-001.md) | 模块接线 | 经典 8051 | 经典 8051 模块接线速查表：ESP8266 ESP-01（AT）（AT89C51 · R01-001） |
| [r01-classic51-wiring-002.md](./r01-classic51-wiring-002.md) | 模块接线 | 经典 8051 | 经典 8051 模块接线速查表：GPS NEO-6M（AT89S52 · R01-002） |
| [r01-classic51-wiring-003.md](./r01-classic51-wiring-003.md) | 模块接线 | 经典 8051 | 经典 8051 模块接线速查表：24C02 EEPROM（STC89C52RC · R01-003） |
| [r01-classic51-wiring-004.md](./r01-classic51-wiring-004.md) | 模块接线 | 经典 8051 | 经典 8051 模块接线速查表：ESP8266 ESP-01（AT）（P89V51RD2 · R01-004） |
| [r01-classic51-wiring-005.md](./r01-classic51-wiring-005.md) | 模块接线 | 经典 8051 | 经典 8051 模块接线速查表：I2C OLED SSD1306（软件 I2C）（AT89C51 · R01-005） |
| [r01-mcs51-toolchain-api-001.md](./r01-mcs51-toolchain-api-001.md) | API 对照 | 8051 工具链与下载 | 8051 工具链与下载 API 对照速查表：定时器中断 ISR（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-001） |
| [r01-mcs51-toolchain-api-002.md](./r01-mcs51-toolchain-api-002.md) | API 对照 | 8051 工具链与下载 | 8051 工具链与下载 API 对照速查表：定时器中断 ISR（Keil C51 / SDCC / STC-ISP · R01-002） |
| [r01-mcs51-toolchain-api-003.md](./r01-mcs51-toolchain-api-003.md) | API 对照 | 8051 工具链与下载 | 8051 工具链与下载 API 对照速查表：Keil 中断嵌套/优先级（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-003） |
| [r01-mcs51-toolchain-error-001.md](./r01-mcs51-toolchain-error-001.md) | 错误码 | 8051 工具链与下载 | 8051 工具链与下载 错误码速查表：串口乱码/无法通信（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-001） |
| [r01-mcs51-toolchain-error-002.md](./r01-mcs51-toolchain-error-002.md) | 错误码 | 8051 工具链与下载 | 8051 工具链与下载 错误码速查表：STC15/STC8 PWM 无输出/频率不对（Keil C51 / SDCC / STC-ISP · R01-002） |
| [r01-mcs51-toolchain-error-003.md](./r01-mcs51-toolchain-error-003.md) | 错误码 | 8051 工具链与下载 | 8051 工具链与下载 错误码速查表：P0 口输出高电平异常/驱动能力不足（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-003） |
| [r01-mcs51-toolchain-error-004.md](./r01-mcs51-toolchain-error-004.md) | 错误码 | 8051 工具链与下载 | 8051 工具链与下载 错误码速查表：中断不触发/程序跑飞（Keil C51 / SDCC / STC-ISP · R01-004） |
| [r01-mcs51-toolchain-periph-001.md](./r01-mcs51-toolchain-periph-001.md) | 外设/寄存器 | 8051 工具链与下载 | 8051 工具链与下载 外设/寄存器速查表：定时器 2（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-001） |
| [r01-mcs51-toolchain-periph-002.md](./r01-mcs51-toolchain-periph-002.md) | 外设/寄存器 | 8051 工具链与下载 | 8051 工具链与下载 外设/寄存器速查表：定时器 0/1/2（Keil C51 / SDCC / STC-ISP · R01-002） |
| [r01-mcs51-toolchain-periph-003.md](./r01-mcs51-toolchain-periph-003.md) | 外设/寄存器 | 8051 工具链与下载 | 8051 工具链与下载 外设/寄存器速查表：ADC（STC15/STC8）（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-003） |
| [r01-mcs51-toolchain-periph-004.md](./r01-mcs51-toolchain-periph-004.md) | 外设/寄存器 | 8051 工具链与下载 | 8051 工具链与下载 外设/寄存器速查表：电源管理 / 时钟（Keil C51 / SDCC / STC-ISP · R01-004） |
| [r01-mcs51-toolchain-periph-005.md](./r01-mcs51-toolchain-periph-005.md) | 外设/寄存器 | 8051 工具链与下载 | 8051 工具链与下载 外设/寄存器速查表：SPI/I2C（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-005） |
| [r01-mcs51-toolchain-periph-006.md](./r01-mcs51-toolchain-periph-006.md) | 外设/寄存器 | 8051 工具链与下载 | 8051 工具链与下载 外设/寄存器速查表：硬件 USB（STC8H8K64U 等）（Keil C51 / SDCC / STC-ISP · R01-006） |
| [r01-mcs51-toolchain-pinout-001.md](./r01-mcs51-toolchain-pinout-001.md) | 引脚映射 | 8051 工具链与下载 | 8051 工具链与下载 引脚映射速查表：下载与调试接口（8051 工具链与下载）（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-001） |
| [r01-mcs51-toolchain-pinout-002.md](./r01-mcs51-toolchain-pinout-002.md) | 引脚映射 | 8051 工具链与下载 | 8051 工具链与下载 引脚映射速查表：P2.0–P2.7（Keil C51 / SDCC / STC-ISP · R01-002） |
| [r01-mcs51-toolchain-pinout-003.md](./r01-mcs51-toolchain-pinout-003.md) | 引脚映射 | 8051 工具链与下载 | 8051 工具链与下载 引脚映射速查表：电源与去耦（8051 工具链与下载）（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-003） |
| [r01-mcs51-toolchain-pinout-004.md](./r01-mcs51-toolchain-pinout-004.md) | 引脚映射 | 8051 工具链与下载 | 8051 工具链与下载 引脚映射速查表：低功耗/唤醒（8051 工具链与下载）（Keil C51 / SDCC / STC-ISP · R01-004） |
| [r01-mcs51-toolchain-pinout-005.md](./r01-mcs51-toolchain-pinout-005.md) | 引脚映射 | 8051 工具链与下载 | 8051 工具链与下载 引脚映射速查表：P4 端口（STC89 等）（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-005） |
| [r01-mcs51-toolchain-pinout-006.md](./r01-mcs51-toolchain-pinout-006.md) | 引脚映射 | 8051 工具链与下载 | 8051 工具链与下载 引脚映射速查表：EA / VPP（Keil C51 / SDCC / STC-ISP · R01-006） |
| [r01-mcs51-toolchain-porting-001.md](./r01-mcs51-toolchain-porting-001.md) | 移植/验证 | 8051 工具链与下载 | 8051 工具链与下载 移植/验证速查表：从 STC15 迁到 STC8：GPIO 与引脚映射（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-001） |
| [r01-mcs51-toolchain-porting-002.md](./r01-mcs51-toolchain-porting-002.md) | 移植/验证 | 8051 工具链与下载 | 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 STM32F1：时钟与延时（Keil C51 / SDCC / STC-ISP · R01-002） |
| [r01-mcs51-toolchain-porting-003.md](./r01-mcs51-toolchain-porting-003.md) | 移植/验证 | 8051 工具链与下载 | 8051 工具链与下载 移植/验证速查表：从 经典 8051 迁到 STC89：UART/I2C/SPI 外设（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-003） |
| [r01-mcs51-toolchain-toolchain-001.md](./r01-mcs51-toolchain-toolchain-001.md) | 工具链命令 | 8051 工具链与下载 | 8051 工具链与下载 工具链命令速查表：stcgal STC8 烧录（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-001） |
| [r01-mcs51-toolchain-toolchain-002.md](./r01-mcs51-toolchain-toolchain-002.md) | 工具链命令 | 8051 工具链与下载 | 8051 工具链与下载 工具链命令速查表：编译错误排查（Keil C51 / SDCC / STC-ISP · R01-002） |
| [r01-mcs51-toolchain-toolchain-003.md](./r01-mcs51-toolchain-toolchain-003.md) | 工具链命令 | 8051 工具链与下载 | 8051 工具链与下载 工具链命令速查表：计算波特率/定时器（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-003） |
| [r01-mcs51-toolchain-toolchain-004.md](./r01-mcs51-toolchain-toolchain-004.md) | 工具链命令 | 8051 工具链与下载 | 8051 工具链与下载 工具链命令速查表：STC8 USB 下载（STC8H8K64U）（Keil C51 / SDCC / STC-ISP · R01-004） |
| [r01-mcs51-toolchain-toolchain-005.md](./r01-mcs51-toolchain-toolchain-005.md) | 工具链命令 | 8051 工具链与下载 | 8051 工具链与下载 工具链命令速查表：STC-ISP 烧录（Linux 替代）（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-005） |
| [r01-mcs51-toolchain-wiring-001.md](./r01-mcs51-toolchain-wiring-001.md) | 模块接线 | 8051 工具链与下载 | 8051 工具链与下载 模块接线速查表：ADC0832 / 外部 ADC（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-001） |
| [r01-mcs51-toolchain-wiring-002.md](./r01-mcs51-toolchain-wiring-002.md) | 模块接线 | 8051 工具链与下载 | 8051 工具链与下载 模块接线速查表：HC-SR04 超声波（Keil C51 / SDCC / STC-ISP · R01-002） |
| [r01-mcs51-toolchain-wiring-003.md](./r01-mcs51-toolchain-wiring-003.md) | 模块接线 | 8051 工具链与下载 | 8051 工具链与下载 模块接线速查表：I2C OLED SSD1306（软件 I2C）（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U · R01-003） |
| [r01-stc15-api-001.md](./r01-stc15-api-001.md) | API 对照 | STC15 | STC15 API 对照速查表：端口定义/输出（STC15W408AS · R01-001） |
| [r01-stc15-api-002.md](./r01-stc15-api-002.md) | API 对照 | STC15 | STC15 API 对照速查表：编译器差异（Keil vs SDCC）（STC15F2K60S2 · R01-002） |
| [r01-stc15-api-003.md](./r01-stc15-api-003.md) | API 对照 | STC15 | STC15 API 对照速查表：I2C 主机（软件模拟）（STC15W4K56S4 · R01-003） |
| [r01-stc15-api-004.md](./r01-stc15-api-004.md) | API 对照 | STC15 | STC15 API 对照速查表：定时器初始化（STC15W204S · R01-004） |
| [r01-stc15-api-005.md](./r01-stc15-api-005.md) | API 对照 | STC15 | STC15 API 对照速查表：8051 与 STC 扩展外设对照（STC15W408AS · R01-005） |
| [r01-stc15-error-001.md](./r01-stc15-error-001.md) | 错误码 | STC15 | STC15 错误码速查表：看门狗导致反复复位（STC15W408AS · R01-001） |
| [r01-stc15-error-002.md](./r01-stc15-error-002.md) | 错误码 | STC15 | STC15 错误码速查表：中断不触发/程序跑飞（STC15F2K60S2 · R01-002） |
| [r01-stc15-error-003.md](./r01-stc15-error-003.md) | 错误码 | STC15 | STC15 错误码速查表：EEPROM/IAP 读写失败或程序跑飞（STC15W4K56S4 · R01-003） |
| [r01-stc15-error-004.md](./r01-stc15-error-004.md) | 错误码 | STC15 | STC15 错误码速查表：STC-ISP 烧录成功但程序不运行（STC15W204S · R01-004） |
| [r01-stc15-error-005.md](./r01-stc15-error-005.md) | 错误码 | STC15 | STC15 错误码速查表：Keil 编译错误 *** ERROR L107: ADDRESS …（STC15W408AS · R01-005） |
| [r01-stc15-error-006.md](./r01-stc15-error-006.md) | 错误码 | STC15 | STC15 错误码速查表：Keil 编译错误 *** ERROR L107: ADDRESS …（STC15F2K60S2 · R01-006） |
| [r01-stc15-error-007.md](./r01-stc15-error-007.md) | 错误码 | STC15 | STC15 错误码速查表：STC89/经典 8051 程序超 64KB 或 XDATA 溢出（STC15W4K56S4 · R01-007） |
| [r01-stc15-periph-001.md](./r01-stc15-periph-001.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：UART 串口（STC15W408AS · R01-001） |
| [r01-stc15-periph-002.md](./r01-stc15-periph-002.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：PWM / PCA（STC15F2K60S2 · R01-002） |
| [r01-stc15-periph-003.md](./r01-stc15-periph-003.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：中断系统（STC15W4K56S4 · R01-003） |
| [r01-stc15-periph-004.md](./r01-stc15-periph-004.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：UART 串口（STC15W204S · R01-004） |
| [r01-stc15-periph-005.md](./r01-stc15-periph-005.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：UART 串口（STC15W408AS · R01-005） |
| [r01-stc15-periph-006.md](./r01-stc15-periph-006.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：中断系统（STC15F2K60S2 · R01-006） |
| [r01-stc15-periph-007.md](./r01-stc15-periph-007.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：PCA/PWM（STC15W4K56S4 · R01-007） |
| [r01-stc15-periph-008.md](./r01-stc15-periph-008.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：GPIO 端口 P0–P3（STC15W204S · R01-008） |
| [r01-stc15-periph-009.md](./r01-stc15-periph-009.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：PWM / PCA（STC15W408AS · R01-009） |
| [r01-stc15-periph-010.md](./r01-stc15-periph-010.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：PCA/PWM（STC15F2K60S2 · R01-010） |
| [r01-stc15-periph-011.md](./r01-stc15-periph-011.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：定时器 0/1/2（STC15W4K56S4 · R01-011） |
| [r01-stc15-periph-012.md](./r01-stc15-periph-012.md) | 外设/寄存器 | STC15 | STC15 外设/寄存器速查表：定时器/串口扩展（STC15/8）（STC15W204S · R01-012） |
| [r01-stc15-pinout-001.md](./r01-stc15-pinout-001.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：ADC/模拟输入（STC15）（STC15W408AS · R01-001） |
| [r01-stc15-pinout-002.md](./r01-stc15-pinout-002.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：VCC / GND（STC15F2K60S2 · R01-002） |
| [r01-stc15-pinout-003.md](./r01-stc15-pinout-003.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：P3.2 / P3.3（STC15W4K56S4 · R01-003） |
| [r01-stc15-pinout-004.md](./r01-stc15-pinout-004.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：RST / 下载（STC15W204S · R01-004） |
| [r01-stc15-pinout-005.md](./r01-stc15-pinout-005.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：串口/总线默认引脚（STC15）（STC15W408AS · R01-005） |
| [r01-stc15-pinout-006.md](./r01-stc15-pinout-006.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：串口/总线默认引脚（STC15）（STC15F2K60S2 · R01-006） |
| [r01-stc15-pinout-007.md](./r01-stc15-pinout-007.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：P5.4 / P5.5（STC15W4K56S4 · R01-007） |
| [r01-stc15-pinout-008.md](./r01-stc15-pinout-008.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：RST / 下载（STC15W204S · R01-008） |
| [r01-stc15-pinout-009.md](./r01-stc15-pinout-009.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：VCC / GND（STC15W408AS · R01-009） |
| [r01-stc15-pinout-010.md](./r01-stc15-pinout-010.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：P5.4 / P5.5（STC15F2K60S2 · R01-010） |
| [r01-stc15-pinout-011.md](./r01-stc15-pinout-011.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：RST / 下载（STC15W4K56S4 · R01-011） |
| [r01-stc15-pinout-012.md](./r01-stc15-pinout-012.md) | 引脚映射 | STC15 | STC15 引脚映射速查表：P5.4 / P5.5（STC15W204S · R01-012） |
| [r01-stc15-porting-001.md](./r01-stc15-porting-001.md) | 移植/验证 | STC15 | STC15 移植/验证速查表：从 STC15 迁到 STC8：GPIO 与引脚映射（STC15W408AS · R01-001） |
| [r01-stc15-porting-002.md](./r01-stc15-porting-002.md) | 移植/验证 | STC15 | STC15 移植/验证速查表：从 STC8 迁到 STM32F1：时钟与延时（STC15F2K60S2 · R01-002） |
| [r01-stc15-porting-003.md](./r01-stc15-porting-003.md) | 移植/验证 | STC15 | STC15 移植/验证速查表：从 STC89 迁到 STC15：UART/I2C/SPI 外设（STC15W4K56S4 · R01-003） |
| [r01-stc15-porting-004.md](./r01-stc15-porting-004.md) | 移植/验证 | STC15 | STC15 移植/验证速查表：从 STC89 迁到 STC15：中断与定时器（STC15W204S · R01-004） |
| [r01-stc15-toolchain-001.md](./r01-stc15-toolchain-001.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：查看代码/RAM 使用（STC15W408AS · R01-001） |
| [r01-stc15-toolchain-002.md](./r01-stc15-toolchain-002.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：工程目录规范（STC15F2K60S2 · R01-002） |
| [r01-stc15-toolchain-003.md](./r01-stc15-toolchain-003.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：查看代码/RAM 使用（STC15W4K56S4 · R01-003） |
| [r01-stc15-toolchain-004.md](./r01-stc15-toolchain-004.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：SDCC 编译选项（STC15W204S · R01-004） |
| [r01-stc15-toolchain-005.md](./r01-stc15-toolchain-005.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：工程目录规范（STC15W408AS · R01-005） |
| [r01-stc15-toolchain-006.md](./r01-stc15-toolchain-006.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：STC-ISP 下载（STC15F2K60S2 · R01-006） |
| [r01-stc15-toolchain-007.md](./r01-stc15-toolchain-007.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：STC-ISP 下载（STC15W4K56S4 · R01-007） |
| [r01-stc15-toolchain-008.md](./r01-stc15-toolchain-008.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：选项字节/熔丝（STC15W204S · R01-008） |
| [r01-stc15-toolchain-009.md](./r01-stc15-toolchain-009.md) | 工具链命令 | STC15 | STC15 工具链命令速查表：SDCC 编译（STC15W408AS · R01-009） |
| [r01-stc15-wiring-001.md](./r01-stc15-wiring-001.md) | 模块接线 | STC15 | STC15 模块接线速查表：SX1278 LoRa（STC15W408AS · R01-001） |
| [r01-stc15-wiring-002.md](./r01-stc15-wiring-002.md) | 模块接线 | STC15 | STC15 模块接线速查表：DS18B20 温度（STC15F2K60S2 · R01-002） |
| [r01-stc15-wiring-003.md](./r01-stc15-wiring-003.md) | 模块接线 | STC15 | STC15 模块接线速查表：DS18B20 温度（STC15W4K56S4 · R01-003） |
| [r01-stc15-wiring-004.md](./r01-stc15-wiring-004.md) | 模块接线 | STC15 | STC15 模块接线速查表：L298N/TB6612 电机驱动（STC15W204S · R01-004） |
| [r01-stc15-wiring-005.md](./r01-stc15-wiring-005.md) | 模块接线 | STC15 | STC15 模块接线速查表：ULN2003 步进电机（STC15W408AS · R01-005） |
| [r01-stc15-wiring-006.md](./r01-stc15-wiring-006.md) | 模块接线 | STC15 | STC15 模块接线速查表：SX1278 LoRa（STC15F2K60S2 · R01-006） |
| [r01-stc8-api-001.md](./r01-stc8-api-001.md) | API 对照 | STC8 | STC8 API 对照速查表：SPI 收发（STC8H8K64U · R01-001） |
| [r01-stc8-api-002.md](./r01-stc8-api-002.md) | API 对照 | STC8 | STC8 API 对照速查表：硬件 I2C 主机（STC8G1K08A · R01-002） |
| [r01-stc8-api-003.md](./r01-stc8-api-003.md) | API 对照 | STC8 | STC8 API 对照速查表：端口定义/输出（STC8A8K64S4A12 · R01-003） |
| [r01-stc8-api-004.md](./r01-stc8-api-004.md) | API 对照 | STC8 | STC8 API 对照速查表：Keil 中断嵌套/优先级（STC8H4K64TL · R01-004） |
| [r01-stc8-api-005.md](./r01-stc8-api-005.md) | API 对照 | STC8 | STC8 API 对照速查表：低功耗/空闲模式（STC8H8K64U · R01-005） |
| [r01-stc8-api-006.md](./r01-stc8-api-006.md) | API 对照 | STC8 | STC8 API 对照速查表：8051 与 STC 扩展外设对照（STC8G1K08A · R01-006） |
| [r01-stc8-api-007.md](./r01-stc8-api-007.md) | API 对照 | STC8 | STC8 API 对照速查表：定时器/计数器外部计数（STC8A8K64S4A12 · R01-007） |
| [r01-stc8-error-001.md](./r01-stc8-error-001.md) | 错误码 | STC8 | STC8 错误码速查表：STC89/经典 8051 程序超 64KB 或 XDATA 溢出（STC8H8K64U · R01-001） |
| [r01-stc8-error-002.md](./r01-stc8-error-002.md) | 错误码 | STC8 | STC8 错误码速查表：Keil 错误 C129: missing ';' before .…（STC8G1K08A · R01-002） |
| [r01-stc8-error-003.md](./r01-stc8-error-003.md) | 错误码 | STC8 | STC8 错误码速查表：复位脚被设为 GPIO 后无法下载（STC8A8K64S4A12 · R01-003） |
| [r01-stc8-error-004.md](./r01-stc8-error-004.md) | 错误码 | STC8 | STC8 错误码速查表：STC8 硬件 I2C 无应答/总线卡死（STC8H4K64TL · R01-004） |
| [r01-stc8-error-005.md](./r01-stc8-error-005.md) | 错误码 | STC8 | STC8 错误码速查表：STC8 头文件/寄存器未定义（STC8H8K64U · R01-005） |
| [r01-stc8-error-006.md](./r01-stc8-error-006.md) | 错误码 | STC8 | STC8 错误码速查表：看门狗导致反复复位（STC8G1K08A · R01-006） |
| [r01-stc8-error-007.md](./r01-stc8-error-007.md) | 错误码 | STC8 | STC8 错误码速查表：STC8 硬件 I2C 无应答/总线卡死（STC8A8K64S4A12 · R01-007） |
| [r01-stc8-periph-001.md](./r01-stc8-periph-001.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：硬件乘除法 MDU（STC8 等）（STC8H8K64U · R01-001） |
| [r01-stc8-periph-002.md](./r01-stc8-periph-002.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：硬件 MDU/乘除法（STC8G1K08A · R01-002） |
| [r01-stc8-periph-003.md](./r01-stc8-periph-003.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：定时器 0/1（STC8A8K64S4A12 · R01-003） |
| [r01-stc8-periph-004.md](./r01-stc8-periph-004.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：EEPROM/IAP（STC8H4K64TL · R01-004） |
| [r01-stc8-periph-005.md](./r01-stc8-periph-005.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：定时器 2（STC8H8K64U · R01-005） |
| [r01-stc8-periph-006.md](./r01-stc8-periph-006.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：ADC（STC15/8 等）（STC8G1K08A · R01-006） |
| [r01-stc8-periph-007.md](./r01-stc8-periph-007.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：SFR 寻址与位操作（STC8A8K64S4A12 · R01-007） |
| [r01-stc8-periph-008.md](./r01-stc8-periph-008.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：ADC（STC15/8 等）（STC8H4K64TL · R01-008） |
| [r01-stc8-periph-009.md](./r01-stc8-periph-009.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：EEPROM / IAP（STC8H8K64U · R01-009） |
| [r01-stc8-periph-010.md](./r01-stc8-periph-010.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：SPI（STC8G1K08A · R01-010） |
| [r01-stc8-periph-011.md](./r01-stc8-periph-011.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：硬件 MDU/乘除法（STC8A8K64S4A12 · R01-011） |
| [r01-stc8-periph-012.md](./r01-stc8-periph-012.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：定时器 0/1（STC8H4K64TL · R01-012） |
| [r01-stc8-periph-013.md](./r01-stc8-periph-013.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：ADC（STC15/STC8）（STC8H8K64U · R01-013） |
| [r01-stc8-periph-014.md](./r01-stc8-periph-014.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：ADC（STC15/STC8）（STC8G1K08A · R01-014） |
| [r01-stc8-periph-015.md](./r01-stc8-periph-015.md) | 外设/寄存器 | STC8 | STC8 外设/寄存器速查表：UART 串口（STC8A8K64S4A12 · R01-015） |
| [r01-stc8-pinout-001.md](./r01-stc8-pinout-001.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：USB / 下载 / VCC（STC8H8K64U · R01-001） |
| [r01-stc8-pinout-002.md](./r01-stc8-pinout-002.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：P4.0–P4.7 扩展口（STC8G1K08A · R01-002） |
| [r01-stc8-pinout-003.md](./r01-stc8-pinout-003.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：低功耗/唤醒（STC8）（STC8A8K64S4A12 · R01-003） |
| [r01-stc8-pinout-004.md](./r01-stc8-pinout-004.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：比较器/LVD 引脚（STC8H4K64TL · R01-004） |
| [r01-stc8-pinout-005.md](./r01-stc8-pinout-005.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：P1.0–P1.7 模拟/数字复用（STC8H8K64U · R01-005） |
| [r01-stc8-pinout-006.md](./r01-stc8-pinout-006.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：P3.0 / P3.1（STC8G1K08A · R01-006） |
| [r01-stc8-pinout-007.md](./r01-stc8-pinout-007.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：P3.0/P3.1 UART1/ISP（STC8A8K64S4A12 · R01-007） |
| [r01-stc8-pinout-008.md](./r01-stc8-pinout-008.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：P3.4 / P3.5（STC8H4K64TL · R01-008） |
| [r01-stc8-pinout-009.md](./r01-stc8-pinout-009.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：USB D-/D+（STC8H8K64U · R01-009） |
| [r01-stc8-pinout-010.md](./r01-stc8-pinout-010.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：晶振/IRC 引脚（STC8G1K08A · R01-010） |
| [r01-stc8-pinout-011.md](./r01-stc8-pinout-011.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：P0.0–P0.7（STC8A8K64S4A12 · R01-011） |
| [r01-stc8-pinout-012.md](./r01-stc8-pinout-012.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：晶振/IRC 引脚（STC8H4K64TL · R01-012） |
| [r01-stc8-pinout-013.md](./r01-stc8-pinout-013.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：PWM/定时器资源（STC8）（STC8H8K64U · R01-013） |
| [r01-stc8-pinout-014.md](./r01-stc8-pinout-014.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：PWM/定时器资源（STC8）（STC8G1K08A · R01-014） |
| [r01-stc8-pinout-015.md](./r01-stc8-pinout-015.md) | 引脚映射 | STC8 | STC8 引脚映射速查表：PWM (15-bit)（STC8A8K64S4A12 · R01-015） |
| [r01-stc8-porting-001.md](./r01-stc8-porting-001.md) | 移植/验证 | STC8 | STC8 移植/验证速查表：从 STC15 迁到 STC8：GPIO 与引脚映射（STC8H8K64U · R01-001） |
| [r01-stc8-porting-002.md](./r01-stc8-porting-002.md) | 移植/验证 | STC8 | STC8 移植/验证速查表：从 STC8 迁到 STM32F1：时钟与延时（STC8G1K08A · R01-002） |
| [r01-stc8-porting-003.md](./r01-stc8-porting-003.md) | 移植/验证 | STC8 | STC8 移植/验证速查表：从 STC8 迁到 STM32F1：UART/I2C/SPI 外设（STC8A8K64S4A12 · R01-003） |
| [r01-stc8-porting-004.md](./r01-stc8-porting-004.md) | 移植/验证 | STC8 | STC8 移植/验证速查表：从 STC89 迁到 STC15：中断与定时器（STC8H4K64TL · R01-004） |
| [r01-stc8-porting-005.md](./r01-stc8-porting-005.md) | 移植/验证 | STC8 | STC8 移植/验证速查表：从 STC89 迁到 STC8：ADC/PWM 模拟外设（STC8H8K64U · R01-005） |
| [r01-stc8-toolchain-001.md](./r01-stc8-toolchain-001.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：工程目录规范（STC8H8K64U · R01-001） |
| [r01-stc8-toolchain-002.md](./r01-stc8-toolchain-002.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：Keil 头文件配置（STC8G1K08A · R01-002） |
| [r01-stc8-toolchain-003.md](./r01-stc8-toolchain-003.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：stcgal STC8 选项/波特率（STC8A8K64S4A12 · R01-003） |
| [r01-stc8-toolchain-004.md](./r01-stc8-toolchain-004.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：STC8 USB 下载检查（STC8H4K64TL · R01-004） |
| [r01-stc8-toolchain-005.md](./r01-stc8-toolchain-005.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：stcgal 下载（STC8H8K64U · R01-005） |
| [r01-stc8-toolchain-006.md](./r01-stc8-toolchain-006.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：固件校验/备份（STC8G1K08A · R01-006） |
| [r01-stc8-toolchain-007.md](./r01-stc8-toolchain-007.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：工程目录规范（STC8A8K64S4A12 · R01-007） |
| [r01-stc8-toolchain-008.md](./r01-stc8-toolchain-008.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：stcgal STC8 选项/波特率（STC8H4K64TL · R01-008） |
| [r01-stc8-toolchain-009.md](./r01-stc8-toolchain-009.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：STC8 头文件检查（STC8H8K64U · R01-009） |
| [r01-stc8-toolchain-010.md](./r01-stc8-toolchain-010.md) | 工具链命令 | STC8 | STC8 工具链命令速查表：烧录失败排查（STC8G1K08A · R01-010） |
| [r01-stc8-wiring-001.md](./r01-stc8-wiring-001.md) | 模块接线 | STC8 | STC8 模块接线速查表：继电器模块（STC8H8K64U · R01-001） |
| [r01-stc8-wiring-002.md](./r01-stc8-wiring-002.md) | 模块接线 | STC8 | STC8 模块接线速查表：DHT11/DHT22（STC8G1K08A · R01-002） |
| [r01-stc8-wiring-003.md](./r01-stc8-wiring-003.md) | 模块接线 | STC8 | STC8 模块接线速查表：ULN2003 步进电机（STC8A8K64S4A12 · R01-003） |
| [r01-stc8-wiring-004.md](./r01-stc8-wiring-004.md) | 模块接线 | STC8 | STC8 模块接线速查表：HC-SR04 超声波（STC8H4K64TL · R01-004） |
| [r01-stc8-wiring-005.md](./r01-stc8-wiring-005.md) | 模块接线 | STC8 | STC8 模块接线速查表：SX1278 LoRa（STC8H8K64U · R01-005） |
| [r01-stc8-wiring-006.md](./r01-stc8-wiring-006.md) | 模块接线 | STC8 | STC8 模块接线速查表：HC-SR04 超声波（STC8G1K08A · R01-006） |
| [r01-stc89-api-001.md](./r01-stc89-api-001.md) | API 对照 | STC89 | STC89 API 对照速查表：I2C 主机（软件模拟）（STC89C52RC · R01-001） |
| [r01-stc89-api-002.md](./r01-stc89-api-002.md) | API 对照 | STC89 | STC89 API 对照速查表：外部中断配置（STC89C58RD+ · R01-002） |
| [r01-stc89-api-003.md](./r01-stc89-api-003.md) | API 对照 | STC89 | STC89 API 对照速查表：外部中断配置（STC90C516RD+ · R01-003） |
| [r01-stc89-api-004.md](./r01-stc89-api-004.md) | API 对照 | STC89 | STC89 API 对照速查表：端口定义/输出（STC89LE52RC (3.3V) · R01-004） |
| [r01-stc89-api-005.md](./r01-stc89-api-005.md) | API 对照 | STC89 | STC89 API 对照速查表：定时器初始化（STC89C52RC · R01-005） |
| [r01-stc89-api-006.md](./r01-stc89-api-006.md) | API 对照 | STC89 | STC89 API 对照速查表：SDCC 内存空间修饰（STC89C58RD+ · R01-006） |
| [r01-stc89-error-001.md](./r01-stc89-error-001.md) | 错误码 | STC89 | STC89 错误码速查表：经典 8051 堆栈溢出/变量被改写（STC89C52RC · R01-001） |
| [r01-stc89-error-002.md](./r01-stc89-error-002.md) | 错误码 | STC89 | STC89 错误码速查表：中断不触发/程序跑飞（STC89C58RD+ · R01-002） |
| [r01-stc89-error-003.md](./r01-stc89-error-003.md) | 错误码 | STC89 | STC89 错误码速查表：看门狗导致反复复位（STC90C516RD+ · R01-003） |
| [r01-stc89-error-004.md](./r01-stc89-error-004.md) | 错误码 | STC89 | STC89 错误码速查表：Keil 错误 *** ERROR L104: MULTIPLE P…（STC89LE52RC (3.3V) · R01-004） |
| [r01-stc89-error-005.md](./r01-stc89-error-005.md) | 错误码 | STC89 | STC89 错误码速查表：P0 口输出高电平异常/驱动能力不足（STC89C52RC · R01-005） |
| [r01-stc89-error-006.md](./r01-stc89-error-006.md) | 错误码 | STC89 | STC89 错误码速查表：EEPROM/IAP 读写失败或程序跑飞（STC89C58RD+ · R01-006） |
| [r01-stc89-error-007.md](./r01-stc89-error-007.md) | 错误码 | STC89 | STC89 错误码速查表：STC89/经典 8051 程序超 64KB 或 XDATA 溢出（STC90C516RD+ · R01-007） |
| [r01-stc89-periph-001.md](./r01-stc89-periph-001.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：定时器/串口扩展（STC15/8）（STC89C52RC · R01-001） |
| [r01-stc89-periph-002.md](./r01-stc89-periph-002.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：EEPROM / IAP（STC89C58RD+ · R01-002） |
| [r01-stc89-periph-003.md](./r01-stc89-periph-003.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：中断系统（STC90C516RD+ · R01-003） |
| [r01-stc89-periph-004.md](./r01-stc89-periph-004.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：UART 串口（STC89LE52RC (3.3V) · R01-004） |
| [r01-stc89-periph-005.md](./r01-stc89-periph-005.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：WDT 与低功耗（STC89C52RC · R01-005） |
| [r01-stc89-periph-006.md](./r01-stc89-periph-006.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：硬件 USB（STC8H8K64U 等）（STC89C58RD+ · R01-006） |
| [r01-stc89-periph-007.md](./r01-stc89-periph-007.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：EEPROM/IAP（STC90C516RD+ · R01-007） |
| [r01-stc89-periph-008.md](./r01-stc89-periph-008.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：硬件 USB（STC8H8K64U 等）（STC89LE52RC (3.3V) · R01-008） |
| [r01-stc89-periph-009.md](./r01-stc89-periph-009.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：EEPROM/IAP（STC89C52RC · R01-009） |
| [r01-stc89-periph-010.md](./r01-stc89-periph-010.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：ADC（STC15/8 等）（STC89C58RD+ · R01-010） |
| [r01-stc89-periph-011.md](./r01-stc89-periph-011.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：定时器/串口扩展（STC15/8）（STC90C516RD+ · R01-011） |
| [r01-stc89-periph-012.md](./r01-stc89-periph-012.md) | 外设/寄存器 | STC89 | STC89 外设/寄存器速查表：硬件 USB（STC8H8K64U 等）（STC89LE52RC (3.3V) · R01-012） |
| [r01-stc89-pinout-001.md](./r01-stc89-pinout-001.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：低功耗/唤醒（STC89）（STC89C52RC · R01-001） |
| [r01-stc89-pinout-002.md](./r01-stc89-pinout-002.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：引脚分配与 strapping 检查（STC89）（STC89C58RD+ · R01-002） |
| [r01-stc89-pinout-003.md](./r01-stc89-pinout-003.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：XTAL1 / XTAL2（STC90C516RD+ · R01-003） |
| [r01-stc89-pinout-004.md](./r01-stc89-pinout-004.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：电气与驱动能力（STC89）（STC89LE52RC (3.3V) · R01-004） |
| [r01-stc89-pinout-005.md](./r01-stc89-pinout-005.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：RST（STC89C52RC · R01-005） |
| [r01-stc89-pinout-006.md](./r01-stc89-pinout-006.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：下载与调试接口（STC89）（STC89C58RD+ · R01-006） |
| [r01-stc89-pinout-007.md](./r01-stc89-pinout-007.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：P1.0–P1.7（STC90C516RD+ · R01-007） |
| [r01-stc89-pinout-008.md](./r01-stc89-pinout-008.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：XTAL1 / XTAL2（STC89LE52RC (3.3V) · R01-008） |
| [r01-stc89-pinout-009.md](./r01-stc89-pinout-009.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：电源与去耦（STC89）（STC89C52RC · R01-009） |
| [r01-stc89-pinout-010.md](./r01-stc89-pinout-010.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：ADC/PWM（型号差异）（STC89C58RD+ · R01-010） |
| [r01-stc89-pinout-011.md](./r01-stc89-pinout-011.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：EA / VPP（STC90C516RD+ · R01-011） |
| [r01-stc89-pinout-012.md](./r01-stc89-pinout-012.md) | 引脚映射 | STC89 | STC89 引脚映射速查表：ALE / PSEN（STC89LE52RC (3.3V) · R01-012） |
| [r01-stc89-porting-001.md](./r01-stc89-porting-001.md) | 移植/验证 | STC89 | STC89 移植/验证速查表：从 STC89 迁到 STC8：GPIO 与引脚映射（STC89C52RC · R01-001） |
| [r01-stc89-porting-002.md](./r01-stc89-porting-002.md) | 移植/验证 | STC89 | STC89 移植/验证速查表：从 STC8 迁到 STM32F1：时钟与延时（STC89C58RD+ · R01-002） |
| [r01-stc89-porting-003.md](./r01-stc89-porting-003.md) | 移植/验证 | STC89 | STC89 移植/验证速查表：从 经典 8051 迁到 STC89：UART/I2C/SPI 外设（STC90C516RD+ · R01-003） |
| [r01-stc89-porting-004.md](./r01-stc89-porting-004.md) | 移植/验证 | STC89 | STC89 移植/验证速查表：从 STC89 迁到 STC15：中断与定时器（STC89LE52RC (3.3V) · R01-004） |
| [r01-stc89-toolchain-001.md](./r01-stc89-toolchain-001.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：查看代码/RAM 使用（STC89C52RC · R01-001） |
| [r01-stc89-toolchain-002.md](./r01-stc89-toolchain-002.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：Keil C51 编译（STC89C58RD+ · R01-002） |
| [r01-stc89-toolchain-003.md](./r01-stc89-toolchain-003.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：烧录失败排查（STC90C516RD+ · R01-003） |
| [r01-stc89-toolchain-004.md](./r01-stc89-toolchain-004.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：固件校验/备份（STC89LE52RC (3.3V) · R01-004） |
| [r01-stc89-toolchain-005.md](./r01-stc89-toolchain-005.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：编译错误定位（STC89C52RC · R01-005） |
| [r01-stc89-toolchain-006.md](./r01-stc89-toolchain-006.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：硬件复位/下载电路（STC89C58RD+ · R01-006） |
| [r01-stc89-toolchain-007.md](./r01-stc89-toolchain-007.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：读取设备/串口（STC90C516RD+ · R01-007） |
| [r01-stc89-toolchain-008.md](./r01-stc89-toolchain-008.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：串口监控（STC89LE52RC (3.3V) · R01-008） |
| [r01-stc89-toolchain-009.md](./r01-stc89-toolchain-009.md) | 工具链命令 | STC89 | STC89 工具链命令速查表：反汇编/列表（STC89C52RC · R01-009） |
| [r01-stc89-wiring-001.md](./r01-stc89-wiring-001.md) | 模块接线 | STC89 | STC89 模块接线速查表：L298N/TB6612 电机驱动（STC89C52RC · R01-001） |
| [r01-stc89-wiring-002.md](./r01-stc89-wiring-002.md) | 模块接线 | STC89 | STC89 模块接线速查表：ESP8266 ESP-01（AT）（STC89C58RD+ · R01-002） |
| [r01-stc89-wiring-003.md](./r01-stc89-wiring-003.md) | 模块接线 | STC89 | STC89 模块接线速查表：LCD1602 字符屏（8-bit）（STC90C516RD+ · R01-003） |
| [r01-stc89-wiring-004.md](./r01-stc89-wiring-004.md) | 模块接线 | STC89 | STC89 模块接线速查表：XPT2046 触摸屏（STC89LE52RC (3.3V) · R01-004） |
| [r01-stc89-wiring-005.md](./r01-stc89-wiring-005.md) | 模块接线 | STC89 | STC89 模块接线速查表：红外接收头（STC89C52RC · R01-005） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 250 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 5 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| classic51 | 45 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 7、错误码 5、API 对照 4、移植/验证 4 |
| stc89 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 5、工具链命令 9、错误码 7、API 对照 6、移植/验证 4 |
| stc15 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 6、工具链命令 9、错误码 7、API 对照 5、移植/验证 4 |
| stc8 | 65 | 引脚映射 15、外设/寄存器 15、模块接线 6、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| mcs51-toolchain | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 3、移植/验证 3 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-classic51-pinout-001.md](./r02-classic51-pinout-001.md) | 引脚映射 | classic51 | GPIO 输入输出与上下拉 | 经典 8051 引脚映射速查表：GPIO 输入输出与上下拉（AT89S51 · R02-001） |
| [r02-classic51-pinout-002.md](./r02-classic51-pinout-002.md) | 引脚映射 | classic51 | 中断引脚与边沿触发映射 | 经典 8051 引脚映射速查表：中断引脚与边沿触发映射（AT89C51 · R02-002） |
| [r02-classic51-pinout-003.md](./r02-classic51-pinout-003.md) | 引脚映射 | classic51 | 定时器通道与 PWM 输出引脚 | 经典 8051 引脚映射速查表：定时器通道与 PWM 输出引脚（AT89S52（8052 兼容） · R02-003） |
| [r02-classic51-pinout-004.md](./r02-classic51-pinout-004.md) | 引脚映射 | classic51 | 8051 引脚第二功能与下载引脚 | 经典 8051 引脚映射速查表：8051 引脚第二功能与下载引脚（8051 最小系统板 · R02-004） |
| [r02-classic51-pinout-005.md](./r02-classic51-pinout-005.md) | 引脚映射 | classic51 | 低功耗唤醒引脚 | 经典 8051 引脚映射速查表：低功耗唤醒引脚（AT89S8253 · R02-005） |
| [r02-classic51-pinout-006.md](./r02-classic51-pinout-006.md) | 引脚映射 | classic51 | 启动/Strapping 与复位引脚 | 经典 8051 引脚映射速查表：启动/Strapping 与复位引脚（AT89S51 · R02-006） |
| [r02-classic51-pinout-007.md](./r02-classic51-pinout-007.md) | 引脚映射 | classic51 | ADC/模拟输入与参考电压 | 经典 8051 引脚映射速查表：ADC/模拟输入与参考电压（AT89C51 · R02-007） |
| [r02-classic51-pinout-008.md](./r02-classic51-pinout-008.md) | 引脚映射 | classic51 | I2C/SPI/UART 复用引脚 | 经典 8051 引脚映射速查表：I2C/SPI/UART 复用引脚（AT89S52（8052 兼容） · R02-008） |
| [r02-classic51-pinout-009.md](./r02-classic51-pinout-009.md) | 引脚映射 | classic51 | 板载 LED 与按键引脚 | 经典 8051 引脚映射速查表：板载 LED 与按键引脚（8051 最小系统板 · R02-009） |
| [r02-classic51-pinout-010.md](./r02-classic51-pinout-010.md) | 引脚映射 | classic51 | 电源、地与去耦引脚 | 经典 8051 引脚映射速查表：电源、地与去耦引脚（AT89S8253 · R02-010） |
| [r02-classic51-periph-001.md](./r02-classic51-periph-001.md) | 外设/寄存器 | classic51 | PCA/增强 PWM 通道寄存器 | 经典 8051 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（AT89S51 · R02-001） |
| [r02-classic51-periph-002.md](./r02-classic51-periph-002.md) | 外设/寄存器 | classic51 | PWM 停机与看门狗保护 | 经典 8051 外设/寄存器速查表：PWM 停机与看门狗保护（AT89C51 · R02-002） |
| [r02-classic51-periph-003.md](./r02-classic51-periph-003.md) | 外设/寄存器 | classic51 | 低功耗模式与唤醒寄存器 | 经典 8051 外设/寄存器速查表：低功耗模式与唤醒寄存器（AT89S52（8052 兼容） · R02-003） |
| [r02-classic51-periph-004.md](./r02-classic51-periph-004.md) | 外设/寄存器 | classic51 | WDT_CONTR 看门狗寄存器 | 经典 8051 外设/寄存器速查表：WDT_CONTR 看门狗寄存器（8051 最小系统板 · R02-004） |
| [r02-classic51-periph-005.md](./r02-classic51-periph-005.md) | 外设/寄存器 | classic51 | 外设时钟使能与复位 | 经典 8051 外设/寄存器速查表：外设时钟使能与复位（AT89S8253 · R02-005） |
| [r02-classic51-periph-006.md](./r02-classic51-periph-006.md) | 外设/寄存器 | classic51 | PxM0/PxM1 端口模式与 P2 复用 | 经典 8051 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（AT89S51 · R02-006） |
| [r02-classic51-periph-007.md](./r02-classic51-periph-007.md) | 外设/寄存器 | classic51 | T0/T1 外部计数与 PCA 捕获 | 经典 8051 外设/寄存器速查表：T0/T1 外部计数与 PCA 捕获（AT89C51 · R02-007） |
| [r02-classic51-periph-008.md](./r02-classic51-periph-008.md) | 外设/寄存器 | classic51 | ADC/比较器触发与采样寄存器 | 经典 8051 外设/寄存器速查表：ADC/比较器触发与采样寄存器（AT89S52（8052 兼容） · R02-008） |
| [r02-classic51-periph-009.md](./r02-classic51-periph-009.md) | 外设/寄存器 | classic51 | 低功耗定时与掉电唤醒 | 经典 8051 外设/寄存器速查表：低功耗定时与掉电唤醒（8051 最小系统板 · R02-009） |
| [r02-classic51-periph-010.md](./r02-classic51-periph-010.md) | 外设/寄存器 | classic51 | 定时器中断与串口波特率联动 | 经典 8051 外设/寄存器速查表：定时器中断与串口波特率联动（AT89S8253 · R02-010） |
| [r02-classic51-wiring-001.md](./r02-classic51-wiring-001.md) | 模块接线 | classic51 | 光敏/LDR 与 ADC 分压 | 经典 8051 模块接线速查表：光敏/LDR 与 ADC 分压（AT89S51 · R02-001） |
| [r02-classic51-wiring-002.md](./r02-classic51-wiring-002.md) | 模块接线 | classic51 | 1-Wire DS18B20 温度传感器 | 经典 8051 模块接线速查表：1-Wire DS18B20 温度传感器（AT89C51 · R02-002） |
| [r02-classic51-wiring-003.md](./r02-classic51-wiring-003.md) | 模块接线 | classic51 | 电机驱动 A4988/TB6612 | 经典 8051 模块接线速查表：电机驱动 A4988/TB6612（AT89S52（8052 兼容） · R02-003） |
| [r02-classic51-wiring-004.md](./r02-classic51-wiring-004.md) | 模块接线 | classic51 | 旋转编码器 + 定时器正交解码 | 经典 8051 模块接线速查表：旋转编码器 + 定时器正交解码（8051 最小系统板 · R02-004） |
| [r02-classic51-wiring-005.md](./r02-classic51-wiring-005.md) | 模块接线 | classic51 | 中断按键与低功耗唤醒 | 经典 8051 模块接线速查表：中断按键与低功耗唤醒（AT89S8253 · R02-005） |
| [r02-classic51-toolchain-001.md](./r02-classic51-toolchain-001.md) | 工具链命令 | classic51 | CMake/Kconfig 配置 | 经典 8051 工具链命令速查表：CMake/Kconfig 配置（AT89S51 · R02-001） |
| [r02-classic51-toolchain-002.md](./r02-classic51-toolchain-002.md) | 工具链命令 | classic51 | OpenOCD/GDB 脚本 | 经典 8051 工具链命令速查表：OpenOCD/GDB 脚本（AT89C51 · R02-002） |
| [r02-classic51-toolchain-003.md](./r02-classic51-toolchain-003.md) | 工具链命令 | classic51 | USB/串口设备权限排查 | 经典 8051 工具链命令速查表：USB/串口设备权限排查（AT89S52（8052 兼容） · R02-003） |
| [r02-classic51-toolchain-004.md](./r02-classic51-toolchain-004.md) | 工具链命令 | classic51 | 批量编译与复现构建 | 经典 8051 工具链命令速查表：批量编译与复现构建（8051 最小系统板 · R02-004） |
| [r02-classic51-toolchain-005.md](./r02-classic51-toolchain-005.md) | 工具链命令 | classic51 | 迁移后的工具链切换 | 经典 8051 工具链命令速查表：迁移后的工具链切换（AT89S8253 · R02-005） |
| [r02-classic51-toolchain-006.md](./r02-classic51-toolchain-006.md) | 工具链命令 | classic51 | SDK 安装与版本检查 | 经典 8051 工具链命令速查表：SDK 安装与版本检查（AT89S51 · R02-006） |
| [r02-classic51-toolchain-007.md](./r02-classic51-toolchain-007.md) | 工具链命令 | classic51 | 目标芯片/板级选择 | 经典 8051 工具链命令速查表：目标芯片/板级选择（AT89C51 · R02-007） |
| [r02-classic51-error-001.md](./r02-classic51-error-001.md) | 错误码 | classic51 | 跑飞/复位与栈溢出 | 经典 8051 错误码速查表：跑飞/复位与栈溢出（AT89S51 · R02-001） |
| [r02-classic51-error-002.md](./r02-classic51-error-002.md) | 错误码 | classic51 | GPIO 输出无效/引脚占用 | 经典 8051 错误码速查表：GPIO 输出无效/引脚占用（AT89C51 · R02-002） |
| [r02-classic51-error-003.md](./r02-classic51-error-003.md) | 错误码 | classic51 | 中断不进与中断风暴 | 经典 8051 错误码速查表：中断不进与中断风暴（AT89S52（8052 兼容） · R02-003） |
| [r02-classic51-error-004.md](./r02-classic51-error-004.md) | 错误码 | classic51 | 定时器/PWM 无输出 | 经典 8051 错误码速查表：定时器/PWM 无输出（8051 最小系统板 · R02-004） |
| [r02-classic51-error-005.md](./r02-classic51-error-005.md) | 错误码 | classic51 | 时钟/波特率偏差 | 经典 8051 错误码速查表：时钟/波特率偏差（AT89S8253 · R02-005） |
| [r02-classic51-api-001.md](./r02-classic51-api-001.md) | API 对照 | classic51 | 低功耗进入与唤醒 API | 经典 8051 API 对照速查表：低功耗进入与唤醒 API（AT89S51 · R02-001） |
| [r02-classic51-api-002.md](./r02-classic51-api-002.md) | API 对照 | classic51 | 看门狗 API | 经典 8051 API 对照速查表：看门狗 API（AT89C51 · R02-002） |
| [r02-classic51-api-003.md](./r02-classic51-api-003.md) | API 对照 | classic51 | RTC/低功耗定时 API | 经典 8051 API 对照速查表：RTC/低功耗定时 API（AT89S52（8052 兼容） · R02-003） |
| [r02-classic51-api-004.md](./r02-classic51-api-004.md) | API 对照 | classic51 | 外设时钟配置 API | 经典 8051 API 对照速查表：外设时钟配置 API（8051 最小系统板 · R02-004） |
| [r02-classic51-porting-001.md](./r02-classic51-porting-001.md) | 移植/验证 | classic51 | 引脚复用与启动约束迁移 | 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——引脚复用与启动约束迁移（STM32F1 → 经典 8051 · R02-001） |
| [r02-classic51-porting-002.md](./r02-classic51-porting-002.md) | 移植/验证 | classic51 | RTOS/SDK 适配迁移 | 经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——RTOS/SDK 适配迁移（STC89 → 经典 8051 · R02-002） |
| [r02-classic51-porting-003.md](./r02-classic51-porting-003.md) | 移植/验证 | classic51 | 调试引脚与烧录接口迁移 | 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——调试引脚与烧录接口迁移（STM32F1 → 经典 8051 · R02-003） |
| [r02-classic51-porting-004.md](./r02-classic51-porting-004.md) | 移植/验证 | classic51 | RTC/低功耗定时迁移 | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——RTC/低功耗定时迁移（STC15 → 经典 8051 · R02-004） |
| [r02-mcs51-toolchain-pinout-001.md](./r02-mcs51-toolchain-pinout-001.md) | 引脚映射 | mcs51-toolchain | GPIO 输入输出与上下拉 | 8051 工具链与下载 引脚映射速查表：GPIO 输入输出与上下拉（SDCC 4.4.0 + stcgal 1.6 · R02-001） |
| [r02-mcs51-toolchain-pinout-002.md](./r02-mcs51-toolchain-pinout-002.md) | 引脚映射 | mcs51-toolchain | 中断引脚与边沿触发映射 | 8051 工具链与下载 引脚映射速查表：中断引脚与边沿触发映射（Keil C51 + STC-ISP · R02-002） |
| [r02-mcs51-toolchain-pinout-003.md](./r02-mcs51-toolchain-pinout-003.md) | 引脚映射 | mcs51-toolchain | 定时器通道与 PWM 输出引脚 | 8051 工具链与下载 引脚映射速查表：定时器通道与 PWM 输出引脚（STC-ISP v6.9x（UART/USB 冷启动下载） · R02-003） |
| [r02-mcs51-toolchain-pinout-004.md](./r02-mcs51-toolchain-pinout-004.md) | 引脚映射 | mcs51-toolchain | 8051 引脚第二功能与下载引脚 | 8051 工具链与下载 引脚映射速查表：8051 引脚第二功能与下载引脚（uCsim s51 仿真 · R02-004） |
| [r02-mcs51-toolchain-pinout-005.md](./r02-mcs51-toolchain-pinout-005.md) | 引脚映射 | mcs51-toolchain | 低功耗唤醒引脚 | 8051 工具链与下载 引脚映射速查表：低功耗唤醒引脚（AT89 ISP 下载器 · R02-005） |
| [r02-mcs51-toolchain-pinout-006.md](./r02-mcs51-toolchain-pinout-006.md) | 引脚映射 | mcs51-toolchain | 启动/Strapping 与复位引脚 | 8051 工具链与下载 引脚映射速查表：启动/Strapping 与复位引脚（SDCC 4.4.0 + stcgal 1.6 · R02-006） |
| [r02-mcs51-toolchain-periph-001.md](./r02-mcs51-toolchain-periph-001.md) | 外设/寄存器 | mcs51-toolchain | PCA/增强 PWM 通道寄存器 | 8051 工具链与下载 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（SDCC 4.4.0 + stcgal 1.6 · R02-001） |
| [r02-mcs51-toolchain-periph-002.md](./r02-mcs51-toolchain-periph-002.md) | 外设/寄存器 | mcs51-toolchain | PWM 停机与看门狗保护 | 8051 工具链与下载 外设/寄存器速查表：PWM 停机与看门狗保护（Keil C51 + STC-ISP · R02-002） |
| [r02-mcs51-toolchain-periph-003.md](./r02-mcs51-toolchain-periph-003.md) | 外设/寄存器 | mcs51-toolchain | 低功耗模式与唤醒寄存器 | 8051 工具链与下载 外设/寄存器速查表：低功耗模式与唤醒寄存器（STC-ISP v6.9x（UART/USB 冷启动下载） · R02-003） |
| [r02-mcs51-toolchain-periph-004.md](./r02-mcs51-toolchain-periph-004.md) | 外设/寄存器 | mcs51-toolchain | WDT_CONTR 看门狗寄存器 | 8051 工具链与下载 外设/寄存器速查表：WDT_CONTR 看门狗寄存器（uCsim s51 仿真 · R02-004） |
| [r02-mcs51-toolchain-periph-005.md](./r02-mcs51-toolchain-periph-005.md) | 外设/寄存器 | mcs51-toolchain | 外设时钟使能与复位 | 8051 工具链与下载 外设/寄存器速查表：外设时钟使能与复位（AT89 ISP 下载器 · R02-005） |
| [r02-mcs51-toolchain-periph-006.md](./r02-mcs51-toolchain-periph-006.md) | 外设/寄存器 | mcs51-toolchain | PxM0/PxM1 端口模式与 P2 复用 | 8051 工具链与下载 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（SDCC 4.4.0 + stcgal 1.6 · R02-006） |
| [r02-mcs51-toolchain-wiring-001.md](./r02-mcs51-toolchain-wiring-001.md) | 模块接线 | mcs51-toolchain | 光敏/LDR 与 ADC 分压 | 8051 工具链与下载 模块接线速查表：光敏/LDR 与 ADC 分压（SDCC 4.4.0 + stcgal 1.6 · R02-001） |
| [r02-mcs51-toolchain-wiring-002.md](./r02-mcs51-toolchain-wiring-002.md) | 模块接线 | mcs51-toolchain | 1-Wire DS18B20 温度传感器 | 8051 工具链与下载 模块接线速查表：1-Wire DS18B20 温度传感器（Keil C51 + STC-ISP · R02-002） |
| [r02-mcs51-toolchain-wiring-003.md](./r02-mcs51-toolchain-wiring-003.md) | 模块接线 | mcs51-toolchain | 电机驱动 A4988/TB6612 | 8051 工具链与下载 模块接线速查表：电机驱动 A4988/TB6612（STC-ISP v6.9x（UART/USB 冷启动下载） · R02-003） |
| [r02-mcs51-toolchain-toolchain-001.md](./r02-mcs51-toolchain-toolchain-001.md) | 工具链命令 | mcs51-toolchain | CMake/Kconfig 配置 | 8051 工具链与下载 工具链命令速查表：CMake/Kconfig 配置（SDCC 4.4.0 + stcgal 1.6 · R02-001） |
| [r02-mcs51-toolchain-toolchain-002.md](./r02-mcs51-toolchain-toolchain-002.md) | 工具链命令 | mcs51-toolchain | OpenOCD/GDB 脚本 | 8051 工具链与下载 工具链命令速查表：OpenOCD/GDB 脚本（Keil C51 + STC-ISP · R02-002） |
| [r02-mcs51-toolchain-toolchain-003.md](./r02-mcs51-toolchain-toolchain-003.md) | 工具链命令 | mcs51-toolchain | USB/串口设备权限排查 | 8051 工具链与下载 工具链命令速查表：USB/串口设备权限排查（STC-ISP v6.9x（UART/USB 冷启动下载） · R02-003） |
| [r02-mcs51-toolchain-toolchain-004.md](./r02-mcs51-toolchain-toolchain-004.md) | 工具链命令 | mcs51-toolchain | 批量编译与复现构建 | 8051 工具链与下载 工具链命令速查表：批量编译与复现构建（uCsim s51 仿真 · R02-004） |
| [r02-mcs51-toolchain-toolchain-005.md](./r02-mcs51-toolchain-toolchain-005.md) | 工具链命令 | mcs51-toolchain | 迁移后的工具链切换 | 8051 工具链与下载 工具链命令速查表：迁移后的工具链切换（AT89 ISP 下载器 · R02-005） |
| [r02-mcs51-toolchain-error-001.md](./r02-mcs51-toolchain-error-001.md) | 错误码 | mcs51-toolchain | 跑飞/复位与栈溢出 | 8051 工具链与下载 错误码速查表：跑飞/复位与栈溢出（SDCC 4.4.0 + stcgal 1.6 · R02-001） |
| [r02-mcs51-toolchain-error-002.md](./r02-mcs51-toolchain-error-002.md) | 错误码 | mcs51-toolchain | GPIO 输出无效/引脚占用 | 8051 工具链与下载 错误码速查表：GPIO 输出无效/引脚占用（Keil C51 + STC-ISP · R02-002） |
| [r02-mcs51-toolchain-error-003.md](./r02-mcs51-toolchain-error-003.md) | 错误码 | mcs51-toolchain | 中断不进与中断风暴 | 8051 工具链与下载 错误码速查表：中断不进与中断风暴（STC-ISP v6.9x（UART/USB 冷启动下载） · R02-003） |
| [r02-mcs51-toolchain-error-004.md](./r02-mcs51-toolchain-error-004.md) | 错误码 | mcs51-toolchain | 定时器/PWM 无输出 | 8051 工具链与下载 错误码速查表：定时器/PWM 无输出（uCsim s51 仿真 · R02-004） |
| [r02-mcs51-toolchain-api-001.md](./r02-mcs51-toolchain-api-001.md) | API 对照 | mcs51-toolchain | 低功耗进入与唤醒 API | 8051 工具链与下载 API 对照速查表：低功耗进入与唤醒 API（SDCC 4.4.0 + stcgal 1.6 · R02-001） |
| [r02-mcs51-toolchain-api-002.md](./r02-mcs51-toolchain-api-002.md) | API 对照 | mcs51-toolchain | 看门狗 API | 8051 工具链与下载 API 对照速查表：看门狗 API（Keil C51 + STC-ISP · R02-002） |
| [r02-mcs51-toolchain-api-003.md](./r02-mcs51-toolchain-api-003.md) | API 对照 | mcs51-toolchain | RTC/低功耗定时 API | 8051 工具链与下载 API 对照速查表：RTC/低功耗定时 API（STC-ISP v6.9x（UART/USB 冷启动下载） · R02-003） |
| [r02-mcs51-toolchain-porting-001.md](./r02-mcs51-toolchain-porting-001.md) | 移植/验证 | mcs51-toolchain | 引脚复用与启动约束迁移 | 8051 工具链与下载 移植/验证速查表：从 STM32F1 迁到 8051 工具链与下载——引脚复用与启动约束迁移（STM32F1 → 8051 工具链与下载 · R02-001） |
| [r02-mcs51-toolchain-porting-002.md](./r02-mcs51-toolchain-porting-002.md) | 移植/验证 | mcs51-toolchain | RTOS/SDK 适配迁移 | 8051 工具链与下载 移植/验证速查表：从 STM32F1 迁到 8051 工具链与下载——RTOS/SDK 适配迁移（STM32F1 → 8051 工具链与下载 · R02-002） |
| [r02-mcs51-toolchain-porting-003.md](./r02-mcs51-toolchain-porting-003.md) | 移植/验证 | mcs51-toolchain | 调试引脚与烧录接口迁移 | 8051 工具链与下载 移植/验证速查表：从 ATmega328P 迁到 8051 工具链与下载——调试引脚与烧录接口迁移（ATmega328P → 8051 工具链与下载 · R02-003） |
| [r02-stc15-pinout-001.md](./r02-stc15-pinout-001.md) | 引脚映射 | stc15 | GPIO 输入输出与上下拉 | STC15 引脚映射速查表：GPIO 输入输出与上下拉（STC15F2K60S2 · R02-001） |
| [r02-stc15-pinout-002.md](./r02-stc15-pinout-002.md) | 引脚映射 | stc15 | 中断引脚与边沿触发映射 | STC15 引脚映射速查表：中断引脚与边沿触发映射（STC15W4K58S4 · R02-002） |
| [r02-stc15-pinout-003.md](./r02-stc15-pinout-003.md) | 引脚映射 | stc15 | 定时器通道与 PWM 输出引脚 | STC15 引脚映射速查表：定时器通道与 PWM 输出引脚（STC15W408AS · R02-003） |
| [r02-stc15-pinout-004.md](./r02-stc15-pinout-004.md) | 引脚映射 | stc15 | 8051 引脚第二功能与下载引脚 | STC15 引脚映射速查表：8051 引脚第二功能与下载引脚（STC15F104W · R02-004） |
| [r02-stc15-pinout-005.md](./r02-stc15-pinout-005.md) | 引脚映射 | stc15 | 低功耗唤醒引脚 | STC15 引脚映射速查表：低功耗唤醒引脚（STC15W204S · R02-005） |
| [r02-stc15-pinout-006.md](./r02-stc15-pinout-006.md) | 引脚映射 | stc15 | 启动/Strapping 与复位引脚 | STC15 引脚映射速查表：启动/Strapping 与复位引脚（STC15F2K60S2 · R02-006） |
| [r02-stc15-pinout-007.md](./r02-stc15-pinout-007.md) | 引脚映射 | stc15 | ADC/模拟输入与参考电压 | STC15 引脚映射速查表：ADC/模拟输入与参考电压（STC15W4K58S4 · R02-007） |
| [r02-stc15-pinout-008.md](./r02-stc15-pinout-008.md) | 引脚映射 | stc15 | I2C/SPI/UART 复用引脚 | STC15 引脚映射速查表：I2C/SPI/UART 复用引脚（STC15W408AS · R02-008） |
| [r02-stc15-pinout-009.md](./r02-stc15-pinout-009.md) | 引脚映射 | stc15 | 板载 LED 与按键引脚 | STC15 引脚映射速查表：板载 LED 与按键引脚（STC15F104W · R02-009） |
| [r02-stc15-pinout-010.md](./r02-stc15-pinout-010.md) | 引脚映射 | stc15 | 电源、地与去耦引脚 | STC15 引脚映射速查表：电源、地与去耦引脚（STC15W204S · R02-010） |
| [r02-stc15-pinout-011.md](./r02-stc15-pinout-011.md) | 引脚映射 | stc15 | 晶振与时钟引脚 | STC15 引脚映射速查表：晶振与时钟引脚（STC15F2K60S2 · R02-011） |
| [r02-stc15-pinout-012.md](./r02-stc15-pinout-012.md) | 引脚映射 | stc15 | USB/SWD/JTAG/ISP 调试接口 | STC15 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（STC15W4K58S4 · R02-012） |
| [r02-stc15-periph-001.md](./r02-stc15-periph-001.md) | 外设/寄存器 | stc15 | PCA/增强 PWM 通道寄存器 | STC15 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（STC15F2K60S2 · R02-001） |
| [r02-stc15-periph-002.md](./r02-stc15-periph-002.md) | 外设/寄存器 | stc15 | PWM 停机与看门狗保护 | STC15 外设/寄存器速查表：PWM 停机与看门狗保护（STC15W4K58S4 · R02-002） |
| [r02-stc15-periph-003.md](./r02-stc15-periph-003.md) | 外设/寄存器 | stc15 | 低功耗模式与唤醒寄存器 | STC15 外设/寄存器速查表：低功耗模式与唤醒寄存器（STC15W408AS · R02-003） |
| [r02-stc15-periph-004.md](./r02-stc15-periph-004.md) | 外设/寄存器 | stc15 | WDT_CONTR 看门狗寄存器 | STC15 外设/寄存器速查表：WDT_CONTR 看门狗寄存器（STC15F104W · R02-004） |
| [r02-stc15-periph-005.md](./r02-stc15-periph-005.md) | 外设/寄存器 | stc15 | 外设时钟使能与复位 | STC15 外设/寄存器速查表：外设时钟使能与复位（STC15W204S · R02-005） |
| [r02-stc15-periph-006.md](./r02-stc15-periph-006.md) | 外设/寄存器 | stc15 | PxM0/PxM1 端口模式与 P2 复用 | STC15 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（STC15F2K60S2 · R02-006） |
| [r02-stc15-periph-007.md](./r02-stc15-periph-007.md) | 外设/寄存器 | stc15 | T0/T1 外部计数与 PCA 捕获 | STC15 外设/寄存器速查表：T0/T1 外部计数与 PCA 捕获（STC15W4K58S4 · R02-007） |
| [r02-stc15-periph-008.md](./r02-stc15-periph-008.md) | 外设/寄存器 | stc15 | ADC/比较器触发与采样寄存器 | STC15 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STC15W408AS · R02-008） |
| [r02-stc15-periph-009.md](./r02-stc15-periph-009.md) | 外设/寄存器 | stc15 | 低功耗定时与掉电唤醒 | STC15 外设/寄存器速查表：低功耗定时与掉电唤醒（STC15F104W · R02-009） |
| [r02-stc15-periph-010.md](./r02-stc15-periph-010.md) | 外设/寄存器 | stc15 | 定时器中断与串口波特率联动 | STC15 外设/寄存器速查表：定时器中断与串口波特率联动（STC15W204S · R02-010） |
| [r02-stc15-periph-011.md](./r02-stc15-periph-011.md) | 外设/寄存器 | stc15 | 中断优先级与向量表配置 | STC15 外设/寄存器速查表：中断优先级与向量表配置（STC15F2K60S2 · R02-011） |
| [r02-stc15-periph-012.md](./r02-stc15-periph-012.md) | 外设/寄存器 | stc15 | 复位源/启动配置/BOOT 寄存器 | STC15 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STC15W4K58S4 · R02-012） |
| [r02-stc15-wiring-001.md](./r02-stc15-wiring-001.md) | 模块接线 | stc15 | 光敏/LDR 与 ADC 分压 | STC15 模块接线速查表：光敏/LDR 与 ADC 分压（STC15F2K60S2 · R02-001） |
| [r02-stc15-wiring-002.md](./r02-stc15-wiring-002.md) | 模块接线 | stc15 | 1-Wire DS18B20 温度传感器 | STC15 模块接线速查表：1-Wire DS18B20 温度传感器（STC15W4K58S4 · R02-002） |
| [r02-stc15-wiring-003.md](./r02-stc15-wiring-003.md) | 模块接线 | stc15 | 电机驱动 A4988/TB6612 | STC15 模块接线速查表：电机驱动 A4988/TB6612（STC15W408AS · R02-003） |
| [r02-stc15-wiring-004.md](./r02-stc15-wiring-004.md) | 模块接线 | stc15 | 旋转编码器 + 定时器正交解码 | STC15 模块接线速查表：旋转编码器 + 定时器正交解码（STC15F104W · R02-004） |
| [r02-stc15-wiring-005.md](./r02-stc15-wiring-005.md) | 模块接线 | stc15 | 中断按键与低功耗唤醒 | STC15 模块接线速查表：中断按键与低功耗唤醒（STC15W204S · R02-005） |
| [r02-stc15-wiring-006.md](./r02-stc15-wiring-006.md) | 模块接线 | stc15 | 多模块共地与电源分配 | STC15 模块接线速查表：多模块共地与电源分配（STC15F2K60S2 · R02-006） |
| [r02-stc15-toolchain-001.md](./r02-stc15-toolchain-001.md) | 工具链命令 | stc15 | CMake/Kconfig 配置 | STC15 工具链命令速查表：CMake/Kconfig 配置（STC15F2K60S2 · R02-001） |
| [r02-stc15-toolchain-002.md](./r02-stc15-toolchain-002.md) | 工具链命令 | stc15 | OpenOCD/GDB 脚本 | STC15 工具链命令速查表：OpenOCD/GDB 脚本（STC15W4K58S4 · R02-002） |
| [r02-stc15-toolchain-003.md](./r02-stc15-toolchain-003.md) | 工具链命令 | stc15 | USB/串口设备权限排查 | STC15 工具链命令速查表：USB/串口设备权限排查（STC15W408AS · R02-003） |
| [r02-stc15-toolchain-004.md](./r02-stc15-toolchain-004.md) | 工具链命令 | stc15 | 批量编译与复现构建 | STC15 工具链命令速查表：批量编译与复现构建（STC15F104W · R02-004） |
| [r02-stc15-toolchain-005.md](./r02-stc15-toolchain-005.md) | 工具链命令 | stc15 | 迁移后的工具链切换 | STC15 工具链命令速查表：迁移后的工具链切换（STC15W204S · R02-005） |
| [r02-stc15-toolchain-006.md](./r02-stc15-toolchain-006.md) | 工具链命令 | stc15 | SDK 安装与版本检查 | STC15 工具链命令速查表：SDK 安装与版本检查（STC15F2K60S2 · R02-006） |
| [r02-stc15-toolchain-007.md](./r02-stc15-toolchain-007.md) | 工具链命令 | stc15 | 目标芯片/板级选择 | STC15 工具链命令速查表：目标芯片/板级选择（STC15W4K58S4 · R02-007） |
| [r02-stc15-toolchain-008.md](./r02-stc15-toolchain-008.md) | 工具链命令 | stc15 | 构建与编译命令 | STC15 工具链命令速查表：构建与编译命令（STC15W408AS · R02-008） |
| [r02-stc15-toolchain-009.md](./r02-stc15-toolchain-009.md) | 工具链命令 | stc15 | 烧录与下载命令 | STC15 工具链命令速查表：烧录与下载命令（STC15F104W · R02-009） |
| [r02-stc15-error-001.md](./r02-stc15-error-001.md) | 错误码 | stc15 | 跑飞/复位与栈溢出 | STC15 错误码速查表：跑飞/复位与栈溢出（STC15F2K60S2 · R02-001） |
| [r02-stc15-error-002.md](./r02-stc15-error-002.md) | 错误码 | stc15 | GPIO 输出无效/引脚占用 | STC15 错误码速查表：GPIO 输出无效/引脚占用（STC15W4K58S4 · R02-002） |
| [r02-stc15-error-003.md](./r02-stc15-error-003.md) | 错误码 | stc15 | 中断不进与中断风暴 | STC15 错误码速查表：中断不进与中断风暴（STC15W408AS · R02-003） |
| [r02-stc15-error-004.md](./r02-stc15-error-004.md) | 错误码 | stc15 | 定时器/PWM 无输出 | STC15 错误码速查表：定时器/PWM 无输出（STC15F104W · R02-004） |
| [r02-stc15-error-005.md](./r02-stc15-error-005.md) | 错误码 | stc15 | 时钟/波特率偏差 | STC15 错误码速查表：时钟/波特率偏差（STC15W204S · R02-005） |
| [r02-stc15-error-006.md](./r02-stc15-error-006.md) | 错误码 | stc15 | 低功耗无法唤醒/电流偏高 | STC15 错误码速查表：低功耗无法唤醒/电流偏高（STC15F2K60S2 · R02-006） |
| [r02-stc15-error-007.md](./r02-stc15-error-007.md) | 错误码 | stc15 | 看门狗复位循环 | STC15 错误码速查表：看门狗复位循环（STC15W4K58S4 · R02-007） |
| [r02-stc15-api-001.md](./r02-stc15-api-001.md) | API 对照 | stc15 | 低功耗进入与唤醒 API | STC15 API 对照速查表：低功耗进入与唤醒 API（STC15F2K60S2 · R02-001） |
| [r02-stc15-api-002.md](./r02-stc15-api-002.md) | API 对照 | stc15 | 看门狗 API | STC15 API 对照速查表：看门狗 API（STC15W4K58S4 · R02-002） |
| [r02-stc15-api-003.md](./r02-stc15-api-003.md) | API 对照 | stc15 | RTC/低功耗定时 API | STC15 API 对照速查表：RTC/低功耗定时 API（STC15W408AS · R02-003） |
| [r02-stc15-api-004.md](./r02-stc15-api-004.md) | API 对照 | stc15 | 外设时钟配置 API | STC15 API 对照速查表：外设时钟配置 API（STC15F104W · R02-004） |
| [r02-stc15-api-005.md](./r02-stc15-api-005.md) | API 对照 | stc15 | GPIO 复用/引脚配置 API | STC15 API 对照速查表：GPIO 复用/引脚配置 API（STC15W204S · R02-005） |
| [r02-stc15-porting-001.md](./r02-stc15-porting-001.md) | 移植/验证 | stc15 | 引脚复用与启动约束迁移 | STC15 移植/验证速查表：从 STM32F1 迁到 STC15——引脚复用与启动约束迁移（STM32F1 → STC15 · R02-001） |
| [r02-stc15-porting-002.md](./r02-stc15-porting-002.md) | 移植/验证 | stc15 | RTOS/SDK 适配迁移 | STC15 移植/验证速查表：从 STC89 迁到 STC15——RTOS/SDK 适配迁移（STC89 → STC15 · R02-002） |
| [r02-stc15-porting-003.md](./r02-stc15-porting-003.md) | 移植/验证 | stc15 | 调试引脚与烧录接口迁移 | STC15 移植/验证速查表：从 经典 8051 迁到 STC15——调试引脚与烧录接口迁移（经典 8051 → STC15 · R02-003） |
| [r02-stc15-porting-004.md](./r02-stc15-porting-004.md) | 移植/验证 | stc15 | RTC/低功耗定时迁移 | STC15 移植/验证速查表：从 STC89 迁到 STC15——RTC/低功耗定时迁移（STC89 → STC15 · R02-004） |
| [r02-stc8-pinout-001.md](./r02-stc8-pinout-001.md) | 引脚映射 | stc8 | GPIO 输入输出与上下拉 | STC8 引脚映射速查表：GPIO 输入输出与上下拉（STC8H8K64U · R02-001） |
| [r02-stc8-pinout-002.md](./r02-stc8-pinout-002.md) | 引脚映射 | stc8 | 中断引脚与边沿触发映射 | STC8 引脚映射速查表：中断引脚与边沿触发映射（STC8A8K64D4 · R02-002） |
| [r02-stc8-pinout-003.md](./r02-stc8-pinout-003.md) | 引脚映射 | stc8 | 定时器通道与 PWM 输出引脚 | STC8 引脚映射速查表：定时器通道与 PWM 输出引脚（STC8G1K08A · R02-003） |
| [r02-stc8-pinout-004.md](./r02-stc8-pinout-004.md) | 引脚映射 | stc8 | 8051 引脚第二功能与下载引脚 | STC8 引脚映射速查表：8051 引脚第二功能与下载引脚（STC8H4K64TL · R02-004） |
| [r02-stc8-pinout-005.md](./r02-stc8-pinout-005.md) | 引脚映射 | stc8 | 低功耗唤醒引脚 | STC8 引脚映射速查表：低功耗唤醒引脚（STC8C2K64S4 · R02-005） |
| [r02-stc8-pinout-006.md](./r02-stc8-pinout-006.md) | 引脚映射 | stc8 | 启动/Strapping 与复位引脚 | STC8 引脚映射速查表：启动/Strapping 与复位引脚（STC8H8K64U · R02-006） |
| [r02-stc8-pinout-007.md](./r02-stc8-pinout-007.md) | 引脚映射 | stc8 | ADC/模拟输入与参考电压 | STC8 引脚映射速查表：ADC/模拟输入与参考电压（STC8A8K64D4 · R02-007） |
| [r02-stc8-pinout-008.md](./r02-stc8-pinout-008.md) | 引脚映射 | stc8 | I2C/SPI/UART 复用引脚 | STC8 引脚映射速查表：I2C/SPI/UART 复用引脚（STC8G1K08A · R02-008） |
| [r02-stc8-pinout-009.md](./r02-stc8-pinout-009.md) | 引脚映射 | stc8 | 板载 LED 与按键引脚 | STC8 引脚映射速查表：板载 LED 与按键引脚（STC8H4K64TL · R02-009） |
| [r02-stc8-pinout-010.md](./r02-stc8-pinout-010.md) | 引脚映射 | stc8 | 电源、地与去耦引脚 | STC8 引脚映射速查表：电源、地与去耦引脚（STC8C2K64S4 · R02-010） |
| [r02-stc8-pinout-011.md](./r02-stc8-pinout-011.md) | 引脚映射 | stc8 | 晶振与时钟引脚 | STC8 引脚映射速查表：晶振与时钟引脚（STC8H8K64U · R02-011） |
| [r02-stc8-pinout-012.md](./r02-stc8-pinout-012.md) | 引脚映射 | stc8 | USB/SWD/JTAG/ISP 调试接口 | STC8 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（STC8A8K64D4 · R02-012） |
| [r02-stc8-pinout-013.md](./r02-stc8-pinout-013.md) | 引脚映射 | stc8 | Flash/PSRAM 占用引脚 | STC8 引脚映射速查表：Flash/PSRAM 占用引脚（STC8G1K08A · R02-013） |
| [r02-stc8-pinout-014.md](./r02-stc8-pinout-014.md) | 引脚映射 | stc8 | 外部中断引脚优先级与分组 | STC8 引脚映射速查表：外部中断引脚优先级与分组（STC8H4K64TL · R02-014） |
| [r02-stc8-pinout-015.md](./r02-stc8-pinout-015.md) | 引脚映射 | stc8 | 定时器输入捕获/编码器引脚 | STC8 引脚映射速查表：定时器输入捕获/编码器引脚（STC8C2K64S4 · R02-015） |
| [r02-stc8-periph-001.md](./r02-stc8-periph-001.md) | 外设/寄存器 | stc8 | PCA/增强 PWM 通道寄存器 | STC8 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（STC8H8K64U · R02-001） |
| [r02-stc8-periph-002.md](./r02-stc8-periph-002.md) | 外设/寄存器 | stc8 | PWM 停机与看门狗保护 | STC8 外设/寄存器速查表：PWM 停机与看门狗保护（STC8A8K64D4 · R02-002） |
| [r02-stc8-periph-003.md](./r02-stc8-periph-003.md) | 外设/寄存器 | stc8 | 低功耗模式与唤醒寄存器 | STC8 外设/寄存器速查表：低功耗模式与唤醒寄存器（STC8G1K08A · R02-003） |
| [r02-stc8-periph-004.md](./r02-stc8-periph-004.md) | 外设/寄存器 | stc8 | WDT_CONTR 看门狗寄存器 | STC8 外设/寄存器速查表：WDT_CONTR 看门狗寄存器（STC8H4K64TL · R02-004） |
| [r02-stc8-periph-005.md](./r02-stc8-periph-005.md) | 外设/寄存器 | stc8 | 外设时钟使能与复位 | STC8 外设/寄存器速查表：外设时钟使能与复位（STC8C2K64S4 · R02-005） |
| [r02-stc8-periph-006.md](./r02-stc8-periph-006.md) | 外设/寄存器 | stc8 | PxM0/PxM1 端口模式与 P2 复用 | STC8 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（STC8H8K64U · R02-006） |
| [r02-stc8-periph-007.md](./r02-stc8-periph-007.md) | 外设/寄存器 | stc8 | T0/T1 外部计数与 PCA 捕获 | STC8 外设/寄存器速查表：T0/T1 外部计数与 PCA 捕获（STC8A8K64D4 · R02-007） |
| [r02-stc8-periph-008.md](./r02-stc8-periph-008.md) | 外设/寄存器 | stc8 | ADC/比较器触发与采样寄存器 | STC8 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STC8G1K08A · R02-008） |
| [r02-stc8-periph-009.md](./r02-stc8-periph-009.md) | 外设/寄存器 | stc8 | 低功耗定时与掉电唤醒 | STC8 外设/寄存器速查表：低功耗定时与掉电唤醒（STC8H4K64TL · R02-009） |
| [r02-stc8-periph-010.md](./r02-stc8-periph-010.md) | 外设/寄存器 | stc8 | 定时器中断与串口波特率联动 | STC8 外设/寄存器速查表：定时器中断与串口波特率联动（STC8C2K64S4 · R02-010） |
| [r02-stc8-periph-011.md](./r02-stc8-periph-011.md) | 外设/寄存器 | stc8 | 中断优先级与向量表配置 | STC8 外设/寄存器速查表：中断优先级与向量表配置（STC8H8K64U · R02-011） |
| [r02-stc8-periph-012.md](./r02-stc8-periph-012.md) | 外设/寄存器 | stc8 | 复位源/启动配置/BOOT 寄存器 | STC8 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STC8A8K64D4 · R02-012） |
| [r02-stc8-periph-013.md](./r02-stc8-periph-013.md) | 外设/寄存器 | stc8 | 调试寄存器与断点观测 | STC8 外设/寄存器速查表：调试寄存器与断点观测（STC8G1K08A · R02-013） |
| [r02-stc8-periph-014.md](./r02-stc8-periph-014.md) | 外设/寄存器 | stc8 | GPIO 原子置位/翻转寄存器 | STC8 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（STC8H4K64TL · R02-014） |
| [r02-stc8-periph-015.md](./r02-stc8-periph-015.md) | 外设/寄存器 | stc8 | 寄存器读写宽度与保留位 | STC8 外设/寄存器速查表：寄存器读写宽度与保留位（STC8C2K64S4 · R02-015） |
| [r02-stc8-wiring-001.md](./r02-stc8-wiring-001.md) | 模块接线 | stc8 | 光敏/LDR 与 ADC 分压 | STC8 模块接线速查表：光敏/LDR 与 ADC 分压（STC8H8K64U · R02-001） |
| [r02-stc8-wiring-002.md](./r02-stc8-wiring-002.md) | 模块接线 | stc8 | 1-Wire DS18B20 温度传感器 | STC8 模块接线速查表：1-Wire DS18B20 温度传感器（STC8A8K64D4 · R02-002） |
| [r02-stc8-wiring-003.md](./r02-stc8-wiring-003.md) | 模块接线 | stc8 | 电机驱动 A4988/TB6612 | STC8 模块接线速查表：电机驱动 A4988/TB6612（STC8G1K08A · R02-003） |
| [r02-stc8-wiring-004.md](./r02-stc8-wiring-004.md) | 模块接线 | stc8 | 旋转编码器 + 定时器正交解码 | STC8 模块接线速查表：旋转编码器 + 定时器正交解码（STC8H4K64TL · R02-004） |
| [r02-stc8-wiring-005.md](./r02-stc8-wiring-005.md) | 模块接线 | stc8 | 中断按键与低功耗唤醒 | STC8 模块接线速查表：中断按键与低功耗唤醒（STC8C2K64S4 · R02-005） |
| [r02-stc8-wiring-006.md](./r02-stc8-wiring-006.md) | 模块接线 | stc8 | 多模块共地与电源分配 | STC8 模块接线速查表：多模块共地与电源分配（STC8H8K64U · R02-006） |
| [r02-stc8-toolchain-001.md](./r02-stc8-toolchain-001.md) | 工具链命令 | stc8 | CMake/Kconfig 配置 | STC8 工具链命令速查表：CMake/Kconfig 配置（STC8H8K64U · R02-001） |
| [r02-stc8-toolchain-002.md](./r02-stc8-toolchain-002.md) | 工具链命令 | stc8 | OpenOCD/GDB 脚本 | STC8 工具链命令速查表：OpenOCD/GDB 脚本（STC8A8K64D4 · R02-002） |
| [r02-stc8-toolchain-003.md](./r02-stc8-toolchain-003.md) | 工具链命令 | stc8 | USB/串口设备权限排查 | STC8 工具链命令速查表：USB/串口设备权限排查（STC8G1K08A · R02-003） |
| [r02-stc8-toolchain-004.md](./r02-stc8-toolchain-004.md) | 工具链命令 | stc8 | 批量编译与复现构建 | STC8 工具链命令速查表：批量编译与复现构建（STC8H4K64TL · R02-004） |
| [r02-stc8-toolchain-005.md](./r02-stc8-toolchain-005.md) | 工具链命令 | stc8 | 迁移后的工具链切换 | STC8 工具链命令速查表：迁移后的工具链切换（STC8C2K64S4 · R02-005） |
| [r02-stc8-toolchain-006.md](./r02-stc8-toolchain-006.md) | 工具链命令 | stc8 | SDK 安装与版本检查 | STC8 工具链命令速查表：SDK 安装与版本检查（STC8H8K64U · R02-006） |
| [r02-stc8-toolchain-007.md](./r02-stc8-toolchain-007.md) | 工具链命令 | stc8 | 目标芯片/板级选择 | STC8 工具链命令速查表：目标芯片/板级选择（STC8A8K64D4 · R02-007） |
| [r02-stc8-toolchain-008.md](./r02-stc8-toolchain-008.md) | 工具链命令 | stc8 | 构建与编译命令 | STC8 工具链命令速查表：构建与编译命令（STC8G1K08A · R02-008） |
| [r02-stc8-toolchain-009.md](./r02-stc8-toolchain-009.md) | 工具链命令 | stc8 | 烧录与下载命令 | STC8 工具链命令速查表：烧录与下载命令（STC8H4K64TL · R02-009） |
| [r02-stc8-toolchain-010.md](./r02-stc8-toolchain-010.md) | 工具链命令 | stc8 | 调试器连接与 GDB | STC8 工具链命令速查表：调试器连接与 GDB（STC8C2K64S4 · R02-010） |
| [r02-stc8-error-001.md](./r02-stc8-error-001.md) | 错误码 | stc8 | 跑飞/复位与栈溢出 | STC8 错误码速查表：跑飞/复位与栈溢出（STC8H8K64U · R02-001） |
| [r02-stc8-error-002.md](./r02-stc8-error-002.md) | 错误码 | stc8 | GPIO 输出无效/引脚占用 | STC8 错误码速查表：GPIO 输出无效/引脚占用（STC8A8K64D4 · R02-002） |
| [r02-stc8-error-003.md](./r02-stc8-error-003.md) | 错误码 | stc8 | 中断不进与中断风暴 | STC8 错误码速查表：中断不进与中断风暴（STC8G1K08A · R02-003） |
| [r02-stc8-error-004.md](./r02-stc8-error-004.md) | 错误码 | stc8 | 定时器/PWM 无输出 | STC8 错误码速查表：定时器/PWM 无输出（STC8H4K64TL · R02-004） |
| [r02-stc8-error-005.md](./r02-stc8-error-005.md) | 错误码 | stc8 | 时钟/波特率偏差 | STC8 错误码速查表：时钟/波特率偏差（STC8C2K64S4 · R02-005） |
| [r02-stc8-error-006.md](./r02-stc8-error-006.md) | 错误码 | stc8 | 低功耗无法唤醒/电流偏高 | STC8 错误码速查表：低功耗无法唤醒/电流偏高（STC8H8K64U · R02-006） |
| [r02-stc8-error-007.md](./r02-stc8-error-007.md) | 错误码 | stc8 | 看门狗复位循环 | STC8 错误码速查表：看门狗复位循环（STC8A8K64D4 · R02-007） |
| [r02-stc8-api-001.md](./r02-stc8-api-001.md) | API 对照 | stc8 | 低功耗进入与唤醒 API | STC8 API 对照速查表：低功耗进入与唤醒 API（STC8H8K64U · R02-001） |
| [r02-stc8-api-002.md](./r02-stc8-api-002.md) | API 对照 | stc8 | 看门狗 API | STC8 API 对照速查表：看门狗 API（STC8A8K64D4 · R02-002） |
| [r02-stc8-api-003.md](./r02-stc8-api-003.md) | API 对照 | stc8 | RTC/低功耗定时 API | STC8 API 对照速查表：RTC/低功耗定时 API（STC8G1K08A · R02-003） |
| [r02-stc8-api-004.md](./r02-stc8-api-004.md) | API 对照 | stc8 | 外设时钟配置 API | STC8 API 对照速查表：外设时钟配置 API（STC8H4K64TL · R02-004） |
| [r02-stc8-api-005.md](./r02-stc8-api-005.md) | API 对照 | stc8 | GPIO 复用/引脚配置 API | STC8 API 对照速查表：GPIO 复用/引脚配置 API（STC8C2K64S4 · R02-005） |
| [r02-stc8-api-006.md](./r02-stc8-api-006.md) | API 对照 | stc8 | 中断使能/优先级 SFR API | STC8 API 对照速查表：中断使能/优先级 SFR API（STC8H8K64U · R02-006） |
| [r02-stc8-api-007.md](./r02-stc8-api-007.md) | API 对照 | stc8 | 延时/系统时基 API | STC8 API 对照速查表：延时/系统时基 API（STC8A8K64D4 · R02-007） |
| [r02-stc8-porting-001.md](./r02-stc8-porting-001.md) | 移植/验证 | stc8 | 引脚复用与启动约束迁移 | STC8 移植/验证速查表：从 STM32F1 迁到 STC8——引脚复用与启动约束迁移（STM32F1 → STC8 · R02-001） |
| [r02-stc8-porting-002.md](./r02-stc8-porting-002.md) | 移植/验证 | stc8 | RTOS/SDK 适配迁移 | STC8 移植/验证速查表：从 STC89 迁到 STC8——RTOS/SDK 适配迁移（STC89 → STC8 · R02-002） |
| [r02-stc8-porting-003.md](./r02-stc8-porting-003.md) | 移植/验证 | stc8 | 调试引脚与烧录接口迁移 | STC8 移植/验证速查表：从 STC15 迁到 STC8——调试引脚与烧录接口迁移（STC15 → STC8 · R02-003） |
| [r02-stc8-porting-004.md](./r02-stc8-porting-004.md) | 移植/验证 | stc8 | RTC/低功耗定时迁移 | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——RTC/低功耗定时迁移（经典 8051 → STC8 · R02-004） |
| [r02-stc8-porting-005.md](./r02-stc8-porting-005.md) | 移植/验证 | stc8 | ADC/比较器迁移 | STC8 移植/验证速查表：从 STC89 迁到 STC8——ADC/比较器迁移（STC89 → STC8 · R02-005） |
| [r02-stc89-pinout-001.md](./r02-stc89-pinout-001.md) | 引脚映射 | stc89 | GPIO 输入输出与上下拉 | STC89 引脚映射速查表：GPIO 输入输出与上下拉（STC89C52RC · R02-001） |
| [r02-stc89-pinout-002.md](./r02-stc89-pinout-002.md) | 引脚映射 | stc89 | 中断引脚与边沿触发映射 | STC89 引脚映射速查表：中断引脚与边沿触发映射（STC89C51RC · R02-002） |
| [r02-stc89-pinout-003.md](./r02-stc89-pinout-003.md) | 引脚映射 | stc89 | 定时器通道与 PWM 输出引脚 | STC89 引脚映射速查表：定时器通道与 PWM 输出引脚（STC89C58RD+ · R02-003） |
| [r02-stc89-pinout-004.md](./r02-stc89-pinout-004.md) | 引脚映射 | stc89 | 8051 引脚第二功能与下载引脚 | STC89 引脚映射速查表：8051 引脚第二功能与下载引脚（STC89LE52RC（3.3V） · R02-004） |
| [r02-stc89-pinout-005.md](./r02-stc89-pinout-005.md) | 引脚映射 | stc89 | 低功耗唤醒引脚 | STC89 引脚映射速查表：低功耗唤醒引脚（STC89C52 最小系统板 · R02-005） |
| [r02-stc89-pinout-006.md](./r02-stc89-pinout-006.md) | 引脚映射 | stc89 | 启动/Strapping 与复位引脚 | STC89 引脚映射速查表：启动/Strapping 与复位引脚（STC89C52RC · R02-006） |
| [r02-stc89-pinout-007.md](./r02-stc89-pinout-007.md) | 引脚映射 | stc89 | ADC/模拟输入与参考电压 | STC89 引脚映射速查表：ADC/模拟输入与参考电压（STC89C51RC · R02-007） |
| [r02-stc89-pinout-008.md](./r02-stc89-pinout-008.md) | 引脚映射 | stc89 | I2C/SPI/UART 复用引脚 | STC89 引脚映射速查表：I2C/SPI/UART 复用引脚（STC89C58RD+ · R02-008） |
| [r02-stc89-pinout-009.md](./r02-stc89-pinout-009.md) | 引脚映射 | stc89 | 板载 LED 与按键引脚 | STC89 引脚映射速查表：板载 LED 与按键引脚（STC89LE52RC（3.3V） · R02-009） |
| [r02-stc89-pinout-010.md](./r02-stc89-pinout-010.md) | 引脚映射 | stc89 | 电源、地与去耦引脚 | STC89 引脚映射速查表：电源、地与去耦引脚（STC89C52 最小系统板 · R02-010） |
| [r02-stc89-pinout-011.md](./r02-stc89-pinout-011.md) | 引脚映射 | stc89 | 晶振与时钟引脚 | STC89 引脚映射速查表：晶振与时钟引脚（STC89C52RC · R02-011） |
| [r02-stc89-pinout-012.md](./r02-stc89-pinout-012.md) | 引脚映射 | stc89 | USB/SWD/JTAG/ISP 调试接口 | STC89 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（STC89C51RC · R02-012） |
| [r02-stc89-periph-001.md](./r02-stc89-periph-001.md) | 外设/寄存器 | stc89 | PCA/增强 PWM 通道寄存器 | STC89 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（STC89C52RC · R02-001） |
| [r02-stc89-periph-002.md](./r02-stc89-periph-002.md) | 外设/寄存器 | stc89 | PWM 停机与看门狗保护 | STC89 外设/寄存器速查表：PWM 停机与看门狗保护（STC89C51RC · R02-002） |
| [r02-stc89-periph-003.md](./r02-stc89-periph-003.md) | 外设/寄存器 | stc89 | 低功耗模式与唤醒寄存器 | STC89 外设/寄存器速查表：低功耗模式与唤醒寄存器（STC89C58RD+ · R02-003） |
| [r02-stc89-periph-004.md](./r02-stc89-periph-004.md) | 外设/寄存器 | stc89 | WDT_CONTR 看门狗寄存器 | STC89 外设/寄存器速查表：WDT_CONTR 看门狗寄存器（STC89LE52RC（3.3V） · R02-004） |
| [r02-stc89-periph-005.md](./r02-stc89-periph-005.md) | 外设/寄存器 | stc89 | 外设时钟使能与复位 | STC89 外设/寄存器速查表：外设时钟使能与复位（STC89C52 最小系统板 · R02-005） |
| [r02-stc89-periph-006.md](./r02-stc89-periph-006.md) | 外设/寄存器 | stc89 | PxM0/PxM1 端口模式与 P2 复用 | STC89 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（STC89C52RC · R02-006） |
| [r02-stc89-periph-007.md](./r02-stc89-periph-007.md) | 外设/寄存器 | stc89 | T0/T1 外部计数与 PCA 捕获 | STC89 外设/寄存器速查表：T0/T1 外部计数与 PCA 捕获（STC89C51RC · R02-007） |
| [r02-stc89-periph-008.md](./r02-stc89-periph-008.md) | 外设/寄存器 | stc89 | ADC/比较器触发与采样寄存器 | STC89 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STC89C58RD+ · R02-008） |
| [r02-stc89-periph-009.md](./r02-stc89-periph-009.md) | 外设/寄存器 | stc89 | 低功耗定时与掉电唤醒 | STC89 外设/寄存器速查表：低功耗定时与掉电唤醒（STC89LE52RC（3.3V） · R02-009） |
| [r02-stc89-periph-010.md](./r02-stc89-periph-010.md) | 外设/寄存器 | stc89 | 定时器中断与串口波特率联动 | STC89 外设/寄存器速查表：定时器中断与串口波特率联动（STC89C52 最小系统板 · R02-010） |
| [r02-stc89-periph-011.md](./r02-stc89-periph-011.md) | 外设/寄存器 | stc89 | 中断优先级与向量表配置 | STC89 外设/寄存器速查表：中断优先级与向量表配置（STC89C52RC · R02-011） |
| [r02-stc89-periph-012.md](./r02-stc89-periph-012.md) | 外设/寄存器 | stc89 | 复位源/启动配置/BOOT 寄存器 | STC89 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STC89C51RC · R02-012） |
| [r02-stc89-wiring-001.md](./r02-stc89-wiring-001.md) | 模块接线 | stc89 | 光敏/LDR 与 ADC 分压 | STC89 模块接线速查表：光敏/LDR 与 ADC 分压（STC89C52RC · R02-001） |
| [r02-stc89-wiring-002.md](./r02-stc89-wiring-002.md) | 模块接线 | stc89 | 1-Wire DS18B20 温度传感器 | STC89 模块接线速查表：1-Wire DS18B20 温度传感器（STC89C51RC · R02-002） |
| [r02-stc89-wiring-003.md](./r02-stc89-wiring-003.md) | 模块接线 | stc89 | 电机驱动 A4988/TB6612 | STC89 模块接线速查表：电机驱动 A4988/TB6612（STC89C58RD+ · R02-003） |
| [r02-stc89-wiring-004.md](./r02-stc89-wiring-004.md) | 模块接线 | stc89 | 旋转编码器 + 定时器正交解码 | STC89 模块接线速查表：旋转编码器 + 定时器正交解码（STC89LE52RC（3.3V） · R02-004） |
| [r02-stc89-wiring-005.md](./r02-stc89-wiring-005.md) | 模块接线 | stc89 | 中断按键与低功耗唤醒 | STC89 模块接线速查表：中断按键与低功耗唤醒（STC89C52 最小系统板 · R02-005） |
| [r02-stc89-toolchain-001.md](./r02-stc89-toolchain-001.md) | 工具链命令 | stc89 | CMake/Kconfig 配置 | STC89 工具链命令速查表：CMake/Kconfig 配置（STC89C52RC · R02-001） |
| [r02-stc89-toolchain-002.md](./r02-stc89-toolchain-002.md) | 工具链命令 | stc89 | OpenOCD/GDB 脚本 | STC89 工具链命令速查表：OpenOCD/GDB 脚本（STC89C51RC · R02-002） |
| [r02-stc89-toolchain-003.md](./r02-stc89-toolchain-003.md) | 工具链命令 | stc89 | USB/串口设备权限排查 | STC89 工具链命令速查表：USB/串口设备权限排查（STC89C58RD+ · R02-003） |
| [r02-stc89-toolchain-004.md](./r02-stc89-toolchain-004.md) | 工具链命令 | stc89 | 批量编译与复现构建 | STC89 工具链命令速查表：批量编译与复现构建（STC89LE52RC（3.3V） · R02-004） |
| [r02-stc89-toolchain-005.md](./r02-stc89-toolchain-005.md) | 工具链命令 | stc89 | 迁移后的工具链切换 | STC89 工具链命令速查表：迁移后的工具链切换（STC89C52 最小系统板 · R02-005） |
| [r02-stc89-toolchain-006.md](./r02-stc89-toolchain-006.md) | 工具链命令 | stc89 | SDK 安装与版本检查 | STC89 工具链命令速查表：SDK 安装与版本检查（STC89C52RC · R02-006） |
| [r02-stc89-toolchain-007.md](./r02-stc89-toolchain-007.md) | 工具链命令 | stc89 | 目标芯片/板级选择 | STC89 工具链命令速查表：目标芯片/板级选择（STC89C51RC · R02-007） |
| [r02-stc89-toolchain-008.md](./r02-stc89-toolchain-008.md) | 工具链命令 | stc89 | 构建与编译命令 | STC89 工具链命令速查表：构建与编译命令（STC89C58RD+ · R02-008） |
| [r02-stc89-toolchain-009.md](./r02-stc89-toolchain-009.md) | 工具链命令 | stc89 | 烧录与下载命令 | STC89 工具链命令速查表：烧录与下载命令（STC89LE52RC（3.3V） · R02-009） |
| [r02-stc89-error-001.md](./r02-stc89-error-001.md) | 错误码 | stc89 | 跑飞/复位与栈溢出 | STC89 错误码速查表：跑飞/复位与栈溢出（STC89C52RC · R02-001） |
| [r02-stc89-error-002.md](./r02-stc89-error-002.md) | 错误码 | stc89 | GPIO 输出无效/引脚占用 | STC89 错误码速查表：GPIO 输出无效/引脚占用（STC89C51RC · R02-002） |
| [r02-stc89-error-003.md](./r02-stc89-error-003.md) | 错误码 | stc89 | 中断不进与中断风暴 | STC89 错误码速查表：中断不进与中断风暴（STC89C58RD+ · R02-003） |
| [r02-stc89-error-004.md](./r02-stc89-error-004.md) | 错误码 | stc89 | 定时器/PWM 无输出 | STC89 错误码速查表：定时器/PWM 无输出（STC89LE52RC（3.3V） · R02-004） |
| [r02-stc89-error-005.md](./r02-stc89-error-005.md) | 错误码 | stc89 | 时钟/波特率偏差 | STC89 错误码速查表：时钟/波特率偏差（STC89C52 最小系统板 · R02-005） |
| [r02-stc89-error-006.md](./r02-stc89-error-006.md) | 错误码 | stc89 | 低功耗无法唤醒/电流偏高 | STC89 错误码速查表：低功耗无法唤醒/电流偏高（STC89C52RC · R02-006） |
| [r02-stc89-error-007.md](./r02-stc89-error-007.md) | 错误码 | stc89 | 看门狗复位循环 | STC89 错误码速查表：看门狗复位循环（STC89C51RC · R02-007） |
| [r02-stc89-api-001.md](./r02-stc89-api-001.md) | API 对照 | stc89 | 低功耗进入与唤醒 API | STC89 API 对照速查表：低功耗进入与唤醒 API（STC89C52RC · R02-001） |
| [r02-stc89-api-002.md](./r02-stc89-api-002.md) | API 对照 | stc89 | 看门狗 API | STC89 API 对照速查表：看门狗 API（STC89C51RC · R02-002） |
| [r02-stc89-api-003.md](./r02-stc89-api-003.md) | API 对照 | stc89 | RTC/低功耗定时 API | STC89 API 对照速查表：RTC/低功耗定时 API（STC89C58RD+ · R02-003） |
| [r02-stc89-api-004.md](./r02-stc89-api-004.md) | API 对照 | stc89 | 外设时钟配置 API | STC89 API 对照速查表：外设时钟配置 API（STC89LE52RC（3.3V） · R02-004） |
| [r02-stc89-api-005.md](./r02-stc89-api-005.md) | API 对照 | stc89 | GPIO 复用/引脚配置 API | STC89 API 对照速查表：GPIO 复用/引脚配置 API（STC89C52 最小系统板 · R02-005） |
| [r02-stc89-api-006.md](./r02-stc89-api-006.md) | API 对照 | stc89 | 中断使能/优先级 SFR API | STC89 API 对照速查表：中断使能/优先级 SFR API（STC89C52RC · R02-006） |
| [r02-stc89-porting-001.md](./r02-stc89-porting-001.md) | 移植/验证 | stc89 | 引脚复用与启动约束迁移 | STC89 移植/验证速查表：从 经典 8051 迁到 STC89——引脚复用与启动约束迁移（经典 8051 → STC89 · R02-001） |
| [r02-stc89-porting-002.md](./r02-stc89-porting-002.md) | 移植/验证 | stc89 | RTOS/SDK 适配迁移 | STC89 移植/验证速查表：从 STM32F1 迁到 STC89——RTOS/SDK 适配迁移（STM32F1 → STC89 · R02-002） |
| [r02-stc89-porting-003.md](./r02-stc89-porting-003.md) | 移植/验证 | stc89 | 调试引脚与烧录接口迁移 | STC89 移植/验证速查表：从 STC15 迁到 STC89——调试引脚与烧录接口迁移（STC15 → STC89 · R02-003） |
| [r02-stc89-porting-004.md](./r02-stc89-porting-004.md) | 移植/验证 | stc89 | RTC/低功耗定时迁移 | STC89 移植/验证速查表：从 STM32F1 迁到 STC89——RTC/低功耗定时迁移（STM32F1 → STC89 · R02-004） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 250 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 5 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| classic51 | 45 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 7、错误码 5、API 对照 4、移植/验证 4 |
| stc89 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 5、工具链命令 9、错误码 7、API 对照 6、移植/验证 4 |
| stc15 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 6、工具链命令 9、错误码 7、API 对照 5、移植/验证 4 |
| stc8 | 65 | 引脚映射 15、外设/寄存器 15、模块接线 6、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| mcs51-toolchain | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 3、移植/验证 3 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-classic51-pinout-001.md](./r03-classic51-pinout-001.md) | 引脚映射 | classic51 | UART：UART RS232/RS485 收发器与方向引脚 | 经典 8051 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（AT89S51 · R03-001） |
| [r03-classic51-pinout-002.md](./r03-classic51-pinout-002.md) | 引脚映射 | classic51 | UART：UART 自动下载与 BOOT 控制引脚 | 经典 8051 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（AT89C51 · R03-002） |
| [r03-classic51-pinout-003.md](./r03-classic51-pinout-003.md) | 引脚映射 | classic51 | UART：LPUART/低功耗串口引脚与唤醒 | 经典 8051 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（AT89S52（8052 兼容） · R03-003） |
| [r03-classic51-pinout-004.md](./r03-classic51-pinout-004.md) | 引脚映射 | classic51 | UART：UART 多实例复用与引脚重映射 | 经典 8051 引脚映射速查表：UART 多实例复用与引脚重映射（8051 最小系统板 · R03-004） |
| [r03-classic51-pinout-005.md](./r03-classic51-pinout-005.md) | 引脚映射 | classic51 | UART：UART 隔离/浪涌保护与共地引脚 | 经典 8051 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（AT89S8253 · R03-005） |
| [r03-classic51-pinout-006.md](./r03-classic51-pinout-006.md) | 引脚映射 | classic51 | UART：UART 波特率误差与晶振时钟引脚 | 经典 8051 引脚映射速查表：UART 波特率误差与晶振时钟引脚（AT89S51 · R03-006） |
| [r03-classic51-pinout-007.md](./r03-classic51-pinout-007.md) | 引脚映射 | classic51 | CAN：CAN TX/RX 收发器引脚与终端电阻 | 经典 8051 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（AT89C51 · R03-007） |
| [r03-classic51-pinout-008.md](./r03-classic51-pinout-008.md) | 引脚映射 | classic51 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | 经典 8051 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（AT89S52（8052 兼容） · R03-008） |
| [r03-classic51-pinout-009.md](./r03-classic51-pinout-009.md) | 引脚映射 | classic51 | CAN：CAN 隔离收发器与共模电感引脚 | 经典 8051 引脚映射速查表：CAN 隔离收发器与共模电感引脚（8051 最小系统板 · R03-009） |
| [r03-classic51-pinout-010.md](./r03-classic51-pinout-010.md) | 引脚映射 | classic51 | CAN：CAN 位定时与采样点时钟源引脚 | 经典 8051 引脚映射速查表：CAN 位定时与采样点时钟源引脚（AT89S8253 · R03-010） |
| [r03-classic51-periph-001.md](./r03-classic51-periph-001.md) | 外设/寄存器 | classic51 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | 经典 8051 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（AT89S51 · R03-001） |
| [r03-classic51-periph-002.md](./r03-classic51-periph-002.md) | 外设/寄存器 | classic51 | CAN：CAN 接收过滤器与 FIFO 寄存器 | 经典 8051 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（AT89C51 · R03-002） |
| [r03-classic51-periph-003.md](./r03-classic51-periph-003.md) | 外设/寄存器 | classic51 | CAN：CAN 中断使能与错误状态寄存器 | 经典 8051 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（AT89S52（8052 兼容） · R03-003） |
| [r03-classic51-periph-004.md](./r03-classic51-periph-004.md) | 外设/寄存器 | classic51 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | 经典 8051 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（8051 最小系统板 · R03-004） |
| [r03-classic51-periph-005.md](./r03-classic51-periph-005.md) | 外设/寄存器 | classic51 | CAN：CAN 2.0B 位定时与帧格式 | 经典 8051 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（AT89S8253 · R03-005） |
| [r03-classic51-periph-006.md](./r03-classic51-periph-006.md) | 外设/寄存器 | classic51 | CAN：CAN 收发器待机/使能与唤醒寄存器 | 经典 8051 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（AT89S51 · R03-006） |
| [r03-classic51-periph-007.md](./r03-classic51-periph-007.md) | 外设/寄存器 | classic51 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | 经典 8051 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（AT89C51 · R03-007） |
| [r03-classic51-periph-008.md](./r03-classic51-periph-008.md) | 外设/寄存器 | classic51 | I2C：I2C 地址寄存器与读写位配置 | 经典 8051 外设/寄存器速查表：I2C 地址寄存器与读写位配置（AT89S52（8052 兼容） · R03-008） |
| [r03-classic51-periph-009.md](./r03-classic51-periph-009.md) | 外设/寄存器 | classic51 | I2C：I2C 时钟分频/时序寄存器计算 | 经典 8051 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（8051 最小系统板 · R03-009） |
| [r03-classic51-periph-010.md](./r03-classic51-periph-010.md) | 外设/寄存器 | classic51 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 经典 8051 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（AT89S8253 · R03-010） |
| [r03-classic51-wiring-001.md](./r03-classic51-wiring-001.md) | 模块接线 | classic51 | I2C：I2C 电平转换模块 3.3V/5V 接线 | 经典 8051 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（AT89S51 · R03-001） |
| [r03-classic51-wiring-002.md](./r03-classic51-wiring-002.md) | 模块接线 | classic51 | I2C：I2C 长线延长器/缓冲器接线 | 经典 8051 模块接线速查表：I2C 长线延长器/缓冲器接线（AT89C51 · R03-002） |
| [r03-classic51-wiring-003.md](./r03-classic51-wiring-003.md) | 模块接线 | classic51 | I2C：I2C 隔离器与共地处理 | 经典 8051 模块接线速查表：I2C 隔离器与共地处理（AT89S52（8052 兼容） · R03-003） |
| [r03-classic51-wiring-004.md](./r03-classic51-wiring-004.md) | 模块接线 | classic51 | I2C：I2C 时钟拉伸模块与挂死恢复 | 经典 8051 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（8051 最小系统板 · R03-004） |
| [r03-classic51-wiring-005.md](./r03-classic51-wiring-005.md) | 模块接线 | classic51 | I2C：I2C 上拉电阻选型与总线电容 | 经典 8051 模块接线速查表：I2C 上拉电阻选型与总线电容（AT89S8253 · R03-005） |
| [r03-classic51-toolchain-001.md](./r03-classic51-toolchain-001.md) | 工具链命令 | classic51 | SPI：SPI 逻辑分析仪模式解码命令 | 经典 8051 工具链命令速查表：SPI 逻辑分析仪模式解码命令（AT89S51 · R03-001） |
| [r03-classic51-toolchain-002.md](./r03-classic51-toolchain-002.md) | 工具链命令 | classic51 | SPI：SPI Flash ID/读写擦除命令 | 经典 8051 工具链命令速查表：SPI Flash ID/读写擦除命令（AT89C51 · R03-002） |
| [r03-classic51-toolchain-003.md](./r03-classic51-toolchain-003.md) | 工具链命令 | classic51 | SPI：SPI 时钟/CS 波形与示波器测量 | 经典 8051 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（AT89S52（8052 兼容） · R03-003） |
| [r03-classic51-toolchain-004.md](./r03-classic51-toolchain-004.md) | 工具链命令 | classic51 | SPI：SPI DMA 吞吐测试与性能命令 | 经典 8051 工具链命令速查表：SPI DMA 吞吐测试与性能命令（8051 最小系统板 · R03-004） |
| [r03-classic51-toolchain-005.md](./r03-classic51-toolchain-005.md) | 工具链命令 | classic51 | SPI：SPI 设备树/spidev 测试命令 | 经典 8051 工具链命令速查表：SPI 设备树/spidev 测试命令（AT89S8253 · R03-005） |
| [r03-classic51-toolchain-006.md](./r03-classic51-toolchain-006.md) | 工具链命令 | classic51 | SPI：SPI 错误日志与寄存器 dump 命令 | 经典 8051 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（AT89S51 · R03-006） |
| [r03-classic51-toolchain-007.md](./r03-classic51-toolchain-007.md) | 工具链命令 | classic51 | UART：UART 串口工具与波特率测试命令 | 经典 8051 工具链命令速查表：UART 串口工具与波特率测试命令（AT89C51 · R03-007） |
| [r03-classic51-error-001.md](./r03-classic51-error-001.md) | 错误码 | classic51 | UART：UART 校验错误 PE 与配置不匹配 | 经典 8051 错误码速查表：UART 校验错误 PE 与配置不匹配（AT89S51 · R03-001） |
| [r03-classic51-error-002.md](./r03-classic51-error-002.md) | 错误码 | classic51 | UART：UART 波特率误差/乱码错误 | 经典 8051 错误码速查表：UART 波特率误差/乱码错误（AT89C51 · R03-002） |
| [r03-classic51-error-003.md](./r03-classic51-error-003.md) | 错误码 | classic51 | UART：UART TX/RX 接反/未共地错误 | 经典 8051 错误码速查表：UART TX/RX 接反/未共地错误（AT89S52（8052 兼容） · R03-003） |
| [r03-classic51-error-004.md](./r03-classic51-error-004.md) | 错误码 | classic51 | UART：UART 流控 CTS 阻塞/死锁 | 经典 8051 错误码速查表：UART 流控 CTS 阻塞/死锁（8051 最小系统板 · R03-004） |
| [r03-classic51-error-005.md](./r03-classic51-error-005.md) | 错误码 | classic51 | UART：UART DMA+IDLE 丢帧/分包错误 | 经典 8051 错误码速查表：UART DMA+IDLE 丢帧/分包错误（AT89S8253 · R03-005） |
| [r03-classic51-api-001.md](./r03-classic51-api-001.md) | API 对照 | classic51 | CAN：CAN 报文接收与过滤器 API | 经典 8051 API 对照速查表：CAN 报文接收与过滤器 API（AT89S51 · R03-001） |
| [r03-classic51-api-002.md](./r03-classic51-api-002.md) | API 对照 | classic51 | CAN：CAN 中断/回调与错误处理 API | 经典 8051 API 对照速查表：CAN 中断/回调与错误处理 API（AT89C51 · R03-002） |
| [r03-classic51-api-003.md](./r03-classic51-api-003.md) | API 对照 | classic51 | CAN：CAN 错误状态/恢复 API | 经典 8051 API 对照速查表：CAN 错误状态/恢复 API（AT89S52（8052 兼容） · R03-003） |
| [r03-classic51-api-004.md](./r03-classic51-api-004.md) | API 对照 | classic51 | CAN：CAN 2.0B 帧格式与发送 API | 经典 8051 API 对照速查表：CAN 2.0B 帧格式与发送 API（8051 最小系统板 · R03-004） |
| [r03-classic51-porting-001.md](./r03-classic51-porting-001.md) | 移植/验证 | classic51 | I2C：I2C 时钟/时序与地址迁移 | 经典 8051 移植/验证速查表：从 ATmega328P 迁到 经典 8051——I2C 时钟/时序与地址迁移（ATmega328P → 经典 8051 · R03-001） |
| [r03-classic51-porting-002.md](./r03-classic51-porting-002.md) | 移植/验证 | classic51 | I2C：I2C 中断/DMA 迁移 | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——I2C 中断/DMA 迁移（STC15 → 经典 8051 · R03-002） |
| [r03-classic51-porting-003.md](./r03-classic51-porting-003.md) | 移植/验证 | classic51 | I2C：I2C 错误码与恢复逻辑迁移 | 经典 8051 移植/验证速查表：从 ATmega328P 迁到 经典 8051——I2C 错误码与恢复逻辑迁移（ATmega328P → 经典 8051 · R03-003） |
| [r03-classic51-porting-004.md](./r03-classic51-porting-004.md) | 移植/验证 | classic51 | I2C：I2C 从机模式迁移 | 经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——I2C 从机模式迁移（STC89 → 经典 8051 · R03-004） |
| [r03-mcs51-toolchain-pinout-001.md](./r03-mcs51-toolchain-pinout-001.md) | 引脚映射 | mcs51-toolchain | I2C：I2C 开漏输出与 5V 电平转换引脚 | 8051 工具链与下载 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（SDCC 4.4.0 + stcgal 1.6 · R03-001） |
| [r03-mcs51-toolchain-pinout-002.md](./r03-mcs51-toolchain-pinout-002.md) | 引脚映射 | mcs51-toolchain | I2C：I2C 时钟拉伸与总线恢复引脚 | 8051 工具链与下载 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（Keil C51 + STC-ISP · R03-002） |
| [r03-mcs51-toolchain-pinout-003.md](./r03-mcs51-toolchain-pinout-003.md) | 引脚映射 | mcs51-toolchain | I2C：I2C 地址扫描与冲突排查引脚 | 8051 工具链与下载 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003） |
| [r03-mcs51-toolchain-pinout-004.md](./r03-mcs51-toolchain-pinout-004.md) | 引脚映射 | mcs51-toolchain | I2C：I2C 主机/从机引脚角色与地址脚 | 8051 工具链与下载 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（uCsim s51 仿真 · R03-004） |
| [r03-mcs51-toolchain-pinout-005.md](./r03-mcs51-toolchain-pinout-005.md) | 引脚映射 | mcs51-toolchain | I2C：I2C 总线电容与上拉电阻核算 | 8051 工具链与下载 引脚映射速查表：I2C 总线电容与上拉电阻核算（AT89 ISP 下载器 · R03-005） |
| [r03-mcs51-toolchain-pinout-006.md](./r03-mcs51-toolchain-pinout-006.md) | 引脚映射 | mcs51-toolchain | I2C：I2C 400kHz/1MHz 模式引脚电气 | 8051 工具链与下载 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（SDCC 4.4.0 + stcgal 1.6 · R03-006） |
| [r03-mcs51-toolchain-periph-001.md](./r03-mcs51-toolchain-periph-001.md) | 外设/寄存器 | mcs51-toolchain | SPI：SPI 波特率预分频与时钟模式 | 8051 工具链与下载 外设/寄存器速查表：SPI 波特率预分频与时钟模式（SDCC 4.4.0 + stcgal 1.6 · R03-001） |
| [r03-mcs51-toolchain-periph-002.md](./r03-mcs51-toolchain-periph-002.md) | 外设/寄存器 | mcs51-toolchain | SPI：SPI 数据寄存器与 8/16 位帧 | 8051 工具链与下载 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（Keil C51 + STC-ISP · R03-002） |
| [r03-mcs51-toolchain-periph-003.md](./r03-mcs51-toolchain-periph-003.md) | 外设/寄存器 | mcs51-toolchain | SPI：SPI DMA 发送/接收与中断标志 | 8051 工具链与下载 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003） |
| [r03-mcs51-toolchain-periph-004.md](./r03-mcs51-toolchain-periph-004.md) | 外设/寄存器 | mcs51-toolchain | SPI：SPI 片选软件/硬件管理与 MODF | 8051 工具链与下载 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（uCsim s51 仿真 · R03-004） |
| [r03-mcs51-toolchain-periph-005.md](./r03-mcs51-toolchain-periph-005.md) | 外设/寄存器 | mcs51-toolchain | SPI：SPI CRC/校验与错误标志寄存器 | 8051 工具链与下载 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（AT89 ISP 下载器 · R03-005） |
| [r03-mcs51-toolchain-periph-006.md](./r03-mcs51-toolchain-periph-006.md) | 外设/寄存器 | mcs51-toolchain | SPI：SPI 四线 QSPI 控制与地址模式 | 8051 工具链与下载 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（SDCC 4.4.0 + stcgal 1.6 · R03-006） |
| [r03-mcs51-toolchain-wiring-001.md](./r03-mcs51-toolchain-wiring-001.md) | 模块接线 | mcs51-toolchain | UART：UART RS232 电平转换接线 | 8051 工具链与下载 模块接线速查表：UART RS232 电平转换接线（SDCC 4.4.0 + stcgal 1.6 · R03-001） |
| [r03-mcs51-toolchain-wiring-002.md](./r03-mcs51-toolchain-wiring-002.md) | 模块接线 | mcs51-toolchain | UART：UART RS485 半双工接线与终端 | 8051 工具链与下载 模块接线速查表：UART RS485 半双工接线与终端（Keil C51 + STC-ISP · R03-002） |
| [r03-mcs51-toolchain-wiring-003.md](./r03-mcs51-toolchain-wiring-003.md) | 模块接线 | mcs51-toolchain | UART：UART 自动下载/一键烧录接线 | 8051 工具链与下载 模块接线速查表：UART 自动下载/一键烧录接线（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003） |
| [r03-mcs51-toolchain-toolchain-001.md](./r03-mcs51-toolchain-toolchain-001.md) | 工具链命令 | mcs51-toolchain | CAN：CAN 错误计数与状态查询命令 | 8051 工具链与下载 工具链命令速查表：CAN 错误计数与状态查询命令（SDCC 4.4.0 + stcgal 1.6 · R03-001） |
| [r03-mcs51-toolchain-toolchain-002.md](./r03-mcs51-toolchain-toolchain-002.md) | 工具链命令 | mcs51-toolchain | CAN：CAN 2.0B 配置与 mtu 设置命令 | 8051 工具链与下载 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（Keil C51 + STC-ISP · R03-002） |
| [r03-mcs51-toolchain-toolchain-003.md](./r03-mcs51-toolchain-toolchain-003.md) | 工具链命令 | mcs51-toolchain | CAN：CAN 位定时/采样点计算命令 | 8051 工具链与下载 工具链命令速查表：CAN 位定时/采样点计算命令（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003） |
| [r03-mcs51-toolchain-toolchain-004.md](./r03-mcs51-toolchain-toolchain-004.md) | 工具链命令 | mcs51-toolchain | CAN：CAN 终端电阻测量与拓扑检查 | 8051 工具链与下载 工具链命令速查表：CAN 终端电阻测量与拓扑检查（uCsim s51 仿真 · R03-004） |
| [r03-mcs51-toolchain-toolchain-005.md](./r03-mcs51-toolchain-toolchain-005.md) | 工具链命令 | mcs51-toolchain | CAN：CAN 日志回放与总线负载测试 | 8051 工具链与下载 工具链命令速查表：CAN 日志回放与总线负载测试（AT89 ISP 下载器 · R03-005） |
| [r03-mcs51-toolchain-error-001.md](./r03-mcs51-toolchain-error-001.md) | 错误码 | mcs51-toolchain | I2C：I2C 总线忙/SCL 被拉低超时 | 8051 工具链与下载 错误码速查表：I2C 总线忙/SCL 被拉低超时（SDCC 4.4.0 + stcgal 1.6 · R03-001） |
| [r03-mcs51-toolchain-error-002.md](./r03-mcs51-toolchain-error-002.md) | 错误码 | mcs51-toolchain | I2C：I2C 时钟拉伸超时与恢复失败 | 8051 工具链与下载 错误码速查表：I2C 时钟拉伸超时与恢复失败（Keil C51 + STC-ISP · R03-002） |
| [r03-mcs51-toolchain-error-003.md](./r03-mcs51-toolchain-error-003.md) | 错误码 | mcs51-toolchain | I2C：I2C FIFO 溢出/接收丢失 | 8051 工具链与下载 错误码速查表：I2C FIFO 溢出/接收丢失（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003） |
| [r03-mcs51-toolchain-error-004.md](./r03-mcs51-toolchain-error-004.md) | 错误码 | mcs51-toolchain | I2C：I2C 引脚复用/上拉导致的电平错误 | 8051 工具链与下载 错误码速查表：I2C 引脚复用/上拉导致的电平错误（uCsim s51 仿真 · R03-004） |
| [r03-mcs51-toolchain-api-001.md](./r03-mcs51-toolchain-api-001.md) | API 对照 | mcs51-toolchain | SPI：SPI DMA/中断传输 API | 8051 工具链与下载 API 对照速查表：SPI DMA/中断传输 API（SDCC 4.4.0 + stcgal 1.6 · R03-001） |
| [r03-mcs51-toolchain-api-002.md](./r03-mcs51-toolchain-api-002.md) | API 对照 | mcs51-toolchain | SPI：SPI 多从机设备添加/片选 API | 8051 工具链与下载 API 对照速查表：SPI 多从机设备添加/片选 API（Keil C51 + STC-ISP · R03-002） |
| [r03-mcs51-toolchain-api-003.md](./r03-mcs51-toolchain-api-003.md) | API 对照 | mcs51-toolchain | SPI：SPI 传输超时/错误处理 API | 8051 工具链与下载 API 对照速查表：SPI 传输超时/错误处理 API（STC-ISP v6.9x（UART/USB 冷启动下载） · R03-003） |
| [r03-mcs51-toolchain-porting-001.md](./r03-mcs51-toolchain-porting-001.md) | 移植/验证 | mcs51-toolchain | UART：UART 中断/DMA/IDLE 迁移 | 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——UART 中断/DMA/IDLE 迁移（STC8 → 8051 工具链与下载 · R03-001） |
| [r03-mcs51-toolchain-porting-002.md](./r03-mcs51-toolchain-porting-002.md) | 移植/验证 | mcs51-toolchain | UART：UART RS485 方向控制迁移 | 8051 工具链与下载 移植/验证速查表：从 经典 8051 迁到 8051 工具链与下载——UART RS485 方向控制迁移（经典 8051 → 8051 工具链与下载 · R03-002） |
| [r03-mcs51-toolchain-porting-003.md](./r03-mcs51-toolchain-porting-003.md) | 移植/验证 | mcs51-toolchain | UART：UART 错误回调迁移 | 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——UART 错误回调迁移（STC8 → 8051 工具链与下载 · R03-003） |
| [r03-stc15-pinout-001.md](./r03-stc15-pinout-001.md) | 引脚映射 | stc15 | UART：UART RTS/CTS 硬件流控引脚 | STC15 引脚映射速查表：UART RTS/CTS 硬件流控引脚（STC15F2K60S2 · R03-001） |
| [r03-stc15-pinout-002.md](./r03-stc15-pinout-002.md) | 引脚映射 | stc15 | UART：UART RS232/RS485 收发器与方向引脚 | STC15 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（STC15W4K58S4 · R03-002） |
| [r03-stc15-pinout-003.md](./r03-stc15-pinout-003.md) | 引脚映射 | stc15 | UART：UART 自动下载与 BOOT 控制引脚 | STC15 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（STC15W408AS · R03-003） |
| [r03-stc15-pinout-004.md](./r03-stc15-pinout-004.md) | 引脚映射 | stc15 | UART：LPUART/低功耗串口引脚与唤醒 | STC15 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（STC15F104W · R03-004） |
| [r03-stc15-pinout-005.md](./r03-stc15-pinout-005.md) | 引脚映射 | stc15 | UART：UART 多实例复用与引脚重映射 | STC15 引脚映射速查表：UART 多实例复用与引脚重映射（STC15W204S · R03-005） |
| [r03-stc15-pinout-006.md](./r03-stc15-pinout-006.md) | 引脚映射 | stc15 | UART：UART 隔离/浪涌保护与共地引脚 | STC15 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STC15F2K60S2 · R03-006） |
| [r03-stc15-pinout-007.md](./r03-stc15-pinout-007.md) | 引脚映射 | stc15 | UART：UART 波特率误差与晶振时钟引脚 | STC15 引脚映射速查表：UART 波特率误差与晶振时钟引脚（STC15W4K58S4 · R03-007） |
| [r03-stc15-pinout-008.md](./r03-stc15-pinout-008.md) | 引脚映射 | stc15 | CAN：CAN TX/RX 收发器引脚与终端电阻 | STC15 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（STC15W408AS · R03-008） |
| [r03-stc15-pinout-009.md](./r03-stc15-pinout-009.md) | 引脚映射 | stc15 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | STC15 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（STC15F104W · R03-009） |
| [r03-stc15-pinout-010.md](./r03-stc15-pinout-010.md) | 引脚映射 | stc15 | CAN：CAN 隔离收发器与共模电感引脚 | STC15 引脚映射速查表：CAN 隔离收发器与共模电感引脚（STC15W204S · R03-010） |
| [r03-stc15-pinout-011.md](./r03-stc15-pinout-011.md) | 引脚映射 | stc15 | CAN：CAN 位定时与采样点时钟源引脚 | STC15 引脚映射速查表：CAN 位定时与采样点时钟源引脚（STC15F2K60S2 · R03-011） |
| [r03-stc15-pinout-012.md](./r03-stc15-pinout-012.md) | 引脚映射 | stc15 | CAN：CAN 过滤器与接收引脚复用 | STC15 引脚映射速查表：CAN 过滤器与接收引脚复用（STC15W4K58S4 · R03-012） |
| [r03-stc15-periph-001.md](./r03-stc15-periph-001.md) | 外设/寄存器 | stc15 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | STC15 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（STC15F2K60S2 · R03-001） |
| [r03-stc15-periph-002.md](./r03-stc15-periph-002.md) | 外设/寄存器 | stc15 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | STC15 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STC15W4K58S4 · R03-002） |
| [r03-stc15-periph-003.md](./r03-stc15-periph-003.md) | 外设/寄存器 | stc15 | CAN：CAN 接收过滤器与 FIFO 寄存器 | STC15 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（STC15W408AS · R03-003） |
| [r03-stc15-periph-004.md](./r03-stc15-periph-004.md) | 外设/寄存器 | stc15 | CAN：CAN 中断使能与错误状态寄存器 | STC15 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（STC15F104W · R03-004） |
| [r03-stc15-periph-005.md](./r03-stc15-periph-005.md) | 外设/寄存器 | stc15 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | STC15 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STC15W204S · R03-005） |
| [r03-stc15-periph-006.md](./r03-stc15-periph-006.md) | 外设/寄存器 | stc15 | CAN：CAN 2.0B 位定时与帧格式 | STC15 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STC15F2K60S2 · R03-006） |
| [r03-stc15-periph-007.md](./r03-stc15-periph-007.md) | 外设/寄存器 | stc15 | CAN：CAN 收发器待机/使能与唤醒寄存器 | STC15 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（STC15W4K58S4 · R03-007） |
| [r03-stc15-periph-008.md](./r03-stc15-periph-008.md) | 外设/寄存器 | stc15 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | STC15 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（STC15W408AS · R03-008） |
| [r03-stc15-periph-009.md](./r03-stc15-periph-009.md) | 外设/寄存器 | stc15 | I2C：I2C 地址寄存器与读写位配置 | STC15 外设/寄存器速查表：I2C 地址寄存器与读写位配置（STC15F104W · R03-009） |
| [r03-stc15-periph-010.md](./r03-stc15-periph-010.md) | 外设/寄存器 | stc15 | I2C：I2C 时钟分频/时序寄存器计算 | STC15 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（STC15W204S · R03-010） |
| [r03-stc15-periph-011.md](./r03-stc15-periph-011.md) | 外设/寄存器 | stc15 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | STC15 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（STC15F2K60S2 · R03-011） |
| [r03-stc15-periph-012.md](./r03-stc15-periph-012.md) | 外设/寄存器 | stc15 | I2C：I2C 中断使能、标志清除与服务函数 | STC15 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（STC15W4K58S4 · R03-012） |
| [r03-stc15-wiring-001.md](./r03-stc15-wiring-001.md) | 模块接线 | stc15 | I2C：I2C 多从机并联与地址冲突 | STC15 模块接线速查表：I2C 多从机并联与地址冲突（STC15F2K60S2 · R03-001） |
| [r03-stc15-wiring-002.md](./r03-stc15-wiring-002.md) | 模块接线 | stc15 | I2C：I2C 电平转换模块 3.3V/5V 接线 | STC15 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（STC15W4K58S4 · R03-002） |
| [r03-stc15-wiring-003.md](./r03-stc15-wiring-003.md) | 模块接线 | stc15 | I2C：I2C 长线延长器/缓冲器接线 | STC15 模块接线速查表：I2C 长线延长器/缓冲器接线（STC15W408AS · R03-003） |
| [r03-stc15-wiring-004.md](./r03-stc15-wiring-004.md) | 模块接线 | stc15 | I2C：I2C 隔离器与共地处理 | STC15 模块接线速查表：I2C 隔离器与共地处理（STC15F104W · R03-004） |
| [r03-stc15-wiring-005.md](./r03-stc15-wiring-005.md) | 模块接线 | stc15 | I2C：I2C 时钟拉伸模块与挂死恢复 | STC15 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（STC15W204S · R03-005） |
| [r03-stc15-wiring-006.md](./r03-stc15-wiring-006.md) | 模块接线 | stc15 | I2C：I2C 上拉电阻选型与总线电容 | STC15 模块接线速查表：I2C 上拉电阻选型与总线电容（STC15F2K60S2 · R03-006） |
| [r03-stc15-toolchain-001.md](./r03-stc15-toolchain-001.md) | 工具链命令 | stc15 | SPI：SPI SDK 主机初始化与传输命令 | STC15 工具链命令速查表：SPI SDK 主机初始化与传输命令（STC15F2K60S2 · R03-001） |
| [r03-stc15-toolchain-002.md](./r03-stc15-toolchain-002.md) | 工具链命令 | stc15 | SPI：SPI 逻辑分析仪模式解码命令 | STC15 工具链命令速查表：SPI 逻辑分析仪模式解码命令（STC15W4K58S4 · R03-002） |
| [r03-stc15-toolchain-003.md](./r03-stc15-toolchain-003.md) | 工具链命令 | stc15 | SPI：SPI Flash ID/读写擦除命令 | STC15 工具链命令速查表：SPI Flash ID/读写擦除命令（STC15W408AS · R03-003） |
| [r03-stc15-toolchain-004.md](./r03-stc15-toolchain-004.md) | 工具链命令 | stc15 | SPI：SPI 时钟/CS 波形与示波器测量 | STC15 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STC15F104W · R03-004） |
| [r03-stc15-toolchain-005.md](./r03-stc15-toolchain-005.md) | 工具链命令 | stc15 | SPI：SPI DMA 吞吐测试与性能命令 | STC15 工具链命令速查表：SPI DMA 吞吐测试与性能命令（STC15W204S · R03-005） |
| [r03-stc15-toolchain-006.md](./r03-stc15-toolchain-006.md) | 工具链命令 | stc15 | SPI：SPI 设备树/spidev 测试命令 | STC15 工具链命令速查表：SPI 设备树/spidev 测试命令（STC15F2K60S2 · R03-006） |
| [r03-stc15-toolchain-007.md](./r03-stc15-toolchain-007.md) | 工具链命令 | stc15 | SPI：SPI 错误日志与寄存器 dump 命令 | STC15 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（STC15W4K58S4 · R03-007） |
| [r03-stc15-toolchain-008.md](./r03-stc15-toolchain-008.md) | 工具链命令 | stc15 | UART：UART 串口工具与波特率测试命令 | STC15 工具链命令速查表：UART 串口工具与波特率测试命令（STC15W408AS · R03-008） |
| [r03-stc15-toolchain-009.md](./r03-stc15-toolchain-009.md) | 工具链命令 | stc15 | UART：UART 日志捕获与时间戳命令 | STC15 工具链命令速查表：UART 日志捕获与时间戳命令（STC15F104W · R03-009） |
| [r03-stc15-error-001.md](./r03-stc15-error-001.md) | 错误码 | stc15 | UART：UART 溢出 ORE/接收丢失 | STC15 错误码速查表：UART 溢出 ORE/接收丢失（STC15F2K60S2 · R03-001） |
| [r03-stc15-error-002.md](./r03-stc15-error-002.md) | 错误码 | stc15 | UART：UART 校验错误 PE 与配置不匹配 | STC15 错误码速查表：UART 校验错误 PE 与配置不匹配（STC15W4K58S4 · R03-002） |
| [r03-stc15-error-003.md](./r03-stc15-error-003.md) | 错误码 | stc15 | UART：UART 波特率误差/乱码错误 | STC15 错误码速查表：UART 波特率误差/乱码错误（STC15W408AS · R03-003） |
| [r03-stc15-error-004.md](./r03-stc15-error-004.md) | 错误码 | stc15 | UART：UART TX/RX 接反/未共地错误 | STC15 错误码速查表：UART TX/RX 接反/未共地错误（STC15F104W · R03-004） |
| [r03-stc15-error-005.md](./r03-stc15-error-005.md) | 错误码 | stc15 | UART：UART 流控 CTS 阻塞/死锁 | STC15 错误码速查表：UART 流控 CTS 阻塞/死锁（STC15W204S · R03-005） |
| [r03-stc15-error-006.md](./r03-stc15-error-006.md) | 错误码 | stc15 | UART：UART DMA+IDLE 丢帧/分包错误 | STC15 错误码速查表：UART DMA+IDLE 丢帧/分包错误（STC15F2K60S2 · R03-006） |
| [r03-stc15-error-007.md](./r03-stc15-error-007.md) | 错误码 | stc15 | UART：UART RS485 方向切换丢包错误 | STC15 错误码速查表：UART RS485 方向切换丢包错误（STC15W4K58S4 · R03-007） |
| [r03-stc15-api-001.md](./r03-stc15-api-001.md) | API 对照 | stc15 | CAN：CAN 报文发送 API | STC15 API 对照速查表：CAN 报文发送 API（STC15F2K60S2 · R03-001） |
| [r03-stc15-api-002.md](./r03-stc15-api-002.md) | API 对照 | stc15 | CAN：CAN 报文接收与过滤器 API | STC15 API 对照速查表：CAN 报文接收与过滤器 API（STC15W4K58S4 · R03-002） |
| [r03-stc15-api-003.md](./r03-stc15-api-003.md) | API 对照 | stc15 | CAN：CAN 中断/回调与错误处理 API | STC15 API 对照速查表：CAN 中断/回调与错误处理 API（STC15W408AS · R03-003） |
| [r03-stc15-api-004.md](./r03-stc15-api-004.md) | API 对照 | stc15 | CAN：CAN 错误状态/恢复 API | STC15 API 对照速查表：CAN 错误状态/恢复 API（STC15F104W · R03-004） |
| [r03-stc15-api-005.md](./r03-stc15-api-005.md) | API 对照 | stc15 | CAN：CAN 2.0B 帧格式与发送 API | STC15 API 对照速查表：CAN 2.0B 帧格式与发送 API（STC15W204S · R03-005） |
| [r03-stc15-porting-001.md](./r03-stc15-porting-001.md) | 移植/验证 | stc15 | I2C：I2C 引脚/上拉/电平迁移 | STC15 移植/验证速查表：从 STC89 迁到 STC15——I2C 引脚/上拉/电平迁移（STC89 → STC15 · R03-001） |
| [r03-stc15-porting-002.md](./r03-stc15-porting-002.md) | 移植/验证 | stc15 | I2C：I2C 时钟/时序与地址迁移 | STC15 移植/验证速查表：从 经典 8051 迁到 STC15——I2C 时钟/时序与地址迁移（经典 8051 → STC15 · R03-002） |
| [r03-stc15-porting-003.md](./r03-stc15-porting-003.md) | 移植/验证 | stc15 | I2C：I2C 中断/DMA 迁移 | STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——I2C 中断/DMA 迁移（ATmega328P → STC15 · R03-003） |
| [r03-stc15-porting-004.md](./r03-stc15-porting-004.md) | 移植/验证 | stc15 | I2C：I2C 错误码与恢复逻辑迁移 | STC15 移植/验证速查表：从 STC89 迁到 STC15——I2C 错误码与恢复逻辑迁移（STC89 → STC15 · R03-004） |
| [r03-stc8-pinout-001.md](./r03-stc8-pinout-001.md) | 引脚映射 | stc8 | SPI：SPI 串联电阻与电平转换引脚 | STC8 引脚映射速查表：SPI 串联电阻与电平转换引脚（STC8H8K64U · R03-001） |
| [r03-stc8-pinout-002.md](./r03-stc8-pinout-002.md) | 引脚映射 | stc8 | SPI：SPI 菊花链与移位寄存器接线引脚 | STC8 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（STC8A8K64D4 · R03-002） |
| [r03-stc8-pinout-003.md](./r03-stc8-pinout-003.md) | 引脚映射 | stc8 | UART：UART TX/RX 交叉与调试串口引脚 | STC8 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STC8G1K08A · R03-003） |
| [r03-stc8-pinout-004.md](./r03-stc8-pinout-004.md) | 引脚映射 | stc8 | UART：UART RTS/CTS 硬件流控引脚 | STC8 引脚映射速查表：UART RTS/CTS 硬件流控引脚（STC8H4K64TL · R03-004） |
| [r03-stc8-pinout-005.md](./r03-stc8-pinout-005.md) | 引脚映射 | stc8 | UART：UART RS232/RS485 收发器与方向引脚 | STC8 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（STC8C2K64S4 · R03-005） |
| [r03-stc8-pinout-006.md](./r03-stc8-pinout-006.md) | 引脚映射 | stc8 | UART：UART 自动下载与 BOOT 控制引脚 | STC8 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（STC8H8K64U · R03-006） |
| [r03-stc8-pinout-007.md](./r03-stc8-pinout-007.md) | 引脚映射 | stc8 | UART：LPUART/低功耗串口引脚与唤醒 | STC8 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（STC8A8K64D4 · R03-007） |
| [r03-stc8-pinout-008.md](./r03-stc8-pinout-008.md) | 引脚映射 | stc8 | UART：UART 多实例复用与引脚重映射 | STC8 引脚映射速查表：UART 多实例复用与引脚重映射（STC8G1K08A · R03-008） |
| [r03-stc8-pinout-009.md](./r03-stc8-pinout-009.md) | 引脚映射 | stc8 | UART：UART 隔离/浪涌保护与共地引脚 | STC8 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STC8H4K64TL · R03-009） |
| [r03-stc8-pinout-010.md](./r03-stc8-pinout-010.md) | 引脚映射 | stc8 | UART：UART 波特率误差与晶振时钟引脚 | STC8 引脚映射速查表：UART 波特率误差与晶振时钟引脚（STC8C2K64S4 · R03-010） |
| [r03-stc8-pinout-011.md](./r03-stc8-pinout-011.md) | 引脚映射 | stc8 | CAN：CAN TX/RX 收发器引脚与终端电阻 | STC8 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（STC8H8K64U · R03-011） |
| [r03-stc8-pinout-012.md](./r03-stc8-pinout-012.md) | 引脚映射 | stc8 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | STC8 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（STC8A8K64D4 · R03-012） |
| [r03-stc8-pinout-013.md](./r03-stc8-pinout-013.md) | 引脚映射 | stc8 | CAN：CAN 隔离收发器与共模电感引脚 | STC8 引脚映射速查表：CAN 隔离收发器与共模电感引脚（STC8G1K08A · R03-013） |
| [r03-stc8-pinout-014.md](./r03-stc8-pinout-014.md) | 引脚映射 | stc8 | CAN：CAN 位定时与采样点时钟源引脚 | STC8 引脚映射速查表：CAN 位定时与采样点时钟源引脚（STC8H4K64TL · R03-014） |
| [r03-stc8-pinout-015.md](./r03-stc8-pinout-015.md) | 引脚映射 | stc8 | CAN：CAN 过滤器与接收引脚复用 | STC8 引脚映射速查表：CAN 过滤器与接收引脚复用（STC8C2K64S4 · R03-015） |
| [r03-stc8-periph-001.md](./r03-stc8-periph-001.md) | 外设/寄存器 | stc8 | UART：UART RS485 方向控制寄存器 | STC8 外设/寄存器速查表：UART RS485 方向控制寄存器（STC8H8K64U · R03-001） |
| [r03-stc8-periph-002.md](./r03-stc8-periph-002.md) | 外设/寄存器 | stc8 | UART：LPUART 低功耗时钟与唤醒寄存器 | STC8 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（STC8A8K64D4 · R03-002） |
| [r03-stc8-periph-003.md](./r03-stc8-periph-003.md) | 外设/寄存器 | stc8 | CAN：CAN 模式寄存器与初始化/正常模式 | STC8 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STC8G1K08A · R03-003） |
| [r03-stc8-periph-004.md](./r03-stc8-periph-004.md) | 外设/寄存器 | stc8 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | STC8 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（STC8H4K64TL · R03-004） |
| [r03-stc8-periph-005.md](./r03-stc8-periph-005.md) | 外设/寄存器 | stc8 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | STC8 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STC8C2K64S4 · R03-005） |
| [r03-stc8-periph-006.md](./r03-stc8-periph-006.md) | 外设/寄存器 | stc8 | CAN：CAN 接收过滤器与 FIFO 寄存器 | STC8 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（STC8H8K64U · R03-006） |
| [r03-stc8-periph-007.md](./r03-stc8-periph-007.md) | 外设/寄存器 | stc8 | CAN：CAN 中断使能与错误状态寄存器 | STC8 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（STC8A8K64D4 · R03-007） |
| [r03-stc8-periph-008.md](./r03-stc8-periph-008.md) | 外设/寄存器 | stc8 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | STC8 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STC8G1K08A · R03-008） |
| [r03-stc8-periph-009.md](./r03-stc8-periph-009.md) | 外设/寄存器 | stc8 | CAN：CAN 2.0B 位定时与帧格式 | STC8 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STC8H4K64TL · R03-009） |
| [r03-stc8-periph-010.md](./r03-stc8-periph-010.md) | 外设/寄存器 | stc8 | CAN：CAN 收发器待机/使能与唤醒寄存器 | STC8 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（STC8C2K64S4 · R03-010） |
| [r03-stc8-periph-011.md](./r03-stc8-periph-011.md) | 外设/寄存器 | stc8 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | STC8 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（STC8H8K64U · R03-011） |
| [r03-stc8-periph-012.md](./r03-stc8-periph-012.md) | 外设/寄存器 | stc8 | I2C：I2C 地址寄存器与读写位配置 | STC8 外设/寄存器速查表：I2C 地址寄存器与读写位配置（STC8A8K64D4 · R03-012） |
| [r03-stc8-periph-013.md](./r03-stc8-periph-013.md) | 外设/寄存器 | stc8 | I2C：I2C 时钟分频/时序寄存器计算 | STC8 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（STC8G1K08A · R03-013） |
| [r03-stc8-periph-014.md](./r03-stc8-periph-014.md) | 外设/寄存器 | stc8 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | STC8 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（STC8H4K64TL · R03-014） |
| [r03-stc8-periph-015.md](./r03-stc8-periph-015.md) | 外设/寄存器 | stc8 | I2C：I2C 中断使能、标志清除与服务函数 | STC8 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（STC8C2K64S4 · R03-015） |
| [r03-stc8-wiring-001.md](./r03-stc8-wiring-001.md) | 模块接线 | stc8 | CAN：CAN USB 适配器与上位机接线 | STC8 模块接线速查表：CAN USB 适配器与上位机接线（STC8H8K64U · R03-001） |
| [r03-stc8-wiring-002.md](./r03-stc8-wiring-002.md) | 模块接线 | stc8 | CAN：CAN 唤醒/待机控制脚接线 | STC8 模块接线速查表：CAN 唤醒/待机控制脚接线（STC8A8K64D4 · R03-002） |
| [r03-stc8-wiring-003.md](./r03-stc8-wiring-003.md) | 模块接线 | stc8 | I2C：I2C OLED/传感器模块接线与上拉 | STC8 模块接线速查表：I2C OLED/传感器模块接线与上拉（STC8G1K08A · R03-003） |
| [r03-stc8-wiring-004.md](./r03-stc8-wiring-004.md) | 模块接线 | stc8 | I2C：I2C 多从机并联与地址冲突 | STC8 模块接线速查表：I2C 多从机并联与地址冲突（STC8H4K64TL · R03-004） |
| [r03-stc8-wiring-005.md](./r03-stc8-wiring-005.md) | 模块接线 | stc8 | I2C：I2C 电平转换模块 3.3V/5V 接线 | STC8 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（STC8C2K64S4 · R03-005） |
| [r03-stc8-wiring-006.md](./r03-stc8-wiring-006.md) | 模块接线 | stc8 | I2C：I2C 长线延长器/缓冲器接线 | STC8 模块接线速查表：I2C 长线延长器/缓冲器接线（STC8H8K64U · R03-006） |
| [r03-stc8-toolchain-001.md](./r03-stc8-toolchain-001.md) | 工具链命令 | stc8 | I2C：I2C 从机地址扫描批量脚本 | STC8 工具链命令速查表：I2C 从机地址扫描批量脚本（STC8H8K64U · R03-001） |
| [r03-stc8-toolchain-002.md](./r03-stc8-toolchain-002.md) | 工具链命令 | stc8 | I2C：I2C 超时/错误码回归测试命令 | STC8 工具链命令速查表：I2C 超时/错误码回归测试命令（STC8A8K64D4 · R03-002） |
| [r03-stc8-toolchain-003.md](./r03-stc8-toolchain-003.md) | 工具链命令 | stc8 | SPI：SPI 回环/读写测试命令 | STC8 工具链命令速查表：SPI 回环/读写测试命令（STC8G1K08A · R03-003） |
| [r03-stc8-toolchain-004.md](./r03-stc8-toolchain-004.md) | 工具链命令 | stc8 | SPI：SPI SDK 主机初始化与传输命令 | STC8 工具链命令速查表：SPI SDK 主机初始化与传输命令（STC8H4K64TL · R03-004） |
| [r03-stc8-toolchain-005.md](./r03-stc8-toolchain-005.md) | 工具链命令 | stc8 | SPI：SPI 逻辑分析仪模式解码命令 | STC8 工具链命令速查表：SPI 逻辑分析仪模式解码命令（STC8C2K64S4 · R03-005） |
| [r03-stc8-toolchain-006.md](./r03-stc8-toolchain-006.md) | 工具链命令 | stc8 | SPI：SPI Flash ID/读写擦除命令 | STC8 工具链命令速查表：SPI Flash ID/读写擦除命令（STC8H8K64U · R03-006） |
| [r03-stc8-toolchain-007.md](./r03-stc8-toolchain-007.md) | 工具链命令 | stc8 | SPI：SPI 时钟/CS 波形与示波器测量 | STC8 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STC8A8K64D4 · R03-007） |
| [r03-stc8-toolchain-008.md](./r03-stc8-toolchain-008.md) | 工具链命令 | stc8 | SPI：SPI DMA 吞吐测试与性能命令 | STC8 工具链命令速查表：SPI DMA 吞吐测试与性能命令（STC8G1K08A · R03-008） |
| [r03-stc8-toolchain-009.md](./r03-stc8-toolchain-009.md) | 工具链命令 | stc8 | SPI：SPI 设备树/spidev 测试命令 | STC8 工具链命令速查表：SPI 设备树/spidev 测试命令（STC8H4K64TL · R03-009） |
| [r03-stc8-toolchain-010.md](./r03-stc8-toolchain-010.md) | 工具链命令 | stc8 | SPI：SPI 错误日志与寄存器 dump 命令 | STC8 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（STC8C2K64S4 · R03-010） |
| [r03-stc8-error-001.md](./r03-stc8-error-001.md) | 错误码 | stc8 | SPI：SPI Flash/屏初始化失败错误 | STC8 错误码速查表：SPI Flash/屏初始化失败错误（STC8H8K64U · R03-001） |
| [r03-stc8-error-002.md](./r03-stc8-error-002.md) | 错误码 | stc8 | SPI：SPI 电平转换/供电导致读回 0xFF | STC8 错误码速查表：SPI 电平转换/供电导致读回 0xFF（STC8A8K64D4 · R03-002） |
| [r03-stc8-error-003.md](./r03-stc8-error-003.md) | 错误码 | stc8 | UART：UART 帧错误 FE/噪声 NE 错误 | STC8 错误码速查表：UART 帧错误 FE/噪声 NE 错误（STC8G1K08A · R03-003） |
| [r03-stc8-error-004.md](./r03-stc8-error-004.md) | 错误码 | stc8 | UART：UART 溢出 ORE/接收丢失 | STC8 错误码速查表：UART 溢出 ORE/接收丢失（STC8H4K64TL · R03-004） |
| [r03-stc8-error-005.md](./r03-stc8-error-005.md) | 错误码 | stc8 | UART：UART 校验错误 PE 与配置不匹配 | STC8 错误码速查表：UART 校验错误 PE 与配置不匹配（STC8C2K64S4 · R03-005） |
| [r03-stc8-error-006.md](./r03-stc8-error-006.md) | 错误码 | stc8 | UART：UART 波特率误差/乱码错误 | STC8 错误码速查表：UART 波特率误差/乱码错误（STC8H8K64U · R03-006） |
| [r03-stc8-error-007.md](./r03-stc8-error-007.md) | 错误码 | stc8 | UART：UART TX/RX 接反/未共地错误 | STC8 错误码速查表：UART TX/RX 接反/未共地错误（STC8A8K64D4 · R03-007） |
| [r03-stc8-api-001.md](./r03-stc8-api-001.md) | API 对照 | stc8 | UART：UART 低功耗唤醒 API | STC8 API 对照速查表：UART 低功耗唤醒 API（STC8H8K64U · R03-001） |
| [r03-stc8-api-002.md](./r03-stc8-api-002.md) | API 对照 | stc8 | UART：UART 不同 SDK 版本 API 差异 | STC8 API 对照速查表：UART 不同 SDK 版本 API 差异（STC8A8K64D4 · R03-002） |
| [r03-stc8-api-003.md](./r03-stc8-api-003.md) | API 对照 | stc8 | CAN：CAN 控制器初始化与位定时 API | STC8 API 对照速查表：CAN 控制器初始化与位定时 API（STC8G1K08A · R03-003） |
| [r03-stc8-api-004.md](./r03-stc8-api-004.md) | API 对照 | stc8 | CAN：CAN 报文发送 API | STC8 API 对照速查表：CAN 报文发送 API（STC8H4K64TL · R03-004） |
| [r03-stc8-api-005.md](./r03-stc8-api-005.md) | API 对照 | stc8 | CAN：CAN 报文接收与过滤器 API | STC8 API 对照速查表：CAN 报文接收与过滤器 API（STC8C2K64S4 · R03-005） |
| [r03-stc8-api-006.md](./r03-stc8-api-006.md) | API 对照 | stc8 | CAN：CAN 中断/回调与错误处理 API | STC8 API 对照速查表：CAN 中断/回调与错误处理 API（STC8H8K64U · R03-006） |
| [r03-stc8-api-007.md](./r03-stc8-api-007.md) | API 对照 | stc8 | CAN：CAN 错误状态/恢复 API | STC8 API 对照速查表：CAN 错误状态/恢复 API（STC8A8K64D4 · R03-007） |
| [r03-stc8-porting-001.md](./r03-stc8-porting-001.md) | 移植/验证 | stc8 | CAN：CAN 收发器待机/低功耗迁移 | STC8 移植/验证速查表：从 STC89 迁到 STC8——CAN 收发器待机/低功耗迁移（STC89 → STC8 · R03-001） |
| [r03-stc8-porting-002.md](./r03-stc8-porting-002.md) | 移植/验证 | stc8 | CAN：CAN 错误恢复/总线关闭迁移 | STC8 移植/验证速查表：从 STC89 迁到 STC8——CAN 错误恢复/总线关闭迁移（STC89 → STC8 · R03-002） |
| [r03-stc8-porting-003.md](./r03-stc8-porting-003.md) | 移植/验证 | stc8 | I2C：I2C 主机 API/寄存器迁移 | STC8 移植/验证速查表：从 STC15 迁到 STC8——I2C 主机 API/寄存器迁移（STC15 → STC8 · R03-003） |
| [r03-stc8-porting-004.md](./r03-stc8-porting-004.md) | 移植/验证 | stc8 | I2C：I2C 引脚/上拉/电平迁移 | STC8 移植/验证速查表：从 STC15 迁到 STC8——I2C 引脚/上拉/电平迁移（STC15 → STC8 · R03-004） |
| [r03-stc8-porting-005.md](./r03-stc8-porting-005.md) | 移植/验证 | stc8 | I2C：I2C 时钟/时序与地址迁移 | STC8 移植/验证速查表：从 STC15 迁到 STC8——I2C 时钟/时序与地址迁移（STC15 → STC8 · R03-005） |
| [r03-stc89-pinout-001.md](./r03-stc89-pinout-001.md) | 引脚映射 | stc89 | CAN：CAN 总线拓扑、分支长度与终端测量 | STC89 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（STC89C52RC · R03-001） |
| [r03-stc89-pinout-002.md](./r03-stc89-pinout-002.md) | 引脚映射 | stc89 | CAN：CAN 错误帧与总线故障引脚排查 | STC89 引脚映射速查表：CAN 错误帧与总线故障引脚排查（STC89C51RC · R03-002） |
| [r03-stc89-pinout-003.md](./r03-stc89-pinout-003.md) | 引脚映射 | stc89 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | STC89 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（STC89C58RD+ · R03-003） |
| [r03-stc89-pinout-004.md](./r03-stc89-pinout-004.md) | 引脚映射 | stc89 | I2C：I2C 多实例引脚复用与重映射 | STC89 引脚映射速查表：I2C 多实例引脚复用与重映射（STC89LE52RC（3.3V） · R03-004） |
| [r03-stc89-pinout-005.md](./r03-stc89-pinout-005.md) | 引脚映射 | stc89 | I2C：I2C 开漏输出与 5V 电平转换引脚 | STC89 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（STC89C52 最小系统板 · R03-005） |
| [r03-stc89-pinout-006.md](./r03-stc89-pinout-006.md) | 引脚映射 | stc89 | I2C：I2C 时钟拉伸与总线恢复引脚 | STC89 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（STC89C52RC · R03-006） |
| [r03-stc89-pinout-007.md](./r03-stc89-pinout-007.md) | 引脚映射 | stc89 | I2C：I2C 地址扫描与冲突排查引脚 | STC89 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STC89C51RC · R03-007） |
| [r03-stc89-pinout-008.md](./r03-stc89-pinout-008.md) | 引脚映射 | stc89 | I2C：I2C 主机/从机引脚角色与地址脚 | STC89 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（STC89C58RD+ · R03-008） |
| [r03-stc89-pinout-009.md](./r03-stc89-pinout-009.md) | 引脚映射 | stc89 | I2C：I2C 总线电容与上拉电阻核算 | STC89 引脚映射速查表：I2C 总线电容与上拉电阻核算（STC89LE52RC（3.3V） · R03-009） |
| [r03-stc89-pinout-010.md](./r03-stc89-pinout-010.md) | 引脚映射 | stc89 | I2C：I2C 400kHz/1MHz 模式引脚电气 | STC89 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（STC89C52 最小系统板 · R03-010） |
| [r03-stc89-pinout-011.md](./r03-stc89-pinout-011.md) | 引脚映射 | stc89 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | STC89 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（STC89C52RC · R03-011） |
| [r03-stc89-pinout-012.md](./r03-stc89-pinout-012.md) | 引脚映射 | stc89 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | STC89 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STC89C51RC · R03-012） |
| [r03-stc89-periph-001.md](./r03-stc89-periph-001.md) | 外设/寄存器 | stc89 | I2C：I2C 时钟拉伸与超时恢复寄存器 | STC89 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（STC89C52RC · R03-001） |
| [r03-stc89-periph-002.md](./r03-stc89-periph-002.md) | 外设/寄存器 | stc89 | I2C：I2C 从机地址过滤与双地址配置 | STC89 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（STC89C51RC · R03-002） |
| [r03-stc89-periph-003.md](./r03-stc89-periph-003.md) | 外设/寄存器 | stc89 | SPI：SPI 控制寄存器 CR1/CR2 配置 | STC89 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（STC89C58RD+ · R03-003） |
| [r03-stc89-periph-004.md](./r03-stc89-periph-004.md) | 外设/寄存器 | stc89 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | STC89 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STC89LE52RC（3.3V） · R03-004） |
| [r03-stc89-periph-005.md](./r03-stc89-periph-005.md) | 外设/寄存器 | stc89 | SPI：SPI 波特率预分频与时钟模式 | STC89 外设/寄存器速查表：SPI 波特率预分频与时钟模式（STC89C52 最小系统板 · R03-005） |
| [r03-stc89-periph-006.md](./r03-stc89-periph-006.md) | 外设/寄存器 | stc89 | SPI：SPI 数据寄存器与 8/16 位帧 | STC89 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（STC89C52RC · R03-006） |
| [r03-stc89-periph-007.md](./r03-stc89-periph-007.md) | 外设/寄存器 | stc89 | SPI：SPI DMA 发送/接收与中断标志 | STC89 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STC89C51RC · R03-007） |
| [r03-stc89-periph-008.md](./r03-stc89-periph-008.md) | 外设/寄存器 | stc89 | SPI：SPI 片选软件/硬件管理与 MODF | STC89 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（STC89C58RD+ · R03-008） |
| [r03-stc89-periph-009.md](./r03-stc89-periph-009.md) | 外设/寄存器 | stc89 | SPI：SPI CRC/校验与错误标志寄存器 | STC89 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（STC89LE52RC（3.3V） · R03-009） |
| [r03-stc89-periph-010.md](./r03-stc89-periph-010.md) | 外设/寄存器 | stc89 | SPI：SPI 四线 QSPI 控制与地址模式 | STC89 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（STC89C52 最小系统板 · R03-010） |
| [r03-stc89-periph-011.md](./r03-stc89-periph-011.md) | 外设/寄存器 | stc89 | UART：UART 控制寄存器与使能位配置 | STC89 外设/寄存器速查表：UART 控制寄存器与使能位配置（STC89C52RC · R03-011） |
| [r03-stc89-periph-012.md](./r03-stc89-periph-012.md) | 外设/寄存器 | stc89 | UART：UART 波特率寄存器与误差计算 | STC89 外设/寄存器速查表：UART 波特率寄存器与误差计算（STC89C51RC · R03-012） |
| [r03-stc89-wiring-001.md](./r03-stc89-wiring-001.md) | 模块接线 | stc89 | SPI：SPI 移位寄存器/数码管扩展接线 | STC89 模块接线速查表：SPI 移位寄存器/数码管扩展接线（STC89C52RC · R03-001） |
| [r03-stc89-wiring-002.md](./r03-stc89-wiring-002.md) | 模块接线 | stc89 | SPI：SPI SD 卡模块接线与电平 | STC89 模块接线速查表：SPI SD 卡模块接线与电平（STC89C51RC · R03-002） |
| [r03-stc89-wiring-003.md](./r03-stc89-wiring-003.md) | 模块接线 | stc89 | UART：USB-TTL 串口模块接线与共地 | STC89 模块接线速查表：USB-TTL 串口模块接线与共地（STC89C58RD+ · R03-003） |
| [r03-stc89-wiring-004.md](./r03-stc89-wiring-004.md) | 模块接线 | stc89 | UART：UART GPS/蓝牙模块接线 | STC89 模块接线速查表：UART GPS/蓝牙模块接线（STC89LE52RC（3.3V） · R03-004） |
| [r03-stc89-wiring-005.md](./r03-stc89-wiring-005.md) | 模块接线 | stc89 | UART：UART RS232 电平转换接线 | STC89 模块接线速查表：UART RS232 电平转换接线（STC89C52 最小系统板 · R03-005） |
| [r03-stc89-toolchain-001.md](./r03-stc89-toolchain-001.md) | 工具链命令 | stc89 | UART：UART 线序/电平测量命令 | STC89 工具链命令速查表：UART 线序/电平测量命令（STC89C52RC · R03-001） |
| [r03-stc89-toolchain-002.md](./r03-stc89-toolchain-002.md) | 工具链命令 | stc89 | UART：UART 协议解析与校验脚本命令 | STC89 工具链命令速查表：UART 协议解析与校验脚本命令（STC89C51RC · R03-002） |
| [r03-stc89-toolchain-003.md](./r03-stc89-toolchain-003.md) | 工具链命令 | stc89 | CAN：CAN 接口配置与 bitrate 设置命令 | STC89 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（STC89C58RD+ · R03-003） |
| [r03-stc89-toolchain-004.md](./r03-stc89-toolchain-004.md) | 工具链命令 | stc89 | CAN：CAN 报文收发 candump/cansend 命令 | STC89 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STC89LE52RC（3.3V） · R03-004） |
| [r03-stc89-toolchain-005.md](./r03-stc89-toolchain-005.md) | 工具链命令 | stc89 | CAN：CAN 错误计数与状态查询命令 | STC89 工具链命令速查表：CAN 错误计数与状态查询命令（STC89C52 最小系统板 · R03-005） |
| [r03-stc89-toolchain-006.md](./r03-stc89-toolchain-006.md) | 工具链命令 | stc89 | CAN：CAN 2.0B 配置与 mtu 设置命令 | STC89 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（STC89C52RC · R03-006） |
| [r03-stc89-toolchain-007.md](./r03-stc89-toolchain-007.md) | 工具链命令 | stc89 | CAN：CAN 位定时/采样点计算命令 | STC89 工具链命令速查表：CAN 位定时/采样点计算命令（STC89C51RC · R03-007） |
| [r03-stc89-toolchain-008.md](./r03-stc89-toolchain-008.md) | 工具链命令 | stc89 | CAN：CAN 终端电阻测量与拓扑检查 | STC89 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STC89C58RD+ · R03-008） |
| [r03-stc89-toolchain-009.md](./r03-stc89-toolchain-009.md) | 工具链命令 | stc89 | CAN：CAN 日志回放与总线负载测试 | STC89 工具链命令速查表：CAN 日志回放与总线负载测试（STC89LE52RC（3.3V） · R03-009） |
| [r03-stc89-error-001.md](./r03-stc89-error-001.md) | 错误码 | stc89 | CAN：CAN 收发器待机/电平错误 | STC89 错误码速查表：CAN 收发器待机/电平错误（STC89C52RC · R03-001） |
| [r03-stc89-error-002.md](./r03-stc89-error-002.md) | 错误码 | stc89 | CAN：CAN 隔离器/共模干扰错误 | STC89 错误码速查表：CAN 隔离器/共模干扰错误（STC89C51RC · R03-002） |
| [r03-stc89-error-003.md](./r03-stc89-error-003.md) | 错误码 | stc89 | I2C：I2C NACK/地址无应答错误 | STC89 错误码速查表：I2C NACK/地址无应答错误（STC89C58RD+ · R03-003） |
| [r03-stc89-error-004.md](./r03-stc89-error-004.md) | 错误码 | stc89 | I2C：I2C 仲裁丢失与多主冲突 | STC89 错误码速查表：I2C 仲裁丢失与多主冲突（STC89LE52RC（3.3V） · R03-004） |
| [r03-stc89-error-005.md](./r03-stc89-error-005.md) | 错误码 | stc89 | I2C：I2C 总线忙/SCL 被拉低超时 | STC89 错误码速查表：I2C 总线忙/SCL 被拉低超时（STC89C52 最小系统板 · R03-005） |
| [r03-stc89-error-006.md](./r03-stc89-error-006.md) | 错误码 | stc89 | I2C：I2C 时钟拉伸超时与恢复失败 | STC89 错误码速查表：I2C 时钟拉伸超时与恢复失败（STC89C52RC · R03-006） |
| [r03-stc89-error-007.md](./r03-stc89-error-007.md) | 错误码 | stc89 | I2C：I2C FIFO 溢出/接收丢失 | STC89 错误码速查表：I2C FIFO 溢出/接收丢失（STC89C51RC · R03-007） |
| [r03-stc89-api-001.md](./r03-stc89-api-001.md) | API 对照 | stc89 | I2C：I2C 总线复位/错误恢复 API | STC89 API 对照速查表：I2C 总线复位/错误恢复 API（STC89C52RC · R03-001） |
| [r03-stc89-api-002.md](./r03-stc89-api-002.md) | API 对照 | stc89 | I2C：I2C 不同 SDK 版本 API 差异 | STC89 API 对照速查表：I2C 不同 SDK 版本 API 差异（STC89C51RC · R03-002） |
| [r03-stc89-api-003.md](./r03-stc89-api-003.md) | API 对照 | stc89 | SPI：SPI 主机初始化与模式 API | STC89 API 对照速查表：SPI 主机初始化与模式 API（STC89C58RD+ · R03-003） |
| [r03-stc89-api-004.md](./r03-stc89-api-004.md) | API 对照 | stc89 | SPI：SPI 阻塞发送/接收/全双工 API | STC89 API 对照速查表：SPI 阻塞发送/接收/全双工 API（STC89LE52RC（3.3V） · R03-004） |
| [r03-stc89-api-005.md](./r03-stc89-api-005.md) | API 对照 | stc89 | SPI：SPI DMA/中断传输 API | STC89 API 对照速查表：SPI DMA/中断传输 API（STC89C52 最小系统板 · R03-005） |
| [r03-stc89-api-006.md](./r03-stc89-api-006.md) | API 对照 | stc89 | SPI：SPI 多从机设备添加/片选 API | STC89 API 对照速查表：SPI 多从机设备添加/片选 API（STC89C52RC · R03-006） |
| [r03-stc89-porting-001.md](./r03-stc89-porting-001.md) | 移植/验证 | stc89 | SPI：SPI 错误处理与重试迁移 | STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——SPI 错误处理与重试迁移（ATmega328P → STC89 · R03-001） |
| [r03-stc89-porting-002.md](./r03-stc89-porting-002.md) | 移植/验证 | stc89 | SPI：SPI 四线 QSPI 迁移 | STC89 移植/验证速查表：从 经典 8051 迁到 STC89——SPI 四线 QSPI 迁移（经典 8051 → STC89 · R03-002） |
| [r03-stc89-porting-003.md](./r03-stc89-porting-003.md) | 移植/验证 | stc89 | UART：UART 初始化/波特率迁移 | STC89 移植/验证速查表：从 STC15 迁到 STC89——UART 初始化/波特率迁移（STC15 → STC89 · R03-003） |
| [r03-stc89-porting-004.md](./r03-stc89-porting-004.md) | 移植/验证 | stc89 | UART：UART 引脚/流控迁移 | STC89 移植/验证速查表：从 STM32F1 迁到 STC89——UART 引脚/流控迁移（STM32F1 → STC89 · R03-004） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 250 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 5 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 80 |
| PWM/定时输出 | 30 |
| 电源/低功耗 | 48 |
| 电机/执行器 | 51 |
| 电池/充电管理 | 41 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| classic51 | 45 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 7、错误码 5、API 对照 4、移植/验证 4 |
| stc89 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 5、工具链命令 9、错误码 7、API 对照 6、移植/验证 4 |
| stc15 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 6、工具链命令 9、错误码 7、API 对照 5、移植/验证 4 |
| stc8 | 65 | 引脚映射 15、外设/寄存器 15、模块接线 6、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| mcs51-toolchain | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 3、移植/验证 3 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-classic51-pinout-001.md](./r04-classic51-pinout-001.md) | 引脚映射 | classic51 | PWM/定时输出：软件 PWM 频率限制与走线（引脚与电气） | 经典 8051 引脚映射速查表：软件 PWM 频率限制与走线（引脚与电气）（AT89S51 · R04-001） |
| [r04-classic51-pinout-002.md](./r04-classic51-pinout-002.md) | 引脚映射 | classic51 | 电源/低功耗：主电源输入与稳压（引脚与电气） | 经典 8051 引脚映射速查表：主电源输入与稳压（引脚与电气）（AT89C51 · R04-002） |
| [r04-classic51-pinout-003.md](./r04-classic51-pinout-003.md) | 引脚映射 | classic51 | 电源/低功耗：电源去耦与地回流（引脚与电气） | 经典 8051 引脚映射速查表：电源去耦与地回流（引脚与电气）（AT89S52（8052 兼容） · R04-003） |
| [r04-classic51-pinout-004.md](./r04-classic51-pinout-004.md) | 引脚映射 | classic51 | 电源/低功耗：复位与上电时序（引脚与电气） | 经典 8051 引脚映射速查表：复位与上电时序（引脚与电气）（8051 最小系统板 · R04-004） |
| [r04-classic51-pinout-005.md](./r04-classic51-pinout-005.md) | 引脚映射 | classic51 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | 经典 8051 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（AT89S8253 · R04-005） |
| [r04-classic51-pinout-006.md](./r04-classic51-pinout-006.md) | 引脚映射 | classic51 | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | 经典 8051 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（AT89S51 · R04-006） |
| [r04-classic51-pinout-007.md](./r04-classic51-pinout-007.md) | 引脚映射 | classic51 | 电源/低功耗：核心电压与电源域（引脚与电气） | 经典 8051 引脚映射速查表：核心电压与电源域（引脚与电气）（AT89C51 · R04-007） |
| [r04-classic51-pinout-008.md](./r04-classic51-pinout-008.md) | 引脚映射 | classic51 | 电源/低功耗：电流采样与功耗测量（引脚与电气） | 经典 8051 引脚映射速查表：电流采样与功耗测量（引脚与电气）（AT89S52（8052 兼容） · R04-008） |
| [r04-classic51-pinout-009.md](./r04-classic51-pinout-009.md) | 引脚映射 | classic51 | 电源/低功耗：保险丝与反接保护（引脚与电气） | 经典 8051 引脚映射速查表：保险丝与反接保护（引脚与电气）（8051 最小系统板 · R04-009） |
| [r04-classic51-pinout-010.md](./r04-classic51-pinout-010.md) | 引脚映射 | classic51 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | 经典 8051 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（AT89S8253 · R04-010） |
| [r04-classic51-periph-001.md](./r04-classic51-periph-001.md) | 外设/寄存器 | classic51 | 电机/执行器：限位开关与急停输入（寄存器与配置） | 经典 8051 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（AT89S51 · R04-001） |
| [r04-classic51-periph-002.md](./r04-classic51-periph-002.md) | 外设/寄存器 | classic51 | 电机/执行器：舵机供电与 PWM（寄存器与配置） | 经典 8051 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（AT89C51 · R04-002） |
| [r04-classic51-periph-003.md](./r04-classic51-periph-003.md) | 外设/寄存器 | classic51 | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | 经典 8051 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（AT89S52（8052 兼容） · R04-003） |
| [r04-classic51-periph-004.md](./r04-classic51-periph-004.md) | 外设/寄存器 | classic51 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | 经典 8051 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（8051 最小系统板 · R04-004） |
| [r04-classic51-periph-005.md](./r04-classic51-periph-005.md) | 外设/寄存器 | classic51 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | 经典 8051 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（AT89S8253 · R04-005） |
| [r04-classic51-periph-006.md](./r04-classic51-periph-006.md) | 外设/寄存器 | classic51 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | 经典 8051 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（AT89S51 · R04-006） |
| [r04-classic51-periph-007.md](./r04-classic51-periph-007.md) | 外设/寄存器 | classic51 | 电池/充电管理：NTC 温度采样（寄存器与配置） | 经典 8051 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（AT89C51 · R04-007） |
| [r04-classic51-periph-008.md](./r04-classic51-periph-008.md) | 外设/寄存器 | classic51 | 电池/充电管理：欠压与过流保护（寄存器与配置） | 经典 8051 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（AT89S52（8052 兼容） · R04-008） |
| [r04-classic51-periph-009.md](./r04-classic51-periph-009.md) | 外设/寄存器 | classic51 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | 经典 8051 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（8051 最小系统板 · R04-009） |
| [r04-classic51-periph-010.md](./r04-classic51-periph-010.md) | 外设/寄存器 | classic51 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | 经典 8051 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（AT89S8253 · R04-010） |
| [r04-classic51-wiring-001.md](./r04-classic51-wiring-001.md) | 模块接线 | classic51 | 电池/充电管理：低功耗续航与休眠（接线与保护） | 经典 8051 模块接线速查表：低功耗续航与休眠（接线与保护）（AT89S51 · R04-001） |
| [r04-classic51-wiring-002.md](./r04-classic51-wiring-002.md) | 模块接线 | classic51 | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（接线与保护） | 经典 8051 模块接线速查表：外部 ADC 扩展：通道分配与输入引脚（接线与保护）（AT89C51 · R04-002） |
| [r04-classic51-wiring-003.md](./r04-classic51-wiring-003.md) | 模块接线 | classic51 | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（接线与保护） | 经典 8051 模块接线速查表：外部 ADC 扩展：参考电压与去耦（接线与保护）（AT89S52（8052 兼容） · R04-003） |
| [r04-classic51-wiring-004.md](./r04-classic51-wiring-004.md) | 模块接线 | classic51 | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（接线与保护） | 经典 8051 模块接线速查表：外部 ADC 扩展：采样时间与输入阻抗（接线与保护）（8051 最小系统板 · R04-004） |
| [r04-classic51-wiring-005.md](./r04-classic51-wiring-005.md) | 模块接线 | classic51 | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（接线与保护） | 经典 8051 模块接线速查表：外部 ADC 扩展：分压采样与量程换算（接线与保护）（AT89S8253 · R04-005） |
| [r04-classic51-toolchain-001.md](./r04-classic51-toolchain-001.md) | 工具链命令 | classic51 | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | 经典 8051 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（AT89S51 · R04-001） |
| [r04-classic51-toolchain-002.md](./r04-classic51-toolchain-002.md) | 工具链命令 | classic51 | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（命令与验证） | 经典 8051 工具链命令速查表：外部 ADC 扩展：分压采样与量程换算（命令与验证）（AT89C51 · R04-002） |
| [r04-classic51-toolchain-003.md](./r04-classic51-toolchain-003.md) | 工具链命令 | classic51 | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（命令与验证） | 经典 8051 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）（AT89S52（8052 兼容） · R04-003） |
| [r04-classic51-toolchain-004.md](./r04-classic51-toolchain-004.md) | 工具链命令 | classic51 | ADC/模拟采样：外部 ADC 扩展：校准与线性化（命令与验证） | 经典 8051 工具链命令速查表：外部 ADC 扩展：校准与线性化（命令与验证）（8051 最小系统板 · R04-004） |
| [r04-classic51-toolchain-005.md](./r04-classic51-toolchain-005.md) | 工具链命令 | classic51 | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（命令与验证） | 经典 8051 工具链命令速查表：外部 ADC 扩展：噪声滤波与平均值（命令与验证）（AT89S8253 · R04-005） |
| [r04-classic51-toolchain-006.md](./r04-classic51-toolchain-006.md) | 工具链命令 | classic51 | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（命令与验证） | 经典 8051 工具链命令速查表：外部 ADC 扩展：过压保护与误差预算（命令与验证）（AT89S51 · R04-006） |
| [r04-classic51-toolchain-007.md](./r04-classic51-toolchain-007.md) | 工具链命令 | classic51 | PWM/定时输出：软件 PWM 定时器与输出引脚（命令与验证） | 经典 8051 工具链命令速查表：软件 PWM 定时器与输出引脚（命令与验证）（AT89C51 · R04-007） |
| [r04-classic51-error-001.md](./r04-classic51-error-001.md) | 错误码 | classic51 | 电机/执行器：步进电机脉冲与方向（定位与恢复） | 经典 8051 错误码速查表：步进电机脉冲与方向（定位与恢复）（AT89S51 · R04-001） |
| [r04-classic51-error-002.md](./r04-classic51-error-002.md) | 错误码 | classic51 | 电机/执行器：编码器 A/B 相输入（定位与恢复） | 经典 8051 错误码速查表：编码器 A/B 相输入（定位与恢复）（AT89C51 · R04-002） |
| [r04-classic51-error-003.md](./r04-classic51-error-003.md) | 错误码 | classic51 | 电机/执行器：电机电流采样（定位与恢复） | 经典 8051 错误码速查表：电机电流采样（定位与恢复）（AT89S52（8052 兼容） · R04-003） |
| [r04-classic51-error-004.md](./r04-classic51-error-004.md) | 错误码 | classic51 | 电机/执行器：限位开关与急停输入（定位与恢复） | 经典 8051 错误码速查表：限位开关与急停输入（定位与恢复）（8051 最小系统板 · R04-004） |
| [r04-classic51-error-005.md](./r04-classic51-error-005.md) | 错误码 | classic51 | 电机/执行器：舵机供电与 PWM（定位与恢复） | 经典 8051 错误码速查表：舵机供电与 PWM（定位与恢复）（AT89S8253 · R04-005） |
| [r04-classic51-api-001.md](./r04-classic51-api-001.md) | API 对照 | classic51 | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（API 与寄存器） | 经典 8051 API 对照速查表：外部 ADC 扩展：参考电压与去耦（API 与寄存器）（AT89S51 · R04-001） |
| [r04-classic51-api-002.md](./r04-classic51-api-002.md) | API 对照 | classic51 | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（API 与寄存器） | 经典 8051 API 对照速查表：外部 ADC 扩展：采样时间与输入阻抗（API 与寄存器）（AT89C51 · R04-002） |
| [r04-classic51-api-003.md](./r04-classic51-api-003.md) | API 对照 | classic51 | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（API 与寄存器） | 经典 8051 API 对照速查表：外部 ADC 扩展：分压采样与量程换算（API 与寄存器）（AT89S52（8052 兼容） · R04-003） |
| [r04-classic51-api-004.md](./r04-classic51-api-004.md) | API 对照 | classic51 | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） | 经典 8051 API 对照速查表：外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）（8051 最小系统板 · R04-004） |
| [r04-classic51-porting-001.md](./r04-classic51-porting-001.md) | 移植/验证 | classic51 | PWM/定时输出：PWM 频率与占空比计算（迁移与回归） | 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——PWM 频率与占空比计算（迁移与回归）（STM32F1 → 经典 8051 · R04-001） |
| [r04-classic51-porting-002.md](./r04-classic51-porting-002.md) | 移植/验证 | classic51 | PWM/定时输出：软件 PWM 死区与外置驱动保护（迁移与回归） | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——软件 PWM 死区与外置驱动保护（迁移与回归）（STC15 → 经典 8051 · R04-002） |
| [r04-classic51-porting-003.md](./r04-classic51-porting-003.md) | 移植/验证 | classic51 | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | 经典 8051 移植/验证速查表：从 STC8 迁到 经典 8051——PWM 舵机 50Hz 控制（迁移与回归）（STC8 → 经典 8051 · R04-003） |
| [r04-classic51-porting-004.md](./r04-classic51-porting-004.md) | 移植/验证 | classic51 | PWM/定时输出：PWM 调光与限流（迁移与回归） | 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——PWM 调光与限流（迁移与回归）（STM32F1 → 经典 8051 · R04-004） |
| [r04-mcs51-toolchain-pinout-001.md](./r04-mcs51-toolchain-pinout-001.md) | 引脚映射 | mcs51-toolchain | 电源/低功耗：保险丝与反接保护（引脚与电气） | 8051 工具链与下载 引脚映射速查表：保险丝与反接保护（引脚与电气）（SDCC 4.4.0 + stcgal 1.6 · R04-001） |
| [r04-mcs51-toolchain-pinout-002.md](./r04-mcs51-toolchain-pinout-002.md) | 引脚映射 | mcs51-toolchain | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | 8051 工具链与下载 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Keil C51 + STC-ISP · R04-002） |
| [r04-mcs51-toolchain-pinout-003.md](./r04-mcs51-toolchain-pinout-003.md) | 引脚映射 | mcs51-toolchain | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | 8051 工具链与下载 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STC-ISP v6.9x（UART/USB 冷启动下载） · R04-003） |
| [r04-mcs51-toolchain-pinout-004.md](./r04-mcs51-toolchain-pinout-004.md) | 引脚映射 | mcs51-toolchain | 电机/执行器：步进电机脉冲与方向（引脚与电气） | 8051 工具链与下载 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（uCsim s51 仿真 · R04-004） |
| [r04-mcs51-toolchain-pinout-005.md](./r04-mcs51-toolchain-pinout-005.md) | 引脚映射 | mcs51-toolchain | 电机/执行器：编码器 A/B 相输入（引脚与电气） | 8051 工具链与下载 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（AT89 ISP 下载器 · R04-005） |
| [r04-mcs51-toolchain-pinout-006.md](./r04-mcs51-toolchain-pinout-006.md) | 引脚映射 | mcs51-toolchain | 电机/执行器：电机电流采样（引脚与电气） | 8051 工具链与下载 引脚映射速查表：电机电流采样（引脚与电气）（SDCC 4.4.0 + stcgal 1.6 · R04-006） |
| [r04-mcs51-toolchain-periph-001.md](./r04-mcs51-toolchain-periph-001.md) | 外设/寄存器 | mcs51-toolchain | 电源/低功耗：复位与上电时序（寄存器与配置） | 8051 工具链与下载 外设/寄存器速查表：复位与上电时序（寄存器与配置）（SDCC 4.4.0 + stcgal 1.6 · R04-001） |
| [r04-mcs51-toolchain-periph-002.md](./r04-mcs51-toolchain-periph-002.md) | 外设/寄存器 | mcs51-toolchain | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 8051 工具链与下载 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（Keil C51 + STC-ISP · R04-002） |
| [r04-mcs51-toolchain-periph-003.md](./r04-mcs51-toolchain-periph-003.md) | 外设/寄存器 | mcs51-toolchain | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | 8051 工具链与下载 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（STC-ISP v6.9x（UART/USB 冷启动下载） · R04-003） |
| [r04-mcs51-toolchain-periph-004.md](./r04-mcs51-toolchain-periph-004.md) | 外设/寄存器 | mcs51-toolchain | 电源/低功耗：核心电压与电源域（寄存器与配置） | 8051 工具链与下载 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（uCsim s51 仿真 · R04-004） |
| [r04-mcs51-toolchain-periph-005.md](./r04-mcs51-toolchain-periph-005.md) | 外设/寄存器 | mcs51-toolchain | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | 8051 工具链与下载 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（AT89 ISP 下载器 · R04-005） |
| [r04-mcs51-toolchain-periph-006.md](./r04-mcs51-toolchain-periph-006.md) | 外设/寄存器 | mcs51-toolchain | 电源/低功耗：保险丝与反接保护（寄存器与配置） | 8051 工具链与下载 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（SDCC 4.4.0 + stcgal 1.6 · R04-006） |
| [r04-mcs51-toolchain-wiring-001.md](./r04-mcs51-toolchain-wiring-001.md) | 模块接线 | mcs51-toolchain | 电机/执行器：H 桥互补 PWM 与死区（接线与保护） | 8051 工具链与下载 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（SDCC 4.4.0 + stcgal 1.6 · R04-001） |
| [r04-mcs51-toolchain-wiring-002.md](./r04-mcs51-toolchain-wiring-002.md) | 模块接线 | mcs51-toolchain | 电机/执行器：步进电机脉冲与方向（接线与保护） | 8051 工具链与下载 模块接线速查表：步进电机脉冲与方向（接线与保护）（Keil C51 + STC-ISP · R04-002） |
| [r04-mcs51-toolchain-wiring-003.md](./r04-mcs51-toolchain-wiring-003.md) | 模块接线 | mcs51-toolchain | 电机/执行器：编码器 A/B 相输入（接线与保护） | 8051 工具链与下载 模块接线速查表：编码器 A/B 相输入（接线与保护）（STC-ISP v6.9x（UART/USB 冷启动下载） · R04-003） |
| [r04-mcs51-toolchain-toolchain-001.md](./r04-mcs51-toolchain-toolchain-001.md) | 工具链命令 | mcs51-toolchain | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | 8051 工具链与下载 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（SDCC 4.4.0 + stcgal 1.6 · R04-001） |
| [r04-mcs51-toolchain-toolchain-002.md](./r04-mcs51-toolchain-toolchain-002.md) | 工具链命令 | mcs51-toolchain | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | 8051 工具链与下载 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（Keil C51 + STC-ISP · R04-002） |
| [r04-mcs51-toolchain-toolchain-003.md](./r04-mcs51-toolchain-toolchain-003.md) | 工具链命令 | mcs51-toolchain | ADC/模拟采样：ADC 采样时间与输入阻抗（命令与验证） | 8051 工具链与下载 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（STC-ISP v6.9x（UART/USB 冷启动下载） · R04-003） |
| [r04-mcs51-toolchain-toolchain-004.md](./r04-mcs51-toolchain-toolchain-004.md) | 工具链命令 | mcs51-toolchain | ADC/模拟采样：ADC 分压采样与量程换算（命令与验证） | 8051 工具链与下载 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（uCsim s51 仿真 · R04-004） |
| [r04-mcs51-toolchain-toolchain-005.md](./r04-mcs51-toolchain-toolchain-005.md) | 工具链命令 | mcs51-toolchain | ADC/模拟采样：ADC 多通道扫描与 DMA（命令与验证） | 8051 工具链与下载 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（AT89 ISP 下载器 · R04-005） |
| [r04-mcs51-toolchain-error-001.md](./r04-mcs51-toolchain-error-001.md) | 错误码 | mcs51-toolchain | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | 8051 工具链与下载 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（SDCC 4.4.0 + stcgal 1.6 · R04-001） |
| [r04-mcs51-toolchain-error-002.md](./r04-mcs51-toolchain-error-002.md) | 错误码 | mcs51-toolchain | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | 8051 工具链与下载 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（Keil C51 + STC-ISP · R04-002） |
| [r04-mcs51-toolchain-error-003.md](./r04-mcs51-toolchain-error-003.md) | 错误码 | mcs51-toolchain | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | 8051 工具链与下载 错误码速查表：PWM 定时器与输出通道（定位与恢复）（STC-ISP v6.9x（UART/USB 冷启动下载） · R04-003） |
| [r04-mcs51-toolchain-error-004.md](./r04-mcs51-toolchain-error-004.md) | 错误码 | mcs51-toolchain | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | 8051 工具链与下载 错误码速查表：PWM 频率与占空比计算（定位与恢复）（uCsim s51 仿真 · R04-004） |
| [r04-mcs51-toolchain-api-001.md](./r04-mcs51-toolchain-api-001.md) | API 对照 | mcs51-toolchain | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | 8051 工具链与下载 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（SDCC 4.4.0 + stcgal 1.6 · R04-001） |
| [r04-mcs51-toolchain-api-002.md](./r04-mcs51-toolchain-api-002.md) | API 对照 | mcs51-toolchain | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | 8051 工具链与下载 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Keil C51 + STC-ISP · R04-002） |
| [r04-mcs51-toolchain-api-003.md](./r04-mcs51-toolchain-api-003.md) | API 对照 | mcs51-toolchain | 电机/执行器：电机电流采样（API 与寄存器） | 8051 工具链与下载 API 对照速查表：电机电流采样（API 与寄存器）（STC-ISP v6.9x（UART/USB 冷启动下载） · R04-003） |
| [r04-mcs51-toolchain-porting-001.md](./r04-mcs51-toolchain-porting-001.md) | 移植/验证 | mcs51-toolchain | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | 8051 工具链与下载 移植/验证速查表：从 ATmega328P 迁到 8051 工具链与下载——ADC 采样时间与输入阻抗（迁移与回归）（ATmega328P → 8051 工具链与下载 · R04-001） |
| [r04-mcs51-toolchain-porting-002.md](./r04-mcs51-toolchain-porting-002.md) | 移植/验证 | mcs51-toolchain | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | 8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——ADC 分压采样与量程换算（迁移与回归）（STC15 → 8051 工具链与下载 · R04-002） |
| [r04-mcs51-toolchain-porting-003.md](./r04-mcs51-toolchain-porting-003.md) | 移植/验证 | mcs51-toolchain | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——ADC 多通道扫描与 DMA（迁移与回归）（STC8 → 8051 工具链与下载 · R04-003） |
| [r04-stc15-pinout-001.md](./r04-stc15-pinout-001.md) | 引脚映射 | stc15 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | STC15 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STC15F2K60S2 · R04-001） |
| [r04-stc15-pinout-002.md](./r04-stc15-pinout-002.md) | 引脚映射 | stc15 | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | STC15 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STC15W4K58S4 · R04-002） |
| [r04-stc15-pinout-003.md](./r04-stc15-pinout-003.md) | 引脚映射 | stc15 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | STC15 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STC15W408AS · R04-003） |
| [r04-stc15-pinout-004.md](./r04-stc15-pinout-004.md) | 引脚映射 | stc15 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | STC15 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（STC15F104W · R04-004） |
| [r04-stc15-pinout-005.md](./r04-stc15-pinout-005.md) | 引脚映射 | stc15 | 电机/执行器：电机电流采样（引脚与电气） | STC15 引脚映射速查表：电机电流采样（引脚与电气）（STC15W204S · R04-005） |
| [r04-stc15-pinout-006.md](./r04-stc15-pinout-006.md) | 引脚映射 | stc15 | 电机/执行器：限位开关与急停输入（引脚与电气） | STC15 引脚映射速查表：限位开关与急停输入（引脚与电气）（STC15F2K60S2 · R04-006） |
| [r04-stc15-pinout-007.md](./r04-stc15-pinout-007.md) | 引脚映射 | stc15 | 电机/执行器：舵机供电与 PWM（引脚与电气） | STC15 引脚映射速查表：舵机供电与 PWM（引脚与电气）（STC15W4K58S4 · R04-007） |
| [r04-stc15-pinout-008.md](./r04-stc15-pinout-008.md) | 引脚映射 | stc15 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | STC15 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STC15W408AS · R04-008） |
| [r04-stc15-pinout-009.md](./r04-stc15-pinout-009.md) | 引脚映射 | stc15 | 电池/充电管理：电池电压采样与分压（引脚与电气） | STC15 引脚映射速查表：电池电压采样与分压（引脚与电气）（STC15F104W · R04-009） |
| [r04-stc15-pinout-010.md](./r04-stc15-pinout-010.md) | 引脚映射 | stc15 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | STC15 引脚映射速查表：充电芯片使能与状态（引脚与电气）（STC15W204S · R04-010） |
| [r04-stc15-pinout-011.md](./r04-stc15-pinout-011.md) | 引脚映射 | stc15 | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | STC15 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（STC15F2K60S2 · R04-011） |
| [r04-stc15-pinout-012.md](./r04-stc15-pinout-012.md) | 引脚映射 | stc15 | 电池/充电管理：NTC 温度采样（引脚与电气） | STC15 引脚映射速查表：NTC 温度采样（引脚与电气）（STC15W4K58S4 · R04-012） |
| [r04-stc15-periph-001.md](./r04-stc15-periph-001.md) | 外设/寄存器 | stc15 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | STC15 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（STC15F2K60S2 · R04-001） |
| [r04-stc15-periph-002.md](./r04-stc15-periph-002.md) | 外设/寄存器 | stc15 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | STC15 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（STC15W4K58S4 · R04-002） |
| [r04-stc15-periph-003.md](./r04-stc15-periph-003.md) | 外设/寄存器 | stc15 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | STC15 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（STC15W408AS · R04-003） |
| [r04-stc15-periph-004.md](./r04-stc15-periph-004.md) | 外设/寄存器 | stc15 | 电池/充电管理：NTC 温度采样（寄存器与配置） | STC15 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（STC15F104W · R04-004） |
| [r04-stc15-periph-005.md](./r04-stc15-periph-005.md) | 外设/寄存器 | stc15 | 电池/充电管理：欠压与过流保护（寄存器与配置） | STC15 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（STC15W204S · R04-005） |
| [r04-stc15-periph-006.md](./r04-stc15-periph-006.md) | 外设/寄存器 | stc15 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | STC15 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（STC15F2K60S2 · R04-006） |
| [r04-stc15-periph-007.md](./r04-stc15-periph-007.md) | 外设/寄存器 | stc15 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | STC15 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（STC15W4K58S4 · R04-007） |
| [r04-stc15-periph-008.md](./r04-stc15-periph-008.md) | 外设/寄存器 | stc15 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | STC15 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（STC15W408AS · R04-008） |
| [r04-stc15-periph-009.md](./r04-stc15-periph-009.md) | 外设/寄存器 | stc15 | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | STC15 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（STC15F104W · R04-009） |
| [r04-stc15-periph-010.md](./r04-stc15-periph-010.md) | 外设/寄存器 | stc15 | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | STC15 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（STC15W204S · R04-010） |
| [r04-stc15-periph-011.md](./r04-stc15-periph-011.md) | 外设/寄存器 | stc15 | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | STC15 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（STC15F2K60S2 · R04-011） |
| [r04-stc15-periph-012.md](./r04-stc15-periph-012.md) | 外设/寄存器 | stc15 | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | STC15 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（STC15W4K58S4 · R04-012） |
| [r04-stc15-wiring-001.md](./r04-stc15-wiring-001.md) | 模块接线 | stc15 | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | STC15 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（STC15F2K60S2 · R04-001） |
| [r04-stc15-wiring-002.md](./r04-stc15-wiring-002.md) | 模块接线 | stc15 | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | STC15 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（STC15W4K58S4 · R04-002） |
| [r04-stc15-wiring-003.md](./r04-stc15-wiring-003.md) | 模块接线 | stc15 | ADC/模拟采样：ADC 校准与线性化（接线与保护） | STC15 模块接线速查表：ADC 校准与线性化（接线与保护）（STC15W408AS · R04-003） |
| [r04-stc15-wiring-004.md](./r04-stc15-wiring-004.md) | 模块接线 | stc15 | ADC/模拟采样：ADC 噪声滤波与平均值（接线与保护） | STC15 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（STC15F104W · R04-004） |
| [r04-stc15-wiring-005.md](./r04-stc15-wiring-005.md) | 模块接线 | stc15 | ADC/模拟采样：ADC 过压保护与误差预算（接线与保护） | STC15 模块接线速查表：ADC 过压保护与误差预算（接线与保护）（STC15W204S · R04-005） |
| [r04-stc15-wiring-006.md](./r04-stc15-wiring-006.md) | 模块接线 | stc15 | PWM/定时输出：PWM 定时器与输出通道（接线与保护） | STC15 模块接线速查表：PWM 定时器与输出通道（接线与保护）（STC15F2K60S2 · R04-006） |
| [r04-stc15-toolchain-001.md](./r04-stc15-toolchain-001.md) | 工具链命令 | stc15 | 电源/低功耗：低功耗模式与唤醒（命令与验证） | STC15 工具链命令速查表：低功耗模式与唤醒（命令与验证）（STC15F2K60S2 · R04-001） |
| [r04-stc15-toolchain-002.md](./r04-stc15-toolchain-002.md) | 工具链命令 | stc15 | 电源/低功耗：核心电压与电源域（命令与验证） | STC15 工具链命令速查表：核心电压与电源域（命令与验证）（STC15W4K58S4 · R04-002） |
| [r04-stc15-toolchain-003.md](./r04-stc15-toolchain-003.md) | 工具链命令 | stc15 | 电源/低功耗：电流采样与功耗测量（命令与验证） | STC15 工具链命令速查表：电流采样与功耗测量（命令与验证）（STC15W408AS · R04-003） |
| [r04-stc15-toolchain-004.md](./r04-stc15-toolchain-004.md) | 工具链命令 | stc15 | 电源/低功耗：保险丝与反接保护（命令与验证） | STC15 工具链命令速查表：保险丝与反接保护（命令与验证）（STC15F104W · R04-004） |
| [r04-stc15-toolchain-005.md](./r04-stc15-toolchain-005.md) | 工具链命令 | stc15 | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | STC15 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（STC15W204S · R04-005） |
| [r04-stc15-toolchain-006.md](./r04-stc15-toolchain-006.md) | 工具链命令 | stc15 | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | STC15 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（STC15F2K60S2 · R04-006） |
| [r04-stc15-toolchain-007.md](./r04-stc15-toolchain-007.md) | 工具链命令 | stc15 | 电机/执行器：步进电机脉冲与方向（命令与验证） | STC15 工具链命令速查表：步进电机脉冲与方向（命令与验证）（STC15W4K58S4 · R04-007） |
| [r04-stc15-toolchain-008.md](./r04-stc15-toolchain-008.md) | 工具链命令 | stc15 | 电机/执行器：编码器 A/B 相输入（命令与验证） | STC15 工具链命令速查表：编码器 A/B 相输入（命令与验证）（STC15W408AS · R04-008） |
| [r04-stc15-toolchain-009.md](./r04-stc15-toolchain-009.md) | 工具链命令 | stc15 | 电机/执行器：电机电流采样（命令与验证） | STC15 工具链命令速查表：电机电流采样（命令与验证）（STC15F104W · R04-009） |
| [r04-stc15-error-001.md](./r04-stc15-error-001.md) | 错误码 | stc15 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | STC15 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STC15F2K60S2 · R04-001） |
| [r04-stc15-error-002.md](./r04-stc15-error-002.md) | 错误码 | stc15 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | STC15 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（STC15W4K58S4 · R04-002） |
| [r04-stc15-error-003.md](./r04-stc15-error-003.md) | 错误码 | stc15 | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | STC15 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（STC15W408AS · R04-003） |
| [r04-stc15-error-004.md](./r04-stc15-error-004.md) | 错误码 | stc15 | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | STC15 错误码速查表：ADC 校准与线性化（定位与恢复）（STC15F104W · R04-004） |
| [r04-stc15-error-005.md](./r04-stc15-error-005.md) | 错误码 | stc15 | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | STC15 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（STC15W204S · R04-005） |
| [r04-stc15-error-006.md](./r04-stc15-error-006.md) | 错误码 | stc15 | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | STC15 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（STC15F2K60S2 · R04-006） |
| [r04-stc15-error-007.md](./r04-stc15-error-007.md) | 错误码 | stc15 | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | STC15 错误码速查表：PWM 定时器与输出通道（定位与恢复）（STC15W4K58S4 · R04-007） |
| [r04-stc15-api-001.md](./r04-stc15-api-001.md) | API 对照 | stc15 | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | STC15 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STC15F2K60S2 · R04-001） |
| [r04-stc15-api-002.md](./r04-stc15-api-002.md) | API 对照 | stc15 | 电源/低功耗：核心电压与电源域（API 与寄存器） | STC15 API 对照速查表：核心电压与电源域（API 与寄存器）（STC15W4K58S4 · R04-002） |
| [r04-stc15-api-003.md](./r04-stc15-api-003.md) | API 对照 | stc15 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | STC15 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STC15W408AS · R04-003） |
| [r04-stc15-api-004.md](./r04-stc15-api-004.md) | API 对照 | stc15 | 电源/低功耗：保险丝与反接保护（API 与寄存器） | STC15 API 对照速查表：保险丝与反接保护（API 与寄存器）（STC15F104W · R04-004） |
| [r04-stc15-api-005.md](./r04-stc15-api-005.md) | API 对照 | stc15 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | STC15 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STC15W204S · R04-005） |
| [r04-stc15-porting-001.md](./r04-stc15-porting-001.md) | 移植/验证 | stc15 | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——电源路径与 USB 电池切换（迁移与回归）（ATmega328P → STC15 · R04-001） |
| [r04-stc15-porting-002.md](./r04-stc15-porting-002.md) | 移植/验证 | stc15 | 电池/充电管理：低功耗续航与休眠（迁移与回归） | STC15 移植/验证速查表：从 STM32F1 迁到 STC15——低功耗续航与休眠（迁移与回归）（STM32F1 → STC15 · R04-002） |
| [r04-stc15-porting-003.md](./r04-stc15-porting-003.md) | 移植/验证 | stc15 | ADC/模拟采样：ADC 通道分配与输入引脚（迁移与回归） | STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——ADC 通道分配与输入引脚（迁移与回归）（ATmega328P → STC15 · R04-003） |
| [r04-stc15-porting-004.md](./r04-stc15-porting-004.md) | 移植/验证 | stc15 | ADC/模拟采样：ADC 参考电压与去耦（迁移与回归） | STC15 移植/验证速查表：从 经典 8051 迁到 STC15——ADC 参考电压与去耦（迁移与回归）（经典 8051 → STC15 · R04-004） |
| [r04-stc8-pinout-001.md](./r04-stc8-pinout-001.md) | 引脚映射 | stc8 | 电池/充电管理：NTC 温度采样（引脚与电气） | STC8 引脚映射速查表：NTC 温度采样（引脚与电气）（STC8H8K64U · R04-001） |
| [r04-stc8-pinout-002.md](./r04-stc8-pinout-002.md) | 引脚映射 | stc8 | 电池/充电管理：欠压与过流保护（引脚与电气） | STC8 引脚映射速查表：欠压与过流保护（引脚与电气）（STC8A8K64D4 · R04-002） |
| [r04-stc8-pinout-003.md](./r04-stc8-pinout-003.md) | 引脚映射 | stc8 | 电池/充电管理：电池保护板与均衡（引脚与电气） | STC8 引脚映射速查表：电池保护板与均衡（引脚与电气）（STC8G1K08A · R04-003） |
| [r04-stc8-pinout-004.md](./r04-stc8-pinout-004.md) | 引脚映射 | stc8 | 电池/充电管理：电源路径与 USB 电池切换（引脚与电气） | STC8 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（STC8H4K64TL · R04-004） |
| [r04-stc8-pinout-005.md](./r04-stc8-pinout-005.md) | 引脚映射 | stc8 | 电池/充电管理：低功耗续航与休眠（引脚与电气） | STC8 引脚映射速查表：低功耗续航与休眠（引脚与电气）（STC8C2K64S4 · R04-005） |
| [r04-stc8-pinout-006.md](./r04-stc8-pinout-006.md) | 引脚映射 | stc8 | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | STC8 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（STC8H8K64U · R04-006） |
| [r04-stc8-pinout-007.md](./r04-stc8-pinout-007.md) | 引脚映射 | stc8 | ADC/模拟采样：ADC 参考电压与去耦（引脚与电气） | STC8 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（STC8A8K64D4 · R04-007） |
| [r04-stc8-pinout-008.md](./r04-stc8-pinout-008.md) | 引脚映射 | stc8 | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | STC8 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（STC8G1K08A · R04-008） |
| [r04-stc8-pinout-009.md](./r04-stc8-pinout-009.md) | 引脚映射 | stc8 | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | STC8 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（STC8H4K64TL · R04-009） |
| [r04-stc8-pinout-010.md](./r04-stc8-pinout-010.md) | 引脚映射 | stc8 | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | STC8 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（STC8C2K64S4 · R04-010） |
| [r04-stc8-pinout-011.md](./r04-stc8-pinout-011.md) | 引脚映射 | stc8 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | STC8 引脚映射速查表：ADC 校准与线性化（引脚与电气）（STC8H8K64U · R04-011） |
| [r04-stc8-pinout-012.md](./r04-stc8-pinout-012.md) | 引脚映射 | stc8 | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | STC8 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（STC8A8K64D4 · R04-012） |
| [r04-stc8-pinout-013.md](./r04-stc8-pinout-013.md) | 引脚映射 | stc8 | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | STC8 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（STC8G1K08A · R04-013） |
| [r04-stc8-pinout-014.md](./r04-stc8-pinout-014.md) | 引脚映射 | stc8 | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | STC8 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（STC8H4K64TL · R04-014） |
| [r04-stc8-pinout-015.md](./r04-stc8-pinout-015.md) | 引脚映射 | stc8 | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | STC8 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（STC8C2K64S4 · R04-015） |
| [r04-stc8-periph-001.md](./r04-stc8-periph-001.md) | 外设/寄存器 | stc8 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | STC8 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STC8H8K64U · R04-001） |
| [r04-stc8-periph-002.md](./r04-stc8-periph-002.md) | 外设/寄存器 | stc8 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | STC8 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（STC8A8K64D4 · R04-002） |
| [r04-stc8-periph-003.md](./r04-stc8-periph-003.md) | 外设/寄存器 | stc8 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | STC8 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STC8G1K08A · R04-003） |
| [r04-stc8-periph-004.md](./r04-stc8-periph-004.md) | 外设/寄存器 | stc8 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | STC8 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（STC8H4K64TL · R04-004） |
| [r04-stc8-periph-005.md](./r04-stc8-periph-005.md) | 外设/寄存器 | stc8 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | STC8 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STC8C2K64S4 · R04-005） |
| [r04-stc8-periph-006.md](./r04-stc8-periph-006.md) | 外设/寄存器 | stc8 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | STC8 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（STC8H8K64U · R04-006） |
| [r04-stc8-periph-007.md](./r04-stc8-periph-007.md) | 外设/寄存器 | stc8 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | STC8 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（STC8A8K64D4 · R04-007） |
| [r04-stc8-periph-008.md](./r04-stc8-periph-008.md) | 外设/寄存器 | stc8 | 电源/低功耗：复位与上电时序（寄存器与配置） | STC8 外设/寄存器速查表：复位与上电时序（寄存器与配置）（STC8G1K08A · R04-008） |
| [r04-stc8-periph-009.md](./r04-stc8-periph-009.md) | 外设/寄存器 | stc8 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | STC8 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（STC8H4K64TL · R04-009） |
| [r04-stc8-periph-010.md](./r04-stc8-periph-010.md) | 外设/寄存器 | stc8 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | STC8 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（STC8C2K64S4 · R04-010） |
| [r04-stc8-periph-011.md](./r04-stc8-periph-011.md) | 外设/寄存器 | stc8 | 电源/低功耗：核心电压与电源域（寄存器与配置） | STC8 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（STC8H8K64U · R04-011） |
| [r04-stc8-periph-012.md](./r04-stc8-periph-012.md) | 外设/寄存器 | stc8 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | STC8 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（STC8A8K64D4 · R04-012） |
| [r04-stc8-periph-013.md](./r04-stc8-periph-013.md) | 外设/寄存器 | stc8 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | STC8 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（STC8G1K08A · R04-013） |
| [r04-stc8-periph-014.md](./r04-stc8-periph-014.md) | 外设/寄存器 | stc8 | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | STC8 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（STC8H4K64TL · R04-014） |
| [r04-stc8-periph-015.md](./r04-stc8-periph-015.md) | 外设/寄存器 | stc8 | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | STC8 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（STC8C2K64S4 · R04-015） |
| [r04-stc8-wiring-001.md](./r04-stc8-wiring-001.md) | 模块接线 | stc8 | ADC/模拟采样：ADC 采样时间与输入阻抗（接线与保护） | STC8 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（STC8H8K64U · R04-001） |
| [r04-stc8-wiring-002.md](./r04-stc8-wiring-002.md) | 模块接线 | stc8 | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | STC8 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（STC8A8K64D4 · R04-002） |
| [r04-stc8-wiring-003.md](./r04-stc8-wiring-003.md) | 模块接线 | stc8 | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | STC8 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（STC8G1K08A · R04-003） |
| [r04-stc8-wiring-004.md](./r04-stc8-wiring-004.md) | 模块接线 | stc8 | ADC/模拟采样：ADC 校准与线性化（接线与保护） | STC8 模块接线速查表：ADC 校准与线性化（接线与保护）（STC8H4K64TL · R04-004） |
| [r04-stc8-wiring-005.md](./r04-stc8-wiring-005.md) | 模块接线 | stc8 | ADC/模拟采样：ADC 噪声滤波与平均值（接线与保护） | STC8 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（STC8C2K64S4 · R04-005） |
| [r04-stc8-wiring-006.md](./r04-stc8-wiring-006.md) | 模块接线 | stc8 | ADC/模拟采样：ADC 过压保护与误差预算（接线与保护） | STC8 模块接线速查表：ADC 过压保护与误差预算（接线与保护）（STC8H8K64U · R04-006） |
| [r04-stc8-toolchain-001.md](./r04-stc8-toolchain-001.md) | 工具链命令 | stc8 | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | STC8 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（STC8H8K64U · R04-001） |
| [r04-stc8-toolchain-002.md](./r04-stc8-toolchain-002.md) | 工具链命令 | stc8 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | STC8 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（STC8A8K64D4 · R04-002） |
| [r04-stc8-toolchain-003.md](./r04-stc8-toolchain-003.md) | 工具链命令 | stc8 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | STC8 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（STC8G1K08A · R04-003） |
| [r04-stc8-toolchain-004.md](./r04-stc8-toolchain-004.md) | 工具链命令 | stc8 | 电源/低功耗：主电源输入与稳压（命令与验证） | STC8 工具链命令速查表：主电源输入与稳压（命令与验证）（STC8H4K64TL · R04-004） |
| [r04-stc8-toolchain-005.md](./r04-stc8-toolchain-005.md) | 工具链命令 | stc8 | 电源/低功耗：电源去耦与地回流（命令与验证） | STC8 工具链命令速查表：电源去耦与地回流（命令与验证）（STC8C2K64S4 · R04-005） |
| [r04-stc8-toolchain-006.md](./r04-stc8-toolchain-006.md) | 工具链命令 | stc8 | 电源/低功耗：复位与上电时序（命令与验证） | STC8 工具链命令速查表：复位与上电时序（命令与验证）（STC8H8K64U · R04-006） |
| [r04-stc8-toolchain-007.md](./r04-stc8-toolchain-007.md) | 工具链命令 | stc8 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | STC8 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（STC8A8K64D4 · R04-007） |
| [r04-stc8-toolchain-008.md](./r04-stc8-toolchain-008.md) | 工具链命令 | stc8 | 电源/低功耗：低功耗模式与唤醒（命令与验证） | STC8 工具链命令速查表：低功耗模式与唤醒（命令与验证）（STC8G1K08A · R04-008） |
| [r04-stc8-toolchain-009.md](./r04-stc8-toolchain-009.md) | 工具链命令 | stc8 | 电源/低功耗：核心电压与电源域（命令与验证） | STC8 工具链命令速查表：核心电压与电源域（命令与验证）（STC8H4K64TL · R04-009） |
| [r04-stc8-toolchain-010.md](./r04-stc8-toolchain-010.md) | 工具链命令 | stc8 | 电源/低功耗：电流采样与功耗测量（命令与验证） | STC8 工具链命令速查表：电流采样与功耗测量（命令与验证）（STC8C2K64S4 · R04-010） |
| [r04-stc8-error-001.md](./r04-stc8-error-001.md) | 错误码 | stc8 | 电池/充电管理：低功耗续航与休眠（定位与恢复） | STC8 错误码速查表：低功耗续航与休眠（定位与恢复）（STC8H8K64U · R04-001） |
| [r04-stc8-error-002.md](./r04-stc8-error-002.md) | 错误码 | stc8 | ADC/模拟采样：ADC 通道分配与输入引脚（定位与恢复） | STC8 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STC8A8K64D4 · R04-002） |
| [r04-stc8-error-003.md](./r04-stc8-error-003.md) | 错误码 | stc8 | ADC/模拟采样：ADC 参考电压与去耦（定位与恢复） | STC8 错误码速查表：ADC 参考电压与去耦（定位与恢复）（STC8G1K08A · R04-003） |
| [r04-stc8-error-004.md](./r04-stc8-error-004.md) | 错误码 | stc8 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | STC8 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STC8H4K64TL · R04-004） |
| [r04-stc8-error-005.md](./r04-stc8-error-005.md) | 错误码 | stc8 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | STC8 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（STC8C2K64S4 · R04-005） |
| [r04-stc8-error-006.md](./r04-stc8-error-006.md) | 错误码 | stc8 | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | STC8 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（STC8H8K64U · R04-006） |
| [r04-stc8-error-007.md](./r04-stc8-error-007.md) | 错误码 | stc8 | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | STC8 错误码速查表：ADC 校准与线性化（定位与恢复）（STC8A8K64D4 · R04-007） |
| [r04-stc8-api-001.md](./r04-stc8-api-001.md) | API 对照 | stc8 | 电源/低功耗：复位与上电时序（API 与寄存器） | STC8 API 对照速查表：复位与上电时序（API 与寄存器）（STC8H8K64U · R04-001） |
| [r04-stc8-api-002.md](./r04-stc8-api-002.md) | API 对照 | stc8 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | STC8 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STC8A8K64D4 · R04-002） |
| [r04-stc8-api-003.md](./r04-stc8-api-003.md) | API 对照 | stc8 | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | STC8 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STC8G1K08A · R04-003） |
| [r04-stc8-api-004.md](./r04-stc8-api-004.md) | API 对照 | stc8 | 电源/低功耗：核心电压与电源域（API 与寄存器） | STC8 API 对照速查表：核心电压与电源域（API 与寄存器）（STC8H4K64TL · R04-004） |
| [r04-stc8-api-005.md](./r04-stc8-api-005.md) | API 对照 | stc8 | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | STC8 API 对照速查表：电流采样与功耗测量（API 与寄存器）（STC8C2K64S4 · R04-005） |
| [r04-stc8-api-006.md](./r04-stc8-api-006.md) | API 对照 | stc8 | 电源/低功耗：保险丝与反接保护（API 与寄存器） | STC8 API 对照速查表：保险丝与反接保护（API 与寄存器）（STC8H8K64U · R04-006） |
| [r04-stc8-api-007.md](./r04-stc8-api-007.md) | API 对照 | stc8 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | STC8 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STC8A8K64D4 · R04-007） |
| [r04-stc8-porting-001.md](./r04-stc8-porting-001.md) | 移植/验证 | stc8 | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——PWM 舵机 50Hz 控制（迁移与回归）（经典 8051 → STC8 · R04-001） |
| [r04-stc8-porting-002.md](./r04-stc8-porting-002.md) | 移植/验证 | stc8 | PWM/定时输出：PWM 调光与限流（迁移与回归） | STC8 移植/验证速查表：从 STC15 迁到 STC8——PWM 调光与限流（迁移与回归）（STC15 → STC8 · R04-002） |
| [r04-stc8-porting-003.md](./r04-stc8-porting-003.md) | 移植/验证 | stc8 | PWM/定时输出：PWM 输入捕获与编码器（迁移与回归） | STC8 移植/验证速查表：从 STC15 迁到 STC8——PWM 输入捕获与编码器（迁移与回归）（STC15 → STC8 · R04-003） |
| [r04-stc8-porting-004.md](./r04-stc8-porting-004.md) | 移植/验证 | stc8 | PWM/定时输出：PWM 刹车与急停保护（迁移与回归） | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——PWM 刹车与急停保护（迁移与回归）（经典 8051 → STC8 · R04-004） |
| [r04-stc8-porting-005.md](./r04-stc8-porting-005.md) | 移植/验证 | stc8 | PWM/定时输出：PWM 高频驱动与走线（迁移与回归） | STC8 移植/验证速查表：从 STC15 迁到 STC8——PWM 高频驱动与走线（迁移与回归）（STC15 → STC8 · R04-005） |
| [r04-stc89-pinout-001.md](./r04-stc89-pinout-001.md) | 引脚映射 | stc89 | 电源/低功耗：保险丝与反接保护（引脚与电气） | STC89 引脚映射速查表：保险丝与反接保护（引脚与电气）（STC89C52RC · R04-001） |
| [r04-stc89-pinout-002.md](./r04-stc89-pinout-002.md) | 引脚映射 | stc89 | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | STC89 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STC89C51RC · R04-002） |
| [r04-stc89-pinout-003.md](./r04-stc89-pinout-003.md) | 引脚映射 | stc89 | 电机/执行器：外置 H 桥 PWM 与死区保护（引脚与电气） | STC89 引脚映射速查表：外置 H 桥 PWM 与死区保护（引脚与电气）（STC89C58RD+ · R04-003） |
| [r04-stc89-pinout-004.md](./r04-stc89-pinout-004.md) | 引脚映射 | stc89 | 电机/执行器：步进电机脉冲与方向（引脚与电气） | STC89 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STC89LE52RC（3.3V） · R04-004） |
| [r04-stc89-pinout-005.md](./r04-stc89-pinout-005.md) | 引脚映射 | stc89 | 电机/执行器：编码器 A/B 相输入（引脚与电气） | STC89 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（STC89C52 最小系统板 · R04-005） |
| [r04-stc89-pinout-006.md](./r04-stc89-pinout-006.md) | 引脚映射 | stc89 | 电机/执行器：电机电流采样（引脚与电气） | STC89 引脚映射速查表：电机电流采样（引脚与电气）（STC89C52RC · R04-006） |
| [r04-stc89-pinout-007.md](./r04-stc89-pinout-007.md) | 引脚映射 | stc89 | 电机/执行器：限位开关与急停输入（引脚与电气） | STC89 引脚映射速查表：限位开关与急停输入（引脚与电气）（STC89C51RC · R04-007） |
| [r04-stc89-pinout-008.md](./r04-stc89-pinout-008.md) | 引脚映射 | stc89 | 电机/执行器：舵机供电与 PWM（引脚与电气） | STC89 引脚映射速查表：舵机供电与 PWM（引脚与电气）（STC89C58RD+ · R04-008） |
| [r04-stc89-pinout-009.md](./r04-stc89-pinout-009.md) | 引脚映射 | stc89 | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | STC89 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STC89LE52RC（3.3V） · R04-009） |
| [r04-stc89-pinout-010.md](./r04-stc89-pinout-010.md) | 引脚映射 | stc89 | 电池/充电管理：电池电压采样与分压（引脚与电气） | STC89 引脚映射速查表：电池电压采样与分压（引脚与电气）（STC89C52 最小系统板 · R04-010） |
| [r04-stc89-pinout-011.md](./r04-stc89-pinout-011.md) | 引脚映射 | stc89 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | STC89 引脚映射速查表：充电芯片使能与状态（引脚与电气）（STC89C52RC · R04-011） |
| [r04-stc89-pinout-012.md](./r04-stc89-pinout-012.md) | 引脚映射 | stc89 | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | STC89 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（STC89C51RC · R04-012） |
| [r04-stc89-periph-001.md](./r04-stc89-periph-001.md) | 外设/寄存器 | stc89 | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | STC89 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（STC89C52RC · R04-001） |
| [r04-stc89-periph-002.md](./r04-stc89-periph-002.md) | 外设/寄存器 | stc89 | 电机/执行器：电机电流采样（寄存器与配置） | STC89 外设/寄存器速查表：电机电流采样（寄存器与配置）（STC89C51RC · R04-002） |
| [r04-stc89-periph-003.md](./r04-stc89-periph-003.md) | 外设/寄存器 | stc89 | 电机/执行器：限位开关与急停输入（寄存器与配置） | STC89 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（STC89C58RD+ · R04-003） |
| [r04-stc89-periph-004.md](./r04-stc89-periph-004.md) | 外设/寄存器 | stc89 | 电机/执行器：舵机供电与 PWM（寄存器与配置） | STC89 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（STC89LE52RC（3.3V） · R04-004） |
| [r04-stc89-periph-005.md](./r04-stc89-periph-005.md) | 外设/寄存器 | stc89 | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | STC89 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（STC89C52 最小系统板 · R04-005） |
| [r04-stc89-periph-006.md](./r04-stc89-periph-006.md) | 外设/寄存器 | stc89 | 电池/充电管理：电池电压采样与分压（寄存器与配置） | STC89 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（STC89C52RC · R04-006） |
| [r04-stc89-periph-007.md](./r04-stc89-periph-007.md) | 外设/寄存器 | stc89 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | STC89 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（STC89C51RC · R04-007） |
| [r04-stc89-periph-008.md](./r04-stc89-periph-008.md) | 外设/寄存器 | stc89 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | STC89 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（STC89C58RD+ · R04-008） |
| [r04-stc89-periph-009.md](./r04-stc89-periph-009.md) | 外设/寄存器 | stc89 | 电池/充电管理：NTC 温度采样（寄存器与配置） | STC89 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（STC89LE52RC（3.3V） · R04-009） |
| [r04-stc89-periph-010.md](./r04-stc89-periph-010.md) | 外设/寄存器 | stc89 | 电池/充电管理：欠压与过流保护（寄存器与配置） | STC89 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（STC89C52 最小系统板 · R04-010） |
| [r04-stc89-periph-011.md](./r04-stc89-periph-011.md) | 外设/寄存器 | stc89 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | STC89 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（STC89C52RC · R04-011） |
| [r04-stc89-periph-012.md](./r04-stc89-periph-012.md) | 外设/寄存器 | stc89 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | STC89 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（STC89C51RC · R04-012） |
| [r04-stc89-wiring-001.md](./r04-stc89-wiring-001.md) | 模块接线 | stc89 | PWM/定时输出：软件 PWM 定时器与输出引脚（接线与保护） | STC89 模块接线速查表：软件 PWM 定时器与输出引脚（接线与保护）（STC89C52RC · R04-001） |
| [r04-stc89-wiring-002.md](./r04-stc89-wiring-002.md) | 模块接线 | stc89 | PWM/定时输出：PWM 频率与占空比计算（接线与保护） | STC89 模块接线速查表：PWM 频率与占空比计算（接线与保护）（STC89C51RC · R04-002） |
| [r04-stc89-wiring-003.md](./r04-stc89-wiring-003.md) | 模块接线 | stc89 | PWM/定时输出：软件 PWM 死区与外置驱动保护（接线与保护） | STC89 模块接线速查表：软件 PWM 死区与外置驱动保护（接线与保护）（STC89C58RD+ · R04-003） |
| [r04-stc89-wiring-004.md](./r04-stc89-wiring-004.md) | 模块接线 | stc89 | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | STC89 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（STC89LE52RC（3.3V） · R04-004） |
| [r04-stc89-wiring-005.md](./r04-stc89-wiring-005.md) | 模块接线 | stc89 | PWM/定时输出：PWM 调光与限流（接线与保护） | STC89 模块接线速查表：PWM 调光与限流（接线与保护）（STC89C52 最小系统板 · R04-005） |
| [r04-stc89-toolchain-001.md](./r04-stc89-toolchain-001.md) | 工具链命令 | stc89 | 电池/充电管理：电池保护板与均衡（命令与验证） | STC89 工具链命令速查表：电池保护板与均衡（命令与验证）（STC89C52RC · R04-001） |
| [r04-stc89-toolchain-002.md](./r04-stc89-toolchain-002.md) | 工具链命令 | stc89 | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | STC89 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（STC89C51RC · R04-002） |
| [r04-stc89-toolchain-003.md](./r04-stc89-toolchain-003.md) | 工具链命令 | stc89 | 电池/充电管理：低功耗续航与休眠（命令与验证） | STC89 工具链命令速查表：低功耗续航与休眠（命令与验证）（STC89C58RD+ · R04-003） |
| [r04-stc89-toolchain-004.md](./r04-stc89-toolchain-004.md) | 工具链命令 | stc89 | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（命令与验证） | STC89 工具链命令速查表：外部 ADC 扩展：通道分配与输入引脚（命令与验证）（STC89LE52RC（3.3V） · R04-004） |
| [r04-stc89-toolchain-005.md](./r04-stc89-toolchain-005.md) | 工具链命令 | stc89 | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（命令与验证） | STC89 工具链命令速查表：外部 ADC 扩展：参考电压与去耦（命令与验证）（STC89C52 最小系统板 · R04-005） |
| [r04-stc89-toolchain-006.md](./r04-stc89-toolchain-006.md) | 工具链命令 | stc89 | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | STC89 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（STC89C52RC · R04-006） |
| [r04-stc89-toolchain-007.md](./r04-stc89-toolchain-007.md) | 工具链命令 | stc89 | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（命令与验证） | STC89 工具链命令速查表：外部 ADC 扩展：分压采样与量程换算（命令与验证）（STC89C51RC · R04-007） |
| [r04-stc89-toolchain-008.md](./r04-stc89-toolchain-008.md) | 工具链命令 | stc89 | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（命令与验证） | STC89 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）（STC89C58RD+ · R04-008） |
| [r04-stc89-toolchain-009.md](./r04-stc89-toolchain-009.md) | 工具链命令 | stc89 | ADC/模拟采样：外部 ADC 扩展：校准与线性化（命令与验证） | STC89 工具链命令速查表：外部 ADC 扩展：校准与线性化（命令与验证）（STC89LE52RC（3.3V） · R04-009） |
| [r04-stc89-error-001.md](./r04-stc89-error-001.md) | 错误码 | stc89 | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | STC89 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（STC89C52RC · R04-001） |
| [r04-stc89-error-002.md](./r04-stc89-error-002.md) | 错误码 | stc89 | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（定位与恢复） | STC89 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（STC89C51RC · R04-002） |
| [r04-stc89-error-003.md](./r04-stc89-error-003.md) | 错误码 | stc89 | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | STC89 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（STC89C58RD+ · R04-003） |
| [r04-stc89-error-004.md](./r04-stc89-error-004.md) | 错误码 | stc89 | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（定位与恢复） | STC89 错误码速查表：外部 ADC 扩展：分压采样与量程换算（定位与恢复）（STC89LE52RC（3.3V） · R04-004） |
| [r04-stc89-error-005.md](./r04-stc89-error-005.md) | 错误码 | stc89 | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（定位与恢复） | STC89 错误码速查表：外部 ADC 扩展：多通道扫描与 DMA（定位与恢复）（STC89C52 最小系统板 · R04-005） |
| [r04-stc89-error-006.md](./r04-stc89-error-006.md) | 错误码 | stc89 | ADC/模拟采样：外部 ADC 扩展：校准与线性化（定位与恢复） | STC89 错误码速查表：外部 ADC 扩展：校准与线性化（定位与恢复）（STC89C52RC · R04-006） |
| [r04-stc89-error-007.md](./r04-stc89-error-007.md) | 错误码 | stc89 | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（定位与恢复） | STC89 错误码速查表：外部 ADC 扩展：噪声滤波与平均值（定位与恢复）（STC89C51RC · R04-007） |
| [r04-stc89-api-001.md](./r04-stc89-api-001.md) | API 对照 | stc89 | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） | STC89 API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）（STC89C52RC · R04-001） |
| [r04-stc89-api-002.md](./r04-stc89-api-002.md) | API 对照 | stc89 | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（API 与寄存器） | STC89 API 对照速查表：外部 ADC 扩展：参考电压与去耦（API 与寄存器）（STC89C51RC · R04-002） |
| [r04-stc89-api-003.md](./r04-stc89-api-003.md) | API 对照 | stc89 | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（API 与寄存器） | STC89 API 对照速查表：外部 ADC 扩展：采样时间与输入阻抗（API 与寄存器）（STC89C58RD+ · R04-003） |
| [r04-stc89-api-004.md](./r04-stc89-api-004.md) | API 对照 | stc89 | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（API 与寄存器） | STC89 API 对照速查表：外部 ADC 扩展：分压采样与量程换算（API 与寄存器）（STC89LE52RC（3.3V） · R04-004） |
| [r04-stc89-api-005.md](./r04-stc89-api-005.md) | API 对照 | stc89 | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器） | STC89 API 对照速查表：外部 ADC 扩展：多通道扫描与 DMA（API 与寄存器）（STC89C52 最小系统板 · R04-005） |
| [r04-stc89-api-006.md](./r04-stc89-api-006.md) | API 对照 | stc89 | ADC/模拟采样：外部 ADC 扩展：校准与线性化（API 与寄存器） | STC89 API 对照速查表：外部 ADC 扩展：校准与线性化（API 与寄存器）（STC89C52RC · R04-006） |
| [r04-stc89-porting-001.md](./r04-stc89-porting-001.md) | 移植/验证 | stc89 | 电源/低功耗：核心电压与电源域（迁移与回归） | STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——核心电压与电源域（迁移与回归）（ATmega328P → STC89 · R04-001） |
| [r04-stc89-porting-002.md](./r04-stc89-porting-002.md) | 移植/验证 | stc89 | 电源/低功耗：电流采样与功耗测量（迁移与回归） | STC89 移植/验证速查表：从 STC8 迁到 STC89——电流采样与功耗测量（迁移与回归）（STC8 → STC89 · R04-002） |
| [r04-stc89-porting-003.md](./r04-stc89-porting-003.md) | 移植/验证 | stc89 | 电源/低功耗：保险丝与反接保护（迁移与回归） | STC89 移植/验证速查表：从 STC8 迁到 STC89——保险丝与反接保护（迁移与回归）（STC8 → STC89 · R04-003） |
| [r04-stc89-porting-004.md](./r04-stc89-porting-004.md) | 移植/验证 | stc89 | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | STC89 移植/验证速查表：从 STC15 迁到 STC89——直流电机 PWM/DIR 驱动（迁移与回归）（STC15 → STC89 · R04-004） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 250 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 5 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 34 |
| BLE/蓝牙低功耗（`ble`） | 29 |
| 以太网/LwIP（`ethernet`） | 29 |
| Thread/Zigbee/802.15.4（`thread`） | 29 |
| LoRaWAN/Sub-GHz（`lorawan`） | 30 |
| MQTT/HTTP/应用协议（`mqtt`） | 31 |
| TLS/DTLS/安全连接（`tls`） | 35 |
| TCP/UDP/IP/网络调试（`network`） | 33 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| classic51 | 45 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 7、错误码 5、API 对照 4、移植/验证 4 |
| stc89 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 5、工具链命令 9、错误码 7、API 对照 6、移植/验证 4 |
| stc15 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 6、工具链命令 9、错误码 7、API 对照 5、移植/验证 4 |
| stc8 | 65 | 引脚映射 15、外设/寄存器 15、模块接线 6、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| mcs51-toolchain | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 3、移植/验证 3 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-classic51-pinout-001.md](./r05-classic51-pinout-001.md) | 引脚映射 | classic51 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT over TLS 与 8883 | 经典 8051 引脚映射速查表：外接 AT 网关：MQTT over TLS 与 8883（AT89S51 · R05-001） |
| [r05-classic51-pinout-002.md](./r05-classic51-pinout-002.md) | 引脚映射 | classic51 | TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号） | 经典 8051 引脚映射速查表：外接模组加密能力与主控硬件加密（按型号）（AT89C51 · R05-002） |
| [r05-classic51-pinout-003.md](./r05-classic51-pinout-003.md) | 引脚映射 | classic51 | TCP/UDP/IP/网络调试：外接 AT 网关：网络抓包 tcpdump/Wireshark | 经典 8051 引脚映射速查表：外接 AT 网关：网络抓包 tcpdump/Wireshark（AT89S52（8052 兼容） · R05-003） |
| [r05-classic51-pinout-004.md](./r05-classic51-pinout-004.md) | 引脚映射 | classic51 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | 经典 8051 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（8051 最小系统板 · R05-004） |
| [r05-classic51-pinout-005.md](./r05-classic51-pinout-005.md) | 引脚映射 | classic51 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组固件升级（按型号） | 经典 8051 引脚映射速查表：外接 BLE 模组（UART AT）：模组固件升级（按型号）（AT89S8253 · R05-005） |
| [r05-classic51-pinout-006.md](./r05-classic51-pinout-006.md) | 引脚映射 | classic51 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | 经典 8051 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（AT89S51 · R05-006） |
| [r05-classic51-pinout-007.md](./r05-classic51-pinout-007.md) | 引脚映射 | classic51 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | 经典 8051 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（AT89C51 · R05-007） |
| [r05-classic51-pinout-008.md](./r05-classic51-pinout-008.md) | 引脚映射 | classic51 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | 经典 8051 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（AT89S52（8052 兼容） · R05-008） |
| [r05-classic51-pinout-009.md](./r05-classic51-pinout-009.md) | 引脚映射 | classic51 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 抓包（Wireshark/tshark） | 经典 8051 引脚映射速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）（8051 最小系统板 · R05-009） |
| [r05-classic51-pinout-010.md](./r05-classic51-pinout-010.md) | 引脚映射 | classic51 | TLS/DTLS/安全连接：外接 AT 网关：安全启动与密钥存储 | 经典 8051 引脚映射速查表：外接 AT 网关：安全启动与密钥存储（AT89S8253 · R05-010） |
| [r05-classic51-periph-001.md](./r05-classic51-periph-001.md) | 外设/寄存器 | classic51 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | 经典 8051 外设/寄存器速查表：外接模组 CA 证书与时间校验（AT89C51 · R05-001） |
| [r05-classic51-periph-002.md](./r05-classic51-periph-002.md) | 外设/寄存器 | classic51 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | 经典 8051 外设/寄存器速查表：外接 AT 网关：DNS 解析与缓存（AT89S52（8052 兼容） · R05-002） |
| [r05-classic51-periph-003.md](./r05-classic51-periph-003.md) | 外设/寄存器 | classic51 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | 经典 8051 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（8051 最小系统板 · R05-003） |
| [r05-classic51-periph-004.md](./r05-classic51-periph-004.md) | 外设/寄存器 | classic51 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | 经典 8051 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（AT89S8253 · R05-004） |
| [r05-classic51-periph-005.md](./r05-classic51-periph-005.md) | 外设/寄存器 | classic51 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | 经典 8051 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（AT89S51 · R05-005） |
| [r05-classic51-periph-006.md](./r05-classic51-periph-006.md) | 外设/寄存器 | classic51 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | 经典 8051 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（AT89C51 · R05-006） |
| [r05-classic51-periph-007.md](./r05-classic51-periph-007.md) | 外设/寄存器 | classic51 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | 经典 8051 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（AT89S52（8052 兼容） · R05-007） |
| [r05-classic51-periph-008.md](./r05-classic51-periph-008.md) | 外设/寄存器 | classic51 | MQTT/HTTP/应用协议：外接 AT 网关：CoAP 请求/响应与 Observe | 经典 8051 外设/寄存器速查表：外接 AT 网关：CoAP 请求/响应与 Observe（8051 最小系统板 · R05-008） |
| [r05-classic51-periph-009.md](./r05-classic51-periph-009.md) | 外设/寄存器 | classic51 | TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883 | 经典 8051 外设/寄存器速查表：外接 AT 网关：MQTT over TLS 端口 8883（AT89S8253 · R05-009） |
| [r05-classic51-periph-010.md](./r05-classic51-periph-010.md) | 外设/寄存器 | classic51 | TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables | 经典 8051 外设/寄存器速查表：外接 AT 网关：防火墙 nftables/iptables（AT89S51 · R05-010） |
| [r05-classic51-wiring-001.md](./r05-classic51-wiring-001.md) | 模块接线 | classic51 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | 经典 8051 模块接线速查表：外接 AT 网关：MQTT 断线重连与退避（AT89S52（8052 兼容） · R05-001） |
| [r05-classic51-wiring-002.md](./r05-classic51-wiring-002.md) | 模块接线 | classic51 | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | 经典 8051 模块接线速查表：外接 AT 网关：DTLS 与 UDP 安全（8051 最小系统板 · R05-002） |
| [r05-classic51-wiring-003.md](./r05-classic51-wiring-003.md) | 模块接线 | classic51 | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | 经典 8051 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（AT89S8253 · R05-003） |
| [r05-classic51-wiring-004.md](./r05-classic51-wiring-004.md) | 模块接线 | classic51 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | 经典 8051 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（AT89S51 · R05-004） |
| [r05-classic51-wiring-005.md](./r05-classic51-wiring-005.md) | 模块接线 | classic51 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | 经典 8051 模块接线速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（AT89C51 · R05-005） |
| [r05-classic51-toolchain-001.md](./r05-classic51-toolchain-001.md) | 工具链命令 | classic51 | TLS/DTLS/安全连接：外接 AT 网关：安全启动与密钥存储 | 经典 8051 工具链命令速查表：外接 AT 网关：安全启动与密钥存储（8051 最小系统板 · R05-001） |
| [r05-classic51-toolchain-002.md](./r05-classic51-toolchain-002.md) | 工具链命令 | classic51 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP 服务器与客户端 | 经典 8051 工具链命令速查表：外接 AT 网关：TCP 服务器与客户端（AT89S8253 · R05-002） |
| [r05-classic51-toolchain-003.md](./r05-classic51-toolchain-003.md) | 工具链命令 | classic51 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持） | 经典 8051 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持）（AT89S51 · R05-003） |
| [r05-classic51-toolchain-004.md](./r05-classic51-toolchain-004.md) | 工具链命令 | classic51 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值 | 经典 8051 工具链命令速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值（AT89C51 · R05-004） |
| [r05-classic51-toolchain-005.md](./r05-classic51-toolchain-005.md) | 工具链命令 | classic51 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | 经典 8051 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（AT89S52（8052 兼容） · R05-005） |
| [r05-classic51-toolchain-006.md](./r05-classic51-toolchain-006.md) | 工具链命令 | classic51 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | 经典 8051 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（8051 最小系统板 · R05-006） |
| [r05-classic51-toolchain-007.md](./r05-classic51-toolchain-007.md) | 工具链命令 | classic51 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | 经典 8051 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（AT89S8253 · R05-007） |
| [r05-classic51-error-001.md](./r05-classic51-error-001.md) | 错误码 | classic51 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | 经典 8051 错误码速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（AT89S8253 · R05-001） |
| [r05-classic51-error-002.md](./r05-classic51-error-002.md) | 错误码 | classic51 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | 经典 8051 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（AT89S51 · R05-002） |
| [r05-classic51-error-003.md](./r05-classic51-error-003.md) | 错误码 | classic51 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | 经典 8051 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（AT89C51 · R05-003） |
| [r05-classic51-error-004.md](./r05-classic51-error-004.md) | 错误码 | classic51 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | 经典 8051 错误码速查表：外接 AT 网关：MQTT 客户端 ID 冲突（AT89S52（8052 兼容） · R05-004） |
| [r05-classic51-error-005.md](./r05-classic51-error-005.md) | 错误码 | classic51 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | 经典 8051 错误码速查表：AT 模组 SSL 配置（AT+CIPSSL）（8051 最小系统板 · R05-005） |
| [r05-classic51-api-001.md](./r05-classic51-api-001.md) | API 对照 | classic51 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | 经典 8051 API 对照速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（AT89S51 · R05-001） |
| [r05-classic51-api-002.md](./r05-classic51-api-002.md) | API 对照 | classic51 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | 经典 8051 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（AT89C51 · R05-002） |
| [r05-classic51-api-003.md](./r05-classic51-api-003.md) | API 对照 | classic51 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | 经典 8051 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（AT89S52（8052 兼容） · R05-003） |
| [r05-classic51-api-004.md](./r05-classic51-api-004.md) | API 对照 | classic51 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | 经典 8051 API 对照速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（8051 最小系统板 · R05-004） |
| [r05-classic51-porting-001.md](./r05-classic51-porting-001.md) | 移植/验证 | classic51 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | 经典 8051 移植/验证速查表：从 ATmega328P 迁到 经典 8051——外接 AT 网关：TCP Keepalive 与重连（ATmega328P → 经典 8051 · R05-001） |
| [r05-classic51-porting-002.md](./r05-classic51-porting-002.md) | 移植/验证 | classic51 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STC15 → 经典 8051 · R05-002） |
| [r05-classic51-porting-003.md](./r05-classic51-porting-003.md) | 移植/验证 | classic51 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（STC15 → 经典 8051 · R05-003） |
| [r05-classic51-porting-004.md](./r05-classic51-porting-004.md) | 移植/验证 | classic51 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | 经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（STC89 → 经典 8051 · R05-004） |
| [r05-mcs51-toolchain-pinout-001.md](./r05-mcs51-toolchain-pinout-001.md) | 引脚映射 | mcs51-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：ICMP ping 与连通性 | 8051 工具链与下载 引脚映射速查表：外接 AT 网关：ICMP ping 与连通性（SDCC 4.4.0 + stcgal 1.6 · R05-001） |
| [r05-mcs51-toolchain-pinout-002.md](./r05-mcs51-toolchain-pinout-002.md) | 引脚映射 | mcs51-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | 8051 工具链与下载 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（Keil C51 + STC-ISP · R05-002） |
| [r05-mcs51-toolchain-pinout-003.md](./r05-mcs51-toolchain-pinout-003.md) | 引脚映射 | mcs51-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | 8051 工具链与下载 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（STC-ISP v6.9x（UART/USB 冷启动下载） · R05-003） |
| [r05-mcs51-toolchain-pinout-004.md](./r05-mcs51-toolchain-pinout-004.md) | 引脚映射 | mcs51-toolchain | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | 8051 工具链与下载 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（uCsim s51 仿真 · R05-004） |
| [r05-mcs51-toolchain-pinout-005.md](./r05-mcs51-toolchain-pinout-005.md) | 引脚映射 | mcs51-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | 8051 工具链与下载 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（AT89 ISP 下载器 · R05-005） |
| [r05-mcs51-toolchain-pinout-006.md](./r05-mcs51-toolchain-pinout-006.md) | 引脚映射 | mcs51-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | 8051 工具链与下载 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（SDCC 4.4.0 + stcgal 1.6 · R05-006） |
| [r05-mcs51-toolchain-periph-001.md](./r05-mcs51-toolchain-periph-001.md) | 外设/寄存器 | mcs51-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | 8051 工具链与下载 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（Keil C51 + STC-ISP · R05-001） |
| [r05-mcs51-toolchain-periph-002.md](./r05-mcs51-toolchain-periph-002.md) | 外设/寄存器 | mcs51-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | 8051 工具链与下载 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（STC-ISP v6.9x（UART/USB 冷启动下载） · R05-002） |
| [r05-mcs51-toolchain-periph-003.md](./r05-mcs51-toolchain-periph-003.md) | 外设/寄存器 | mcs51-toolchain | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | 8051 工具链与下载 外设/寄存器速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（uCsim s51 仿真 · R05-003） |
| [r05-mcs51-toolchain-periph-004.md](./r05-mcs51-toolchain-periph-004.md) | 外设/寄存器 | mcs51-toolchain | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | 8051 工具链与下载 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（AT89 ISP 下载器 · R05-004） |
| [r05-mcs51-toolchain-periph-005.md](./r05-mcs51-toolchain-periph-005.md) | 外设/寄存器 | mcs51-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | 8051 工具链与下载 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（SDCC 4.4.0 + stcgal 1.6 · R05-005） |
| [r05-mcs51-toolchain-periph-006.md](./r05-mcs51-toolchain-periph-006.md) | 外设/寄存器 | mcs51-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain | 8051 工具链与下载 外设/寄存器速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain（Keil C51 + STC-ISP · R05-006） |
| [r05-mcs51-toolchain-wiring-001.md](./r05-mcs51-toolchain-wiring-001.md) | 模块接线 | mcs51-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | 8051 工具链与下载 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STC-ISP v6.9x（UART/USB 冷启动下载） · R05-001） |
| [r05-mcs51-toolchain-wiring-002.md](./r05-mcs51-toolchain-wiring-002.md) | 模块接线 | mcs51-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | 8051 工具链与下载 模块接线速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（uCsim s51 仿真 · R05-002） |
| [r05-mcs51-toolchain-wiring-003.md](./r05-mcs51-toolchain-wiring-003.md) | 模块接线 | mcs51-toolchain | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | 8051 工具链与下载 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（AT89 ISP 下载器 · R05-003） |
| [r05-mcs51-toolchain-toolchain-001.md](./r05-mcs51-toolchain-toolchain-001.md) | 工具链命令 | mcs51-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | 8051 工具链与下载 工具链命令速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（uCsim s51 仿真 · R05-001） |
| [r05-mcs51-toolchain-toolchain-002.md](./r05-mcs51-toolchain-toolchain-002.md) | 工具链命令 | mcs51-toolchain | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | 8051 工具链与下载 工具链命令速查表：外接 AT 网关：随机数熵源与 RNG（AT89 ISP 下载器 · R05-002） |
| [r05-mcs51-toolchain-toolchain-003.md](./r05-mcs51-toolchain-toolchain-003.md) | 工具链命令 | mcs51-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | 8051 工具链与下载 工具链命令速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（SDCC 4.4.0 + stcgal 1.6 · R05-003） |
| [r05-mcs51-toolchain-toolchain-004.md](./r05-mcs51-toolchain-toolchain-004.md) | 工具链命令 | mcs51-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | 8051 工具链与下载 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（Keil C51 + STC-ISP · R05-004） |
| [r05-mcs51-toolchain-toolchain-005.md](./r05-mcs51-toolchain-toolchain-005.md) | 工具链命令 | mcs51-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | 8051 工具链与下载 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（STC-ISP v6.9x（UART/USB 冷启动下载） · R05-005） |
| [r05-mcs51-toolchain-error-001.md](./r05-mcs51-toolchain-error-001.md) | 错误码 | mcs51-toolchain | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | 8051 工具链与下载 错误码速查表：外接 AT 网关 TLS 抓包与日志（AT89 ISP 下载器 · R05-001） |
| [r05-mcs51-toolchain-error-002.md](./r05-mcs51-toolchain-error-002.md) | 错误码 | mcs51-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | 8051 工具链与下载 错误码速查表：外接 AT 网关：网络命名空间/容器网络（SDCC 4.4.0 + stcgal 1.6 · R05-002） |
| [r05-mcs51-toolchain-error-003.md](./r05-mcs51-toolchain-error-003.md) | 错误码 | mcs51-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | 8051 工具链与下载 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（Keil C51 + STC-ISP · R05-003） |
| [r05-mcs51-toolchain-error-004.md](./r05-mcs51-toolchain-error-004.md) | 错误码 | mcs51-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | 8051 工具链与下载 错误码速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（STC-ISP v6.9x（UART/USB 冷启动下载） · R05-004） |
| [r05-mcs51-toolchain-api-001.md](./r05-mcs51-toolchain-api-001.md) | API 对照 | mcs51-toolchain | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | 8051 工具链与下载 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（SDCC 4.4.0 + stcgal 1.6 · R05-001） |
| [r05-mcs51-toolchain-api-002.md](./r05-mcs51-toolchain-api-002.md) | API 对照 | mcs51-toolchain | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | 8051 工具链与下载 API 对照速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（Keil C51 + STC-ISP · R05-002） |
| [r05-mcs51-toolchain-api-003.md](./r05-mcs51-toolchain-api-003.md) | API 对照 | mcs51-toolchain | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | 8051 工具链与下载 API 对照速查表：外接模组 CA 证书与时间校验（STC-ISP v6.9x（UART/USB 冷启动下载） · R05-003） |
| [r05-mcs51-toolchain-porting-001.md](./r05-mcs51-toolchain-porting-001.md) | 移植/验证 | mcs51-toolchain | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | 8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——外接 AT 网关：路由与默认网关（STC15 → 8051 工具链与下载 · R05-001） |
| [r05-mcs51-toolchain-porting-002.md](./r05-mcs51-toolchain-porting-002.md) | 移植/验证 | mcs51-toolchain | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | 8051 工具链与下载 移植/验证速查表：从 STM32F1 迁到 8051 工具链与下载——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STM32F1 → 8051 工具链与下载 · R05-002） |
| [r05-mcs51-toolchain-porting-003.md](./r05-mcs51-toolchain-porting-003.md) | 移植/验证 | mcs51-toolchain | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | 8051 工具链与下载 移植/验证速查表：从 ATmega328P 迁到 8051 工具链与下载——外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（ATmega328P → 8051 工具链与下载 · R05-003） |
| [r05-stc15-pinout-001.md](./r05-stc15-pinout-001.md) | 引脚映射 | stc15 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | STC15 引脚映射速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（STC15F2K60S2 · R05-001） |
| [r05-stc15-pinout-002.md](./r05-stc15-pinout-002.md) | 引脚映射 | stc15 | TLS/DTLS/安全连接：外接 AT 网关：X.509 证书解析与过期 | STC15 引脚映射速查表：外接 AT 网关：X.509 证书解析与过期（STC15W4K58S4 · R05-002） |
| [r05-stc15-pinout-003.md](./r05-stc15-pinout-003.md) | 引脚映射 | stc15 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | STC15 引脚映射速查表：外接 AT 网关：NAT 与端口转发（STC15W408AS · R05-003） |
| [r05-stc15-pinout-004.md](./r05-stc15-pinout-004.md) | 引脚映射 | stc15 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | STC15 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STC15F104W · R05-004） |
| [r05-stc15-pinout-005.md](./r05-stc15-pinout-005.md) | 引脚映射 | stc15 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | STC15 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（STC15W204S · R05-005） |
| [r05-stc15-pinout-006.md](./r05-stc15-pinout-006.md) | 引脚映射 | stc15 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | STC15 引脚映射速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（STC15F2K60S2 · R05-006） |
| [r05-stc15-pinout-007.md](./r05-stc15-pinout-007.md) | 引脚映射 | stc15 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | STC15 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（STC15W4K58S4 · R05-007） |
| [r05-stc15-pinout-008.md](./r05-stc15-pinout-008.md) | 引脚映射 | stc15 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | STC15 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（STC15W408AS · R05-008） |
| [r05-stc15-pinout-009.md](./r05-stc15-pinout-009.md) | 引脚映射 | stc15 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session | STC15 引脚映射速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（STC15F104W · R05-009） |
| [r05-stc15-pinout-010.md](./r05-stc15-pinout-010.md) | 引脚映射 | stc15 | TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | STC15 引脚映射速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（STC15W204S · R05-010） |
| [r05-stc15-pinout-011.md](./r05-stc15-pinout-011.md) | 引脚映射 | stc15 | TCP/UDP/IP/网络调试：外接 AT 网关：DHCP 客户端与租约 | STC15 引脚映射速查表：外接 AT 网关：DHCP 客户端与租约（STC15F2K60S2 · R05-011） |
| [r05-stc15-pinout-012.md](./r05-stc15-pinout-012.md) | 引脚映射 | stc15 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | STC15 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（STC15W4K58S4 · R05-012） |
| [r05-stc15-periph-001.md](./r05-stc15-periph-001.md) | 外设/寄存器 | stc15 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用 | STC15 外设/寄存器速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（STC15W4K58S4 · R05-001） |
| [r05-stc15-periph-002.md](./r05-stc15-periph-002.md) | 外设/寄存器 | stc15 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | STC15 外设/寄存器速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（STC15W408AS · R05-002） |
| [r05-stc15-periph-003.md](./r05-stc15-periph-003.md) | 外设/寄存器 | stc15 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | STC15 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（STC15F104W · R05-003） |
| [r05-stc15-periph-004.md](./r05-stc15-periph-004.md) | 外设/寄存器 | stc15 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STC15 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STC15W204S · R05-004） |
| [r05-stc15-periph-005.md](./r05-stc15-periph-005.md) | 外设/寄存器 | stc15 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | STC15 外设/寄存器速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（STC15F2K60S2 · R05-005） |
| [r05-stc15-periph-006.md](./r05-stc15-periph-006.md) | 外设/寄存器 | stc15 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | STC15 外设/寄存器速查表：外接模组 CA 证书与时间校验（STC15W4K58S4 · R05-006） |
| [r05-stc15-periph-007.md](./r05-stc15-periph-007.md) | 外设/寄存器 | stc15 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | STC15 外设/寄存器速查表：外接 AT 网关：DNS 解析与缓存（STC15W408AS · R05-007） |
| [r05-stc15-periph-008.md](./r05-stc15-periph-008.md) | 外设/寄存器 | stc15 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STC15 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STC15F104W · R05-008） |
| [r05-stc15-periph-009.md](./r05-stc15-periph-009.md) | 外设/寄存器 | stc15 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | STC15 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STC15W204S · R05-009） |
| [r05-stc15-periph-010.md](./r05-stc15-periph-010.md) | 外设/寄存器 | stc15 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | STC15 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STC15F2K60S2 · R05-010） |
| [r05-stc15-periph-011.md](./r05-stc15-periph-011.md) | 外设/寄存器 | stc15 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | STC15 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（STC15W4K58S4 · R05-011） |
| [r05-stc15-periph-012.md](./r05-stc15-periph-012.md) | 外设/寄存器 | stc15 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | STC15 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STC15W408AS · R05-012） |
| [r05-stc15-wiring-001.md](./r05-stc15-wiring-001.md) | 模块接线 | stc15 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STC15 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STC15W408AS · R05-001） |
| [r05-stc15-wiring-002.md](./r05-stc15-wiring-002.md) | 模块接线 | stc15 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STC15 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STC15F104W · R05-002） |
| [r05-stc15-wiring-003.md](./r05-stc15-wiring-003.md) | 模块接线 | stc15 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STC15 模块接线速查表：外接 AT 网关：MQTT 客户端 ID 冲突（STC15W204S · R05-003） |
| [r05-stc15-wiring-004.md](./r05-stc15-wiring-004.md) | 模块接线 | stc15 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STC15 模块接线速查表：AT 模组 SSL 配置（AT+CIPSSL）（STC15F2K60S2 · R05-004） |
| [r05-stc15-wiring-005.md](./r05-stc15-wiring-005.md) | 模块接线 | stc15 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STC15 模块接线速查表：外接 AT 网关：路由与默认网关（STC15W4K58S4 · R05-005） |
| [r05-stc15-wiring-006.md](./r05-stc15-wiring-006.md) | 模块接线 | stc15 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STC15 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STC15W408AS · R05-006） |
| [r05-stc15-toolchain-001.md](./r05-stc15-toolchain-001.md) | 工具链命令 | stc15 | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | STC15 工具链命令速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（STC15F104W · R05-001） |
| [r05-stc15-toolchain-002.md](./r05-stc15-toolchain-002.md) | 工具链命令 | stc15 | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | STC15 工具链命令速查表：外接 AT 网关：UDP 广播与单播（STC15W204S · R05-002） |
| [r05-stc15-toolchain-003.md](./r05-stc15-toolchain-003.md) | 工具链命令 | stc15 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | STC15 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（STC15F2K60S2 · R05-003） |
| [r05-stc15-toolchain-004.md](./r05-stc15-toolchain-004.md) | 工具链命令 | stc15 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | STC15 工具链命令速查表：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（STC15W4K58S4 · R05-004） |
| [r05-stc15-toolchain-005.md](./r05-stc15-toolchain-005.md) | 工具链命令 | stc15 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | STC15 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（STC15W408AS · R05-005） |
| [r05-stc15-toolchain-006.md](./r05-stc15-toolchain-006.md) | 工具链命令 | stc15 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STC15 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STC15F104W · R05-006） |
| [r05-stc15-toolchain-007.md](./r05-stc15-toolchain-007.md) | 工具链命令 | stc15 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STC15 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STC15W204S · R05-007） |
| [r05-stc15-toolchain-008.md](./r05-stc15-toolchain-008.md) | 工具链命令 | stc15 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STC15 工具链命令速查表：外接 AT 网关：MQTT 客户端 ID 冲突（STC15F2K60S2 · R05-008） |
| [r05-stc15-toolchain-009.md](./r05-stc15-toolchain-009.md) | 工具链命令 | stc15 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STC15 工具链命令速查表：AT 模组 SSL 配置（AT+CIPSSL）（STC15W4K58S4 · R05-009） |
| [r05-stc15-error-001.md](./r05-stc15-error-001.md) | 错误码 | stc15 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | STC15 错误码速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（STC15W204S · R05-001） |
| [r05-stc15-error-002.md](./r05-stc15-error-002.md) | 错误码 | stc15 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STC15 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STC15F2K60S2 · R05-002） |
| [r05-stc15-error-003.md](./r05-stc15-error-003.md) | 错误码 | stc15 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | STC15 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STC15W4K58S4 · R05-003） |
| [r05-stc15-error-004.md](./r05-stc15-error-004.md) | 错误码 | stc15 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | STC15 错误码速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（STC15W408AS · R05-004） |
| [r05-stc15-error-005.md](./r05-stc15-error-005.md) | 错误码 | stc15 | TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存 | STC15 错误码速查表：外接模组 TLS 会话槽位与内存（STC15F104W · R05-005） |
| [r05-stc15-error-006.md](./r05-stc15-error-006.md) | 错误码 | stc15 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | STC15 错误码速查表：外接 AT 网关：TCP Keepalive 与重连（STC15W204S · R05-006） |
| [r05-stc15-error-007.md](./r05-stc15-error-007.md) | 错误码 | stc15 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | STC15 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STC15F2K60S2 · R05-007） |
| [r05-stc15-api-001.md](./r05-stc15-api-001.md) | API 对照 | stc15 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦 | STC15 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组共存与供电去耦（STC15F2K60S2 · R05-001） |
| [r05-stc15-api-002.md](./r05-stc15-api-002.md) | API 对照 | stc15 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | STC15 API 对照速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（STC15W4K58S4 · R05-002） |
| [r05-stc15-api-003.md](./r05-stc15-api-003.md) | API 对照 | stc15 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | STC15 API 对照速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（STC15W408AS · R05-003） |
| [r05-stc15-api-004.md](./r05-stc15-api-004.md) | API 对照 | stc15 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | STC15 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（STC15F104W · R05-004） |
| [r05-stc15-api-005.md](./r05-stc15-api-005.md) | API 对照 | stc15 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | STC15 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STC15W204S · R05-005） |
| [r05-stc15-porting-001.md](./r05-stc15-porting-001.md) | 移植/验证 | stc15 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | STC15 移植/验证速查表：从 STM32F1 迁到 STC15——外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32F1 → STC15 · R05-001） |
| [r05-stc15-porting-002.md](./r05-stc15-porting-002.md) | 移植/验证 | stc15 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | STC15 移植/验证速查表：从 经典 8051 迁到 STC15——外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（经典 8051 → STC15 · R05-002） |
| [r05-stc15-porting-003.md](./r05-stc15-porting-003.md) | 移植/验证 | stc15 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（ATmega328P → STC15 · R05-003） |
| [r05-stc15-porting-004.md](./r05-stc15-porting-004.md) | 移植/验证 | stc15 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | STC15 移植/验证速查表：从 STC8 迁到 STC15——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STC8 → STC15 · R05-004） |
| [r05-stc8-pinout-001.md](./r05-stc8-pinout-001.md) | 引脚映射 | stc8 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STC8 引脚映射速查表：外接 AT 网关：MQTT 客户端 ID 冲突（STC8H8K64U · R05-001） |
| [r05-stc8-pinout-002.md](./r05-stc8-pinout-002.md) | 引脚映射 | stc8 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STC8 引脚映射速查表：AT 模组 SSL 配置（AT+CIPSSL）（STC8A8K64D4 · R05-002） |
| [r05-stc8-pinout-003.md](./r05-stc8-pinout-003.md) | 引脚映射 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STC8 引脚映射速查表：外接 AT 网关：路由与默认网关（STC8G1K08A · R05-003） |
| [r05-stc8-pinout-004.md](./r05-stc8-pinout-004.md) | 引脚映射 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STC8 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STC8H4K64TL · R05-004） |
| [r05-stc8-pinout-005.md](./r05-stc8-pinout-005.md) | 引脚映射 | stc8 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | STC8 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（STC8C2K64S4 · R05-005） |
| [r05-stc8-pinout-006.md](./r05-stc8-pinout-006.md) | 引脚映射 | stc8 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | STC8 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（STC8H8K64U · R05-006） |
| [r05-stc8-pinout-007.md](./r05-stc8-pinout-007.md) | 引脚映射 | stc8 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | STC8 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（STC8A8K64D4 · R05-007） |
| [r05-stc8-pinout-008.md](./r05-stc8-pinout-008.md) | 引脚映射 | stc8 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | STC8 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（STC8G1K08A · R05-008） |
| [r05-stc8-pinout-009.md](./r05-stc8-pinout-009.md) | 引脚映射 | stc8 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | STC8 引脚映射速查表：外接 AT 网关：MQTT 吞吐与内存预算（STC8H4K64TL · R05-009） |
| [r05-stc8-pinout-010.md](./r05-stc8-pinout-010.md) | 引脚映射 | stc8 | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | STC8 引脚映射速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（STC8C2K64S4 · R05-010） |
| [r05-stc8-pinout-011.md](./r05-stc8-pinout-011.md) | 引脚映射 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | STC8 引脚映射速查表：外接 AT 网关：UDP 广播与单播（STC8H8K64U · R05-011） |
| [r05-stc8-pinout-012.md](./r05-stc8-pinout-012.md) | 引脚映射 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | STC8 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（STC8A8K64D4 · R05-012） |
| [r05-stc8-pinout-013.md](./r05-stc8-pinout-013.md) | 引脚映射 | stc8 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | STC8 引脚映射速查表：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（STC8G1K08A · R05-013） |
| [r05-stc8-pinout-014.md](./r05-stc8-pinout-014.md) | 引脚映射 | stc8 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | STC8 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（STC8H4K64TL · R05-014） |
| [r05-stc8-pinout-015.md](./r05-stc8-pinout-015.md) | 引脚映射 | stc8 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STC8 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STC8C2K64S4 · R05-015） |
| [r05-stc8-periph-001.md](./r05-stc8-periph-001.md) | 外设/寄存器 | stc8 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | STC8 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（STC8A8K64D4 · R05-001） |
| [r05-stc8-periph-002.md](./r05-stc8-periph-002.md) | 外设/寄存器 | stc8 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | STC8 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STC8G1K08A · R05-002） |
| [r05-stc8-periph-003.md](./r05-stc8-periph-003.md) | 外设/寄存器 | stc8 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | STC8 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STC8H4K64TL · R05-003） |
| [r05-stc8-periph-004.md](./r05-stc8-periph-004.md) | 外设/寄存器 | stc8 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ | STC8 外设/寄存器速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（STC8C2K64S4 · R05-004） |
| [r05-stc8-periph-005.md](./r05-stc8-periph-005.md) | 外设/寄存器 | stc8 | TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存 | STC8 外设/寄存器速查表：外接模组 TLS 会话槽位与内存（STC8H8K64U · R05-005） |
| [r05-stc8-periph-006.md](./r05-stc8-periph-006.md) | 外设/寄存器 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP Keepalive 与重连 | STC8 外设/寄存器速查表：外接 AT 网关：TCP Keepalive 与重连（STC8A8K64D4 · R05-006） |
| [r05-stc8-periph-007.md](./r05-stc8-periph-007.md) | 外设/寄存器 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | STC8 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STC8G1K08A · R05-007） |
| [r05-stc8-periph-008.md](./r05-stc8-periph-008.md) | 外设/寄存器 | stc8 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | STC8 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（STC8H4K64TL · R05-008） |
| [r05-stc8-periph-009.md](./r05-stc8-periph-009.md) | 外设/寄存器 | stc8 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | STC8 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（STC8C2K64S4 · R05-009） |
| [r05-stc8-periph-010.md](./r05-stc8-periph-010.md) | 外设/寄存器 | stc8 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | STC8 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（STC8H8K64U · R05-010） |
| [r05-stc8-periph-011.md](./r05-stc8-periph-011.md) | 外设/寄存器 | stc8 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | STC8 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（STC8A8K64D4 · R05-011） |
| [r05-stc8-periph-012.md](./r05-stc8-periph-012.md) | 外设/寄存器 | stc8 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus | STC8 外设/寄存器速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus（STC8G1K08A · R05-012） |
| [r05-stc8-periph-013.md](./r05-stc8-periph-013.md) | 外设/寄存器 | stc8 | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | STC8 外设/寄存器速查表：外接模组 TLS 内存与证书槽位优化（STC8H4K64TL · R05-013） |
| [r05-stc8-periph-014.md](./r05-stc8-periph-014.md) | 外设/寄存器 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：代理 HTTP_PROXY 与 TLS | STC8 外设/寄存器速查表：外接 AT 网关：代理 HTTP_PROXY 与 TLS（STC8C2K64S4 · R05-014） |
| [r05-stc8-periph-015.md](./r05-stc8-periph-015.md) | 外设/寄存器 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | STC8 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（STC8H8K64U · R05-015） |
| [r05-stc8-wiring-001.md](./r05-stc8-wiring-001.md) | 模块接线 | stc8 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | STC8 模块接线速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（STC8G1K08A · R05-001） |
| [r05-stc8-wiring-002.md](./r05-stc8-wiring-002.md) | 模块接线 | stc8 | TLS/DTLS/安全连接：外接 AT 网关：X.509 证书解析与过期 | STC8 模块接线速查表：外接 AT 网关：X.509 证书解析与过期（STC8H4K64TL · R05-002） |
| [r05-stc8-wiring-003.md](./r05-stc8-wiring-003.md) | 模块接线 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | STC8 模块接线速查表：外接 AT 网关：NAT 与端口转发（STC8C2K64S4 · R05-003） |
| [r05-stc8-wiring-004.md](./r05-stc8-wiring-004.md) | 模块接线 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | STC8 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STC8H8K64U · R05-004） |
| [r05-stc8-wiring-005.md](./r05-stc8-wiring-005.md) | 模块接线 | stc8 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | STC8 模块接线速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（STC8A8K64D4 · R05-005） |
| [r05-stc8-wiring-006.md](./r05-stc8-wiring-006.md) | 模块接线 | stc8 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | STC8 模块接线速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（STC8G1K08A · R05-006） |
| [r05-stc8-toolchain-001.md](./r05-stc8-toolchain-001.md) | 工具链命令 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STC8 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（STC8H4K64TL · R05-001） |
| [r05-stc8-toolchain-002.md](./r05-stc8-toolchain-002.md) | 工具链命令 | stc8 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | STC8 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（STC8C2K64S4 · R05-002） |
| [r05-stc8-toolchain-003.md](./r05-stc8-toolchain-003.md) | 工具链命令 | stc8 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | STC8 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（STC8H8K64U · R05-003） |
| [r05-stc8-toolchain-004.md](./r05-stc8-toolchain-004.md) | 工具链命令 | stc8 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | STC8 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STC8A8K64D4 · R05-004） |
| [r05-stc8-toolchain-005.md](./r05-stc8-toolchain-005.md) | 工具链命令 | stc8 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | STC8 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（STC8G1K08A · R05-005） |
| [r05-stc8-toolchain-006.md](./r05-stc8-toolchain-006.md) | 工具链命令 | stc8 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | STC8 工具链命令速查表：外接 AT 网关：MQTT 断线重连与退避（STC8H4K64TL · R05-006） |
| [r05-stc8-toolchain-007.md](./r05-stc8-toolchain-007.md) | 工具链命令 | stc8 | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | STC8 工具链命令速查表：外接 AT 网关：DTLS 与 UDP 安全（STC8C2K64S4 · R05-007） |
| [r05-stc8-toolchain-008.md](./r05-stc8-toolchain-008.md) | 工具链命令 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | STC8 工具链命令速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（STC8H8K64U · R05-008） |
| [r05-stc8-toolchain-009.md](./r05-stc8-toolchain-009.md) | 工具链命令 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STC8 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（STC8A8K64D4 · R05-009） |
| [r05-stc8-toolchain-010.md](./r05-stc8-toolchain-010.md) | 工具链命令 | stc8 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | STC8 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（STC8G1K08A · R05-010） |
| [r05-stc8-error-001.md](./r05-stc8-error-001.md) | 错误码 | stc8 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | STC8 错误码速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（STC8C2K64S4 · R05-001） |
| [r05-stc8-error-002.md](./r05-stc8-error-002.md) | 错误码 | stc8 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | STC8 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（STC8H8K64U · R05-002） |
| [r05-stc8-error-003.md](./r05-stc8-error-003.md) | 错误码 | stc8 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | STC8 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（STC8A8K64D4 · R05-003） |
| [r05-stc8-error-004.md](./r05-stc8-error-004.md) | 错误码 | stc8 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 抓包（Wireshark/tshark） | STC8 错误码速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）（STC8G1K08A · R05-004） |
| [r05-stc8-error-005.md](./r05-stc8-error-005.md) | 错误码 | stc8 | TLS/DTLS/安全连接：外接 AT 网关：安全启动与密钥存储 | STC8 错误码速查表：外接 AT 网关：安全启动与密钥存储（STC8H4K64TL · R05-005） |
| [r05-stc8-error-006.md](./r05-stc8-error-006.md) | 错误码 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：TCP 服务器与客户端 | STC8 错误码速查表：外接 AT 网关：TCP 服务器与客户端（STC8C2K64S4 · R05-006） |
| [r05-stc8-error-007.md](./r05-stc8-error-007.md) | 错误码 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持） | STC8 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组 SoftAP 与 NAT（若支持）（STC8H8K64U · R05-007） |
| [r05-stc8-api-001.md](./r05-stc8-api-001.md) | API 对照 | stc8 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | STC8 API 对照速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（STC8H8K64U · R05-001） |
| [r05-stc8-api-002.md](./r05-stc8-api-002.md) | API 对照 | stc8 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | STC8 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（STC8A8K64D4 · R05-002） |
| [r05-stc8-api-003.md](./r05-stc8-api-003.md) | API 对照 | stc8 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | STC8 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（STC8G1K08A · R05-003） |
| [r05-stc8-api-004.md](./r05-stc8-api-004.md) | API 对照 | stc8 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2 | STC8 API 对照速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（STC8H4K64TL · R05-004） |
| [r05-stc8-api-005.md](./r05-stc8-api-005.md) | API 对照 | stc8 | TLS/DTLS/安全连接：外接模组 CA 证书与时间校验 | STC8 API 对照速查表：外接模组 CA 证书与时间校验（STC8C2K64S4 · R05-005） |
| [r05-stc8-api-006.md](./r05-stc8-api-006.md) | API 对照 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存 | STC8 API 对照速查表：外接 AT 网关：DNS 解析与缓存（STC8H8K64U · R05-006） |
| [r05-stc8-api-007.md](./r05-stc8-api-007.md) | API 对照 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | STC8 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STC8A8K64D4 · R05-007） |
| [r05-stc8-porting-001.md](./r05-stc8-porting-001.md) | 移植/验证 | stc8 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（经典 8051 → STC8 · R05-001） |
| [r05-stc8-porting-002.md](./r05-stc8-porting-002.md) | 移植/验证 | stc8 | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——AT 模组 MQTT 指令（经典 8051 → STC8 · R05-002） |
| [r05-stc8-porting-003.md](./r05-stc8-porting-003.md) | 移植/验证 | stc8 | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | STC8 移植/验证速查表：从 STC89 迁到 STC8——外接 AT 网关 TLS 抓包与日志（STC89 → STC8 · R05-003） |
| [r05-stc8-porting-004.md](./r05-stc8-porting-004.md) | 移植/验证 | stc8 | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | STC8 移植/验证速查表：从 STC15 迁到 STC8——外接 AT 网关：网络命名空间/容器网络（STC15 → STC8 · R05-004） |
| [r05-stc8-porting-005.md](./r05-stc8-porting-005.md) | 移植/验证 | stc8 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（经典 8051 → STC8 · R05-005） |
| [r05-stc89-pinout-001.md](./r05-stc89-pinout-001.md) | 引脚映射 | stc89 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 配对与绑定 | STC89 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 配对与绑定（STC89C52RC · R05-001） |
| [r05-stc89-pinout-002.md](./r05-stc89-pinout-002.md) | 引脚映射 | stc89 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | STC89 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（STC89C51RC · R05-002） |
| [r05-stc89-pinout-003.md](./r05-stc89-pinout-003.md) | 引脚映射 | stc89 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | STC89 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（STC89C58RD+ · R05-003） |
| [r05-stc89-pinout-004.md](./r05-stc89-pinout-004.md) | 引脚映射 | stc89 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | STC89 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（STC89LE52RC（3.3V） · R05-004） |
| [r05-stc89-pinout-005.md](./r05-stc89-pinout-005.md) | 引脚映射 | stc89 | MQTT/HTTP/应用协议：外接 AT 网关：HTTP/HTTPS 请求与 JSON | STC89 引脚映射速查表：外接 AT 网关：HTTP/HTTPS 请求与 JSON（STC89C52 最小系统板 · R05-005） |
| [r05-stc89-pinout-006.md](./r05-stc89-pinout-006.md) | 引脚映射 | stc89 | TLS/DTLS/安全连接：外接 AT 网关：X.509 证书解析与过期 | STC89 引脚映射速查表：外接 AT 网关：X.509 证书解析与过期（STC89C52RC · R05-006） |
| [r05-stc89-pinout-007.md](./r05-stc89-pinout-007.md) | 引脚映射 | stc89 | TCP/UDP/IP/网络调试：外接 AT 网关：NAT 与端口转发 | STC89 引脚映射速查表：外接 AT 网关：NAT 与端口转发（STC89C51RC · R05-007） |
| [r05-stc89-pinout-008.md](./r05-stc89-pinout-008.md) | 引脚映射 | stc89 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | STC89 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STC89C58RD+ · R05-008） |
| [r05-stc89-pinout-009.md](./r05-stc89-pinout-009.md) | 引脚映射 | stc89 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | STC89 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（STC89LE52RC（3.3V） · R05-009） |
| [r05-stc89-pinout-010.md](./r05-stc89-pinout-010.md) | 引脚映射 | stc89 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | STC89 引脚映射速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（STC89C52 最小系统板 · R05-010） |
| [r05-stc89-pinout-011.md](./r05-stc89-pinout-011.md) | 引脚映射 | stc89 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | STC89 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（STC89C52RC · R05-011） |
| [r05-stc89-pinout-012.md](./r05-stc89-pinout-012.md) | 引脚映射 | stc89 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | STC89 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（STC89C51RC · R05-012） |
| [r05-stc89-periph-001.md](./r05-stc89-periph-001.md) | 外设/寄存器 | stc89 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | STC89 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（STC89C51RC · R05-001） |
| [r05-stc89-periph-002.md](./r05-stc89-periph-002.md) | 外设/寄存器 | stc89 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | STC89 外设/寄存器速查表：外接 AT 网关：MQTT 吞吐与内存预算（STC89C58RD+ · R05-002） |
| [r05-stc89-periph-003.md](./r05-stc89-periph-003.md) | 外设/寄存器 | stc89 | TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链 | STC89 外设/寄存器速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（STC89LE52RC（3.3V） · R05-003） |
| [r05-stc89-periph-004.md](./r05-stc89-periph-004.md) | 外设/寄存器 | stc89 | TCP/UDP/IP/网络调试：外接 AT 网关：UDP 广播与单播 | STC89 外设/寄存器速查表：外接 AT 网关：UDP 广播与单播（STC89C52 最小系统板 · R05-004） |
| [r05-stc89-periph-005.md](./r05-stc89-periph-005.md) | 外设/寄存器 | stc89 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽 | STC89 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 信道与 20/40 MHz 带宽（STC89C52RC · R05-005） |
| [r05-stc89-periph-006.md](./r05-stc89-periph-006.md) | 外设/寄存器 | stc89 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知 | STC89 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Notify/Indicate 通知（STC89C51RC · R05-006） |
| [r05-stc89-periph-007.md](./r05-stc89-periph-007.md) | 外设/寄存器 | stc89 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | STC89 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（STC89C58RD+ · R05-007） |
| [r05-stc89-periph-008.md](./r05-stc89-periph-008.md) | 外设/寄存器 | stc89 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STC89 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STC89LE52RC（3.3V） · R05-008） |
| [r05-stc89-periph-009.md](./r05-stc89-periph-009.md) | 外设/寄存器 | stc89 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STC89 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STC89C52 最小系统板 · R05-009） |
| [r05-stc89-periph-010.md](./r05-stc89-periph-010.md) | 外设/寄存器 | stc89 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STC89 外设/寄存器速查表：外接 AT 网关：MQTT 客户端 ID 冲突（STC89C52RC · R05-010） |
| [r05-stc89-periph-011.md](./r05-stc89-periph-011.md) | 外设/寄存器 | stc89 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STC89 外设/寄存器速查表：AT 模组 SSL 配置（AT+CIPSSL）（STC89C51RC · R05-011） |
| [r05-stc89-periph-012.md](./r05-stc89-periph-012.md) | 外设/寄存器 | stc89 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STC89 外设/寄存器速查表：外接 AT 网关：路由与默认网关（STC89C58RD+ · R05-012） |
| [r05-stc89-wiring-001.md](./r05-stc89-wiring-001.md) | 模块接线 | stc89 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | STC89 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（STC89C58RD+ · R05-001） |
| [r05-stc89-wiring-002.md](./r05-stc89-wiring-002.md) | 模块接线 | stc89 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | STC89 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（STC89LE52RC（3.3V） · R05-002） |
| [r05-stc89-wiring-003.md](./r05-stc89-wiring-003.md) | 模块接线 | stc89 | MQTT/HTTP/应用协议：外接 AT 网关：WebSocket 与即时消息 | STC89 模块接线速查表：外接 AT 网关：WebSocket 与即时消息（STC89C52 最小系统板 · R05-003） |
| [r05-stc89-wiring-004.md](./r05-stc89-wiring-004.md) | 模块接线 | stc89 | TLS/DTLS/安全连接：外接 AT 网关：HTTPS OTA 签名与防回滚 | STC89 模块接线速查表：外接 AT 网关：HTTPS OTA 签名与防回滚（STC89C52RC · R05-004） |
| [r05-stc89-wiring-005.md](./r05-stc89-wiring-005.md) | 模块接线 | stc89 | TCP/UDP/IP/网络调试：外接 AT 网关：iperf3 吞吐与丢包 | STC89 模块接线速查表：外接 AT 网关：iperf3 吞吐与丢包（STC89C51RC · R05-005） |
| [r05-stc89-toolchain-001.md](./r05-stc89-toolchain-001.md) | 工具链命令 | stc89 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | STC89 工具链命令速查表：外接 AT 网关：随机数熵源与 RNG（STC89LE52RC（3.3V） · R05-001） |
| [r05-stc89-toolchain-002.md](./r05-stc89-toolchain-002.md) | 工具链命令 | stc89 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | STC89 工具链命令速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（STC89C52 最小系统板 · R05-002） |
| [r05-stc89-toolchain-003.md](./r05-stc89-toolchain-003.md) | 工具链命令 | stc89 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STC89 工具链命令速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（STC89C52RC · R05-003） |
| [r05-stc89-toolchain-004.md](./r05-stc89-toolchain-004.md) | 工具链命令 | stc89 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | STC89 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（STC89C51RC · R05-004） |
| [r05-stc89-toolchain-005.md](./r05-stc89-toolchain-005.md) | 工具链命令 | stc89 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | STC89 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（STC89C58RD+ · R05-005） |
| [r05-stc89-toolchain-006.md](./r05-stc89-toolchain-006.md) | 工具链命令 | stc89 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | STC89 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STC89LE52RC（3.3V） · R05-006） |
| [r05-stc89-toolchain-007.md](./r05-stc89-toolchain-007.md) | 工具链命令 | stc89 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | STC89 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（STC89C52 最小系统板 · R05-007） |
| [r05-stc89-toolchain-008.md](./r05-stc89-toolchain-008.md) | 工具链命令 | stc89 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 断线重连与退避 | STC89 工具链命令速查表：外接 AT 网关：MQTT 断线重连与退避（STC89C52RC · R05-008） |
| [r05-stc89-toolchain-009.md](./r05-stc89-toolchain-009.md) | 工具链命令 | stc89 | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | STC89 工具链命令速查表：外接 AT 网关：DTLS 与 UDP 安全（STC89C51RC · R05-009） |
| [r05-stc89-error-001.md](./r05-stc89-error-001.md) | 错误码 | stc89 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 主题设计与 QoS 选择 | STC89 错误码速查表：外接 AT 网关：MQTT 主题设计与 QoS 选择（STC89C52 最小系统板 · R05-001） |
| [r05-stc89-error-002.md](./r05-stc89-error-002.md) | 错误码 | stc89 | TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG | STC89 错误码速查表：外接 AT 网关：随机数熵源与 RNG（STC89C52RC · R05-002） |
| [r05-stc89-error-003.md](./r05-stc89-error-003.md) | 错误码 | stc89 | TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem | STC89 错误码速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem（STC89C51RC · R05-003） |
| [r05-stc89-error-004.md](./r05-stc89-error-004.md) | 错误码 | stc89 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | STC89 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（STC89C58RD+ · R05-004） |
| [r05-stc89-error-005.md](./r05-stc89-error-005.md) | 错误码 | stc89 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU | STC89 错误码速查表：外接 BLE 模组（UART AT）：BLE 连接参数与 MTU（STC89LE52RC（3.3V） · R05-005） |
| [r05-stc89-error-006.md](./r05-stc89-error-006.md) | 错误码 | stc89 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | STC89 错误码速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（STC89C52 最小系统板 · R05-006） |
| [r05-stc89-error-007.md](./r05-stc89-error-007.md) | 错误码 | stc89 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | STC89 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STC89C52RC · R05-007） |
| [r05-stc89-api-001.md](./r05-stc89-api-001.md) | API 对照 | stc89 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | STC89 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STC89C52RC · R05-001） |
| [r05-stc89-api-002.md](./r05-stc89-api-002.md) | API 对照 | stc89 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | STC89 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STC89C51RC · R05-002） |
| [r05-stc89-api-003.md](./r05-stc89-api-003.md) | API 对照 | stc89 | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突 | STC89 API 对照速查表：外接 AT 网关：MQTT 客户端 ID 冲突（STC89C58RD+ · R05-003） |
| [r05-stc89-api-004.md](./r05-stc89-api-004.md) | API 对照 | stc89 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | STC89 API 对照速查表：AT 模组 SSL 配置（AT+CIPSSL）（STC89LE52RC（3.3V） · R05-004） |
| [r05-stc89-api-005.md](./r05-stc89-api-005.md) | API 对照 | stc89 | TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关 | STC89 API 对照速查表：外接 AT 网关：路由与默认网关（STC89C52 最小系统板 · R05-005） |
| [r05-stc89-api-006.md](./r05-stc89-api-006.md) | API 对照 | stc89 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | STC89 API 对照速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（STC89C52RC · R05-006） |
| [r05-stc89-porting-001.md](./r05-stc89-porting-001.md) | 移植/验证 | stc89 | TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全 | STC89 移植/验证速查表：从 STC15 迁到 STC89——外接 AT 网关：DTLS 与 UDP 安全（STC15 → STC89 · R05-001） |
| [r05-stc89-porting-002.md](./r05-stc89-porting-002.md) | 移植/验证 | stc89 | TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优 | STC89 移植/验证速查表：从 STM32F1 迁到 STC89——外接 AT 网关：LwIP 内存与 pbuf 调优（STM32F1 → STC89 · R05-002） |
| [r05-stc89-porting-003.md](./r05-stc89-porting-003.md) | 移植/验证 | stc89 | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（ATmega328P → STC89 · R05-003） |
| [r05-stc89-porting-004.md](./r05-stc89-porting-004.md) | 移植/验证 | stc89 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | STC89 移植/验证速查表：从 STM32F1 迁到 STC89——外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（STM32F1 → STC89 · R05-004） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 250 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 5 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 49 |
| 中断优先级与响应（`interrupt`） | 51 |
| 时钟树与定时源（`clock`） | 52 |
| 看门狗与复位安全（`watchdog`） | 49 |
| 调度与实时性（`scheduling`） | 49 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| classic51 | 45 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 7、错误码 5、API 对照 4、移植/验证 4 |
| stc89 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 5、工具链命令 9、错误码 7、API 对照 6、移植/验证 4 |
| stc15 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 6、工具链命令 9、错误码 7、API 对照 5、移植/验证 4 |
| stc8 | 65 | 引脚映射 15、外设/寄存器 15、模块接线 6、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| mcs51-toolchain | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 3、移植/验证 3 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-classic51-pinout-001.md](./r06-classic51-pinout-001.md) | 引脚映射 | classic51 | 调度与实时性：优先级天花板协议 | 经典 8051 引脚映射速查表：优先级天花板协议（AT89S51 · R06-001） |
| [r06-classic51-pinout-002.md](./r06-classic51-pinout-002.md) | 引脚映射 | classic51 | RTOS 内核与并发：中断与主循环共享变量安全规则 | 经典 8051 引脚映射速查表：中断与主循环共享变量安全规则（AT89C51 · R06-002） |
| [r06-classic51-pinout-003.md](./r06-classic51-pinout-003.md) | 引脚映射 | classic51 | 中断优先级与响应：中断优先级寄存器与抢占 | 经典 8051 引脚映射速查表：中断优先级寄存器与抢占（AT89S52（8052 兼容） · R06-003） |
| [r06-classic51-pinout-004.md](./r06-classic51-pinout-004.md) | 引脚映射 | classic51 | 时钟树与定时源：PLL 倍频与分频配置 | 经典 8051 引脚映射速查表：PLL 倍频与分频配置（8051 最小系统板 · R06-004） |
| [r06-classic51-pinout-005.md](./r06-classic51-pinout-005.md) | 引脚映射 | classic51 | 看门狗与复位安全：主循环看门狗与喂狗策略 | 经典 8051 引脚映射速查表：主循环看门狗与喂狗策略（AT89S8253 · R06-005） |
| [r06-classic51-pinout-006.md](./r06-classic51-pinout-006.md) | 引脚映射 | classic51 | 调度与实时性：最早截止优先 EDF | 经典 8051 引脚映射速查表：最早截止优先 EDF（AT89S51 · R06-006） |
| [r06-classic51-pinout-007.md](./r06-classic51-pinout-007.md) | 引脚映射 | classic51 | RTOS 内核与并发：事件标志与二值信号量（软件实现） | 经典 8051 引脚映射速查表：事件标志与二值信号量（软件实现）（AT89C51 · R06-007） |
| [r06-classic51-pinout-008.md](./r06-classic51-pinout-008.md) | 引脚映射 | classic51 | 中断优先级与响应：向量表重定位与 Bootloader | 经典 8051 引脚映射速查表：向量表重定位与 Bootloader（AT89S52（8052 兼容） · R06-008） |
| [r06-classic51-pinout-009.md](./r06-classic51-pinout-009.md) | 引脚映射 | classic51 | 时钟树与定时源：时钟失效检测与复位 | 经典 8051 引脚映射速查表：时钟失效检测与复位（8051 最小系统板 · R06-009） |
| [r06-classic51-pinout-010.md](./r06-classic51-pinout-010.md) | 引脚映射 | classic51 | 看门狗与复位安全：仿真器单步与看门狗暂停 | 经典 8051 引脚映射速查表：仿真器单步与看门狗暂停（AT89S8253 · R06-010） |
| [r06-classic51-periph-001.md](./r06-classic51-periph-001.md) | 外设/寄存器 | classic51 | 时钟树与定时源：定时器预分频与计数周期 | 经典 8051 外设/寄存器速查表：定时器预分频与计数周期（AT89C51 · R06-001） |
| [r06-classic51-periph-002.md](./r06-classic51-periph-002.md) | 外设/寄存器 | classic51 | 看门狗与复位安全：Idle/Power-down 下看门狗处理 | 经典 8051 外设/寄存器速查表：Idle/Power-down 下看门狗处理（AT89S52（8052 兼容） · R06-002） |
| [r06-classic51-periph-003.md](./r06-classic51-periph-003.md) | 外设/寄存器 | classic51 | 调度与实时性：单核任务时间片与负载分配 | 经典 8051 外设/寄存器速查表：单核任务时间片与负载分配（8051 最小系统板 · R06-003） |
| [r06-classic51-periph-004.md](./r06-classic51-periph-004.md) | 外设/寄存器 | classic51 | RTOS 内核与并发：内部 RAM/XDATA 内存规划 | 经典 8051 外设/寄存器速查表：内部 RAM/XDATA 内存规划（AT89S8253 · R06-004） |
| [r06-classic51-periph-005.md](./r06-classic51-periph-005.md) | 外设/寄存器 | classic51 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | 经典 8051 外设/寄存器速查表：PLIC 与 CLIC 中断控制器（AT89S51 · R06-005） |
| [r06-classic51-periph-006.md](./r06-classic51-periph-006.md) | 外设/寄存器 | classic51 | 时钟树与定时源：定时器节拍源与精度对照 | 经典 8051 外设/寄存器速查表：定时器节拍源与精度对照（AT89C51 · R06-006） |
| [r06-classic51-periph-007.md](./r06-classic51-periph-007.md) | 外设/寄存器 | classic51 | 看门狗与复位安全：看门狗间隔定时模式 | 经典 8051 外设/寄存器速查表：看门狗间隔定时模式（AT89S52（8052 兼容） · R06-007） |
| [r06-classic51-periph-008.md](./r06-classic51-periph-008.md) | 外设/寄存器 | classic51 | 调度与实时性：节拍抖动测量方法 | 经典 8051 外设/寄存器速查表：节拍抖动测量方法（8051 最小系统板 · R06-008） |
| [r06-classic51-periph-009.md](./r06-classic51-periph-009.md) | 外设/寄存器 | classic51 | RTOS 内核与并发：前后台任务通信与标志 | 经典 8051 外设/寄存器速查表：前后台任务通信与标志（AT89S8253 · R06-009） |
| [r06-classic51-periph-010.md](./r06-classic51-periph-010.md) | 外设/寄存器 | classic51 | 中断优先级与响应：异常复位与程序卡死定位 | 经典 8051 外设/寄存器速查表：异常复位与程序卡死定位（AT89S51 · R06-010） |
| [r06-classic51-wiring-001.md](./r06-classic51-wiring-001.md) | 模块接线 | classic51 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | 经典 8051 模块接线速查表：RTC 时钟源 LSE 与 LSI 校准（AT89S52（8052 兼容） · R06-001） |
| [r06-classic51-wiring-002.md](./r06-classic51-wiring-002.md) | 模块接线 | classic51 | 看门狗与复位安全：复位标志与复位原因定位 | 经典 8051 模块接线速查表：复位标志与复位原因定位（8051 最小系统板 · R06-002） |
| [r06-classic51-wiring-003.md](./r06-classic51-wiring-003.md) | 模块接线 | classic51 | 调度与实时性：CPU 负载与空闲任务统计 | 经典 8051 模块接线速查表：CPU 负载与空闲任务统计（AT89S8253 · R06-003） |
| [r06-classic51-wiring-004.md](./r06-classic51-wiring-004.md) | 模块接线 | classic51 | RTOS 内核与并发：事件标志组与前后台同步 | 经典 8051 模块接线速查表：事件标志组与前后台同步（AT89S51 · R06-004） |
| [r06-classic51-wiring-005.md](./r06-classic51-wiring-005.md) | 模块接线 | classic51 | 中断优先级与响应：定时器更新与比较中断 | 经典 8051 模块接线速查表：定时器更新与比较中断（AT89C51 · R06-005） |
| [r06-classic51-toolchain-001.md](./r06-classic51-toolchain-001.md) | 工具链命令 | classic51 | 看门狗与复位安全：运行时看门狗托管 | 经典 8051 工具链命令速查表：运行时看门狗托管（8051 最小系统板 · R06-001） |
| [r06-classic51-toolchain-002.md](./r06-classic51-toolchain-002.md) | 工具链命令 | classic51 | 调度与实时性：截止时间调度与可调度性分析 | 经典 8051 工具链命令速查表：截止时间调度与可调度性分析（AT89S8253 · R06-002） |
| [r06-classic51-toolchain-003.md](./r06-classic51-toolchain-003.md) | 工具链命令 | classic51 | RTOS 内核与并发：ISR 置标志到主循环处理 | 经典 8051 工具链命令速查表：ISR 置标志到主循环处理（AT89S51 · R06-003） |
| [r06-classic51-toolchain-004.md](./r06-classic51-toolchain-004.md) | 工具链命令 | classic51 | 中断优先级与响应：看门狗与唤醒中断 | 经典 8051 工具链命令速查表：看门狗与唤醒中断（AT89C51 · R06-004） |
| [r06-classic51-toolchain-005.md](./r06-classic51-toolchain-005.md) | 工具链命令 | classic51 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | 经典 8051 工具链命令速查表：时钟精度与 RTOS tick 漂移（AT89S52（8052 兼容） · R06-005） |
| [r06-classic51-toolchain-006.md](./r06-classic51-toolchain-006.md) | 工具链命令 | classic51 | 看门狗与复位安全：看门狗重载与配置寄存器 | 经典 8051 工具链命令速查表：看门狗重载与配置寄存器（8051 最小系统板 · R06-006） |
| [r06-classic51-toolchain-007.md](./r06-classic51-toolchain-007.md) | 工具链命令 | classic51 | 调度与实时性：中断优先级与抢占配置 | 经典 8051 工具链命令速查表：中断优先级与抢占配置（AT89S8253 · R06-007） |
| [r06-classic51-error-001.md](./r06-classic51-error-001.md) | 错误码 | classic51 | RTOS 内核与并发：启动初始化顺序与主循环启动 | 经典 8051 错误码速查表：启动初始化顺序与主循环启动（AT89S8253 · R06-001） |
| [r06-classic51-error-002.md](./r06-classic51-error-002.md) | 错误码 | classic51 | 中断优先级与响应：串口接收中断与环形缓冲 | 经典 8051 错误码速查表：串口接收中断与环形缓冲（AT89S51 · R06-002） |
| [r06-classic51-error-003.md](./r06-classic51-error-003.md) | 错误码 | classic51 | 时钟树与定时源：内部 RC 时钟校准 | 经典 8051 错误码速查表：内部 RC 时钟校准（AT89C51 · R06-003） |
| [r06-classic51-error-004.md](./r06-classic51-error-004.md) | 错误码 | classic51 | 看门狗与复位安全：看门狗复位后的状态恢复 | 经典 8051 错误码速查表：看门狗复位后的状态恢复（AT89S52（8052 兼容） · R06-004） |
| [r06-classic51-error-005.md](./r06-classic51-error-005.md) | 错误码 | classic51 | 调度与实时性：调度追踪与运行统计 | 经典 8051 错误码速查表：调度追踪与运行统计（8051 最小系统板 · R06-005） |
| [r06-classic51-api-001.md](./r06-classic51-api-001.md) | API 对照 | classic51 | 时钟树与定时源：机器周期与定时器时钟换算 | 经典 8051 API 对照速查表：机器周期与定时器时钟换算（AT89S51 · R06-001） |
| [r06-classic51-api-002.md](./r06-classic51-api-002.md) | API 对照 | classic51 | 看门狗与复位安全：中断看门狗 IWDT | 经典 8051 API 对照速查表：中断看门狗 IWDT（AT89C51 · R06-002） |
| [r06-classic51-api-003.md](./r06-classic51-api-003.md) | API 对照 | classic51 | 调度与实时性：优先级反转与继承 | 经典 8051 API 对照速查表：优先级反转与继承（AT89S52（8052 兼容） · R06-003） |
| [r06-classic51-api-004.md](./r06-classic51-api-004.md) | API 对照 | classic51 | RTOS 内核与并发：临界区与共享变量原子保护 | 经典 8051 API 对照速查表：临界区与共享变量原子保护（8051 最小系统板 · R06-004） |
| [r06-classic51-porting-001.md](./r06-classic51-porting-001.md) | 移植/验证 | classic51 | 时钟树与定时源：看门狗 RC 时钟偏差 | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——看门狗 RC 时钟偏差（STC15 → 经典 8051 · R06-001） |
| [r06-classic51-porting-002.md](./r06-classic51-porting-002.md) | 移植/验证 | classic51 | 看门狗与复位安全：看门狗超时与 LSI 公差 | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——看门狗超时与 LSI 公差（STC15 → 经典 8051 · R06-002） |
| [r06-classic51-porting-003.md](./r06-classic51-porting-003.md) | 移植/验证 | classic51 | 调度与实时性：看门狗与调度健康监控 | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——看门狗与调度健康监控（STC15 → 经典 8051 · R06-003） |
| [r06-classic51-porting-004.md](./r06-classic51-porting-004.md) | 移植/验证 | classic51 | RTOS 内核与并发：Idle/Power-down 低功耗节拍 | 经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——Idle/Power-down 低功耗节拍（STC89 → 经典 8051 · R06-004） |
| [r06-mcs51-toolchain-pinout-001.md](./r06-mcs51-toolchain-pinout-001.md) | 引脚映射 | mcs51-toolchain | 看门狗与复位安全：看门狗与 Bootloader 交接 | 8051 工具链与下载 引脚映射速查表：看门狗与 Bootloader 交接（SDCC 4.4.0 + stcgal 1.6 · R06-001） |
| [r06-mcs51-toolchain-pinout-002.md](./r06-mcs51-toolchain-pinout-002.md) | 引脚映射 | mcs51-toolchain | 调度与实时性：优先级天花板协议 | 8051 工具链与下载 引脚映射速查表：优先级天花板协议（Keil C51 + STC-ISP · R06-002） |
| [r06-mcs51-toolchain-pinout-003.md](./r06-mcs51-toolchain-pinout-003.md) | 引脚映射 | mcs51-toolchain | RTOS 内核与并发：中断与主循环共享变量安全规则 | 8051 工具链与下载 引脚映射速查表：中断与主循环共享变量安全规则（STC-ISP v6.9x（UART/USB 冷启动下载） · R06-003） |
| [r06-mcs51-toolchain-pinout-004.md](./r06-mcs51-toolchain-pinout-004.md) | 引脚映射 | mcs51-toolchain | 中断优先级与响应：中断优先级寄存器与抢占 | 8051 工具链与下载 引脚映射速查表：中断优先级寄存器与抢占（uCsim s51 仿真 · R06-004） |
| [r06-mcs51-toolchain-pinout-005.md](./r06-mcs51-toolchain-pinout-005.md) | 引脚映射 | mcs51-toolchain | 时钟树与定时源：PLL 倍频与分频配置 | 8051 工具链与下载 引脚映射速查表：PLL 倍频与分频配置（AT89 ISP 下载器 · R06-005） |
| [r06-mcs51-toolchain-pinout-006.md](./r06-mcs51-toolchain-pinout-006.md) | 引脚映射 | mcs51-toolchain | 看门狗与复位安全：主循环看门狗与喂狗策略 | 8051 工具链与下载 引脚映射速查表：主循环看门狗与喂狗策略（SDCC 4.4.0 + stcgal 1.6 · R06-006） |
| [r06-mcs51-toolchain-periph-001.md](./r06-mcs51-toolchain-periph-001.md) | 外设/寄存器 | mcs51-toolchain | RTOS 内核与并发：事件标志组与前后台同步 | 8051 工具链与下载 外设/寄存器速查表：事件标志组与前后台同步（Keil C51 + STC-ISP · R06-001） |
| [r06-mcs51-toolchain-periph-002.md](./r06-mcs51-toolchain-periph-002.md) | 外设/寄存器 | mcs51-toolchain | 中断优先级与响应：定时器更新与比较中断 | 8051 工具链与下载 外设/寄存器速查表：定时器更新与比较中断（STC-ISP v6.9x（UART/USB 冷启动下载） · R06-002） |
| [r06-mcs51-toolchain-periph-003.md](./r06-mcs51-toolchain-periph-003.md) | 外设/寄存器 | mcs51-toolchain | 时钟树与定时源：看门狗 RC 时钟偏差 | 8051 工具链与下载 外设/寄存器速查表：看门狗 RC 时钟偏差（uCsim s51 仿真 · R06-003） |
| [r06-mcs51-toolchain-periph-004.md](./r06-mcs51-toolchain-periph-004.md) | 外设/寄存器 | mcs51-toolchain | 看门狗与复位安全：看门狗超时与 LSI 公差 | 8051 工具链与下载 外设/寄存器速查表：看门狗超时与 LSI 公差（AT89 ISP 下载器 · R06-004） |
| [r06-mcs51-toolchain-periph-005.md](./r06-mcs51-toolchain-periph-005.md) | 外设/寄存器 | mcs51-toolchain | 调度与实时性：看门狗与调度健康监控 | 8051 工具链与下载 外设/寄存器速查表：看门狗与调度健康监控（SDCC 4.4.0 + stcgal 1.6 · R06-005） |
| [r06-mcs51-toolchain-periph-006.md](./r06-mcs51-toolchain-periph-006.md) | 外设/寄存器 | mcs51-toolchain | RTOS 内核与并发：Idle/Power-down 低功耗节拍 | 8051 工具链与下载 外设/寄存器速查表：Idle/Power-down 低功耗节拍（Keil C51 + STC-ISP · R06-006） |
| [r06-mcs51-toolchain-wiring-001.md](./r06-mcs51-toolchain-wiring-001.md) | 模块接线 | mcs51-toolchain | 调度与实时性：优先级反转与继承 | 8051 工具链与下载 模块接线速查表：优先级反转与继承（STC-ISP v6.9x（UART/USB 冷启动下载） · R06-001） |
| [r06-mcs51-toolchain-wiring-002.md](./r06-mcs51-toolchain-wiring-002.md) | 模块接线 | mcs51-toolchain | RTOS 内核与并发：临界区与共享变量原子保护 | 8051 工具链与下载 模块接线速查表：临界区与共享变量原子保护（uCsim s51 仿真 · R06-002） |
| [r06-mcs51-toolchain-wiring-003.md](./r06-mcs51-toolchain-wiring-003.md) | 模块接线 | mcs51-toolchain | 中断优先级与响应：INT0/INT1 外部中断与触发沿 | 8051 工具链与下载 模块接线速查表：INT0/INT1 外部中断与触发沿（AT89 ISP 下载器 · R06-003） |
| [r06-mcs51-toolchain-toolchain-001.md](./r06-mcs51-toolchain-toolchain-001.md) | 工具链命令 | mcs51-toolchain | 中断优先级与响应：中断向量命名与启动文件 | 8051 工具链与下载 工具链命令速查表：中断向量命名与启动文件（uCsim s51 仿真 · R06-001） |
| [r06-mcs51-toolchain-toolchain-002.md](./r06-mcs51-toolchain-toolchain-002.md) | 工具链命令 | mcs51-toolchain | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | 8051 工具链与下载 工具链命令速查表：外部晶振与内部 RC 时钟切换（AT89 ISP 下载器 · R06-002） |
| [r06-mcs51-toolchain-toolchain-003.md](./r06-mcs51-toolchain-toolchain-003.md) | 工具链命令 | mcs51-toolchain | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | 8051 工具链与下载 工具链命令速查表：窗口看门狗 WWDG 窗口（SDCC 4.4.0 + stcgal 1.6 · R06-003） |
| [r06-mcs51-toolchain-toolchain-004.md](./r06-mcs51-toolchain-toolchain-004.md) | 工具链命令 | mcs51-toolchain | 调度与实时性：速率单调调度 RMS | 8051 工具链与下载 工具链命令速查表：速率单调调度 RMS（Keil C51 + STC-ISP · R06-004） |
| [r06-mcs51-toolchain-toolchain-005.md](./r06-mcs51-toolchain-toolchain-005.md) | 工具链命令 | mcs51-toolchain | RTOS 内核与并发：环形缓冲队列与轮询超时 | 8051 工具链与下载 工具链命令速查表：环形缓冲队列与轮询超时（STC-ISP v6.9x（UART/USB 冷启动下载） · R06-005） |
| [r06-mcs51-toolchain-error-001.md](./r06-mcs51-toolchain-error-001.md) | 错误码 | mcs51-toolchain | 看门狗与复位安全：主循环阻塞喂狗风险 | 8051 工具链与下载 错误码速查表：主循环阻塞喂狗风险（AT89 ISP 下载器 · R06-001） |
| [r06-mcs51-toolchain-error-002.md](./r06-mcs51-toolchain-error-002.md) | 错误码 | mcs51-toolchain | 调度与实时性：协同式调度与状态机 | 8051 工具链与下载 错误码速查表：协同式调度与状态机（SDCC 4.4.0 + stcgal 1.6 · R06-002） |
| [r06-mcs51-toolchain-error-003.md](./r06-mcs51-toolchain-error-003.md) | 错误码 | mcs51-toolchain | RTOS 内核与并发：定时器节拍与软件定时任务 | 8051 工具链与下载 错误码速查表：定时器节拍与软件定时任务（Keil C51 + STC-ISP · R06-003） |
| [r06-mcs51-toolchain-error-004.md](./r06-mcs51-toolchain-error-004.md) | 错误码 | mcs51-toolchain | 中断优先级与响应：RTOS 中断优先级上限 | 8051 工具链与下载 错误码速查表：RTOS 中断优先级上限（STC-ISP v6.9x（UART/USB 冷启动下载） · R06-004） |
| [r06-mcs51-toolchain-api-001.md](./r06-mcs51-toolchain-api-001.md) | API 对照 | mcs51-toolchain | 调度与实时性：调度追踪与运行统计 | 8051 工具链与下载 API 对照速查表：调度追踪与运行统计（SDCC 4.4.0 + stcgal 1.6 · R06-001） |
| [r06-mcs51-toolchain-api-002.md](./r06-mcs51-toolchain-api-002.md) | API 对照 | mcs51-toolchain | RTOS 内核与并发：前后台任务拆分与优先级规划 | 8051 工具链与下载 API 对照速查表：前后台任务拆分与优先级规划（Keil C51 + STC-ISP · R06-002） |
| [r06-mcs51-toolchain-api-003.md](./r06-mcs51-toolchain-api-003.md) | API 对照 | mcs51-toolchain | 中断优先级与响应：两级/四级中断优先级配置 | 8051 工具链与下载 API 对照速查表：两级/四级中断优先级配置（STC-ISP v6.9x（UART/USB 冷启动下载） · R06-003） |
| [r06-mcs51-toolchain-porting-001.md](./r06-mcs51-toolchain-porting-001.md) | 移植/验证 | mcs51-toolchain | 中断优先级与响应：DMA 完成中断与半传输 | 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——DMA 完成中断与半传输（STC8 → 8051 工具链与下载 · R06-001） |
| [r06-mcs51-toolchain-porting-002.md](./r06-mcs51-toolchain-porting-002.md) | 移植/验证 | mcs51-toolchain | 时钟树与定时源：定时器时钟与 PWM 频率 | 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——定时器时钟与 PWM 频率（STC8 → 8051 工具链与下载 · R06-002） |
| [r06-mcs51-toolchain-porting-003.md](./r06-mcs51-toolchain-porting-003.md) | 移植/验证 | mcs51-toolchain | 看门狗与复位安全：看门狗熔丝与选项字节 | 8051 工具链与下载 移植/验证速查表：从 经典 8051 迁到 8051 工具链与下载——看门狗熔丝与选项字节（经典 8051 → 8051 工具链与下载 · R06-003） |
| [r06-stc15-pinout-001.md](./r06-stc15-pinout-001.md) | 引脚映射 | stc15 | RTOS 内核与并发：内部 RAM/XDATA 内存规划 | STC15 引脚映射速查表：内部 RAM/XDATA 内存规划（STC15F2K60S2 · R06-001） |
| [r06-stc15-pinout-002.md](./r06-stc15-pinout-002.md) | 引脚映射 | stc15 | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | STC15 引脚映射速查表：PLIC 与 CLIC 中断控制器（STC15W4K58S4 · R06-002） |
| [r06-stc15-pinout-003.md](./r06-stc15-pinout-003.md) | 引脚映射 | stc15 | 时钟树与定时源：定时器节拍源与精度对照 | STC15 引脚映射速查表：定时器节拍源与精度对照（STC15W408AS · R06-003） |
| [r06-stc15-pinout-004.md](./r06-stc15-pinout-004.md) | 引脚映射 | stc15 | 看门狗与复位安全：看门狗间隔定时模式 | STC15 引脚映射速查表：看门狗间隔定时模式（STC15F104W · R06-004） |
| [r06-stc15-pinout-005.md](./r06-stc15-pinout-005.md) | 引脚映射 | stc15 | 调度与实时性：节拍抖动测量方法 | STC15 引脚映射速查表：节拍抖动测量方法（STC15W204S · R06-005） |
| [r06-stc15-pinout-006.md](./r06-stc15-pinout-006.md) | 引脚映射 | stc15 | RTOS 内核与并发：前后台任务通信与标志 | STC15 引脚映射速查表：前后台任务通信与标志（STC15F2K60S2 · R06-006） |
| [r06-stc15-pinout-007.md](./r06-stc15-pinout-007.md) | 引脚映射 | stc15 | 中断优先级与响应：异常复位与程序卡死定位 | STC15 引脚映射速查表：异常复位与程序卡死定位（STC15W4K58S4 · R06-007） |
| [r06-stc15-pinout-008.md](./r06-stc15-pinout-008.md) | 引脚映射 | stc15 | 时钟树与定时源：外部 32.768 kHz 晶振 | STC15 引脚映射速查表：外部 32.768 kHz 晶振（STC15W408AS · R06-008） |
| [r06-stc15-pinout-009.md](./r06-stc15-pinout-009.md) | 引脚映射 | stc15 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STC15 引脚映射速查表：看门狗与 Bootloader 交接（STC15F104W · R06-009） |
| [r06-stc15-pinout-010.md](./r06-stc15-pinout-010.md) | 引脚映射 | stc15 | 调度与实时性：优先级天花板协议 | STC15 引脚映射速查表：优先级天花板协议（STC15W204S · R06-010） |
| [r06-stc15-pinout-011.md](./r06-stc15-pinout-011.md) | 引脚映射 | stc15 | RTOS 内核与并发：中断与主循环共享变量安全规则 | STC15 引脚映射速查表：中断与主循环共享变量安全规则（STC15F2K60S2 · R06-011） |
| [r06-stc15-pinout-012.md](./r06-stc15-pinout-012.md) | 引脚映射 | stc15 | 中断优先级与响应：中断优先级寄存器与抢占 | STC15 引脚映射速查表：中断优先级寄存器与抢占（STC15W4K58S4 · R06-012） |
| [r06-stc15-periph-001.md](./r06-stc15-periph-001.md) | 外设/寄存器 | stc15 | 中断优先级与响应：INT0/INT1 外部中断与触发沿 | STC15 外设/寄存器速查表：INT0/INT1 外部中断与触发沿（STC15W4K58S4 · R06-001） |
| [r06-stc15-periph-002.md](./r06-stc15-periph-002.md) | 外设/寄存器 | stc15 | 时钟树与定时源：定时器输出与频率测量 | STC15 外设/寄存器速查表：定时器输出与频率测量（STC15W408AS · R06-002） |
| [r06-stc15-periph-003.md](./r06-stc15-periph-003.md) | 外设/寄存器 | stc15 | 看门狗与复位安全：主循环阻塞喂狗风险 | STC15 外设/寄存器速查表：主循环阻塞喂狗风险（STC15F104W · R06-003） |
| [r06-stc15-periph-004.md](./r06-stc15-periph-004.md) | 外设/寄存器 | stc15 | 调度与实时性：协同式调度与状态机 | STC15 外设/寄存器速查表：协同式调度与状态机（STC15W204S · R06-004） |
| [r06-stc15-periph-005.md](./r06-stc15-periph-005.md) | 外设/寄存器 | stc15 | RTOS 内核与并发：定时器节拍与软件定时任务 | STC15 外设/寄存器速查表：定时器节拍与软件定时任务（STC15F2K60S2 · R06-005） |
| [r06-stc15-periph-006.md](./r06-stc15-periph-006.md) | 外设/寄存器 | stc15 | 中断优先级与响应：RTOS 中断优先级上限 | STC15 外设/寄存器速查表：RTOS 中断优先级上限（STC15W4K58S4 · R06-006） |
| [r06-stc15-periph-007.md](./r06-stc15-periph-007.md) | 外设/寄存器 | stc15 | 时钟树与定时源：低功耗模式时钟切换 | STC15 外设/寄存器速查表：低功耗模式时钟切换（STC15W408AS · R06-007） |
| [r06-stc15-periph-008.md](./r06-stc15-periph-008.md) | 外设/寄存器 | stc15 | 看门狗与复位安全：运行时看门狗托管 | STC15 外设/寄存器速查表：运行时看门狗托管（STC15F104W · R06-008） |
| [r06-stc15-periph-009.md](./r06-stc15-periph-009.md) | 外设/寄存器 | stc15 | 调度与实时性：截止时间调度与可调度性分析 | STC15 外设/寄存器速查表：截止时间调度与可调度性分析（STC15W204S · R06-009） |
| [r06-stc15-periph-010.md](./r06-stc15-periph-010.md) | 外设/寄存器 | stc15 | RTOS 内核与并发：ISR 置标志到主循环处理 | STC15 外设/寄存器速查表：ISR 置标志到主循环处理（STC15F2K60S2 · R06-010） |
| [r06-stc15-periph-011.md](./r06-stc15-periph-011.md) | 外设/寄存器 | stc15 | 中断优先级与响应：看门狗与唤醒中断 | STC15 外设/寄存器速查表：看门狗与唤醒中断（STC15W4K58S4 · R06-011） |
| [r06-stc15-periph-012.md](./r06-stc15-periph-012.md) | 外设/寄存器 | stc15 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | STC15 外设/寄存器速查表：时钟精度与 RTOS tick 漂移（STC15W408AS · R06-012） |
| [r06-stc15-wiring-001.md](./r06-stc15-wiring-001.md) | 模块接线 | stc15 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | STC15 模块接线速查表：时钟精度与 RTOS tick 漂移（STC15W408AS · R06-001） |
| [r06-stc15-wiring-002.md](./r06-stc15-wiring-002.md) | 模块接线 | stc15 | 看门狗与复位安全：看门狗重载与配置寄存器 | STC15 模块接线速查表：看门狗重载与配置寄存器（STC15F104W · R06-002） |
| [r06-stc15-wiring-003.md](./r06-stc15-wiring-003.md) | 模块接线 | stc15 | 调度与实时性：中断优先级与抢占配置 | STC15 模块接线速查表：中断优先级与抢占配置（STC15W204S · R06-003） |
| [r06-stc15-wiring-004.md](./r06-stc15-wiring-004.md) | 模块接线 | stc15 | RTOS 内核与并发：看门狗/复位选项与运行检查 | STC15 模块接线速查表：看门狗/复位选项与运行检查（STC15F2K60S2 · R06-004） |
| [r06-stc15-wiring-005.md](./r06-stc15-wiring-005.md) | 模块接线 | stc15 | 中断优先级与响应：DMA 完成中断与半传输 | STC15 模块接线速查表：DMA 完成中断与半传输（STC15W4K58S4 · R06-005） |
| [r06-stc15-wiring-006.md](./r06-stc15-wiring-006.md) | 模块接线 | stc15 | 时钟树与定时源：定时器时钟与 PWM 频率 | STC15 模块接线速查表：定时器时钟与 PWM 频率（STC15W408AS · R06-006） |
| [r06-stc15-toolchain-001.md](./r06-stc15-toolchain-001.md) | 工具链命令 | stc15 | 中断优先级与响应：中断优先级反转与屏蔽 | STC15 工具链命令速查表：中断优先级反转与屏蔽（STC15F104W · R06-001） |
| [r06-stc15-toolchain-002.md](./r06-stc15-toolchain-002.md) | 工具链命令 | stc15 | 时钟树与定时源：RTC 日历与闹钟唤醒 | STC15 工具链命令速查表：RTC 日历与闹钟唤醒（STC15W204S · R06-002） |
| [r06-stc15-toolchain-003.md](./r06-stc15-toolchain-003.md) | 工具链命令 | stc15 | 看门狗与复位安全：看门狗控制/重载寄存器 | STC15 工具链命令速查表：看门狗控制/重载寄存器（STC15F2K60S2 · R06-003） |
| [r06-stc15-toolchain-004.md](./r06-stc15-toolchain-004.md) | 工具链命令 | stc15 | 调度与实时性：栈水位与任务栈规划 | STC15 工具链命令速查表：栈水位与任务栈规划（STC15W4K58S4 · R06-004） |
| [r06-stc15-toolchain-005.md](./r06-stc15-toolchain-005.md) | 工具链命令 | stc15 | RTOS 内核与并发：主循环心跳与看门狗喂狗 | STC15 工具链命令速查表：主循环心跳与看门狗喂狗（STC15W408AS · R06-005） |
| [r06-stc15-toolchain-006.md](./r06-stc15-toolchain-006.md) | 工具链命令 | stc15 | 中断优先级与响应：按键中断与任务通知 | STC15 工具链命令速查表：按键中断与任务通知（STC15F104W · R06-006） |
| [r06-stc15-toolchain-007.md](./r06-stc15-toolchain-007.md) | 工具链命令 | stc15 | 时钟树与定时源：时钟故障与复位标志 | STC15 工具链命令速查表：时钟故障与复位标志（STC15W204S · R06-007） |
| [r06-stc15-toolchain-008.md](./r06-stc15-toolchain-008.md) | 工具链命令 | stc15 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | STC15 工具链命令速查表：独立看门狗 IWDG 超时计算（STC15F2K60S2 · R06-008） |
| [r06-stc15-toolchain-009.md](./r06-stc15-toolchain-009.md) | 工具链命令 | stc15 | 调度与实时性：优先级调度与就绪队列 | STC15 工具链命令速查表：优先级调度与就绪队列（STC15W4K58S4 · R06-009） |
| [r06-stc15-error-001.md](./r06-stc15-error-001.md) | 错误码 | stc15 | 中断优先级与响应：串口接收中断与环形缓冲 | STC15 错误码速查表：串口接收中断与环形缓冲（STC15W204S · R06-001） |
| [r06-stc15-error-002.md](./r06-stc15-error-002.md) | 错误码 | stc15 | 时钟树与定时源：内部 RC 时钟校准 | STC15 错误码速查表：内部 RC 时钟校准（STC15F2K60S2 · R06-002） |
| [r06-stc15-error-003.md](./r06-stc15-error-003.md) | 错误码 | stc15 | 看门狗与复位安全：看门狗复位后的状态恢复 | STC15 错误码速查表：看门狗复位后的状态恢复（STC15W4K58S4 · R06-003） |
| [r06-stc15-error-004.md](./r06-stc15-error-004.md) | 错误码 | stc15 | 调度与实时性：调度追踪与运行统计 | STC15 错误码速查表：调度追踪与运行统计（STC15W408AS · R06-004） |
| [r06-stc15-error-005.md](./r06-stc15-error-005.md) | 错误码 | stc15 | RTOS 内核与并发：前后台任务拆分与优先级规划 | STC15 错误码速查表：前后台任务拆分与优先级规划（STC15F104W · R06-005） |
| [r06-stc15-error-006.md](./r06-stc15-error-006.md) | 错误码 | stc15 | 中断优先级与响应：两级/四级中断优先级配置 | STC15 错误码速查表：两级/四级中断优先级配置（STC15W204S · R06-006） |
| [r06-stc15-error-007.md](./r06-stc15-error-007.md) | 错误码 | stc15 | 时钟树与定时源：机器周期与定时器时钟换算 | STC15 错误码速查表：机器周期与定时器时钟换算（STC15F2K60S2 · R06-007） |
| [r06-stc15-api-001.md](./r06-stc15-api-001.md) | API 对照 | stc15 | RTOS 内核与并发：主循环空闲与低功耗入口 | STC15 API 对照速查表：主循环空闲与低功耗入口（STC15F2K60S2 · R06-001） |
| [r06-stc15-api-002.md](./r06-stc15-api-002.md) | API 对照 | stc15 | 中断优先级与响应：软件触发中断与上下文保存 | STC15 API 对照速查表：软件触发中断与上下文保存（STC15W4K58S4 · R06-002） |
| [r06-stc15-api-003.md](./r06-stc15-api-003.md) | API 对照 | stc15 | 时钟树与定时源：双核时钟域与门控 | STC15 API 对照速查表：双核时钟域与门控（STC15W408AS · R06-003） |
| [r06-stc15-api-004.md](./r06-stc15-api-004.md) | API 对照 | stc15 | 看门狗与复位安全：看门狗状态查询与复位原因 | STC15 API 对照速查表：看门狗状态查询与复位原因（STC15F104W · R06-004） |
| [r06-stc15-api-005.md](./r06-stc15-api-005.md) | API 对照 | stc15 | 调度与实时性：中断屏蔽与任务隔离 | STC15 API 对照速查表：中断屏蔽与任务隔离（STC15W204S · R06-005） |
| [r06-stc15-porting-001.md](./r06-stc15-porting-001.md) | 移植/验证 | stc15 | 时钟树与定时源：晶振频偏与负载电容 | STC15 移植/验证速查表：从 STC8 迁到 STC15——晶振频偏与负载电容（STC8 → STC15 · R06-001） |
| [r06-stc15-porting-002.md](./r06-stc15-porting-002.md) | 移植/验证 | stc15 | 看门狗与复位安全：硬件看门狗与喂狗脉冲 | STC15 移植/验证速查表：从 经典 8051 迁到 STC15——硬件看门狗与喂狗脉冲（经典 8051 → STC15 · R06-002） |
| [r06-stc15-porting-003.md](./r06-stc15-porting-003.md) | 移植/验证 | stc15 | 调度与实时性：固定优先级抢占与时间片 | STC15 移植/验证速查表：从 STC89 迁到 STC15——固定优先级抢占与时间片（STC89 → STC15 · R06-003） |
| [r06-stc15-porting-004.md](./r06-stc15-porting-004.md) | 移植/验证 | stc15 | RTOS 内核与并发：单核任务时间片与节拍分配 | STC15 移植/验证速查表：从 经典 8051 迁到 STC15——单核任务时间片与节拍分配（经典 8051 → STC15 · R06-004） |
| [r06-stc8-pinout-001.md](./r06-stc8-pinout-001.md) | 引脚映射 | stc8 | 时钟树与定时源：定时器节拍源与精度对照 | STC8 引脚映射速查表：定时器节拍源与精度对照（STC8H8K64U · R06-001） |
| [r06-stc8-pinout-002.md](./r06-stc8-pinout-002.md) | 引脚映射 | stc8 | 看门狗与复位安全：看门狗间隔定时模式 | STC8 引脚映射速查表：看门狗间隔定时模式（STC8A8K64D4 · R06-002） |
| [r06-stc8-pinout-003.md](./r06-stc8-pinout-003.md) | 引脚映射 | stc8 | 调度与实时性：节拍抖动测量方法 | STC8 引脚映射速查表：节拍抖动测量方法（STC8G1K08A · R06-003） |
| [r06-stc8-pinout-004.md](./r06-stc8-pinout-004.md) | 引脚映射 | stc8 | RTOS 内核与并发：前后台任务通信与标志 | STC8 引脚映射速查表：前后台任务通信与标志（STC8H4K64TL · R06-004） |
| [r06-stc8-pinout-005.md](./r06-stc8-pinout-005.md) | 引脚映射 | stc8 | 中断优先级与响应：异常复位与程序卡死定位 | STC8 引脚映射速查表：异常复位与程序卡死定位（STC8C2K64S4 · R06-005） |
| [r06-stc8-pinout-006.md](./r06-stc8-pinout-006.md) | 引脚映射 | stc8 | 时钟树与定时源：外部 32.768 kHz 晶振 | STC8 引脚映射速查表：外部 32.768 kHz 晶振（STC8H8K64U · R06-006） |
| [r06-stc8-pinout-007.md](./r06-stc8-pinout-007.md) | 引脚映射 | stc8 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STC8 引脚映射速查表：看门狗与 Bootloader 交接（STC8A8K64D4 · R06-007） |
| [r06-stc8-pinout-008.md](./r06-stc8-pinout-008.md) | 引脚映射 | stc8 | 调度与实时性：优先级天花板协议 | STC8 引脚映射速查表：优先级天花板协议（STC8G1K08A · R06-008） |
| [r06-stc8-pinout-009.md](./r06-stc8-pinout-009.md) | 引脚映射 | stc8 | RTOS 内核与并发：中断与主循环共享变量安全规则 | STC8 引脚映射速查表：中断与主循环共享变量安全规则（STC8H4K64TL · R06-009） |
| [r06-stc8-pinout-010.md](./r06-stc8-pinout-010.md) | 引脚映射 | stc8 | 中断优先级与响应：中断优先级寄存器与抢占 | STC8 引脚映射速查表：中断优先级寄存器与抢占（STC8C2K64S4 · R06-010） |
| [r06-stc8-pinout-011.md](./r06-stc8-pinout-011.md) | 引脚映射 | stc8 | 时钟树与定时源：PLL 倍频与分频配置 | STC8 引脚映射速查表：PLL 倍频与分频配置（STC8H8K64U · R06-011） |
| [r06-stc8-pinout-012.md](./r06-stc8-pinout-012.md) | 引脚映射 | stc8 | 看门狗与复位安全：主循环看门狗与喂狗策略 | STC8 引脚映射速查表：主循环看门狗与喂狗策略（STC8A8K64D4 · R06-012） |
| [r06-stc8-pinout-013.md](./r06-stc8-pinout-013.md) | 引脚映射 | stc8 | 调度与实时性：最早截止优先 EDF | STC8 引脚映射速查表：最早截止优先 EDF（STC8G1K08A · R06-013） |
| [r06-stc8-pinout-014.md](./r06-stc8-pinout-014.md) | 引脚映射 | stc8 | RTOS 内核与并发：事件标志与二值信号量（软件实现） | STC8 引脚映射速查表：事件标志与二值信号量（软件实现）（STC8H4K64TL · R06-014） |
| [r06-stc8-pinout-015.md](./r06-stc8-pinout-015.md) | 引脚映射 | stc8 | 中断优先级与响应：向量表重定位与 Bootloader | STC8 引脚映射速查表：向量表重定位与 Bootloader（STC8C2K64S4 · R06-015） |
| [r06-stc8-periph-001.md](./r06-stc8-periph-001.md) | 外设/寄存器 | stc8 | 调度与实时性：CPU 负载与空闲任务统计 | STC8 外设/寄存器速查表：CPU 负载与空闲任务统计（STC8A8K64D4 · R06-001） |
| [r06-stc8-periph-002.md](./r06-stc8-periph-002.md) | 外设/寄存器 | stc8 | RTOS 内核与并发：事件标志组与前后台同步 | STC8 外设/寄存器速查表：事件标志组与前后台同步（STC8G1K08A · R06-002） |
| [r06-stc8-periph-003.md](./r06-stc8-periph-003.md) | 外设/寄存器 | stc8 | 中断优先级与响应：定时器更新与比较中断 | STC8 外设/寄存器速查表：定时器更新与比较中断（STC8H4K64TL · R06-003） |
| [r06-stc8-periph-004.md](./r06-stc8-periph-004.md) | 外设/寄存器 | stc8 | 时钟树与定时源：看门狗 RC 时钟偏差 | STC8 外设/寄存器速查表：看门狗 RC 时钟偏差（STC8C2K64S4 · R06-004） |
| [r06-stc8-periph-005.md](./r06-stc8-periph-005.md) | 外设/寄存器 | stc8 | 看门狗与复位安全：看门狗超时与 LSI 公差 | STC8 外设/寄存器速查表：看门狗超时与 LSI 公差（STC8H8K64U · R06-005） |
| [r06-stc8-periph-006.md](./r06-stc8-periph-006.md) | 外设/寄存器 | stc8 | 调度与实时性：看门狗与调度健康监控 | STC8 外设/寄存器速查表：看门狗与调度健康监控（STC8A8K64D4 · R06-006） |
| [r06-stc8-periph-007.md](./r06-stc8-periph-007.md) | 外设/寄存器 | stc8 | RTOS 内核与并发：Idle/Power-down 低功耗节拍 | STC8 外设/寄存器速查表：Idle/Power-down 低功耗节拍（STC8G1K08A · R06-007） |
| [r06-stc8-periph-008.md](./r06-stc8-periph-008.md) | 外设/寄存器 | stc8 | 中断优先级与响应：中断亲和性与多核分发 | STC8 外设/寄存器速查表：中断亲和性与多核分发（STC8H4K64TL · R06-008） |
| [r06-stc8-periph-009.md](./r06-stc8-periph-009.md) | 外设/寄存器 | stc8 | 时钟树与定时源：时钟门控与外设使能 | STC8 外设/寄存器速查表：时钟门控与外设使能（STC8C2K64S4 · R06-009） |
| [r06-stc8-periph-010.md](./r06-stc8-periph-010.md) | 外设/寄存器 | stc8 | 看门狗与复位安全：看门狗超时与睡眠唤醒 | STC8 外设/寄存器速查表：看门狗超时与睡眠唤醒（STC8H8K64U · R06-010） |
| [r06-stc8-periph-011.md](./r06-stc8-periph-011.md) | 外设/寄存器 | stc8 | 调度与实时性：优先级与节拍实验方法 | STC8 外设/寄存器速查表：优先级与节拍实验方法（STC8A8K64D4 · R06-011） |
| [r06-stc8-periph-012.md](./r06-stc8-periph-012.md) | 外设/寄存器 | stc8 | RTOS 内核与并发：状态机与协作式任务模型 | STC8 外设/寄存器速查表：状态机与协作式任务模型（STC8G1K08A · R06-012） |
| [r06-stc8-periph-013.md](./r06-stc8-periph-013.md) | 外设/寄存器 | stc8 | 中断优先级与响应：共享中断与中断风暴 | STC8 外设/寄存器速查表：共享中断与中断风暴（STC8H4K64TL · R06-013） |
| [r06-stc8-periph-014.md](./r06-stc8-periph-014.md) | 外设/寄存器 | stc8 | 时钟树与定时源：时钟树初始化顺序与回读 | STC8 外设/寄存器速查表：时钟树初始化顺序与回读（STC8C2K64S4 · R06-014） |
| [r06-stc8-periph-015.md](./r06-stc8-periph-015.md) | 外设/寄存器 | stc8 | 看门狗与复位安全：看门狗启动与关闭顺序 | STC8 外设/寄存器速查表：看门狗启动与关闭顺序（STC8H8K64U · R06-015） |
| [r06-stc8-wiring-001.md](./r06-stc8-wiring-001.md) | 模块接线 | stc8 | 调度与实时性：中断优先级与负载分配 | STC8 模块接线速查表：中断优先级与负载分配（STC8G1K08A · R06-001） |
| [r06-stc8-wiring-002.md](./r06-stc8-wiring-002.md) | 模块接线 | stc8 | RTOS 内核与并发：启动初始化顺序与主循环启动 | STC8 模块接线速查表：启动初始化顺序与主循环启动（STC8H4K64TL · R06-002） |
| [r06-stc8-wiring-003.md](./r06-stc8-wiring-003.md) | 模块接线 | stc8 | 中断优先级与响应：串口接收中断与环形缓冲 | STC8 模块接线速查表：串口接收中断与环形缓冲（STC8C2K64S4 · R06-003） |
| [r06-stc8-wiring-004.md](./r06-stc8-wiring-004.md) | 模块接线 | stc8 | 时钟树与定时源：内部 RC 时钟校准 | STC8 模块接线速查表：内部 RC 时钟校准（STC8H8K64U · R06-004） |
| [r06-stc8-wiring-005.md](./r06-stc8-wiring-005.md) | 模块接线 | stc8 | 看门狗与复位安全：看门狗复位后的状态恢复 | STC8 模块接线速查表：看门狗复位后的状态恢复（STC8A8K64D4 · R06-005） |
| [r06-stc8-wiring-006.md](./r06-stc8-wiring-006.md) | 模块接线 | stc8 | 调度与实时性：调度追踪与运行统计 | STC8 模块接线速查表：调度追踪与运行统计（STC8G1K08A · R06-006） |
| [r06-stc8-toolchain-001.md](./r06-stc8-toolchain-001.md) | 工具链命令 | stc8 | 调度与实时性：上下文切换时间测量 | STC8 工具链命令速查表：上下文切换时间测量（STC8H4K64TL · R06-001） |
| [r06-stc8-toolchain-002.md](./r06-stc8-toolchain-002.md) | 工具链命令 | stc8 | RTOS 内核与并发：关中断临界区与寄存器组保护 | STC8 工具链命令速查表：关中断临界区与寄存器组保护（STC8C2K64S4 · R06-002） |
| [r06-stc8-toolchain-003.md](./r06-stc8-toolchain-003.md) | 工具链命令 | stc8 | 中断优先级与响应：GPIO 中断去抖与清除 | STC8 工具链命令速查表：GPIO 中断去抖与清除（STC8H8K64U · R06-003） |
| [r06-stc8-toolchain-004.md](./r06-stc8-toolchain-004.md) | 工具链命令 | stc8 | 时钟树与定时源：掉电唤醒定时器时钟 | STC8 工具链命令速查表：掉电唤醒定时器时钟（STC8A8K64D4 · R06-004） |
| [r06-stc8-toolchain-005.md](./r06-stc8-toolchain-005.md) | 工具链命令 | stc8 | 看门狗与复位安全：外部看门狗芯片接线 | STC8 工具链命令速查表：外部看门狗芯片接线（STC8G1K08A · R06-005） |
| [r06-stc8-toolchain-006.md](./r06-stc8-toolchain-006.md) | 工具链命令 | stc8 | 调度与实时性：事件驱动任务拆分 | STC8 工具链命令速查表：事件驱动任务拆分（STC8H4K64TL · R06-006） |
| [r06-stc8-toolchain-007.md](./r06-stc8-toolchain-007.md) | 工具链命令 | stc8 | RTOS 内核与并发：主循环空闲与低功耗入口 | STC8 工具链命令速查表：主循环空闲与低功耗入口（STC8C2K64S4 · R06-007） |
| [r06-stc8-toolchain-008.md](./r06-stc8-toolchain-008.md) | 工具链命令 | stc8 | 中断优先级与响应：软件触发中断与上下文保存 | STC8 工具链命令速查表：软件触发中断与上下文保存（STC8H8K64U · R06-008） |
| [r06-stc8-toolchain-009.md](./r06-stc8-toolchain-009.md) | 工具链命令 | stc8 | 时钟树与定时源：双核时钟域与门控 | STC8 工具链命令速查表：双核时钟域与门控（STC8A8K64D4 · R06-009） |
| [r06-stc8-toolchain-010.md](./r06-stc8-toolchain-010.md) | 工具链命令 | stc8 | 看门狗与复位安全：看门狗状态查询与复位原因 | STC8 工具链命令速查表：看门狗状态查询与复位原因（STC8G1K08A · R06-010） |
| [r06-stc8-error-001.md](./r06-stc8-error-001.md) | 错误码 | stc8 | RTOS 内核与并发：单核任务时间片与节拍分配 | STC8 错误码速查表：单核任务时间片与节拍分配（STC8C2K64S4 · R06-001） |
| [r06-stc8-error-002.md](./r06-stc8-error-002.md) | 错误码 | stc8 | 中断优先级与响应：GIC 中断分发与亲和 | STC8 错误码速查表：GIC 中断分发与亲和（STC8H8K64U · R06-002） |
| [r06-stc8-error-003.md](./r06-stc8-error-003.md) | 错误码 | stc8 | 时钟树与定时源：时钟模式与掉电功耗权衡 | STC8 错误码速查表：时钟模式与掉电功耗权衡（STC8A8K64D4 · R06-003） |
| [r06-stc8-error-004.md](./r06-stc8-error-004.md) | 错误码 | stc8 | 看门狗与复位安全：STC WDT_CONTR 喂狗 | STC8 错误码速查表：STC WDT_CONTR 喂狗（STC8G1K08A · R06-004） |
| [r06-stc8-error-005.md](./r06-stc8-error-005.md) | 错误码 | stc8 | 调度与实时性：中断优先级与负载分配 | STC8 错误码速查表：中断优先级与负载分配（STC8H4K64TL · R06-005） |
| [r06-stc8-error-006.md](./r06-stc8-error-006.md) | 错误码 | stc8 | RTOS 内核与并发：启动初始化顺序与主循环启动 | STC8 错误码速查表：启动初始化顺序与主循环启动（STC8C2K64S4 · R06-006） |
| [r06-stc8-error-007.md](./r06-stc8-error-007.md) | 错误码 | stc8 | 中断优先级与响应：串口接收中断与环形缓冲 | STC8 错误码速查表：串口接收中断与环形缓冲（STC8H8K64U · R06-007） |
| [r06-stc8-api-001.md](./r06-stc8-api-001.md) | API 对照 | stc8 | 看门狗与复位安全：看门狗重载与配置寄存器 | STC8 API 对照速查表：看门狗重载与配置寄存器（STC8H8K64U · R06-001） |
| [r06-stc8-api-002.md](./r06-stc8-api-002.md) | API 对照 | stc8 | 调度与实时性：中断优先级与抢占配置 | STC8 API 对照速查表：中断优先级与抢占配置（STC8A8K64D4 · R06-002） |
| [r06-stc8-api-003.md](./r06-stc8-api-003.md) | API 对照 | stc8 | RTOS 内核与并发：看门狗/复位选项与运行检查 | STC8 API 对照速查表：看门狗/复位选项与运行检查（STC8G1K08A · R06-003） |
| [r06-stc8-api-004.md](./r06-stc8-api-004.md) | API 对照 | stc8 | 中断优先级与响应：DMA 完成中断与半传输 | STC8 API 对照速查表：DMA 完成中断与半传输（STC8H4K64TL · R06-004） |
| [r06-stc8-api-005.md](./r06-stc8-api-005.md) | API 对照 | stc8 | 时钟树与定时源：定时器时钟与 PWM 频率 | STC8 API 对照速查表：定时器时钟与 PWM 频率（STC8C2K64S4 · R06-005） |
| [r06-stc8-api-006.md](./r06-stc8-api-006.md) | API 对照 | stc8 | 看门狗与复位安全：看门狗熔丝与选项字节 | STC8 API 对照速查表：看门狗熔丝与选项字节（STC8H8K64U · R06-006） |
| [r06-stc8-api-007.md](./r06-stc8-api-007.md) | API 对照 | stc8 | 调度与实时性：抢占式调度与时间片 | STC8 API 对照速查表：抢占式调度与时间片（STC8A8K64D4 · R06-007） |
| [r06-stc8-porting-001.md](./r06-stc8-porting-001.md) | 移植/验证 | stc8 | 看门狗与复位安全：看门狗超时与睡眠唤醒 | STC8 移植/验证速查表：从 STM32F1 迁到 STC8——看门狗超时与睡眠唤醒（STM32F1 → STC8 · R06-001） |
| [r06-stc8-porting-002.md](./r06-stc8-porting-002.md) | 移植/验证 | stc8 | 调度与实时性：优先级与节拍实验方法 | STC8 移植/验证速查表：从 ATmega328P 迁到 STC8——优先级与节拍实验方法（ATmega328P → STC8 · R06-002） |
| [r06-stc8-porting-003.md](./r06-stc8-porting-003.md) | 移植/验证 | stc8 | RTOS 内核与并发：状态机与协作式任务模型 | STC8 移植/验证速查表：从 ATmega328P 迁到 STC8——状态机与协作式任务模型（ATmega328P → STC8 · R06-003） |
| [r06-stc8-porting-004.md](./r06-stc8-porting-004.md) | 移植/验证 | stc8 | 中断优先级与响应：共享中断与中断风暴 | STC8 移植/验证速查表：从 STM32F1 迁到 STC8——共享中断与中断风暴（STM32F1 → STC8 · R06-004） |
| [r06-stc8-porting-005.md](./r06-stc8-porting-005.md) | 移植/验证 | stc8 | 时钟树与定时源：时钟树初始化顺序与回读 | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——时钟树初始化顺序与回读（经典 8051 → STC8 · R06-005） |
| [r06-stc89-pinout-001.md](./r06-stc89-pinout-001.md) | 引脚映射 | stc89 | 中断优先级与响应：中断亲和性与多核分发 | STC89 引脚映射速查表：中断亲和性与多核分发（STC89C52RC · R06-001） |
| [r06-stc89-pinout-002.md](./r06-stc89-pinout-002.md) | 引脚映射 | stc89 | 时钟树与定时源：时钟门控与外设使能 | STC89 引脚映射速查表：时钟门控与外设使能（STC89C51RC · R06-002） |
| [r06-stc89-pinout-003.md](./r06-stc89-pinout-003.md) | 引脚映射 | stc89 | 看门狗与复位安全：看门狗超时与睡眠唤醒 | STC89 引脚映射速查表：看门狗超时与睡眠唤醒（STC89C58RD+ · R06-003） |
| [r06-stc89-pinout-004.md](./r06-stc89-pinout-004.md) | 引脚映射 | stc89 | 调度与实时性：优先级与节拍实验方法 | STC89 引脚映射速查表：优先级与节拍实验方法（STC89LE52RC（3.3V） · R06-004） |
| [r06-stc89-pinout-005.md](./r06-stc89-pinout-005.md) | 引脚映射 | stc89 | RTOS 内核与并发：状态机与协作式任务模型 | STC89 引脚映射速查表：状态机与协作式任务模型（STC89C52 最小系统板 · R06-005） |
| [r06-stc89-pinout-006.md](./r06-stc89-pinout-006.md) | 引脚映射 | stc89 | 中断优先级与响应：共享中断与中断风暴 | STC89 引脚映射速查表：共享中断与中断风暴（STC89C52RC · R06-006） |
| [r06-stc89-pinout-007.md](./r06-stc89-pinout-007.md) | 引脚映射 | stc89 | 时钟树与定时源：时钟树初始化顺序与回读 | STC89 引脚映射速查表：时钟树初始化顺序与回读（STC89C51RC · R06-007） |
| [r06-stc89-pinout-008.md](./r06-stc89-pinout-008.md) | 引脚映射 | stc89 | 看门狗与复位安全：看门狗启动与关闭顺序 | STC89 引脚映射速查表：看门狗启动与关闭顺序（STC89C58RD+ · R06-008） |
| [r06-stc89-pinout-009.md](./r06-stc89-pinout-009.md) | 引脚映射 | stc89 | 调度与实时性：死锁与锁顺序 | STC89 引脚映射速查表：死锁与锁顺序（STC89LE52RC（3.3V） · R06-009） |
| [r06-stc89-pinout-010.md](./r06-stc89-pinout-010.md) | 引脚映射 | stc89 | RTOS 内核与并发：节拍计数与任务耗时测量 | STC89 引脚映射速查表：节拍计数与任务耗时测量（STC89C52 最小系统板 · R06-010） |
| [r06-stc89-pinout-011.md](./r06-stc89-pinout-011.md) | 引脚映射 | stc89 | 中断优先级与响应：中断向量命名与启动文件 | STC89 引脚映射速查表：中断向量命名与启动文件（STC89C52RC · R06-011） |
| [r06-stc89-pinout-012.md](./r06-stc89-pinout-012.md) | 引脚映射 | stc89 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | STC89 引脚映射速查表：外部晶振与内部 RC 时钟切换（STC89C51RC · R06-012） |
| [r06-stc89-periph-001.md](./r06-stc89-periph-001.md) | 外设/寄存器 | stc89 | 时钟树与定时源：定时器输出与频率测量 | STC89 外设/寄存器速查表：定时器输出与频率测量（STC89C51RC · R06-001） |
| [r06-stc89-periph-002.md](./r06-stc89-periph-002.md) | 外设/寄存器 | stc89 | 看门狗与复位安全：主循环阻塞喂狗风险 | STC89 外设/寄存器速查表：主循环阻塞喂狗风险（STC89C58RD+ · R06-002） |
| [r06-stc89-periph-003.md](./r06-stc89-periph-003.md) | 外设/寄存器 | stc89 | 调度与实时性：协同式调度与状态机 | STC89 外设/寄存器速查表：协同式调度与状态机（STC89LE52RC（3.3V） · R06-003） |
| [r06-stc89-periph-004.md](./r06-stc89-periph-004.md) | 外设/寄存器 | stc89 | RTOS 内核与并发：定时器节拍与软件定时任务 | STC89 外设/寄存器速查表：定时器节拍与软件定时任务（STC89C52 最小系统板 · R06-004） |
| [r06-stc89-periph-005.md](./r06-stc89-periph-005.md) | 外设/寄存器 | stc89 | 中断优先级与响应：RTOS 中断优先级上限 | STC89 外设/寄存器速查表：RTOS 中断优先级上限（STC89C52RC · R06-005） |
| [r06-stc89-periph-006.md](./r06-stc89-periph-006.md) | 外设/寄存器 | stc89 | 时钟树与定时源：低功耗模式时钟切换 | STC89 外设/寄存器速查表：低功耗模式时钟切换（STC89C51RC · R06-006） |
| [r06-stc89-periph-007.md](./r06-stc89-periph-007.md) | 外设/寄存器 | stc89 | 看门狗与复位安全：运行时看门狗托管 | STC89 外设/寄存器速查表：运行时看门狗托管（STC89C58RD+ · R06-007） |
| [r06-stc89-periph-008.md](./r06-stc89-periph-008.md) | 外设/寄存器 | stc89 | 调度与实时性：截止时间调度与可调度性分析 | STC89 外设/寄存器速查表：截止时间调度与可调度性分析（STC89LE52RC（3.3V） · R06-008） |
| [r06-stc89-periph-009.md](./r06-stc89-periph-009.md) | 外设/寄存器 | stc89 | RTOS 内核与并发：ISR 置标志到主循环处理 | STC89 外设/寄存器速查表：ISR 置标志到主循环处理（STC89C52 最小系统板 · R06-009） |
| [r06-stc89-periph-010.md](./r06-stc89-periph-010.md) | 外设/寄存器 | stc89 | 中断优先级与响应：看门狗与唤醒中断 | STC89 外设/寄存器速查表：看门狗与唤醒中断（STC89C52RC · R06-010） |
| [r06-stc89-periph-011.md](./r06-stc89-periph-011.md) | 外设/寄存器 | stc89 | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | STC89 外设/寄存器速查表：时钟精度与 RTOS tick 漂移（STC89C51RC · R06-011） |
| [r06-stc89-periph-012.md](./r06-stc89-periph-012.md) | 外设/寄存器 | stc89 | 看门狗与复位安全：看门狗重载与配置寄存器 | STC89 外设/寄存器速查表：看门狗重载与配置寄存器（STC89C58RD+ · R06-012） |
| [r06-stc89-wiring-001.md](./r06-stc89-wiring-001.md) | 模块接线 | stc89 | 调度与实时性：中断屏蔽与任务隔离 | STC89 模块接线速查表：中断屏蔽与任务隔离（STC89C58RD+ · R06-001） |
| [r06-stc89-wiring-002.md](./r06-stc89-wiring-002.md) | 模块接线 | stc89 | RTOS 内核与并发：前后台事件标志与临界区 | STC89 模块接线速查表：前后台事件标志与临界区（STC89LE52RC（3.3V） · R06-002） |
| [r06-stc89-wiring-003.md](./r06-stc89-wiring-003.md) | 模块接线 | stc89 | 中断优先级与响应：中断优先级反转与屏蔽 | STC89 模块接线速查表：中断优先级反转与屏蔽（STC89C52 最小系统板 · R06-003） |
| [r06-stc89-wiring-004.md](./r06-stc89-wiring-004.md) | 模块接线 | stc89 | 时钟树与定时源：RTC 日历与闹钟唤醒 | STC89 模块接线速查表：RTC 日历与闹钟唤醒（STC89C52RC · R06-004） |
| [r06-stc89-wiring-005.md](./r06-stc89-wiring-005.md) | 模块接线 | stc89 | 看门狗与复位安全：看门狗控制/重载寄存器 | STC89 模块接线速查表：看门狗控制/重载寄存器（STC89C51RC · R06-005） |
| [r06-stc89-toolchain-001.md](./r06-stc89-toolchain-001.md) | 工具链命令 | stc89 | 调度与实时性：节拍抖动测量方法 | STC89 工具链命令速查表：节拍抖动测量方法（STC89LE52RC（3.3V） · R06-001） |
| [r06-stc89-toolchain-002.md](./r06-stc89-toolchain-002.md) | 工具链命令 | stc89 | RTOS 内核与并发：前后台任务通信与标志 | STC89 工具链命令速查表：前后台任务通信与标志（STC89C52 最小系统板 · R06-002） |
| [r06-stc89-toolchain-003.md](./r06-stc89-toolchain-003.md) | 工具链命令 | stc89 | 中断优先级与响应：异常复位与程序卡死定位 | STC89 工具链命令速查表：异常复位与程序卡死定位（STC89C52RC · R06-003） |
| [r06-stc89-toolchain-004.md](./r06-stc89-toolchain-004.md) | 工具链命令 | stc89 | 时钟树与定时源：外部 32.768 kHz 晶振 | STC89 工具链命令速查表：外部 32.768 kHz 晶振（STC89C51RC · R06-004） |
| [r06-stc89-toolchain-005.md](./r06-stc89-toolchain-005.md) | 工具链命令 | stc89 | 看门狗与复位安全：看门狗与 Bootloader 交接 | STC89 工具链命令速查表：看门狗与 Bootloader 交接（STC89C58RD+ · R06-005） |
| [r06-stc89-toolchain-006.md](./r06-stc89-toolchain-006.md) | 工具链命令 | stc89 | 调度与实时性：优先级天花板协议 | STC89 工具链命令速查表：优先级天花板协议（STC89LE52RC（3.3V） · R06-006） |
| [r06-stc89-toolchain-007.md](./r06-stc89-toolchain-007.md) | 工具链命令 | stc89 | RTOS 内核与并发：中断与主循环共享变量安全规则 | STC89 工具链命令速查表：中断与主循环共享变量安全规则（STC89C52 最小系统板 · R06-007） |
| [r06-stc89-toolchain-008.md](./r06-stc89-toolchain-008.md) | 工具链命令 | stc89 | 中断优先级与响应：中断优先级寄存器与抢占 | STC89 工具链命令速查表：中断优先级寄存器与抢占（STC89C52RC · R06-008） |
| [r06-stc89-toolchain-009.md](./r06-stc89-toolchain-009.md) | 工具链命令 | stc89 | 时钟树与定时源：PLL 倍频与分频配置 | STC89 工具链命令速查表：PLL 倍频与分频配置（STC89C51RC · R06-009） |
| [r06-stc89-error-001.md](./r06-stc89-error-001.md) | 错误码 | stc89 | 中断优先级与响应：串口接收中断与环形缓冲 | STC89 错误码速查表：串口接收中断与环形缓冲（STC89C52 最小系统板 · R06-001） |
| [r06-stc89-error-002.md](./r06-stc89-error-002.md) | 错误码 | stc89 | 时钟树与定时源：内部 RC 时钟校准 | STC89 错误码速查表：内部 RC 时钟校准（STC89C52RC · R06-002） |
| [r06-stc89-error-003.md](./r06-stc89-error-003.md) | 错误码 | stc89 | 看门狗与复位安全：看门狗复位后的状态恢复 | STC89 错误码速查表：看门狗复位后的状态恢复（STC89C51RC · R06-003） |
| [r06-stc89-error-004.md](./r06-stc89-error-004.md) | 错误码 | stc89 | 调度与实时性：调度追踪与运行统计 | STC89 错误码速查表：调度追踪与运行统计（STC89C58RD+ · R06-004） |
| [r06-stc89-error-005.md](./r06-stc89-error-005.md) | 错误码 | stc89 | RTOS 内核与并发：前后台任务拆分与优先级规划 | STC89 错误码速查表：前后台任务拆分与优先级规划（STC89LE52RC（3.3V） · R06-005） |
| [r06-stc89-error-006.md](./r06-stc89-error-006.md) | 错误码 | stc89 | 中断优先级与响应：两级/四级中断优先级配置 | STC89 错误码速查表：两级/四级中断优先级配置（STC89C52 最小系统板 · R06-006） |
| [r06-stc89-error-007.md](./r06-stc89-error-007.md) | 错误码 | stc89 | 时钟树与定时源：机器周期与定时器时钟换算 | STC89 错误码速查表：机器周期与定时器时钟换算（STC89C52RC · R06-007） |
| [r06-stc89-api-001.md](./r06-stc89-api-001.md) | API 对照 | stc89 | 时钟树与定时源：时钟门控与外设使能 | STC89 API 对照速查表：时钟门控与外设使能（STC89C52RC · R06-001） |
| [r06-stc89-api-002.md](./r06-stc89-api-002.md) | API 对照 | stc89 | 看门狗与复位安全：看门狗超时与睡眠唤醒 | STC89 API 对照速查表：看门狗超时与睡眠唤醒（STC89C51RC · R06-002） |
| [r06-stc89-api-003.md](./r06-stc89-api-003.md) | API 对照 | stc89 | 调度与实时性：优先级与节拍实验方法 | STC89 API 对照速查表：优先级与节拍实验方法（STC89C58RD+ · R06-003） |
| [r06-stc89-api-004.md](./r06-stc89-api-004.md) | API 对照 | stc89 | RTOS 内核与并发：状态机与协作式任务模型 | STC89 API 对照速查表：状态机与协作式任务模型（STC89LE52RC（3.3V） · R06-004） |
| [r06-stc89-api-005.md](./r06-stc89-api-005.md) | API 对照 | stc89 | 中断优先级与响应：共享中断与中断风暴 | STC89 API 对照速查表：共享中断与中断风暴（STC89C52 最小系统板 · R06-005） |
| [r06-stc89-api-006.md](./r06-stc89-api-006.md) | API 对照 | stc89 | 时钟树与定时源：时钟树初始化顺序与回读 | STC89 API 对照速查表：时钟树初始化顺序与回读（STC89C52RC · R06-006） |
| [r06-stc89-porting-001.md](./r06-stc89-porting-001.md) | 移植/验证 | stc89 | RTOS 内核与并发：单核任务时间片与节拍分配 | STC89 移植/验证速查表：从 经典 8051 迁到 STC89——单核任务时间片与节拍分配（经典 8051 → STC89 · R06-001） |
| [r06-stc89-porting-002.md](./r06-stc89-porting-002.md) | 移植/验证 | stc89 | 中断优先级与响应：GIC 中断分发与亲和 | STC89 移植/验证速查表：从 STC15 迁到 STC89——GIC 中断分发与亲和（STC15 → STC89 · R06-002） |
| [r06-stc89-porting-003.md](./r06-stc89-porting-003.md) | 移植/验证 | stc89 | 时钟树与定时源：时钟模式与掉电功耗权衡 | STC89 移植/验证速查表：从 STC8 迁到 STC89——时钟模式与掉电功耗权衡（STC8 → STC89 · R06-003） |
| [r06-stc89-porting-004.md](./r06-stc89-porting-004.md) | 移植/验证 | stc89 | 看门狗与复位安全：STC WDT_CONTR 喂狗 | STC89 移植/验证速查表：从 经典 8051 迁到 STC89——STC WDT_CONTR 喂狗（经典 8051 → STC89 · R06-004） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 250 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 5 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 50 |
| EEPROM/NVS 配置存储（`eeprom`） | 48 |
| OTA/DFU/IAP 固件升级（`ota`） | 50 |
| 分区表与启动布局（`partition`） | 51 |
| 文件系统与掉电一致性（`filesystem`） | 51 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| classic51 | 45 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 7、错误码 5、API 对照 4、移植/验证 4 |
| stc89 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 5、工具链命令 9、错误码 7、API 对照 6、移植/验证 4 |
| stc15 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 6、工具链命令 9、错误码 7、API 对照 5、移植/验证 4 |
| stc8 | 65 | 引脚映射 15、外设/寄存器 15、模块接线 6、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| mcs51-toolchain | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 3、移植/验证 3 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-classic51-pinout-001.md](./r07-classic51-pinout-001.md) | 引脚映射 | classic51 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 经典 8051 引脚映射速查表：SPI NOR 读 JEDEC ID（AT89S51 · R07-001） |
| [r07-classic51-pinout-002.md](./r07-classic51-pinout-002.md) | 引脚映射 | classic51 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 经典 8051 引脚映射速查表：AT24C 外置 EEPROM 页写（AT89C51 · R07-002） |
| [r07-classic51-pinout-003.md](./r07-classic51-pinout-003.md) | 引脚映射 | classic51 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 经典 8051 引脚映射速查表：A/B 双分区 OTA（AT89S52（8052 兼容） · R07-003） |
| [r07-classic51-pinout-004.md](./r07-classic51-pinout-004.md) | 引脚映射 | classic51 | 分区表与启动布局：CODE/IAP 地址布局 | 经典 8051 引脚映射速查表：CODE/IAP 地址布局（8051 最小系统板 · R07-004） |
| [r07-classic51-pinout-005.md](./r07-classic51-pinout-005.md) | 引脚映射 | classic51 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 经典 8051 引脚映射速查表：LittleFS 挂载与恢复（AT89S8253 · R07-005） |
| [r07-classic51-pinout-006.md](./r07-classic51-pinout-006.md) | 引脚映射 | classic51 | Flash 读写与擦除：QSPI 四线模式与模式位 | 经典 8051 引脚映射速查表：QSPI 四线模式与模式位（AT89S51 · R07-006） |
| [r07-classic51-pinout-007.md](./r07-classic51-pinout-007.md) | 引脚映射 | classic51 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 经典 8051 引脚映射速查表：ACK 轮询与超时（AT89C51 · R07-007） |
| [r07-classic51-pinout-008.md](./r07-classic51-pinout-008.md) | 引脚映射 | classic51 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 经典 8051 引脚映射速查表：OTA 回滚与确认标志（AT89S52（8052 兼容） · R07-008） |
| [r07-classic51-pinout-009.md](./r07-classic51-pinout-009.md) | 引脚映射 | classic51 | 分区表与启动布局：CODE/IAP/参数区布局 | 经典 8051 引脚映射速查表：CODE/IAP/参数区布局（8051 最小系统板 · R07-009） |
| [r07-classic51-pinout-010.md](./r07-classic51-pinout-010.md) | 引脚映射 | classic51 | 文件系统与掉电一致性：Petit FatFs 选型 | 经典 8051 引脚映射速查表：Petit FatFs 选型（AT89S8253 · R07-010） |
| [r07-classic51-periph-001.md](./r07-classic51-periph-001.md) | 外设/寄存器 | classic51 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 经典 8051 外设/寄存器速查表：USB DFU 升级（AT89C51 · R07-001） |
| [r07-classic51-periph-002.md](./r07-classic51-periph-002.md) | 外设/寄存器 | classic51 | 分区表与启动布局：复位向量与 IAP 标志 | 经典 8051 外设/寄存器速查表：复位向量与 IAP 标志（AT89S52（8052 兼容） · R07-002） |
| [r07-classic51-periph-003.md](./r07-classic51-periph-003.md) | 外设/寄存器 | classic51 | 文件系统与掉电一致性：无片内文件系统与外置存储 | 经典 8051 外设/寄存器速查表：无片内文件系统与外置存储（8051 最小系统板 · R07-003） |
| [r07-classic51-periph-004.md](./r07-classic51-periph-004.md) | 外设/寄存器 | classic51 | Flash 读写与擦除：写保护与状态寄存器 | 经典 8051 外设/寄存器速查表：写保护与状态寄存器（AT89S8253 · R07-004） |
| [r07-classic51-periph-005.md](./r07-classic51-periph-005.md) | 外设/寄存器 | classic51 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 经典 8051 外设/寄存器速查表：I2C 地址偏移与 A2-A0（AT89S51 · R07-005） |
| [r07-classic51-periph-006.md](./r07-classic51-periph-006.md) | 外设/寄存器 | classic51 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 经典 8051 外设/寄存器速查表：UART IAP 升级（AT89C51 · R07-006） |
| [r07-classic51-periph-007.md](./r07-classic51-periph-007.md) | 外设/寄存器 | classic51 | 分区表与启动布局：A/B 应用分区 | 经典 8051 外设/寄存器速查表：A/B 应用分区（AT89S52（8052 兼容） · R07-007） |
| [r07-classic51-periph-008.md](./r07-classic51-periph-008.md) | 外设/寄存器 | classic51 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 经典 8051 外设/寄存器速查表：外置 Flash 坏块管理（8051 最小系统板 · R07-008） |
| [r07-classic51-periph-009.md](./r07-classic51-periph-009.md) | 外设/寄存器 | classic51 | Flash 读写与擦除：XIP 与内存映射 | 经典 8051 外设/寄存器速查表：XIP 与内存映射（AT89S8253 · R07-009） |
| [r07-classic51-periph-010.md](./r07-classic51-periph-010.md) | 外设/寄存器 | classic51 | EEPROM/NVS 配置存储：片内 IAP/EEPROM 配置块 | 经典 8051 外设/寄存器速查表：片内 IAP/EEPROM 配置块（AT89S51 · R07-010） |
| [r07-classic51-wiring-001.md](./r07-classic51-wiring-001.md) | 模块接线 | classic51 | 文件系统与掉电一致性：临时文件写后替换 | 经典 8051 模块接线速查表：临时文件写后替换（AT89S52（8052 兼容） · R07-001） |
| [r07-classic51-wiring-002.md](./r07-classic51-wiring-002.md) | 模块接线 | classic51 | Flash 读写与擦除：双 Bank 交换与回滚 | 经典 8051 模块接线速查表：双 Bank 交换与回滚（8051 最小系统板 · R07-002） |
| [r07-classic51-wiring-003.md](./r07-classic51-wiring-003.md) | 模块接线 | classic51 | EEPROM/NVS 配置存储：配置扇区双备份与轮换 | 经典 8051 模块接线速查表：配置扇区双备份与轮换（AT89S8253 · R07-003） |
| [r07-classic51-wiring-004.md](./r07-classic51-wiring-004.md) | 模块接线 | classic51 | OTA/DFU/IAP 固件升级：串口 ISP 冷启动下载 | 经典 8051 模块接线速查表：串口 ISP 冷启动下载（AT89S51 · R07-004） |
| [r07-classic51-wiring-005.md](./r07-classic51-wiring-005.md) | 模块接线 | classic51 | 分区表与启动布局：链接脚本与 Flash 偏移 | 经典 8051 模块接线速查表：链接脚本与 Flash 偏移（AT89C51 · R07-005） |
| [r07-classic51-toolchain-001.md](./r07-classic51-toolchain-001.md) | 工具链命令 | classic51 | EEPROM/NVS 配置存储：IAP/EEPROM 写前擦除策略 | 经典 8051 工具链命令速查表：IAP/EEPROM 写前擦除策略（8051 最小系统板 · R07-001） |
| [r07-classic51-toolchain-002.md](./r07-classic51-toolchain-002.md) | 工具链命令 | classic51 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 经典 8051 工具链命令速查表：Bootloader 自身升级（AT89S8253 · R07-002） |
| [r07-classic51-toolchain-003.md](./r07-classic51-toolchain-003.md) | 工具链命令 | classic51 | 分区表与启动布局：参数页双备份 | 经典 8051 工具链命令速查表：参数页双备份（AT89S51 · R07-003） |
| [r07-classic51-toolchain-004.md](./r07-classic51-toolchain-004.md) | 工具链命令 | classic51 | 文件系统与掉电一致性：外置存储初始化排查 | 经典 8051 工具链命令速查表：外置存储初始化排查（AT89C51 · R07-004） |
| [r07-classic51-toolchain-005.md](./r07-classic51-toolchain-005.md) | 工具链命令 | classic51 | Flash 读写与擦除：SPI 时序与上拉 | 经典 8051 工具链命令速查表：SPI 时序与上拉（AT89S52（8052 兼容） · R07-005） |
| [r07-classic51-toolchain-006.md](./r07-classic51-toolchain-006.md) | 工具链命令 | classic51 | EEPROM/NVS 配置存储：掉电配置原子写 | 经典 8051 工具链命令速查表：掉电配置原子写（8051 最小系统板 · R07-006） |
| [r07-classic51-toolchain-007.md](./r07-classic51-toolchain-007.md) | 工具链命令 | classic51 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 经典 8051 工具链命令速查表：升级状态机与断电恢复（AT89S8253 · R07-007） |
| [r07-classic51-error-001.md](./r07-classic51-error-001.md) | 错误码 | classic51 | 分区表与启动布局：分区标签命名 | 经典 8051 错误码速查表：分区标签命名（AT89S8253 · R07-001） |
| [r07-classic51-error-002.md](./r07-classic51-error-002.md) | 错误码 | classic51 | 文件系统与掉电一致性：磨损均衡与块分配 | 经典 8051 错误码速查表：磨损均衡与块分配（AT89S51 · R07-002） |
| [r07-classic51-error-003.md](./r07-classic51-error-003.md) | 错误码 | classic51 | Flash 读写与擦除：容量识别与 0x9F 命令 | 经典 8051 错误码速查表：容量识别与 0x9F 命令（AT89C51 · R07-003） |
| [r07-classic51-error-004.md](./r07-classic51-error-004.md) | 错误码 | classic51 | EEPROM/NVS 配置存储：配置版本迁移 | 经典 8051 错误码速查表：配置版本迁移（AT89S52（8052 兼容） · R07-004） |
| [r07-classic51-error-005.md](./r07-classic51-error-005.md) | 错误码 | classic51 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 经典 8051 错误码速查表：升级前后配置保留（8051 最小系统板 · R07-005） |
| [r07-classic51-api-001.md](./r07-classic51-api-001.md) | API 对照 | classic51 | Flash 读写与擦除：Flash 寿命与数据保持 | 经典 8051 API 对照速查表：Flash 寿命与数据保持（AT89S51 · R07-001） |
| [r07-classic51-api-002.md](./r07-classic51-api-002.md) | API 对照 | classic51 | EEPROM/NVS 配置存储：配置区对齐与填充 | 经典 8051 API 对照速查表：配置区对齐与填充（AT89C51 · R07-002） |
| [r07-classic51-api-003.md](./r07-classic51-api-003.md) | API 对照 | classic51 | OTA/DFU/IAP 固件升级：升级日志与上报 | 经典 8051 API 对照速查表：升级日志与上报（AT89S52（8052 兼容） · R07-003） |
| [r07-classic51-api-004.md](./r07-classic51-api-004.md) | API 对照 | classic51 | 分区表与启动布局：FATFS 分区对齐 | 经典 8051 API 对照速查表：FATFS 分区对齐（8051 最小系统板 · R07-004） |
| [r07-classic51-porting-001.md](./r07-classic51-porting-001.md) | 移植/验证 | classic51 | OTA/DFU/IAP 固件升级：密文固件与解密 | 经典 8051 移植/验证速查表：从 8051 工具链与下载 迁到 经典 8051——密文固件与解密（8051 工具链与下载 → 经典 8051 · R07-001） |
| [r07-classic51-porting-002.md](./r07-classic51-porting-002.md) | 移植/验证 | classic51 | 分区表与启动布局：链接脚本与存储类型布局 | 经典 8051 移植/验证速查表：从 STC8 迁到 经典 8051——链接脚本与存储类型布局（STC8 → 经典 8051 · R07-002） |
| [r07-classic51-porting-003.md](./r07-classic51-porting-003.md) | 移植/验证 | classic51 | 文件系统与掉电一致性：分区格式化 | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——分区格式化（STC15 → 经典 8051 · R07-003） |
| [r07-classic51-porting-004.md](./r07-classic51-porting-004.md) | 移植/验证 | classic51 | Flash 读写与擦除：量产烧录与校验 | 经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——量产烧录与校验（STC89 → 经典 8051 · R07-004） |
| [r07-mcs51-toolchain-pinout-001.md](./r07-mcs51-toolchain-pinout-001.md) | 引脚映射 | mcs51-toolchain | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 8051 工具链与下载 引脚映射速查表：SPI NOR 读 JEDEC ID（SDCC 4.4.0 + stcgal 1.6 · R07-001） |
| [r07-mcs51-toolchain-pinout-002.md](./r07-mcs51-toolchain-pinout-002.md) | 引脚映射 | mcs51-toolchain | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 8051 工具链与下载 引脚映射速查表：AT24C 外置 EEPROM 页写（Keil C51 + STC-ISP · R07-002） |
| [r07-mcs51-toolchain-pinout-003.md](./r07-mcs51-toolchain-pinout-003.md) | 引脚映射 | mcs51-toolchain | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 8051 工具链与下载 引脚映射速查表：A/B 双分区 OTA（STC-ISP v6.9x（UART/USB 冷启动下载） · R07-003） |
| [r07-mcs51-toolchain-pinout-004.md](./r07-mcs51-toolchain-pinout-004.md) | 引脚映射 | mcs51-toolchain | 分区表与启动布局：CODE/IAP 地址布局 | 8051 工具链与下载 引脚映射速查表：CODE/IAP 地址布局（uCsim s51 仿真 · R07-004） |
| [r07-mcs51-toolchain-pinout-005.md](./r07-mcs51-toolchain-pinout-005.md) | 引脚映射 | mcs51-toolchain | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 8051 工具链与下载 引脚映射速查表：LittleFS 挂载与恢复（AT89 ISP 下载器 · R07-005） |
| [r07-mcs51-toolchain-pinout-006.md](./r07-mcs51-toolchain-pinout-006.md) | 引脚映射 | mcs51-toolchain | Flash 读写与擦除：QSPI 四线模式与模式位 | 8051 工具链与下载 引脚映射速查表：QSPI 四线模式与模式位（SDCC 4.4.0 + stcgal 1.6 · R07-006） |
| [r07-mcs51-toolchain-periph-001.md](./r07-mcs51-toolchain-periph-001.md) | 外设/寄存器 | mcs51-toolchain | OTA/DFU/IAP 固件升级：USB DFU 升级 | 8051 工具链与下载 外设/寄存器速查表：USB DFU 升级（Keil C51 + STC-ISP · R07-001） |
| [r07-mcs51-toolchain-periph-002.md](./r07-mcs51-toolchain-periph-002.md) | 外设/寄存器 | mcs51-toolchain | 分区表与启动布局：复位向量与 IAP 标志 | 8051 工具链与下载 外设/寄存器速查表：复位向量与 IAP 标志（STC-ISP v6.9x（UART/USB 冷启动下载） · R07-002） |
| [r07-mcs51-toolchain-periph-003.md](./r07-mcs51-toolchain-periph-003.md) | 外设/寄存器 | mcs51-toolchain | 文件系统与掉电一致性：无片内文件系统与外置存储 | 8051 工具链与下载 外设/寄存器速查表：无片内文件系统与外置存储（uCsim s51 仿真 · R07-003） |
| [r07-mcs51-toolchain-periph-004.md](./r07-mcs51-toolchain-periph-004.md) | 外设/寄存器 | mcs51-toolchain | Flash 读写与擦除：写保护与状态寄存器 | 8051 工具链与下载 外设/寄存器速查表：写保护与状态寄存器（AT89 ISP 下载器 · R07-004） |
| [r07-mcs51-toolchain-periph-005.md](./r07-mcs51-toolchain-periph-005.md) | 外设/寄存器 | mcs51-toolchain | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 8051 工具链与下载 外设/寄存器速查表：I2C 地址偏移与 A2-A0（SDCC 4.4.0 + stcgal 1.6 · R07-005） |
| [r07-mcs51-toolchain-periph-006.md](./r07-mcs51-toolchain-periph-006.md) | 外设/寄存器 | mcs51-toolchain | OTA/DFU/IAP 固件升级：UART IAP 升级 | 8051 工具链与下载 外设/寄存器速查表：UART IAP 升级（Keil C51 + STC-ISP · R07-006） |
| [r07-mcs51-toolchain-wiring-001.md](./r07-mcs51-toolchain-wiring-001.md) | 模块接线 | mcs51-toolchain | 文件系统与掉电一致性：临时文件写后替换 | 8051 工具链与下载 模块接线速查表：临时文件写后替换（STC-ISP v6.9x（UART/USB 冷启动下载） · R07-001） |
| [r07-mcs51-toolchain-wiring-002.md](./r07-mcs51-toolchain-wiring-002.md) | 模块接线 | mcs51-toolchain | Flash 读写与擦除：双 Bank 交换与回滚 | 8051 工具链与下载 模块接线速查表：双 Bank 交换与回滚（uCsim s51 仿真 · R07-002） |
| [r07-mcs51-toolchain-wiring-003.md](./r07-mcs51-toolchain-wiring-003.md) | 模块接线 | mcs51-toolchain | EEPROM/NVS 配置存储：配置扇区双备份与轮换 | 8051 工具链与下载 模块接线速查表：配置扇区双备份与轮换（AT89 ISP 下载器 · R07-003） |
| [r07-mcs51-toolchain-toolchain-001.md](./r07-mcs51-toolchain-toolchain-001.md) | 工具链命令 | mcs51-toolchain | EEPROM/NVS 配置存储：IAP/EEPROM 写前擦除策略 | 8051 工具链与下载 工具链命令速查表：IAP/EEPROM 写前擦除策略（uCsim s51 仿真 · R07-001） |
| [r07-mcs51-toolchain-toolchain-002.md](./r07-mcs51-toolchain-toolchain-002.md) | 工具链命令 | mcs51-toolchain | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 8051 工具链与下载 工具链命令速查表：Bootloader 自身升级（AT89 ISP 下载器 · R07-002） |
| [r07-mcs51-toolchain-toolchain-003.md](./r07-mcs51-toolchain-toolchain-003.md) | 工具链命令 | mcs51-toolchain | 分区表与启动布局：参数页双备份 | 8051 工具链与下载 工具链命令速查表：参数页双备份（SDCC 4.4.0 + stcgal 1.6 · R07-003） |
| [r07-mcs51-toolchain-toolchain-004.md](./r07-mcs51-toolchain-toolchain-004.md) | 工具链命令 | mcs51-toolchain | 文件系统与掉电一致性：外置存储初始化排查 | 8051 工具链与下载 工具链命令速查表：外置存储初始化排查（Keil C51 + STC-ISP · R07-004） |
| [r07-mcs51-toolchain-toolchain-005.md](./r07-mcs51-toolchain-toolchain-005.md) | 工具链命令 | mcs51-toolchain | Flash 读写与擦除：SPI 时序与上拉 | 8051 工具链与下载 工具链命令速查表：SPI 时序与上拉（STC-ISP v6.9x（UART/USB 冷启动下载） · R07-005） |
| [r07-mcs51-toolchain-error-001.md](./r07-mcs51-toolchain-error-001.md) | 错误码 | mcs51-toolchain | 分区表与启动布局：分区标签命名 | 8051 工具链与下载 错误码速查表：分区标签命名（AT89 ISP 下载器 · R07-001） |
| [r07-mcs51-toolchain-error-002.md](./r07-mcs51-toolchain-error-002.md) | 错误码 | mcs51-toolchain | 文件系统与掉电一致性：磨损均衡与块分配 | 8051 工具链与下载 错误码速查表：磨损均衡与块分配（SDCC 4.4.0 + stcgal 1.6 · R07-002） |
| [r07-mcs51-toolchain-error-003.md](./r07-mcs51-toolchain-error-003.md) | 错误码 | mcs51-toolchain | Flash 读写与擦除：容量识别与 0x9F 命令 | 8051 工具链与下载 错误码速查表：容量识别与 0x9F 命令（Keil C51 + STC-ISP · R07-003） |
| [r07-mcs51-toolchain-error-004.md](./r07-mcs51-toolchain-error-004.md) | 错误码 | mcs51-toolchain | EEPROM/NVS 配置存储：配置版本迁移 | 8051 工具链与下载 错误码速查表：配置版本迁移（STC-ISP v6.9x（UART/USB 冷启动下载） · R07-004） |
| [r07-mcs51-toolchain-api-001.md](./r07-mcs51-toolchain-api-001.md) | API 对照 | mcs51-toolchain | Flash 读写与擦除：Flash 寿命与数据保持 | 8051 工具链与下载 API 对照速查表：Flash 寿命与数据保持（SDCC 4.4.0 + stcgal 1.6 · R07-001） |
| [r07-mcs51-toolchain-api-002.md](./r07-mcs51-toolchain-api-002.md) | API 对照 | mcs51-toolchain | EEPROM/NVS 配置存储：配置区对齐与填充 | 8051 工具链与下载 API 对照速查表：配置区对齐与填充（Keil C51 + STC-ISP · R07-002） |
| [r07-mcs51-toolchain-api-003.md](./r07-mcs51-toolchain-api-003.md) | API 对照 | mcs51-toolchain | OTA/DFU/IAP 固件升级：升级日志与上报 | 8051 工具链与下载 API 对照速查表：升级日志与上报（STC-ISP v6.9x（UART/USB 冷启动下载） · R07-003） |
| [r07-mcs51-toolchain-porting-001.md](./r07-mcs51-toolchain-porting-001.md) | 移植/验证 | mcs51-toolchain | OTA/DFU/IAP 固件升级：密文固件与解密 | 8051 工具链与下载 移植/验证速查表：从 STC89 迁到 8051 工具链与下载——密文固件与解密（STC89 → 8051 工具链与下载 · R07-001） |
| [r07-mcs51-toolchain-porting-002.md](./r07-mcs51-toolchain-porting-002.md) | 移植/验证 | mcs51-toolchain | 分区表与启动布局：链接脚本与存储类型布局 | 8051 工具链与下载 移植/验证速查表：从 STC89 迁到 8051 工具链与下载——链接脚本与存储类型布局（STC89 → 8051 工具链与下载 · R07-002） |
| [r07-mcs51-toolchain-porting-003.md](./r07-mcs51-toolchain-porting-003.md) | 移植/验证 | mcs51-toolchain | 文件系统与掉电一致性：分区格式化 | 8051 工具链与下载 移植/验证速查表：从 STC8 迁到 8051 工具链与下载——分区格式化（STC8 → 8051 工具链与下载 · R07-003） |
| [r07-stc15-pinout-001.md](./r07-stc15-pinout-001.md) | 引脚映射 | stc15 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STC15 引脚映射速查表：SPI NOR 读 JEDEC ID（STC15F2K60S2 · R07-001） |
| [r07-stc15-pinout-002.md](./r07-stc15-pinout-002.md) | 引脚映射 | stc15 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | STC15 引脚映射速查表：AT24C 外置 EEPROM 页写（STC15W4K58S4 · R07-002） |
| [r07-stc15-pinout-003.md](./r07-stc15-pinout-003.md) | 引脚映射 | stc15 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STC15 引脚映射速查表：A/B 双分区 OTA（STC15W408AS · R07-003） |
| [r07-stc15-pinout-004.md](./r07-stc15-pinout-004.md) | 引脚映射 | stc15 | 分区表与启动布局：CODE/IAP 地址布局 | STC15 引脚映射速查表：CODE/IAP 地址布局（STC15F104W · R07-004） |
| [r07-stc15-pinout-005.md](./r07-stc15-pinout-005.md) | 引脚映射 | stc15 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STC15 引脚映射速查表：LittleFS 挂载与恢复（STC15W204S · R07-005） |
| [r07-stc15-pinout-006.md](./r07-stc15-pinout-006.md) | 引脚映射 | stc15 | Flash 读写与擦除：QSPI 四线模式与模式位 | STC15 引脚映射速查表：QSPI 四线模式与模式位（STC15F2K60S2 · R07-006） |
| [r07-stc15-pinout-007.md](./r07-stc15-pinout-007.md) | 引脚映射 | stc15 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STC15 引脚映射速查表：ACK 轮询与超时（STC15W4K58S4 · R07-007） |
| [r07-stc15-pinout-008.md](./r07-stc15-pinout-008.md) | 引脚映射 | stc15 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STC15 引脚映射速查表：OTA 回滚与确认标志（STC15W408AS · R07-008） |
| [r07-stc15-pinout-009.md](./r07-stc15-pinout-009.md) | 引脚映射 | stc15 | 分区表与启动布局：CODE/IAP/参数区布局 | STC15 引脚映射速查表：CODE/IAP/参数区布局（STC15F104W · R07-009） |
| [r07-stc15-pinout-010.md](./r07-stc15-pinout-010.md) | 引脚映射 | stc15 | 文件系统与掉电一致性：Petit FatFs 选型 | STC15 引脚映射速查表：Petit FatFs 选型（STC15W204S · R07-010） |
| [r07-stc15-pinout-011.md](./r07-stc15-pinout-011.md) | 引脚映射 | stc15 | Flash 读写与擦除：擦除粒度与页编程 | STC15 引脚映射速查表：擦除粒度与页编程（STC15F2K60S2 · R07-011） |
| [r07-stc15-pinout-012.md](./r07-stc15-pinout-012.md) | 引脚映射 | stc15 | EEPROM/NVS 配置存储：WP 写保护引脚 | STC15 引脚映射速查表：WP 写保护引脚（STC15W4K58S4 · R07-012） |
| [r07-stc15-periph-001.md](./r07-stc15-periph-001.md) | 外设/寄存器 | stc15 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STC15 外设/寄存器速查表：USB DFU 升级（STC15W4K58S4 · R07-001） |
| [r07-stc15-periph-002.md](./r07-stc15-periph-002.md) | 外设/寄存器 | stc15 | 分区表与启动布局：复位向量与 IAP 标志 | STC15 外设/寄存器速查表：复位向量与 IAP 标志（STC15W408AS · R07-002） |
| [r07-stc15-periph-003.md](./r07-stc15-periph-003.md) | 外设/寄存器 | stc15 | 文件系统与掉电一致性：无片内文件系统与外置存储 | STC15 外设/寄存器速查表：无片内文件系统与外置存储（STC15F104W · R07-003） |
| [r07-stc15-periph-004.md](./r07-stc15-periph-004.md) | 外设/寄存器 | stc15 | Flash 读写与擦除：写保护与状态寄存器 | STC15 外设/寄存器速查表：写保护与状态寄存器（STC15W204S · R07-004） |
| [r07-stc15-periph-005.md](./r07-stc15-periph-005.md) | 外设/寄存器 | stc15 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STC15 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STC15F2K60S2 · R07-005） |
| [r07-stc15-periph-006.md](./r07-stc15-periph-006.md) | 外设/寄存器 | stc15 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STC15 外设/寄存器速查表：UART IAP 升级（STC15W4K58S4 · R07-006） |
| [r07-stc15-periph-007.md](./r07-stc15-periph-007.md) | 外设/寄存器 | stc15 | 分区表与启动布局：A/B 应用分区 | STC15 外设/寄存器速查表：A/B 应用分区（STC15W408AS · R07-007） |
| [r07-stc15-periph-008.md](./r07-stc15-periph-008.md) | 外设/寄存器 | stc15 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STC15 外设/寄存器速查表：外置 Flash 坏块管理（STC15F104W · R07-008） |
| [r07-stc15-periph-009.md](./r07-stc15-periph-009.md) | 外设/寄存器 | stc15 | Flash 读写与擦除：XIP 与内存映射 | STC15 外设/寄存器速查表：XIP 与内存映射（STC15W204S · R07-009） |
| [r07-stc15-periph-010.md](./r07-stc15-periph-010.md) | 外设/寄存器 | stc15 | EEPROM/NVS 配置存储：片内 IAP/EEPROM 配置块 | STC15 外设/寄存器速查表：片内 IAP/EEPROM 配置块（STC15F2K60S2 · R07-010） |
| [r07-stc15-periph-011.md](./r07-stc15-periph-011.md) | 外设/寄存器 | stc15 | OTA/DFU/IAP 固件升级：ISP/IAP 双区引导 | STC15 外设/寄存器速查表：ISP/IAP 双区引导（STC15W4K58S4 · R07-011） |
| [r07-stc15-periph-012.md](./r07-stc15-periph-012.md) | 外设/寄存器 | stc15 | 分区表与启动布局：存储数据分区 | STC15 外设/寄存器速查表：存储数据分区（STC15W408AS · R07-012） |
| [r07-stc15-wiring-001.md](./r07-stc15-wiring-001.md) | 模块接线 | stc15 | 文件系统与掉电一致性：临时文件写后替换 | STC15 模块接线速查表：临时文件写后替换（STC15W408AS · R07-001） |
| [r07-stc15-wiring-002.md](./r07-stc15-wiring-002.md) | 模块接线 | stc15 | Flash 读写与擦除：双 Bank 交换与回滚 | STC15 模块接线速查表：双 Bank 交换与回滚（STC15F104W · R07-002） |
| [r07-stc15-wiring-003.md](./r07-stc15-wiring-003.md) | 模块接线 | stc15 | EEPROM/NVS 配置存储：配置扇区双备份与轮换 | STC15 模块接线速查表：配置扇区双备份与轮换（STC15W204S · R07-003） |
| [r07-stc15-wiring-004.md](./r07-stc15-wiring-004.md) | 模块接线 | stc15 | OTA/DFU/IAP 固件升级：串口 ISP 冷启动下载 | STC15 模块接线速查表：串口 ISP 冷启动下载（STC15F2K60S2 · R07-004） |
| [r07-stc15-wiring-005.md](./r07-stc15-wiring-005.md) | 模块接线 | stc15 | 分区表与启动布局：链接脚本与 Flash 偏移 | STC15 模块接线速查表：链接脚本与 Flash 偏移（STC15W4K58S4 · R07-005） |
| [r07-stc15-wiring-006.md](./r07-stc15-wiring-006.md) | 模块接线 | stc15 | 文件系统与掉电一致性：目录项与掉电恢复 | STC15 模块接线速查表：目录项与掉电恢复（STC15W408AS · R07-006） |
| [r07-stc15-toolchain-001.md](./r07-stc15-toolchain-001.md) | 工具链命令 | stc15 | EEPROM/NVS 配置存储：IAP/EEPROM 写前擦除策略 | STC15 工具链命令速查表：IAP/EEPROM 写前擦除策略（STC15F104W · R07-001） |
| [r07-stc15-toolchain-002.md](./r07-stc15-toolchain-002.md) | 工具链命令 | stc15 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STC15 工具链命令速查表：Bootloader 自身升级（STC15W204S · R07-002） |
| [r07-stc15-toolchain-003.md](./r07-stc15-toolchain-003.md) | 工具链命令 | stc15 | 分区表与启动布局：参数页双备份 | STC15 工具链命令速查表：参数页双备份（STC15F2K60S2 · R07-003） |
| [r07-stc15-toolchain-004.md](./r07-stc15-toolchain-004.md) | 工具链命令 | stc15 | 文件系统与掉电一致性：外置存储初始化排查 | STC15 工具链命令速查表：外置存储初始化排查（STC15W4K58S4 · R07-004） |
| [r07-stc15-toolchain-005.md](./r07-stc15-toolchain-005.md) | 工具链命令 | stc15 | Flash 读写与擦除：SPI 时序与上拉 | STC15 工具链命令速查表：SPI 时序与上拉（STC15W408AS · R07-005） |
| [r07-stc15-toolchain-006.md](./r07-stc15-toolchain-006.md) | 工具链命令 | stc15 | EEPROM/NVS 配置存储：掉电配置原子写 | STC15 工具链命令速查表：掉电配置原子写（STC15F104W · R07-006） |
| [r07-stc15-toolchain-007.md](./r07-stc15-toolchain-007.md) | 工具链命令 | stc15 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | STC15 工具链命令速查表：升级状态机与断电恢复（STC15W204S · R07-007） |
| [r07-stc15-toolchain-008.md](./r07-stc15-toolchain-008.md) | 工具链命令 | stc15 | 分区表与启动布局：扇区与分区边界对齐 | STC15 工具链命令速查表：扇区与分区边界对齐（STC15F2K60S2 · R07-008） |
| [r07-stc15-toolchain-009.md](./r07-stc15-toolchain-009.md) | 工具链命令 | stc15 | 文件系统与掉电一致性：空间不足与扩容 | STC15 工具链命令速查表：空间不足与扩容（STC15W4K58S4 · R07-009） |
| [r07-stc15-error-001.md](./r07-stc15-error-001.md) | 错误码 | stc15 | 分区表与启动布局：分区标签命名 | STC15 错误码速查表：分区标签命名（STC15W204S · R07-001） |
| [r07-stc15-error-002.md](./r07-stc15-error-002.md) | 错误码 | stc15 | 文件系统与掉电一致性：磨损均衡与块分配 | STC15 错误码速查表：磨损均衡与块分配（STC15F2K60S2 · R07-002） |
| [r07-stc15-error-003.md](./r07-stc15-error-003.md) | 错误码 | stc15 | Flash 读写与擦除：容量识别与 0x9F 命令 | STC15 错误码速查表：容量识别与 0x9F 命令（STC15W4K58S4 · R07-003） |
| [r07-stc15-error-004.md](./r07-stc15-error-004.md) | 错误码 | stc15 | EEPROM/NVS 配置存储：配置版本迁移 | STC15 错误码速查表：配置版本迁移（STC15W408AS · R07-004） |
| [r07-stc15-error-005.md](./r07-stc15-error-005.md) | 错误码 | stc15 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STC15 错误码速查表：升级前后配置保留（STC15F104W · R07-005） |
| [r07-stc15-error-006.md](./r07-stc15-error-006.md) | 错误码 | stc15 | 分区表与启动布局：分区容量计算 | STC15 错误码速查表：分区容量计算（STC15W204S · R07-006） |
| [r07-stc15-error-007.md](./r07-stc15-error-007.md) | 错误码 | stc15 | 文件系统与掉电一致性：文件系统块大小 | STC15 错误码速查表：文件系统块大小（STC15F2K60S2 · R07-007） |
| [r07-stc15-api-001.md](./r07-stc15-api-001.md) | API 对照 | stc15 | Flash 读写与擦除：Flash 寿命与数据保持 | STC15 API 对照速查表：Flash 寿命与数据保持（STC15F2K60S2 · R07-001） |
| [r07-stc15-api-002.md](./r07-stc15-api-002.md) | API 对照 | stc15 | EEPROM/NVS 配置存储：配置区对齐与填充 | STC15 API 对照速查表：配置区对齐与填充（STC15W4K58S4 · R07-002） |
| [r07-stc15-api-003.md](./r07-stc15-api-003.md) | API 对照 | stc15 | OTA/DFU/IAP 固件升级：升级日志与上报 | STC15 API 对照速查表：升级日志与上报（STC15W408AS · R07-003） |
| [r07-stc15-api-004.md](./r07-stc15-api-004.md) | API 对照 | stc15 | 分区表与启动布局：FATFS 分区对齐 | STC15 API 对照速查表：FATFS 分区对齐（STC15F104W · R07-004） |
| [r07-stc15-api-005.md](./r07-stc15-api-005.md) | API 对照 | stc15 | 文件系统与掉电一致性：文件系统日志模式 | STC15 API 对照速查表：文件系统日志模式（STC15W204S · R07-005） |
| [r07-stc15-porting-001.md](./r07-stc15-porting-001.md) | 移植/验证 | stc15 | OTA/DFU/IAP 固件升级：密文固件与解密 | STC15 移植/验证速查表：从 8051 工具链与下载 迁到 STC15——密文固件与解密（8051 工具链与下载 → STC15 · R07-001） |
| [r07-stc15-porting-002.md](./r07-stc15-porting-002.md) | 移植/验证 | stc15 | 分区表与启动布局：链接脚本与存储类型布局 | STC15 移植/验证速查表：从 STC8 迁到 STC15——链接脚本与存储类型布局（STC8 → STC15 · R07-002） |
| [r07-stc15-porting-003.md](./r07-stc15-porting-003.md) | 移植/验证 | stc15 | 文件系统与掉电一致性：分区格式化 | STC15 移植/验证速查表：从 8051 工具链与下载 迁到 STC15——分区格式化（8051 工具链与下载 → STC15 · R07-003） |
| [r07-stc15-porting-004.md](./r07-stc15-porting-004.md) | 移植/验证 | stc15 | Flash 读写与擦除：量产烧录与校验 | STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——量产烧录与校验（ATmega328P → STC15 · R07-004） |
| [r07-stc8-pinout-001.md](./r07-stc8-pinout-001.md) | 引脚映射 | stc8 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STC8 引脚映射速查表：SPI NOR 读 JEDEC ID（STC8H8K64U · R07-001） |
| [r07-stc8-pinout-002.md](./r07-stc8-pinout-002.md) | 引脚映射 | stc8 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | STC8 引脚映射速查表：AT24C 外置 EEPROM 页写（STC8A8K64D4 · R07-002） |
| [r07-stc8-pinout-003.md](./r07-stc8-pinout-003.md) | 引脚映射 | stc8 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STC8 引脚映射速查表：A/B 双分区 OTA（STC8G1K08A · R07-003） |
| [r07-stc8-pinout-004.md](./r07-stc8-pinout-004.md) | 引脚映射 | stc8 | 分区表与启动布局：CODE/IAP 地址布局 | STC8 引脚映射速查表：CODE/IAP 地址布局（STC8H4K64TL · R07-004） |
| [r07-stc8-pinout-005.md](./r07-stc8-pinout-005.md) | 引脚映射 | stc8 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STC8 引脚映射速查表：LittleFS 挂载与恢复（STC8C2K64S4 · R07-005） |
| [r07-stc8-pinout-006.md](./r07-stc8-pinout-006.md) | 引脚映射 | stc8 | Flash 读写与擦除：QSPI 四线模式与模式位 | STC8 引脚映射速查表：QSPI 四线模式与模式位（STC8H8K64U · R07-006） |
| [r07-stc8-pinout-007.md](./r07-stc8-pinout-007.md) | 引脚映射 | stc8 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STC8 引脚映射速查表：ACK 轮询与超时（STC8A8K64D4 · R07-007） |
| [r07-stc8-pinout-008.md](./r07-stc8-pinout-008.md) | 引脚映射 | stc8 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STC8 引脚映射速查表：OTA 回滚与确认标志（STC8G1K08A · R07-008） |
| [r07-stc8-pinout-009.md](./r07-stc8-pinout-009.md) | 引脚映射 | stc8 | 分区表与启动布局：CODE/IAP/参数区布局 | STC8 引脚映射速查表：CODE/IAP/参数区布局（STC8H4K64TL · R07-009） |
| [r07-stc8-pinout-010.md](./r07-stc8-pinout-010.md) | 引脚映射 | stc8 | 文件系统与掉电一致性：Petit FatFs 选型 | STC8 引脚映射速查表：Petit FatFs 选型（STC8C2K64S4 · R07-010） |
| [r07-stc8-pinout-011.md](./r07-stc8-pinout-011.md) | 引脚映射 | stc8 | Flash 读写与擦除：擦除粒度与页编程 | STC8 引脚映射速查表：擦除粒度与页编程（STC8H8K64U · R07-011） |
| [r07-stc8-pinout-012.md](./r07-stc8-pinout-012.md) | 引脚映射 | stc8 | EEPROM/NVS 配置存储：WP 写保护引脚 | STC8 引脚映射速查表：WP 写保护引脚（STC8A8K64D4 · R07-012） |
| [r07-stc8-pinout-013.md](./r07-stc8-pinout-013.md) | 引脚映射 | stc8 | OTA/DFU/IAP 固件升级：固件签名验证 | STC8 引脚映射速查表：固件签名验证（STC8G1K08A · R07-013） |
| [r07-stc8-pinout-014.md](./r07-stc8-pinout-014.md) | 引脚映射 | stc8 | 分区表与启动布局：参数区与校准区 | STC8 引脚映射速查表：参数区与校准区（STC8H4K64TL · R07-014） |
| [r07-stc8-pinout-015.md](./r07-stc8-pinout-015.md) | 引脚映射 | stc8 | 文件系统与掉电一致性：Petit FatFs 扇区与缓冲配置 | STC8 引脚映射速查表：Petit FatFs 扇区与缓冲配置（STC8C2K64S4 · R07-015） |
| [r07-stc8-periph-001.md](./r07-stc8-periph-001.md) | 外设/寄存器 | stc8 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STC8 外设/寄存器速查表：USB DFU 升级（STC8A8K64D4 · R07-001） |
| [r07-stc8-periph-002.md](./r07-stc8-periph-002.md) | 外设/寄存器 | stc8 | 分区表与启动布局：复位向量与 IAP 标志 | STC8 外设/寄存器速查表：复位向量与 IAP 标志（STC8G1K08A · R07-002） |
| [r07-stc8-periph-003.md](./r07-stc8-periph-003.md) | 外设/寄存器 | stc8 | 文件系统与掉电一致性：无片内文件系统与外置存储 | STC8 外设/寄存器速查表：无片内文件系统与外置存储（STC8H4K64TL · R07-003） |
| [r07-stc8-periph-004.md](./r07-stc8-periph-004.md) | 外设/寄存器 | stc8 | Flash 读写与擦除：写保护与状态寄存器 | STC8 外设/寄存器速查表：写保护与状态寄存器（STC8C2K64S4 · R07-004） |
| [r07-stc8-periph-005.md](./r07-stc8-periph-005.md) | 外设/寄存器 | stc8 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STC8 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STC8H8K64U · R07-005） |
| [r07-stc8-periph-006.md](./r07-stc8-periph-006.md) | 外设/寄存器 | stc8 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STC8 外设/寄存器速查表：UART IAP 升级（STC8A8K64D4 · R07-006） |
| [r07-stc8-periph-007.md](./r07-stc8-periph-007.md) | 外设/寄存器 | stc8 | 分区表与启动布局：A/B 应用分区 | STC8 外设/寄存器速查表：A/B 应用分区（STC8G1K08A · R07-007） |
| [r07-stc8-periph-008.md](./r07-stc8-periph-008.md) | 外设/寄存器 | stc8 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STC8 外设/寄存器速查表：外置 Flash 坏块管理（STC8H4K64TL · R07-008） |
| [r07-stc8-periph-009.md](./r07-stc8-periph-009.md) | 外设/寄存器 | stc8 | Flash 读写与擦除：XIP 与内存映射 | STC8 外设/寄存器速查表：XIP 与内存映射（STC8C2K64S4 · R07-009） |
| [r07-stc8-periph-010.md](./r07-stc8-periph-010.md) | 外设/寄存器 | stc8 | EEPROM/NVS 配置存储：片内 IAP/EEPROM 配置块 | STC8 外设/寄存器速查表：片内 IAP/EEPROM 配置块（STC8H8K64U · R07-010） |
| [r07-stc8-periph-011.md](./r07-stc8-periph-011.md) | 外设/寄存器 | stc8 | OTA/DFU/IAP 固件升级：ISP/IAP 双区引导 | STC8 外设/寄存器速查表：ISP/IAP 双区引导（STC8A8K64D4 · R07-011） |
| [r07-stc8-periph-012.md](./r07-stc8-periph-012.md) | 外设/寄存器 | stc8 | 分区表与启动布局：存储数据分区 | STC8 外设/寄存器速查表：存储数据分区（STC8G1K08A · R07-012） |
| [r07-stc8-periph-013.md](./r07-stc8-periph-013.md) | 外设/寄存器 | stc8 | 文件系统与掉电一致性：fsync 与原子 rename | STC8 外设/寄存器速查表：fsync 与原子 rename（STC8H4K64TL · R07-013） |
| [r07-stc8-periph-014.md](./r07-stc8-periph-014.md) | 外设/寄存器 | stc8 | Flash 读写与擦除：ISP 加密位与读保护 | STC8 外设/寄存器速查表：ISP 加密位与读保护（STC8C2K64S4 · R07-014） |
| [r07-stc8-periph-015.md](./r07-stc8-periph-015.md) | 外设/寄存器 | stc8 | EEPROM/NVS 配置存储：IAP 扇区轮换与回收 | STC8 外设/寄存器速查表：IAP 扇区轮换与回收（STC8H8K64U · R07-015） |
| [r07-stc8-wiring-001.md](./r07-stc8-wiring-001.md) | 模块接线 | stc8 | 文件系统与掉电一致性：临时文件写后替换 | STC8 模块接线速查表：临时文件写后替换（STC8G1K08A · R07-001） |
| [r07-stc8-wiring-002.md](./r07-stc8-wiring-002.md) | 模块接线 | stc8 | Flash 读写与擦除：双 Bank 交换与回滚 | STC8 模块接线速查表：双 Bank 交换与回滚（STC8H4K64TL · R07-002） |
| [r07-stc8-wiring-003.md](./r07-stc8-wiring-003.md) | 模块接线 | stc8 | EEPROM/NVS 配置存储：配置扇区双备份与轮换 | STC8 模块接线速查表：配置扇区双备份与轮换（STC8C2K64S4 · R07-003） |
| [r07-stc8-wiring-004.md](./r07-stc8-wiring-004.md) | 模块接线 | stc8 | OTA/DFU/IAP 固件升级：串口 ISP 冷启动下载 | STC8 模块接线速查表：串口 ISP 冷启动下载（STC8H8K64U · R07-004） |
| [r07-stc8-wiring-005.md](./r07-stc8-wiring-005.md) | 模块接线 | stc8 | 分区表与启动布局：链接脚本与 Flash 偏移 | STC8 模块接线速查表：链接脚本与 Flash 偏移（STC8A8K64D4 · R07-005） |
| [r07-stc8-wiring-006.md](./r07-stc8-wiring-006.md) | 模块接线 | stc8 | 文件系统与掉电一致性：目录项与掉电恢复 | STC8 模块接线速查表：目录项与掉电恢复（STC8G1K08A · R07-006） |
| [r07-stc8-toolchain-001.md](./r07-stc8-toolchain-001.md) | 工具链命令 | stc8 | EEPROM/NVS 配置存储：IAP/EEPROM 写前擦除策略 | STC8 工具链命令速查表：IAP/EEPROM 写前擦除策略（STC8H4K64TL · R07-001） |
| [r07-stc8-toolchain-002.md](./r07-stc8-toolchain-002.md) | 工具链命令 | stc8 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STC8 工具链命令速查表：Bootloader 自身升级（STC8C2K64S4 · R07-002） |
| [r07-stc8-toolchain-003.md](./r07-stc8-toolchain-003.md) | 工具链命令 | stc8 | 分区表与启动布局：参数页双备份 | STC8 工具链命令速查表：参数页双备份（STC8H8K64U · R07-003） |
| [r07-stc8-toolchain-004.md](./r07-stc8-toolchain-004.md) | 工具链命令 | stc8 | 文件系统与掉电一致性：外置存储初始化排查 | STC8 工具链命令速查表：外置存储初始化排查（STC8A8K64D4 · R07-004） |
| [r07-stc8-toolchain-005.md](./r07-stc8-toolchain-005.md) | 工具链命令 | stc8 | Flash 读写与擦除：SPI 时序与上拉 | STC8 工具链命令速查表：SPI 时序与上拉（STC8G1K08A · R07-005） |
| [r07-stc8-toolchain-006.md](./r07-stc8-toolchain-006.md) | 工具链命令 | stc8 | EEPROM/NVS 配置存储：掉电配置原子写 | STC8 工具链命令速查表：掉电配置原子写（STC8H4K64TL · R07-006） |
| [r07-stc8-toolchain-007.md](./r07-stc8-toolchain-007.md) | 工具链命令 | stc8 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | STC8 工具链命令速查表：升级状态机与断电恢复（STC8C2K64S4 · R07-007） |
| [r07-stc8-toolchain-008.md](./r07-stc8-toolchain-008.md) | 工具链命令 | stc8 | 分区表与启动布局：扇区与分区边界对齐 | STC8 工具链命令速查表：扇区与分区边界对齐（STC8H8K64U · R07-008） |
| [r07-stc8-toolchain-009.md](./r07-stc8-toolchain-009.md) | 工具链命令 | stc8 | 文件系统与掉电一致性：空间不足与扩容 | STC8 工具链命令速查表：空间不足与扩容（STC8A8K64D4 · R07-009） |
| [r07-stc8-toolchain-010.md](./r07-stc8-toolchain-010.md) | 工具链命令 | stc8 | Flash 读写与擦除：片选与总线共享 | STC8 工具链命令速查表：片选与总线共享（STC8G1K08A · R07-010） |
| [r07-stc8-error-001.md](./r07-stc8-error-001.md) | 错误码 | stc8 | 分区表与启动布局：分区标签命名 | STC8 错误码速查表：分区标签命名（STC8C2K64S4 · R07-001） |
| [r07-stc8-error-002.md](./r07-stc8-error-002.md) | 错误码 | stc8 | 文件系统与掉电一致性：磨损均衡与块分配 | STC8 错误码速查表：磨损均衡与块分配（STC8H8K64U · R07-002） |
| [r07-stc8-error-003.md](./r07-stc8-error-003.md) | 错误码 | stc8 | Flash 读写与擦除：容量识别与 0x9F 命令 | STC8 错误码速查表：容量识别与 0x9F 命令（STC8A8K64D4 · R07-003） |
| [r07-stc8-error-004.md](./r07-stc8-error-004.md) | 错误码 | stc8 | EEPROM/NVS 配置存储：配置版本迁移 | STC8 错误码速查表：配置版本迁移（STC8G1K08A · R07-004） |
| [r07-stc8-error-005.md](./r07-stc8-error-005.md) | 错误码 | stc8 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STC8 错误码速查表：升级前后配置保留（STC8H4K64TL · R07-005） |
| [r07-stc8-error-006.md](./r07-stc8-error-006.md) | 错误码 | stc8 | 分区表与启动布局：分区容量计算 | STC8 错误码速查表：分区容量计算（STC8C2K64S4 · R07-006） |
| [r07-stc8-error-007.md](./r07-stc8-error-007.md) | 错误码 | stc8 | 文件系统与掉电一致性：文件系统块大小 | STC8 错误码速查表：文件系统块大小（STC8H8K64U · R07-007） |
| [r07-stc8-api-001.md](./r07-stc8-api-001.md) | API 对照 | stc8 | Flash 读写与擦除：Flash 寿命与数据保持 | STC8 API 对照速查表：Flash 寿命与数据保持（STC8H8K64U · R07-001） |
| [r07-stc8-api-002.md](./r07-stc8-api-002.md) | API 对照 | stc8 | EEPROM/NVS 配置存储：配置区对齐与填充 | STC8 API 对照速查表：配置区对齐与填充（STC8A8K64D4 · R07-002） |
| [r07-stc8-api-003.md](./r07-stc8-api-003.md) | API 对照 | stc8 | OTA/DFU/IAP 固件升级：升级日志与上报 | STC8 API 对照速查表：升级日志与上报（STC8G1K08A · R07-003） |
| [r07-stc8-api-004.md](./r07-stc8-api-004.md) | API 对照 | stc8 | 分区表与启动布局：FATFS 分区对齐 | STC8 API 对照速查表：FATFS 分区对齐（STC8H4K64TL · R07-004） |
| [r07-stc8-api-005.md](./r07-stc8-api-005.md) | API 对照 | stc8 | 文件系统与掉电一致性：文件系统日志模式 | STC8 API 对照速查表：文件系统日志模式（STC8C2K64S4 · R07-005） |
| [r07-stc8-api-006.md](./r07-stc8-api-006.md) | API 对照 | stc8 | Flash 读写与擦除：外部 Flash 供电与去耦 | STC8 API 对照速查表：外部 Flash 供电与去耦（STC8H8K64U · R07-006） |
| [r07-stc8-api-007.md](./r07-stc8-api-007.md) | API 对照 | stc8 | EEPROM/NVS 配置存储：ISP/IAP 配置位与选项 | STC8 API 对照速查表：ISP/IAP 配置位与选项（STC8A8K64D4 · R07-007） |
| [r07-stc8-porting-001.md](./r07-stc8-porting-001.md) | 移植/验证 | stc8 | OTA/DFU/IAP 固件升级：密文固件与解密 | STC8 移植/验证速查表：从 8051 工具链与下载 迁到 STC8——密文固件与解密（8051 工具链与下载 → STC8 · R07-001） |
| [r07-stc8-porting-002.md](./r07-stc8-porting-002.md) | 移植/验证 | stc8 | 分区表与启动布局：链接脚本与存储类型布局 | STC8 移植/验证速查表：从 8051 工具链与下载 迁到 STC8——链接脚本与存储类型布局（8051 工具链与下载 → STC8 · R07-002） |
| [r07-stc8-porting-003.md](./r07-stc8-porting-003.md) | 移植/验证 | stc8 | 文件系统与掉电一致性：分区格式化 | STC8 移植/验证速查表：从 STC89 迁到 STC8——分区格式化（STC89 → STC8 · R07-003） |
| [r07-stc8-porting-004.md](./r07-stc8-porting-004.md) | 移植/验证 | stc8 | Flash 读写与擦除：量产烧录与校验 | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——量产烧录与校验（经典 8051 → STC8 · R07-004） |
| [r07-stc8-porting-005.md](./r07-stc8-porting-005.md) | 移植/验证 | stc8 | EEPROM/NVS 配置存储：配置回滚与默认值 | STC8 移植/验证速查表：从 ATmega328P 迁到 STC8——配置回滚与默认值（ATmega328P → STC8 · R07-005） |
| [r07-stc89-pinout-001.md](./r07-stc89-pinout-001.md) | 引脚映射 | stc89 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | STC89 引脚映射速查表：SPI NOR 读 JEDEC ID（STC89C52RC · R07-001） |
| [r07-stc89-pinout-002.md](./r07-stc89-pinout-002.md) | 引脚映射 | stc89 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | STC89 引脚映射速查表：AT24C 外置 EEPROM 页写（STC89C51RC · R07-002） |
| [r07-stc89-pinout-003.md](./r07-stc89-pinout-003.md) | 引脚映射 | stc89 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | STC89 引脚映射速查表：A/B 双分区 OTA（STC89C58RD+ · R07-003） |
| [r07-stc89-pinout-004.md](./r07-stc89-pinout-004.md) | 引脚映射 | stc89 | 分区表与启动布局：CODE/IAP 地址布局 | STC89 引脚映射速查表：CODE/IAP 地址布局（STC89LE52RC（3.3V） · R07-004） |
| [r07-stc89-pinout-005.md](./r07-stc89-pinout-005.md) | 引脚映射 | stc89 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | STC89 引脚映射速查表：LittleFS 挂载与恢复（STC89C52 最小系统板 · R07-005） |
| [r07-stc89-pinout-006.md](./r07-stc89-pinout-006.md) | 引脚映射 | stc89 | Flash 读写与擦除：QSPI 四线模式与模式位 | STC89 引脚映射速查表：QSPI 四线模式与模式位（STC89C52RC · R07-006） |
| [r07-stc89-pinout-007.md](./r07-stc89-pinout-007.md) | 引脚映射 | stc89 | EEPROM/NVS 配置存储：ACK 轮询与超时 | STC89 引脚映射速查表：ACK 轮询与超时（STC89C51RC · R07-007） |
| [r07-stc89-pinout-008.md](./r07-stc89-pinout-008.md) | 引脚映射 | stc89 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | STC89 引脚映射速查表：OTA 回滚与确认标志（STC89C58RD+ · R07-008） |
| [r07-stc89-pinout-009.md](./r07-stc89-pinout-009.md) | 引脚映射 | stc89 | 分区表与启动布局：CODE/IAP/参数区布局 | STC89 引脚映射速查表：CODE/IAP/参数区布局（STC89LE52RC（3.3V） · R07-009） |
| [r07-stc89-pinout-010.md](./r07-stc89-pinout-010.md) | 引脚映射 | stc89 | 文件系统与掉电一致性：Petit FatFs 选型 | STC89 引脚映射速查表：Petit FatFs 选型（STC89C52 最小系统板 · R07-010） |
| [r07-stc89-pinout-011.md](./r07-stc89-pinout-011.md) | 引脚映射 | stc89 | Flash 读写与擦除：擦除粒度与页编程 | STC89 引脚映射速查表：擦除粒度与页编程（STC89C52RC · R07-011） |
| [r07-stc89-pinout-012.md](./r07-stc89-pinout-012.md) | 引脚映射 | stc89 | EEPROM/NVS 配置存储：WP 写保护引脚 | STC89 引脚映射速查表：WP 写保护引脚（STC89C51RC · R07-012） |
| [r07-stc89-periph-001.md](./r07-stc89-periph-001.md) | 外设/寄存器 | stc89 | OTA/DFU/IAP 固件升级：USB DFU 升级 | STC89 外设/寄存器速查表：USB DFU 升级（STC89C51RC · R07-001） |
| [r07-stc89-periph-002.md](./r07-stc89-periph-002.md) | 外设/寄存器 | stc89 | 分区表与启动布局：复位向量与 IAP 标志 | STC89 外设/寄存器速查表：复位向量与 IAP 标志（STC89C58RD+ · R07-002） |
| [r07-stc89-periph-003.md](./r07-stc89-periph-003.md) | 外设/寄存器 | stc89 | 文件系统与掉电一致性：无片内文件系统与外置存储 | STC89 外设/寄存器速查表：无片内文件系统与外置存储（STC89LE52RC（3.3V） · R07-003） |
| [r07-stc89-periph-004.md](./r07-stc89-periph-004.md) | 外设/寄存器 | stc89 | Flash 读写与擦除：写保护与状态寄存器 | STC89 外设/寄存器速查表：写保护与状态寄存器（STC89C52 最小系统板 · R07-004） |
| [r07-stc89-periph-005.md](./r07-stc89-periph-005.md) | 外设/寄存器 | stc89 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | STC89 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STC89C52RC · R07-005） |
| [r07-stc89-periph-006.md](./r07-stc89-periph-006.md) | 外设/寄存器 | stc89 | OTA/DFU/IAP 固件升级：UART IAP 升级 | STC89 外设/寄存器速查表：UART IAP 升级（STC89C51RC · R07-006） |
| [r07-stc89-periph-007.md](./r07-stc89-periph-007.md) | 外设/寄存器 | stc89 | 分区表与启动布局：A/B 应用分区 | STC89 外设/寄存器速查表：A/B 应用分区（STC89C58RD+ · R07-007） |
| [r07-stc89-periph-008.md](./r07-stc89-periph-008.md) | 外设/寄存器 | stc89 | 文件系统与掉电一致性：外置 Flash 坏块管理 | STC89 外设/寄存器速查表：外置 Flash 坏块管理（STC89LE52RC（3.3V） · R07-008） |
| [r07-stc89-periph-009.md](./r07-stc89-periph-009.md) | 外设/寄存器 | stc89 | Flash 读写与擦除：XIP 与内存映射 | STC89 外设/寄存器速查表：XIP 与内存映射（STC89C52 最小系统板 · R07-009） |
| [r07-stc89-periph-010.md](./r07-stc89-periph-010.md) | 外设/寄存器 | stc89 | EEPROM/NVS 配置存储：片内 IAP/EEPROM 配置块 | STC89 外设/寄存器速查表：片内 IAP/EEPROM 配置块（STC89C52RC · R07-010） |
| [r07-stc89-periph-011.md](./r07-stc89-periph-011.md) | 外设/寄存器 | stc89 | OTA/DFU/IAP 固件升级：ISP/IAP 双区引导 | STC89 外设/寄存器速查表：ISP/IAP 双区引导（STC89C51RC · R07-011） |
| [r07-stc89-periph-012.md](./r07-stc89-periph-012.md) | 外设/寄存器 | stc89 | 分区表与启动布局：存储数据分区 | STC89 外设/寄存器速查表：存储数据分区（STC89C58RD+ · R07-012） |
| [r07-stc89-wiring-001.md](./r07-stc89-wiring-001.md) | 模块接线 | stc89 | 文件系统与掉电一致性：临时文件写后替换 | STC89 模块接线速查表：临时文件写后替换（STC89C58RD+ · R07-001） |
| [r07-stc89-wiring-002.md](./r07-stc89-wiring-002.md) | 模块接线 | stc89 | Flash 读写与擦除：双 Bank 交换与回滚 | STC89 模块接线速查表：双 Bank 交换与回滚（STC89LE52RC（3.3V） · R07-002） |
| [r07-stc89-wiring-003.md](./r07-stc89-wiring-003.md) | 模块接线 | stc89 | EEPROM/NVS 配置存储：配置扇区双备份与轮换 | STC89 模块接线速查表：配置扇区双备份与轮换（STC89C52 最小系统板 · R07-003） |
| [r07-stc89-wiring-004.md](./r07-stc89-wiring-004.md) | 模块接线 | stc89 | OTA/DFU/IAP 固件升级：串口 ISP 冷启动下载 | STC89 模块接线速查表：串口 ISP 冷启动下载（STC89C52RC · R07-004） |
| [r07-stc89-wiring-005.md](./r07-stc89-wiring-005.md) | 模块接线 | stc89 | 分区表与启动布局：链接脚本与 Flash 偏移 | STC89 模块接线速查表：链接脚本与 Flash 偏移（STC89C51RC · R07-005） |
| [r07-stc89-toolchain-001.md](./r07-stc89-toolchain-001.md) | 工具链命令 | stc89 | EEPROM/NVS 配置存储：IAP/EEPROM 写前擦除策略 | STC89 工具链命令速查表：IAP/EEPROM 写前擦除策略（STC89LE52RC（3.3V） · R07-001） |
| [r07-stc89-toolchain-002.md](./r07-stc89-toolchain-002.md) | 工具链命令 | stc89 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | STC89 工具链命令速查表：Bootloader 自身升级（STC89C52 最小系统板 · R07-002） |
| [r07-stc89-toolchain-003.md](./r07-stc89-toolchain-003.md) | 工具链命令 | stc89 | 分区表与启动布局：参数页双备份 | STC89 工具链命令速查表：参数页双备份（STC89C52RC · R07-003） |
| [r07-stc89-toolchain-004.md](./r07-stc89-toolchain-004.md) | 工具链命令 | stc89 | 文件系统与掉电一致性：外置存储初始化排查 | STC89 工具链命令速查表：外置存储初始化排查（STC89C51RC · R07-004） |
| [r07-stc89-toolchain-005.md](./r07-stc89-toolchain-005.md) | 工具链命令 | stc89 | Flash 读写与擦除：SPI 时序与上拉 | STC89 工具链命令速查表：SPI 时序与上拉（STC89C58RD+ · R07-005） |
| [r07-stc89-toolchain-006.md](./r07-stc89-toolchain-006.md) | 工具链命令 | stc89 | EEPROM/NVS 配置存储：掉电配置原子写 | STC89 工具链命令速查表：掉电配置原子写（STC89LE52RC（3.3V） · R07-006） |
| [r07-stc89-toolchain-007.md](./r07-stc89-toolchain-007.md) | 工具链命令 | stc89 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | STC89 工具链命令速查表：升级状态机与断电恢复（STC89C52 最小系统板 · R07-007） |
| [r07-stc89-toolchain-008.md](./r07-stc89-toolchain-008.md) | 工具链命令 | stc89 | 分区表与启动布局：扇区与分区边界对齐 | STC89 工具链命令速查表：扇区与分区边界对齐（STC89C52RC · R07-008） |
| [r07-stc89-toolchain-009.md](./r07-stc89-toolchain-009.md) | 工具链命令 | stc89 | 文件系统与掉电一致性：空间不足与扩容 | STC89 工具链命令速查表：空间不足与扩容（STC89C51RC · R07-009） |
| [r07-stc89-error-001.md](./r07-stc89-error-001.md) | 错误码 | stc89 | 分区表与启动布局：分区标签命名 | STC89 错误码速查表：分区标签命名（STC89C52 最小系统板 · R07-001） |
| [r07-stc89-error-002.md](./r07-stc89-error-002.md) | 错误码 | stc89 | 文件系统与掉电一致性：磨损均衡与块分配 | STC89 错误码速查表：磨损均衡与块分配（STC89C52RC · R07-002） |
| [r07-stc89-error-003.md](./r07-stc89-error-003.md) | 错误码 | stc89 | Flash 读写与擦除：容量识别与 0x9F 命令 | STC89 错误码速查表：容量识别与 0x9F 命令（STC89C51RC · R07-003） |
| [r07-stc89-error-004.md](./r07-stc89-error-004.md) | 错误码 | stc89 | EEPROM/NVS 配置存储：配置版本迁移 | STC89 错误码速查表：配置版本迁移（STC89C58RD+ · R07-004） |
| [r07-stc89-error-005.md](./r07-stc89-error-005.md) | 错误码 | stc89 | OTA/DFU/IAP 固件升级：升级前后配置保留 | STC89 错误码速查表：升级前后配置保留（STC89LE52RC（3.3V） · R07-005） |
| [r07-stc89-error-006.md](./r07-stc89-error-006.md) | 错误码 | stc89 | 分区表与启动布局：分区容量计算 | STC89 错误码速查表：分区容量计算（STC89C52 最小系统板 · R07-006） |
| [r07-stc89-error-007.md](./r07-stc89-error-007.md) | 错误码 | stc89 | 文件系统与掉电一致性：文件系统块大小 | STC89 错误码速查表：文件系统块大小（STC89C52RC · R07-007） |
| [r07-stc89-api-001.md](./r07-stc89-api-001.md) | API 对照 | stc89 | Flash 读写与擦除：Flash 寿命与数据保持 | STC89 API 对照速查表：Flash 寿命与数据保持（STC89C52RC · R07-001） |
| [r07-stc89-api-002.md](./r07-stc89-api-002.md) | API 对照 | stc89 | EEPROM/NVS 配置存储：配置区对齐与填充 | STC89 API 对照速查表：配置区对齐与填充（STC89C51RC · R07-002） |
| [r07-stc89-api-003.md](./r07-stc89-api-003.md) | API 对照 | stc89 | OTA/DFU/IAP 固件升级：升级日志与上报 | STC89 API 对照速查表：升级日志与上报（STC89C58RD+ · R07-003） |
| [r07-stc89-api-004.md](./r07-stc89-api-004.md) | API 对照 | stc89 | 分区表与启动布局：FATFS 分区对齐 | STC89 API 对照速查表：FATFS 分区对齐（STC89LE52RC（3.3V） · R07-004） |
| [r07-stc89-api-005.md](./r07-stc89-api-005.md) | API 对照 | stc89 | 文件系统与掉电一致性：文件系统日志模式 | STC89 API 对照速查表：文件系统日志模式（STC89C52 最小系统板 · R07-005） |
| [r07-stc89-api-006.md](./r07-stc89-api-006.md) | API 对照 | stc89 | Flash 读写与擦除：外部 Flash 供电与去耦 | STC89 API 对照速查表：外部 Flash 供电与去耦（STC89C52RC · R07-006） |
| [r07-stc89-porting-001.md](./r07-stc89-porting-001.md) | 移植/验证 | stc89 | OTA/DFU/IAP 固件升级：密文固件与解密 | STC89 移植/验证速查表：从 STM32F1 迁到 STC89——密文固件与解密（STM32F1 → STC89 · R07-001） |
| [r07-stc89-porting-002.md](./r07-stc89-porting-002.md) | 移植/验证 | stc89 | 分区表与启动布局：链接脚本与存储类型布局 | STC89 移植/验证速查表：从 经典 8051 迁到 STC89——链接脚本与存储类型布局（经典 8051 → STC89 · R07-002） |
| [r07-stc89-porting-003.md](./r07-stc89-porting-003.md) | 移植/验证 | stc89 | 文件系统与掉电一致性：分区格式化 | STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——分区格式化（ATmega328P → STC89 · R07-003） |
| [r07-stc89-porting-004.md](./r07-stc89-porting-004.md) | 移植/验证 | stc89 | Flash 读写与擦除：量产烧录与校验 | STC89 移植/验证速查表：从 STM32F1 迁到 STC89——量产烧录与校验（STM32F1 → STC89 · R07-004） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 250 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 5 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 50 |
| 音频接口与采集（`i2s-audio`） | 48 |
| 摄像头采集与接口（`camera`） | 50 |
| 显示接口与图形（`display`） | 51 |
| 边缘 AI 推理与加速（`edge-ai`） | 51 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| classic51 | 45 | 引脚映射 10、外设/寄存器 10、模块接线 5、工具链命令 7、错误码 5、API 对照 4、移植/验证 4 |
| stc89 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 5、工具链命令 9、错误码 7、API 对照 6、移植/验证 4 |
| stc15 | 55 | 引脚映射 12、外设/寄存器 12、模块接线 6、工具链命令 9、错误码 7、API 对照 5、移植/验证 4 |
| stc8 | 65 | 引脚映射 15、外设/寄存器 15、模块接线 6、工具链命令 10、错误码 7、API 对照 7、移植/验证 5 |
| mcs51-toolchain | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 5、错误码 4、API 对照 3、移植/验证 3 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-classic51-pinout-001.md](./r08-classic51-pinout-001.md) | 引脚映射 | classic51 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 经典 8051 引脚映射速查表：SPI 屏片选与 DC 时序（AT89S51 · R08-001） |
| [r08-classic51-pinout-002.md](./r08-classic51-pinout-002.md) | 引脚映射 | classic51 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 经典 8051 引脚映射速查表：定时器/PWM 音频时钟与采样率（AT89C51 · R08-002） |
| [r08-classic51-pinout-003.md](./r08-classic51-pinout-003.md) | 引脚映射 | classic51 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 经典 8051 引脚映射速查表：SPI/UART 摄像头模块时序（AT89S52（8052 兼容） · R08-003） |
| [r08-classic51-pinout-004.md](./r08-classic51-pinout-004.md) | 引脚映射 | classic51 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 经典 8051 引脚映射速查表：小尺寸 SPI 屏行场同步（8051 最小系统板 · R08-004） |
| [r08-classic51-pinout-005.md](./r08-classic51-pinout-005.md) | 引脚映射 | classic51 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 经典 8051 引脚映射速查表：TinyML 模型量化 int8（AT89S8253 · R08-005） |
| [r08-classic51-pinout-006.md](./r08-classic51-pinout-006.md) | 引脚映射 | classic51 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 经典 8051 引脚映射速查表：SPI 时钟频率与刷新率（AT89S51 · R08-006） |
| [r08-classic51-pinout-007.md](./r08-classic51-pinout-007.md) | 引脚映射 | classic51 | 音频接口与采集：PWM 音频位宽与占空比 | 经典 8051 引脚映射速查表：PWM 音频位宽与占空比（AT89C51 · R08-007） |
| [r08-classic51-pinout-008.md](./r08-classic51-pinout-008.md) | 引脚映射 | classic51 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 经典 8051 引脚映射速查表：摄像头串口链路 通道与速率（AT89S52（8052 兼容） · R08-008） |
| [r08-classic51-pinout-009.md](./r08-classic51-pinout-009.md) | 引脚映射 | classic51 | 显示接口与图形：SPI 屏初始化与通道核对 | 经典 8051 引脚映射速查表：SPI 屏初始化与通道核对（8051 最小系统板 · R08-009） |
| [r08-classic51-pinout-010.md](./r08-classic51-pinout-010.md) | 引脚映射 | classic51 | 边缘 AI 推理与加速：模型算子与内存规划 | 经典 8051 引脚映射速查表：模型算子与内存规划（AT89S8253 · R08-010） |
| [r08-classic51-periph-001.md](./r08-classic51-periph-001.md) | 外设/寄存器 | classic51 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 经典 8051 外设/寄存器速查表：摄像头模块时钟与帧同步（AT89C51 · R08-001） |
| [r08-classic51-periph-002.md](./r08-classic51-periph-002.md) | 外设/寄存器 | classic51 | 显示接口与图形：小屏显示输出配置 | 经典 8051 外设/寄存器速查表：小屏显示输出配置（AT89S52（8052 兼容） · R08-002） |
| [r08-classic51-periph-003.md](./r08-classic51-periph-003.md) | 外设/寄存器 | classic51 | 边缘 AI 推理与加速：推理时延测量 | 经典 8051 外设/寄存器速查表：推理时延测量（8051 最小系统板 · R08-003） |
| [r08-classic51-periph-004.md](./r08-classic51-periph-004.md) | 外设/寄存器 | classic51 | SPI/I2C 屏与触摸：字库与位图存储布局 | 经典 8051 外设/寄存器速查表：字库与位图存储布局（AT89S8253 · R08-004） |
| [r08-classic51-periph-005.md](./r08-classic51-periph-005.md) | 外设/寄存器 | classic51 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 经典 8051 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（AT89S51 · R08-005） |
| [r08-classic51-periph-006.md](./r08-classic51-periph-006.md) | 外设/寄存器 | classic51 | 摄像头采集与接口：帧缓冲与缓冲读取 | 经典 8051 外设/寄存器速查表：帧缓冲与缓冲读取（AT89C51 · R08-006） |
| [r08-classic51-periph-007.md](./r08-classic51-periph-007.md) | 外设/寄存器 | classic51 | 显示接口与图形：显示图层与窗口裁剪 | 经典 8051 外设/寄存器速查表：显示图层与窗口裁剪（AT89S52（8052 兼容） · R08-007） |
| [r08-classic51-periph-008.md](./r08-classic51-periph-008.md) | 外设/寄存器 | classic51 | 边缘 AI 推理与加速：摄像头推理流水线 | 经典 8051 外设/寄存器速查表：摄像头推理流水线（8051 最小系统板 · R08-008） |
| [r08-classic51-periph-009.md](./r08-classic51-periph-009.md) | 外设/寄存器 | classic51 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 经典 8051 外设/寄存器速查表：LVGL 缓冲与刷新区域（AT89S8253 · R08-009） |
| [r08-classic51-periph-010.md](./r08-classic51-periph-010.md) | 外设/寄存器 | classic51 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 经典 8051 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（AT89S51 · R08-010） |
| [r08-classic51-wiring-001.md](./r08-classic51-wiring-001.md) | 模块接线 | classic51 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 经典 8051 模块接线速查表：CPU/TinyML 推理（AT89S52（8052 兼容） · R08-001） |
| [r08-classic51-wiring-002.md](./r08-classic51-wiring-002.md) | 模块接线 | classic51 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 经典 8051 模块接线速查表：背光 PWM 调光频率（8051 最小系统板 · R08-002） |
| [r08-classic51-wiring-003.md](./r08-classic51-wiring-003.md) | 模块接线 | classic51 | 音频接口与采集：ADC 麦克风采样与偏置 | 经典 8051 模块接线速查表：ADC 麦克风采样与偏置（AT89S8253 · R08-003） |
| [r08-classic51-wiring-004.md](./r08-classic51-wiring-004.md) | 模块接线 | classic51 | 摄像头采集与接口：自动曝光与白平衡 | 经典 8051 模块接线速查表：自动曝光与白平衡（AT89S51 · R08-004） |
| [r08-classic51-wiring-005.md](./r08-classic51-wiring-005.md) | 模块接线 | classic51 | 显示接口与图形：帧缓冲双缓冲与撕裂 | 经典 8051 模块接线速查表：帧缓冲双缓冲与撕裂（AT89C51 · R08-005） |
| [r08-classic51-toolchain-001.md](./r08-classic51-toolchain-001.md) | 工具链命令 | classic51 | 音频接口与采集：音频采样率换算 | 经典 8051 工具链命令速查表：音频采样率换算（8051 最小系统板 · R08-001） |
| [r08-classic51-toolchain-002.md](./r08-classic51-toolchain-002.md) | 工具链命令 | classic51 | 摄像头采集与接口：摄像头供电与去耦 | 经典 8051 工具链命令速查表：摄像头供电与去耦（AT89S8253 · R08-002） |
| [r08-classic51-toolchain-003.md](./r08-classic51-toolchain-003.md) | 工具链命令 | classic51 | 显示接口与图形：显示电源上电时序 | 经典 8051 工具链命令速查表：显示电源上电时序（AT89S51 · R08-003） |
| [r08-classic51-toolchain-004.md](./r08-classic51-toolchain-004.md) | 工具链命令 | classic51 | 边缘 AI 推理与加速：关键词唤醒 KWS | 经典 8051 工具链命令速查表：关键词唤醒 KWS（AT89C51 · R08-004） |
| [r08-classic51-toolchain-005.md](./r08-classic51-toolchain-005.md) | 工具链命令 | classic51 | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | 经典 8051 工具链命令速查表：SPI 屏 单字节轮询刷新（AT89S52（8052 兼容） · R08-005） |
| [r08-classic51-toolchain-006.md](./r08-classic51-toolchain-006.md) | 工具链命令 | classic51 | 音频接口与采集：音频缓冲欠载处理 | 经典 8051 工具链命令速查表：音频缓冲欠载处理（8051 最小系统板 · R08-006） |
| [r08-classic51-toolchain-007.md](./r08-classic51-toolchain-007.md) | 工具链命令 | classic51 | 摄像头采集与接口：排线长度与信号完整性 | 经典 8051 工具链命令速查表：排线长度与信号完整性（AT89S8253 · R08-007） |
| [r08-classic51-error-001.md](./r08-classic51-error-001.md) | 错误码 | classic51 | 显示接口与图形：窗口叠加与透明色 | 经典 8051 错误码速查表：窗口叠加与透明色（AT89S8253 · R08-001） |
| [r08-classic51-error-002.md](./r08-classic51-error-002.md) | 错误码 | classic51 | 边缘 AI 推理与加速：内存带宽与推理 | 经典 8051 错误码速查表：内存带宽与推理（AT89S51 · R08-002） |
| [r08-classic51-error-003.md](./r08-classic51-error-003.md) | 错误码 | classic51 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 经典 8051 错误码速查表：RGB565 颜色格式转换（AT89C51 · R08-003） |
| [r08-classic51-error-004.md](./r08-classic51-error-004.md) | 错误码 | classic51 | 音频接口与采集：音频回环测试方法 | 经典 8051 错误码速查表：音频回环测试方法（AT89S52（8052 兼容） · R08-004） |
| [r08-classic51-error-005.md](./r08-classic51-error-005.md) | 错误码 | classic51 | 摄像头采集与接口：摄像头帧丢弃排查 | 经典 8051 错误码速查表：摄像头帧丢弃排查（8051 最小系统板 · R08-005） |
| [r08-classic51-api-001.md](./r08-classic51-api-001.md) | API 对照 | classic51 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 经典 8051 API 对照速查表：OLED 对比度与偏压设置（AT89S51 · R08-001） |
| [r08-classic51-api-002.md](./r08-classic51-api-002.md) | API 对照 | classic51 | 音频接口与采集：麦克风增益与高通滤波 | 经典 8051 API 对照速查表：麦克风增益与高通滤波（AT89C51 · R08-002） |
| [r08-classic51-api-003.md](./r08-classic51-api-003.md) | API 对照 | classic51 | 摄像头采集与接口：摄像头时钟干扰 | 经典 8051 API 对照速查表：摄像头时钟干扰（AT89S52（8052 兼容） · R08-003） |
| [r08-classic51-api-004.md](./r08-classic51-api-004.md) | API 对照 | classic51 | 显示接口与图形：图形显示管线 | 经典 8051 API 对照速查表：图形显示管线（8051 最小系统板 · R08-004） |
| [r08-classic51-porting-001.md](./r08-classic51-porting-001.md) | 移植/验证 | classic51 | 摄像头采集与接口：摄像头待机功耗 | 经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——摄像头待机功耗（STC89 → 经典 8051 · R08-001） |
| [r08-classic51-porting-002.md](./r08-classic51-porting-002.md) | 移植/验证 | classic51 | 显示接口与图形：显示撕裂与刷新同步 | 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——显示撕裂与刷新同步（STM32F1 → 经典 8051 · R08-002） |
| [r08-classic51-porting-003.md](./r08-classic51-porting-003.md) | 移植/验证 | classic51 | 边缘 AI 推理与加速：边缘模型存储与加载 | 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——边缘模型存储与加载（STC15 → 经典 8051 · R08-003） |
| [r08-classic51-porting-004.md](./r08-classic51-porting-004.md) | 移植/验证 | classic51 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——低功耗显示刷新策略（STM32F1 → 经典 8051 · R08-004） |
| [r08-mcs51-toolchain-pinout-001.md](./r08-mcs51-toolchain-pinout-001.md) | 引脚映射 | mcs51-toolchain | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 8051 工具链与下载 引脚映射速查表：SPI 屏片选与 DC 时序（SDCC 4.4.0 + stcgal 1.6 · R08-001） |
| [r08-mcs51-toolchain-pinout-002.md](./r08-mcs51-toolchain-pinout-002.md) | 引脚映射 | mcs51-toolchain | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 8051 工具链与下载 引脚映射速查表：定时器/PWM 音频时钟与采样率（Keil C51 + STC-ISP · R08-002） |
| [r08-mcs51-toolchain-pinout-003.md](./r08-mcs51-toolchain-pinout-003.md) | 引脚映射 | mcs51-toolchain | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 8051 工具链与下载 引脚映射速查表：SPI/UART 摄像头模块时序（STC-ISP v6.9x（UART/USB 冷启动下载） · R08-003） |
| [r08-mcs51-toolchain-pinout-004.md](./r08-mcs51-toolchain-pinout-004.md) | 引脚映射 | mcs51-toolchain | 显示接口与图形：小尺寸 SPI 屏行场同步 | 8051 工具链与下载 引脚映射速查表：小尺寸 SPI 屏行场同步（uCsim s51 仿真 · R08-004） |
| [r08-mcs51-toolchain-pinout-005.md](./r08-mcs51-toolchain-pinout-005.md) | 引脚映射 | mcs51-toolchain | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 8051 工具链与下载 引脚映射速查表：TinyML 模型量化 int8（AT89 ISP 下载器 · R08-005） |
| [r08-mcs51-toolchain-pinout-006.md](./r08-mcs51-toolchain-pinout-006.md) | 引脚映射 | mcs51-toolchain | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 8051 工具链与下载 引脚映射速查表：SPI 时钟频率与刷新率（SDCC 4.4.0 + stcgal 1.6 · R08-006） |
| [r08-mcs51-toolchain-periph-001.md](./r08-mcs51-toolchain-periph-001.md) | 外设/寄存器 | mcs51-toolchain | 摄像头采集与接口：摄像头模块时钟与帧同步 | 8051 工具链与下载 外设/寄存器速查表：摄像头模块时钟与帧同步（Keil C51 + STC-ISP · R08-001） |
| [r08-mcs51-toolchain-periph-002.md](./r08-mcs51-toolchain-periph-002.md) | 外设/寄存器 | mcs51-toolchain | 显示接口与图形：小屏显示输出配置 | 8051 工具链与下载 外设/寄存器速查表：小屏显示输出配置（STC-ISP v6.9x（UART/USB 冷启动下载） · R08-002） |
| [r08-mcs51-toolchain-periph-003.md](./r08-mcs51-toolchain-periph-003.md) | 外设/寄存器 | mcs51-toolchain | 边缘 AI 推理与加速：推理时延测量 | 8051 工具链与下载 外设/寄存器速查表：推理时延测量（uCsim s51 仿真 · R08-003） |
| [r08-mcs51-toolchain-periph-004.md](./r08-mcs51-toolchain-periph-004.md) | 外设/寄存器 | mcs51-toolchain | SPI/I2C 屏与触摸：字库与位图存储布局 | 8051 工具链与下载 外设/寄存器速查表：字库与位图存储布局（AT89 ISP 下载器 · R08-004） |
| [r08-mcs51-toolchain-periph-005.md](./r08-mcs51-toolchain-periph-005.md) | 外设/寄存器 | mcs51-toolchain | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 8051 工具链与下载 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（SDCC 4.4.0 + stcgal 1.6 · R08-005） |
| [r08-mcs51-toolchain-periph-006.md](./r08-mcs51-toolchain-periph-006.md) | 外设/寄存器 | mcs51-toolchain | 摄像头采集与接口：帧缓冲与缓冲读取 | 8051 工具链与下载 外设/寄存器速查表：帧缓冲与缓冲读取（Keil C51 + STC-ISP · R08-006） |
| [r08-mcs51-toolchain-wiring-001.md](./r08-mcs51-toolchain-wiring-001.md) | 模块接线 | mcs51-toolchain | 边缘 AI 推理与加速：CPU/TinyML 推理 | 8051 工具链与下载 模块接线速查表：CPU/TinyML 推理（STC-ISP v6.9x（UART/USB 冷启动下载） · R08-001） |
| [r08-mcs51-toolchain-wiring-002.md](./r08-mcs51-toolchain-wiring-002.md) | 模块接线 | mcs51-toolchain | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 8051 工具链与下载 模块接线速查表：背光 PWM 调光频率（uCsim s51 仿真 · R08-002） |
| [r08-mcs51-toolchain-wiring-003.md](./r08-mcs51-toolchain-wiring-003.md) | 模块接线 | mcs51-toolchain | 音频接口与采集：ADC 麦克风采样与偏置 | 8051 工具链与下载 模块接线速查表：ADC 麦克风采样与偏置（AT89 ISP 下载器 · R08-003） |
| [r08-mcs51-toolchain-toolchain-001.md](./r08-mcs51-toolchain-toolchain-001.md) | 工具链命令 | mcs51-toolchain | 音频接口与采集：音频采样率换算 | 8051 工具链与下载 工具链命令速查表：音频采样率换算（uCsim s51 仿真 · R08-001） |
| [r08-mcs51-toolchain-toolchain-002.md](./r08-mcs51-toolchain-toolchain-002.md) | 工具链命令 | mcs51-toolchain | 摄像头采集与接口：摄像头供电与去耦 | 8051 工具链与下载 工具链命令速查表：摄像头供电与去耦（AT89 ISP 下载器 · R08-002） |
| [r08-mcs51-toolchain-toolchain-003.md](./r08-mcs51-toolchain-toolchain-003.md) | 工具链命令 | mcs51-toolchain | 显示接口与图形：显示电源上电时序 | 8051 工具链与下载 工具链命令速查表：显示电源上电时序（SDCC 4.4.0 + stcgal 1.6 · R08-003） |
| [r08-mcs51-toolchain-toolchain-004.md](./r08-mcs51-toolchain-toolchain-004.md) | 工具链命令 | mcs51-toolchain | 边缘 AI 推理与加速：关键词唤醒 KWS | 8051 工具链与下载 工具链命令速查表：关键词唤醒 KWS（Keil C51 + STC-ISP · R08-004） |
| [r08-mcs51-toolchain-toolchain-005.md](./r08-mcs51-toolchain-toolchain-005.md) | 工具链命令 | mcs51-toolchain | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | 8051 工具链与下载 工具链命令速查表：SPI 屏 单字节轮询刷新（STC-ISP v6.9x（UART/USB 冷启动下载） · R08-005） |
| [r08-mcs51-toolchain-error-001.md](./r08-mcs51-toolchain-error-001.md) | 错误码 | mcs51-toolchain | 显示接口与图形：窗口叠加与透明色 | 8051 工具链与下载 错误码速查表：窗口叠加与透明色（AT89 ISP 下载器 · R08-001） |
| [r08-mcs51-toolchain-error-002.md](./r08-mcs51-toolchain-error-002.md) | 错误码 | mcs51-toolchain | 边缘 AI 推理与加速：内存带宽与推理 | 8051 工具链与下载 错误码速查表：内存带宽与推理（SDCC 4.4.0 + stcgal 1.6 · R08-002） |
| [r08-mcs51-toolchain-error-003.md](./r08-mcs51-toolchain-error-003.md) | 错误码 | mcs51-toolchain | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 8051 工具链与下载 错误码速查表：RGB565 颜色格式转换（Keil C51 + STC-ISP · R08-003） |
| [r08-mcs51-toolchain-error-004.md](./r08-mcs51-toolchain-error-004.md) | 错误码 | mcs51-toolchain | 音频接口与采集：音频回环测试方法 | 8051 工具链与下载 错误码速查表：音频回环测试方法（STC-ISP v6.9x（UART/USB 冷启动下载） · R08-004） |
| [r08-mcs51-toolchain-api-001.md](./r08-mcs51-toolchain-api-001.md) | API 对照 | mcs51-toolchain | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 8051 工具链与下载 API 对照速查表：OLED 对比度与偏压设置（SDCC 4.4.0 + stcgal 1.6 · R08-001） |
| [r08-mcs51-toolchain-api-002.md](./r08-mcs51-toolchain-api-002.md) | API 对照 | mcs51-toolchain | 音频接口与采集：麦克风增益与高通滤波 | 8051 工具链与下载 API 对照速查表：麦克风增益与高通滤波（Keil C51 + STC-ISP · R08-002） |
| [r08-mcs51-toolchain-api-003.md](./r08-mcs51-toolchain-api-003.md) | API 对照 | mcs51-toolchain | 摄像头采集与接口：摄像头时钟干扰 | 8051 工具链与下载 API 对照速查表：摄像头时钟干扰（STC-ISP v6.9x（UART/USB 冷启动下载） · R08-003） |
| [r08-mcs51-toolchain-porting-001.md](./r08-mcs51-toolchain-porting-001.md) | 移植/验证 | mcs51-toolchain | 摄像头采集与接口：摄像头待机功耗 | 8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——摄像头待机功耗（STC15 → 8051 工具链与下载 · R08-001） |
| [r08-mcs51-toolchain-porting-002.md](./r08-mcs51-toolchain-porting-002.md) | 移植/验证 | mcs51-toolchain | 显示接口与图形：显示撕裂与刷新同步 | 8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——显示撕裂与刷新同步（STC15 → 8051 工具链与下载 · R08-002） |
| [r08-mcs51-toolchain-porting-003.md](./r08-mcs51-toolchain-porting-003.md) | 移植/验证 | mcs51-toolchain | 边缘 AI 推理与加速：边缘模型存储与加载 | 8051 工具链与下载 移植/验证速查表：从 STM32F1 迁到 8051 工具链与下载——边缘模型存储与加载（STM32F1 → 8051 工具链与下载 · R08-003） |
| [r08-stc15-pinout-001.md](./r08-stc15-pinout-001.md) | 引脚映射 | stc15 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STC15 引脚映射速查表：SPI 屏片选与 DC 时序（STC15F2K60S2 · R08-001） |
| [r08-stc15-pinout-002.md](./r08-stc15-pinout-002.md) | 引脚映射 | stc15 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | STC15 引脚映射速查表：定时器/PWM 音频时钟与采样率（STC15W4K58S4 · R08-002） |
| [r08-stc15-pinout-003.md](./r08-stc15-pinout-003.md) | 引脚映射 | stc15 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STC15 引脚映射速查表：SPI/UART 摄像头模块时序（STC15W408AS · R08-003） |
| [r08-stc15-pinout-004.md](./r08-stc15-pinout-004.md) | 引脚映射 | stc15 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STC15 引脚映射速查表：小尺寸 SPI 屏行场同步（STC15F104W · R08-004） |
| [r08-stc15-pinout-005.md](./r08-stc15-pinout-005.md) | 引脚映射 | stc15 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STC15 引脚映射速查表：TinyML 模型量化 int8（STC15W204S · R08-005） |
| [r08-stc15-pinout-006.md](./r08-stc15-pinout-006.md) | 引脚映射 | stc15 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STC15 引脚映射速查表：SPI 时钟频率与刷新率（STC15F2K60S2 · R08-006） |
| [r08-stc15-pinout-007.md](./r08-stc15-pinout-007.md) | 引脚映射 | stc15 | 音频接口与采集：PWM 音频位宽与占空比 | STC15 引脚映射速查表：PWM 音频位宽与占空比（STC15W4K58S4 · R08-007） |
| [r08-stc15-pinout-008.md](./r08-stc15-pinout-008.md) | 引脚映射 | stc15 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STC15 引脚映射速查表：摄像头串口链路 通道与速率（STC15W408AS · R08-008） |
| [r08-stc15-pinout-009.md](./r08-stc15-pinout-009.md) | 引脚映射 | stc15 | 显示接口与图形：SPI 屏初始化与通道核对 | STC15 引脚映射速查表：SPI 屏初始化与通道核对（STC15F104W · R08-009） |
| [r08-stc15-pinout-010.md](./r08-stc15-pinout-010.md) | 引脚映射 | stc15 | 边缘 AI 推理与加速：模型算子与内存规划 | STC15 引脚映射速查表：模型算子与内存规划（STC15W204S · R08-010） |
| [r08-stc15-pinout-011.md](./r08-stc15-pinout-011.md) | 引脚映射 | stc15 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | STC15 引脚映射速查表：I2C OLED 地址与页刷新（STC15F2K60S2 · R08-011） |
| [r08-stc15-pinout-012.md](./r08-stc15-pinout-012.md) | 引脚映射 | stc15 | 音频接口与采集：音频环形缓冲与更新 | STC15 引脚映射速查表：音频环形缓冲与更新（STC15W4K58S4 · R08-012） |
| [r08-stc15-periph-001.md](./r08-stc15-periph-001.md) | 外设/寄存器 | stc15 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STC15 外设/寄存器速查表：摄像头模块时钟与帧同步（STC15W4K58S4 · R08-001） |
| [r08-stc15-periph-002.md](./r08-stc15-periph-002.md) | 外设/寄存器 | stc15 | 显示接口与图形：小屏显示输出配置 | STC15 外设/寄存器速查表：小屏显示输出配置（STC15W408AS · R08-002） |
| [r08-stc15-periph-003.md](./r08-stc15-periph-003.md) | 外设/寄存器 | stc15 | 边缘 AI 推理与加速：推理时延测量 | STC15 外设/寄存器速查表：推理时延测量（STC15F104W · R08-003） |
| [r08-stc15-periph-004.md](./r08-stc15-periph-004.md) | 外设/寄存器 | stc15 | SPI/I2C 屏与触摸：字库与位图存储布局 | STC15 外设/寄存器速查表：字库与位图存储布局（STC15W204S · R08-004） |
| [r08-stc15-periph-005.md](./r08-stc15-periph-005.md) | 外设/寄存器 | stc15 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | STC15 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC15F2K60S2 · R08-005） |
| [r08-stc15-periph-006.md](./r08-stc15-periph-006.md) | 外设/寄存器 | stc15 | 摄像头采集与接口：帧缓冲与缓冲读取 | STC15 外设/寄存器速查表：帧缓冲与缓冲读取（STC15W4K58S4 · R08-006） |
| [r08-stc15-periph-007.md](./r08-stc15-periph-007.md) | 外设/寄存器 | stc15 | 显示接口与图形：显示图层与窗口裁剪 | STC15 外设/寄存器速查表：显示图层与窗口裁剪（STC15W408AS · R08-007） |
| [r08-stc15-periph-008.md](./r08-stc15-periph-008.md) | 外设/寄存器 | stc15 | 边缘 AI 推理与加速：摄像头推理流水线 | STC15 外设/寄存器速查表：摄像头推理流水线（STC15F104W · R08-008） |
| [r08-stc15-periph-009.md](./r08-stc15-periph-009.md) | 外设/寄存器 | stc15 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STC15 外设/寄存器速查表：LVGL 缓冲与刷新区域（STC15W204S · R08-009） |
| [r08-stc15-periph-010.md](./r08-stc15-periph-010.md) | 外设/寄存器 | stc15 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | STC15 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（STC15F2K60S2 · R08-010） |
| [r08-stc15-periph-011.md](./r08-stc15-periph-011.md) | 外设/寄存器 | stc15 | 摄像头采集与接口：JPEG 帧获取与解码 | STC15 外设/寄存器速查表：JPEG 帧获取与解码（STC15W4K58S4 · R08-011） |
| [r08-stc15-periph-012.md](./r08-stc15-periph-012.md) | 外设/寄存器 | stc15 | 显示接口与图形：缓冲/CPU 图形填充 | STC15 外设/寄存器速查表：缓冲/CPU 图形填充（STC15W408AS · R08-012） |
| [r08-stc15-wiring-001.md](./r08-stc15-wiring-001.md) | 模块接线 | stc15 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STC15 模块接线速查表：CPU/TinyML 推理（STC15W408AS · R08-001） |
| [r08-stc15-wiring-002.md](./r08-stc15-wiring-002.md) | 模块接线 | stc15 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STC15 模块接线速查表：背光 PWM 调光频率（STC15F104W · R08-002） |
| [r08-stc15-wiring-003.md](./r08-stc15-wiring-003.md) | 模块接线 | stc15 | 音频接口与采集：ADC 麦克风采样与偏置 | STC15 模块接线速查表：ADC 麦克风采样与偏置（STC15W204S · R08-003） |
| [r08-stc15-wiring-004.md](./r08-stc15-wiring-004.md) | 模块接线 | stc15 | 摄像头采集与接口：自动曝光与白平衡 | STC15 模块接线速查表：自动曝光与白平衡（STC15F2K60S2 · R08-004） |
| [r08-stc15-wiring-005.md](./r08-stc15-wiring-005.md) | 模块接线 | stc15 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STC15 模块接线速查表：帧缓冲双缓冲与撕裂（STC15W4K58S4 · R08-005） |
| [r08-stc15-wiring-006.md](./r08-stc15-wiring-006.md) | 模块接线 | stc15 | 边缘 AI 推理与加速：模型转换与校准集 | STC15 模块接线速查表：模型转换与校准集（STC15W408AS · R08-006） |
| [r08-stc15-toolchain-001.md](./r08-stc15-toolchain-001.md) | 工具链命令 | stc15 | 音频接口与采集：音频采样率换算 | STC15 工具链命令速查表：音频采样率换算（STC15F104W · R08-001） |
| [r08-stc15-toolchain-002.md](./r08-stc15-toolchain-002.md) | 工具链命令 | stc15 | 摄像头采集与接口：摄像头供电与去耦 | STC15 工具链命令速查表：摄像头供电与去耦（STC15W204S · R08-002） |
| [r08-stc15-toolchain-003.md](./r08-stc15-toolchain-003.md) | 工具链命令 | stc15 | 显示接口与图形：显示电源上电时序 | STC15 工具链命令速查表：显示电源上电时序（STC15F2K60S2 · R08-003） |
| [r08-stc15-toolchain-004.md](./r08-stc15-toolchain-004.md) | 工具链命令 | stc15 | 边缘 AI 推理与加速：关键词唤醒 KWS | STC15 工具链命令速查表：关键词唤醒 KWS（STC15W4K58S4 · R08-004） |
| [r08-stc15-toolchain-005.md](./r08-stc15-toolchain-005.md) | 工具链命令 | stc15 | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | STC15 工具链命令速查表：SPI 屏 单字节轮询刷新（STC15W408AS · R08-005） |
| [r08-stc15-toolchain-006.md](./r08-stc15-toolchain-006.md) | 工具链命令 | stc15 | 音频接口与采集：音频缓冲欠载处理 | STC15 工具链命令速查表：音频缓冲欠载处理（STC15F104W · R08-006） |
| [r08-stc15-toolchain-007.md](./r08-stc15-toolchain-007.md) | 工具链命令 | stc15 | 摄像头采集与接口：排线长度与信号完整性 | STC15 工具链命令速查表：排线长度与信号完整性（STC15W204S · R08-007） |
| [r08-stc15-toolchain-008.md](./r08-stc15-toolchain-008.md) | 工具链命令 | stc15 | 显示接口与图形：屏初始化命令序列 | STC15 工具链命令速查表：屏初始化命令序列（STC15F2K60S2 · R08-008） |
| [r08-stc15-toolchain-009.md](./r08-stc15-toolchain-009.md) | 工具链命令 | stc15 | 边缘 AI 推理与加速：视觉唤醒词 | STC15 工具链命令速查表：视觉唤醒词（STC15W4K58S4 · R08-009） |
| [r08-stc15-error-001.md](./r08-stc15-error-001.md) | 错误码 | stc15 | 显示接口与图形：窗口叠加与透明色 | STC15 错误码速查表：窗口叠加与透明色（STC15W204S · R08-001） |
| [r08-stc15-error-002.md](./r08-stc15-error-002.md) | 错误码 | stc15 | 边缘 AI 推理与加速：内存带宽与推理 | STC15 错误码速查表：内存带宽与推理（STC15F2K60S2 · R08-002） |
| [r08-stc15-error-003.md](./r08-stc15-error-003.md) | 错误码 | stc15 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STC15 错误码速查表：RGB565 颜色格式转换（STC15W4K58S4 · R08-003） |
| [r08-stc15-error-004.md](./r08-stc15-error-004.md) | 错误码 | stc15 | 音频接口与采集：音频回环测试方法 | STC15 错误码速查表：音频回环测试方法（STC15W408AS · R08-004） |
| [r08-stc15-error-005.md](./r08-stc15-error-005.md) | 错误码 | stc15 | 摄像头采集与接口：摄像头帧丢弃排查 | STC15 错误码速查表：摄像头帧丢弃排查（STC15F104W · R08-005） |
| [r08-stc15-error-006.md](./r08-stc15-error-006.md) | 错误码 | stc15 | 显示接口与图形：显示色彩格式与色深 | STC15 错误码速查表：显示色彩格式与色深（STC15W204S · R08-006） |
| [r08-stc15-error-007.md](./r08-stc15-error-007.md) | 错误码 | stc15 | 边缘 AI 推理与加速：双缓冲采集推理 | STC15 错误码速查表：双缓冲采集推理（STC15F2K60S2 · R08-007） |
| [r08-stc15-api-001.md](./r08-stc15-api-001.md) | API 对照 | stc15 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STC15 API 对照速查表：OLED 对比度与偏压设置（STC15F2K60S2 · R08-001） |
| [r08-stc15-api-002.md](./r08-stc15-api-002.md) | API 对照 | stc15 | 音频接口与采集：麦克风增益与高通滤波 | STC15 API 对照速查表：麦克风增益与高通滤波（STC15W4K58S4 · R08-002） |
| [r08-stc15-api-003.md](./r08-stc15-api-003.md) | API 对照 | stc15 | 摄像头采集与接口：摄像头时钟干扰 | STC15 API 对照速查表：摄像头时钟干扰（STC15W408AS · R08-003） |
| [r08-stc15-api-004.md](./r08-stc15-api-004.md) | API 对照 | stc15 | 显示接口与图形：图形显示管线 | STC15 API 对照速查表：图形显示管线（STC15F104W · R08-004） |
| [r08-stc15-api-005.md](./r08-stc15-api-005.md) | API 对照 | stc15 | 边缘 AI 推理与加速：推理功耗与散热 | STC15 API 对照速查表：推理功耗与散热（STC15W204S · R08-005） |
| [r08-stc15-porting-001.md](./r08-stc15-porting-001.md) | 移植/验证 | stc15 | 摄像头采集与接口：摄像头待机功耗 | STC15 移植/验证速查表：从 STC8 迁到 STC15——摄像头待机功耗（STC8 → STC15 · R08-001） |
| [r08-stc15-porting-002.md](./r08-stc15-porting-002.md) | 移植/验证 | stc15 | 显示接口与图形：显示撕裂与刷新同步 | STC15 移植/验证速查表：从 8051 工具链与下载 迁到 STC15——显示撕裂与刷新同步（8051 工具链与下载 → STC15 · R08-002） |
| [r08-stc15-porting-003.md](./r08-stc15-porting-003.md) | 移植/验证 | stc15 | 边缘 AI 推理与加速：边缘模型存储与加载 | STC15 移植/验证速查表：从 8051 工具链与下载 迁到 STC15——边缘模型存储与加载（8051 工具链与下载 → STC15 · R08-003） |
| [r08-stc15-porting-004.md](./r08-stc15-porting-004.md) | 移植/验证 | stc15 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STC15 移植/验证速查表：从 8051 工具链与下载 迁到 STC15——低功耗显示刷新策略（8051 工具链与下载 → STC15 · R08-004） |
| [r08-stc8-pinout-001.md](./r08-stc8-pinout-001.md) | 引脚映射 | stc8 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STC8 引脚映射速查表：SPI 屏片选与 DC 时序（STC8H8K64U · R08-001） |
| [r08-stc8-pinout-002.md](./r08-stc8-pinout-002.md) | 引脚映射 | stc8 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | STC8 引脚映射速查表：定时器/PWM 音频时钟与采样率（STC8A8K64D4 · R08-002） |
| [r08-stc8-pinout-003.md](./r08-stc8-pinout-003.md) | 引脚映射 | stc8 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STC8 引脚映射速查表：SPI/UART 摄像头模块时序（STC8G1K08A · R08-003） |
| [r08-stc8-pinout-004.md](./r08-stc8-pinout-004.md) | 引脚映射 | stc8 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STC8 引脚映射速查表：小尺寸 SPI 屏行场同步（STC8H4K64TL · R08-004） |
| [r08-stc8-pinout-005.md](./r08-stc8-pinout-005.md) | 引脚映射 | stc8 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STC8 引脚映射速查表：TinyML 模型量化 int8（STC8C2K64S4 · R08-005） |
| [r08-stc8-pinout-006.md](./r08-stc8-pinout-006.md) | 引脚映射 | stc8 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STC8 引脚映射速查表：SPI 时钟频率与刷新率（STC8H8K64U · R08-006） |
| [r08-stc8-pinout-007.md](./r08-stc8-pinout-007.md) | 引脚映射 | stc8 | 音频接口与采集：PWM 音频位宽与占空比 | STC8 引脚映射速查表：PWM 音频位宽与占空比（STC8A8K64D4 · R08-007） |
| [r08-stc8-pinout-008.md](./r08-stc8-pinout-008.md) | 引脚映射 | stc8 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STC8 引脚映射速查表：摄像头串口链路 通道与速率（STC8G1K08A · R08-008） |
| [r08-stc8-pinout-009.md](./r08-stc8-pinout-009.md) | 引脚映射 | stc8 | 显示接口与图形：SPI 屏初始化与通道核对 | STC8 引脚映射速查表：SPI 屏初始化与通道核对（STC8H4K64TL · R08-009） |
| [r08-stc8-pinout-010.md](./r08-stc8-pinout-010.md) | 引脚映射 | stc8 | 边缘 AI 推理与加速：模型算子与内存规划 | STC8 引脚映射速查表：模型算子与内存规划（STC8C2K64S4 · R08-010） |
| [r08-stc8-pinout-011.md](./r08-stc8-pinout-011.md) | 引脚映射 | stc8 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | STC8 引脚映射速查表：I2C OLED 地址与页刷新（STC8H8K64U · R08-011） |
| [r08-stc8-pinout-012.md](./r08-stc8-pinout-012.md) | 引脚映射 | stc8 | 音频接口与采集：音频环形缓冲与更新 | STC8 引脚映射速查表：音频环形缓冲与更新（STC8A8K64D4 · R08-012） |
| [r08-stc8-pinout-013.md](./r08-stc8-pinout-013.md) | 引脚映射 | stc8 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | STC8 引脚映射速查表：摄像头 I2C 配置寄存器（STC8G1K08A · R08-013） |
| [r08-stc8-pinout-014.md](./r08-stc8-pinout-014.md) | 引脚映射 | stc8 | 显示接口与图形：SPI 屏与排线 | STC8 引脚映射速查表：SPI 屏与排线（STC8H4K64TL · R08-014） |
| [r08-stc8-pinout-015.md](./r08-stc8-pinout-015.md) | 引脚映射 | stc8 | 边缘 AI 推理与加速：Tensor Arena 大小估算 | STC8 引脚映射速查表：Tensor Arena 大小估算（STC8C2K64S4 · R08-015） |
| [r08-stc8-periph-001.md](./r08-stc8-periph-001.md) | 外设/寄存器 | stc8 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STC8 外设/寄存器速查表：摄像头模块时钟与帧同步（STC8A8K64D4 · R08-001） |
| [r08-stc8-periph-002.md](./r08-stc8-periph-002.md) | 外设/寄存器 | stc8 | 显示接口与图形：小屏显示输出配置 | STC8 外设/寄存器速查表：小屏显示输出配置（STC8G1K08A · R08-002） |
| [r08-stc8-periph-003.md](./r08-stc8-periph-003.md) | 外设/寄存器 | stc8 | 边缘 AI 推理与加速：推理时延测量 | STC8 外设/寄存器速查表：推理时延测量（STC8H4K64TL · R08-003） |
| [r08-stc8-periph-004.md](./r08-stc8-periph-004.md) | 外设/寄存器 | stc8 | SPI/I2C 屏与触摸：字库与位图存储布局 | STC8 外设/寄存器速查表：字库与位图存储布局（STC8C2K64S4 · R08-004） |
| [r08-stc8-periph-005.md](./r08-stc8-periph-005.md) | 外设/寄存器 | stc8 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | STC8 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC8H8K64U · R08-005） |
| [r08-stc8-periph-006.md](./r08-stc8-periph-006.md) | 外设/寄存器 | stc8 | 摄像头采集与接口：帧缓冲与缓冲读取 | STC8 外设/寄存器速查表：帧缓冲与缓冲读取（STC8A8K64D4 · R08-006） |
| [r08-stc8-periph-007.md](./r08-stc8-periph-007.md) | 外设/寄存器 | stc8 | 显示接口与图形：显示图层与窗口裁剪 | STC8 外设/寄存器速查表：显示图层与窗口裁剪（STC8G1K08A · R08-007） |
| [r08-stc8-periph-008.md](./r08-stc8-periph-008.md) | 外设/寄存器 | stc8 | 边缘 AI 推理与加速：摄像头推理流水线 | STC8 外设/寄存器速查表：摄像头推理流水线（STC8H4K64TL · R08-008） |
| [r08-stc8-periph-009.md](./r08-stc8-periph-009.md) | 外设/寄存器 | stc8 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STC8 外设/寄存器速查表：LVGL 缓冲与刷新区域（STC8C2K64S4 · R08-009） |
| [r08-stc8-periph-010.md](./r08-stc8-periph-010.md) | 外设/寄存器 | stc8 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | STC8 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（STC8H8K64U · R08-010） |
| [r08-stc8-periph-011.md](./r08-stc8-periph-011.md) | 外设/寄存器 | stc8 | 摄像头采集与接口：JPEG 帧获取与解码 | STC8 外设/寄存器速查表：JPEG 帧获取与解码（STC8A8K64D4 · R08-011） |
| [r08-stc8-periph-012.md](./r08-stc8-periph-012.md) | 外设/寄存器 | stc8 | 显示接口与图形：缓冲/CPU 图形填充 | STC8 外设/寄存器速查表：缓冲/CPU 图形填充（STC8G1K08A · R08-012） |
| [r08-stc8-periph-013.md](./r08-stc8-periph-013.md) | 外设/寄存器 | stc8 | 边缘 AI 推理与加速：TinyML 算子适配 | STC8 外设/寄存器速查表：TinyML 算子适配（STC8H4K64TL · R08-013） |
| [r08-stc8-periph-014.md](./r08-stc8-periph-014.md) | 外设/寄存器 | stc8 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | STC8 外设/寄存器速查表：触摸 I2C 读取与坐标校准（STC8C2K64S4 · R08-014） |
| [r08-stc8-periph-015.md](./r08-stc8-periph-015.md) | 外设/寄存器 | stc8 | 音频接口与采集：PWM 音频与低通滤波 | STC8 外设/寄存器速查表：PWM 音频与低通滤波（STC8H8K64U · R08-015） |
| [r08-stc8-wiring-001.md](./r08-stc8-wiring-001.md) | 模块接线 | stc8 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STC8 模块接线速查表：CPU/TinyML 推理（STC8G1K08A · R08-001） |
| [r08-stc8-wiring-002.md](./r08-stc8-wiring-002.md) | 模块接线 | stc8 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STC8 模块接线速查表：背光 PWM 调光频率（STC8H4K64TL · R08-002） |
| [r08-stc8-wiring-003.md](./r08-stc8-wiring-003.md) | 模块接线 | stc8 | 音频接口与采集：ADC 麦克风采样与偏置 | STC8 模块接线速查表：ADC 麦克风采样与偏置（STC8C2K64S4 · R08-003） |
| [r08-stc8-wiring-004.md](./r08-stc8-wiring-004.md) | 模块接线 | stc8 | 摄像头采集与接口：自动曝光与白平衡 | STC8 模块接线速查表：自动曝光与白平衡（STC8H8K64U · R08-004） |
| [r08-stc8-wiring-005.md](./r08-stc8-wiring-005.md) | 模块接线 | stc8 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STC8 模块接线速查表：帧缓冲双缓冲与撕裂（STC8A8K64D4 · R08-005） |
| [r08-stc8-wiring-006.md](./r08-stc8-wiring-006.md) | 模块接线 | stc8 | 边缘 AI 推理与加速：模型转换与校准集 | STC8 模块接线速查表：模型转换与校准集（STC8G1K08A · R08-006） |
| [r08-stc8-toolchain-001.md](./r08-stc8-toolchain-001.md) | 工具链命令 | stc8 | 音频接口与采集：音频采样率换算 | STC8 工具链命令速查表：音频采样率换算（STC8H4K64TL · R08-001） |
| [r08-stc8-toolchain-002.md](./r08-stc8-toolchain-002.md) | 工具链命令 | stc8 | 摄像头采集与接口：摄像头供电与去耦 | STC8 工具链命令速查表：摄像头供电与去耦（STC8C2K64S4 · R08-002） |
| [r08-stc8-toolchain-003.md](./r08-stc8-toolchain-003.md) | 工具链命令 | stc8 | 显示接口与图形：显示电源上电时序 | STC8 工具链命令速查表：显示电源上电时序（STC8H8K64U · R08-003） |
| [r08-stc8-toolchain-004.md](./r08-stc8-toolchain-004.md) | 工具链命令 | stc8 | 边缘 AI 推理与加速：关键词唤醒 KWS | STC8 工具链命令速查表：关键词唤醒 KWS（STC8A8K64D4 · R08-004） |
| [r08-stc8-toolchain-005.md](./r08-stc8-toolchain-005.md) | 工具链命令 | stc8 | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | STC8 工具链命令速查表：SPI 屏 单字节轮询刷新（STC8G1K08A · R08-005） |
| [r08-stc8-toolchain-006.md](./r08-stc8-toolchain-006.md) | 工具链命令 | stc8 | 音频接口与采集：音频缓冲欠载处理 | STC8 工具链命令速查表：音频缓冲欠载处理（STC8H4K64TL · R08-006） |
| [r08-stc8-toolchain-007.md](./r08-stc8-toolchain-007.md) | 工具链命令 | stc8 | 摄像头采集与接口：排线长度与信号完整性 | STC8 工具链命令速查表：排线长度与信号完整性（STC8C2K64S4 · R08-007） |
| [r08-stc8-toolchain-008.md](./r08-stc8-toolchain-008.md) | 工具链命令 | stc8 | 显示接口与图形：屏初始化命令序列 | STC8 工具链命令速查表：屏初始化命令序列（STC8H8K64U · R08-008） |
| [r08-stc8-toolchain-009.md](./r08-stc8-toolchain-009.md) | 工具链命令 | stc8 | 边缘 AI 推理与加速：视觉唤醒词 | STC8 工具链命令速查表：视觉唤醒词（STC8A8K64D4 · R08-009） |
| [r08-stc8-toolchain-010.md](./r08-stc8-toolchain-010.md) | 工具链命令 | stc8 | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | STC8 工具链命令速查表：显示屏排线与电平匹配（STC8G1K08A · R08-010） |
| [r08-stc8-error-001.md](./r08-stc8-error-001.md) | 错误码 | stc8 | 显示接口与图形：窗口叠加与透明色 | STC8 错误码速查表：窗口叠加与透明色（STC8C2K64S4 · R08-001） |
| [r08-stc8-error-002.md](./r08-stc8-error-002.md) | 错误码 | stc8 | 边缘 AI 推理与加速：内存带宽与推理 | STC8 错误码速查表：内存带宽与推理（STC8H8K64U · R08-002） |
| [r08-stc8-error-003.md](./r08-stc8-error-003.md) | 错误码 | stc8 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STC8 错误码速查表：RGB565 颜色格式转换（STC8A8K64D4 · R08-003） |
| [r08-stc8-error-004.md](./r08-stc8-error-004.md) | 错误码 | stc8 | 音频接口与采集：音频回环测试方法 | STC8 错误码速查表：音频回环测试方法（STC8G1K08A · R08-004） |
| [r08-stc8-error-005.md](./r08-stc8-error-005.md) | 错误码 | stc8 | 摄像头采集与接口：摄像头帧丢弃排查 | STC8 错误码速查表：摄像头帧丢弃排查（STC8H4K64TL · R08-005） |
| [r08-stc8-error-006.md](./r08-stc8-error-006.md) | 错误码 | stc8 | 显示接口与图形：显示色彩格式与色深 | STC8 错误码速查表：显示色彩格式与色深（STC8C2K64S4 · R08-006） |
| [r08-stc8-error-007.md](./r08-stc8-error-007.md) | 错误码 | stc8 | 边缘 AI 推理与加速：双缓冲采集推理 | STC8 错误码速查表：双缓冲采集推理（STC8H8K64U · R08-007） |
| [r08-stc8-api-001.md](./r08-stc8-api-001.md) | API 对照 | stc8 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STC8 API 对照速查表：OLED 对比度与偏压设置（STC8H8K64U · R08-001） |
| [r08-stc8-api-002.md](./r08-stc8-api-002.md) | API 对照 | stc8 | 音频接口与采集：麦克风增益与高通滤波 | STC8 API 对照速查表：麦克风增益与高通滤波（STC8A8K64D4 · R08-002） |
| [r08-stc8-api-003.md](./r08-stc8-api-003.md) | API 对照 | stc8 | 摄像头采集与接口：摄像头时钟干扰 | STC8 API 对照速查表：摄像头时钟干扰（STC8G1K08A · R08-003） |
| [r08-stc8-api-004.md](./r08-stc8-api-004.md) | API 对照 | stc8 | 显示接口与图形：图形显示管线 | STC8 API 对照速查表：图形显示管线（STC8H4K64TL · R08-004） |
| [r08-stc8-api-005.md](./r08-stc8-api-005.md) | API 对照 | stc8 | 边缘 AI 推理与加速：推理功耗与散热 | STC8 API 对照速查表：推理功耗与散热（STC8C2K64S4 · R08-005） |
| [r08-stc8-api-006.md](./r08-stc8-api-006.md) | API 对照 | stc8 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | STC8 API 对照速查表：TFT 复位与上电时序（STC8H8K64U · R08-006） |
| [r08-stc8-api-007.md](./r08-stc8-api-007.md) | API 对照 | stc8 | 音频接口与采集：麦克风偏置与隔直电容 | STC8 API 对照速查表：麦克风偏置与隔直电容（STC8A8K64D4 · R08-007） |
| [r08-stc8-porting-001.md](./r08-stc8-porting-001.md) | 移植/验证 | stc8 | 摄像头采集与接口：摄像头待机功耗 | STC8 移植/验证速查表：从 STM32F1 迁到 STC8——摄像头待机功耗（STM32F1 → STC8 · R08-001） |
| [r08-stc8-porting-002.md](./r08-stc8-porting-002.md) | 移植/验证 | stc8 | 显示接口与图形：显示撕裂与刷新同步 | STC8 移植/验证速查表：从 经典 8051 迁到 STC8——显示撕裂与刷新同步（经典 8051 → STC8 · R08-002） |
| [r08-stc8-porting-003.md](./r08-stc8-porting-003.md) | 移植/验证 | stc8 | 边缘 AI 推理与加速：边缘模型存储与加载 | STC8 移植/验证速查表：从 ATmega328P 迁到 STC8——边缘模型存储与加载（ATmega328P → STC8 · R08-003） |
| [r08-stc8-porting-004.md](./r08-stc8-porting-004.md) | 移植/验证 | stc8 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STC8 移植/验证速查表：从 STC89 迁到 STC8——低功耗显示刷新策略（STC89 → STC8 · R08-004） |
| [r08-stc8-porting-005.md](./r08-stc8-porting-005.md) | 移植/验证 | stc8 | 音频接口与采集：音频 THD 测量 | STC8 移植/验证速查表：从 STM32F1 迁到 STC8——音频 THD 测量（STM32F1 → STC8 · R08-005） |
| [r08-stc89-pinout-001.md](./r08-stc89-pinout-001.md) | 引脚映射 | stc89 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | STC89 引脚映射速查表：SPI 屏片选与 DC 时序（STC89C52RC · R08-001） |
| [r08-stc89-pinout-002.md](./r08-stc89-pinout-002.md) | 引脚映射 | stc89 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | STC89 引脚映射速查表：定时器/PWM 音频时钟与采样率（STC89C51RC · R08-002） |
| [r08-stc89-pinout-003.md](./r08-stc89-pinout-003.md) | 引脚映射 | stc89 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | STC89 引脚映射速查表：SPI/UART 摄像头模块时序（STC89C58RD+ · R08-003） |
| [r08-stc89-pinout-004.md](./r08-stc89-pinout-004.md) | 引脚映射 | stc89 | 显示接口与图形：小尺寸 SPI 屏行场同步 | STC89 引脚映射速查表：小尺寸 SPI 屏行场同步（STC89LE52RC（3.3V） · R08-004） |
| [r08-stc89-pinout-005.md](./r08-stc89-pinout-005.md) | 引脚映射 | stc89 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | STC89 引脚映射速查表：TinyML 模型量化 int8（STC89C52 最小系统板 · R08-005） |
| [r08-stc89-pinout-006.md](./r08-stc89-pinout-006.md) | 引脚映射 | stc89 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | STC89 引脚映射速查表：SPI 时钟频率与刷新率（STC89C52RC · R08-006） |
| [r08-stc89-pinout-007.md](./r08-stc89-pinout-007.md) | 引脚映射 | stc89 | 音频接口与采集：PWM 音频位宽与占空比 | STC89 引脚映射速查表：PWM 音频位宽与占空比（STC89C51RC · R08-007） |
| [r08-stc89-pinout-008.md](./r08-stc89-pinout-008.md) | 引脚映射 | stc89 | 摄像头采集与接口：摄像头串口链路 通道与速率 | STC89 引脚映射速查表：摄像头串口链路 通道与速率（STC89C58RD+ · R08-008） |
| [r08-stc89-pinout-009.md](./r08-stc89-pinout-009.md) | 引脚映射 | stc89 | 显示接口与图形：SPI 屏初始化与通道核对 | STC89 引脚映射速查表：SPI 屏初始化与通道核对（STC89LE52RC（3.3V） · R08-009） |
| [r08-stc89-pinout-010.md](./r08-stc89-pinout-010.md) | 引脚映射 | stc89 | 边缘 AI 推理与加速：模型算子与内存规划 | STC89 引脚映射速查表：模型算子与内存规划（STC89C52 最小系统板 · R08-010） |
| [r08-stc89-pinout-011.md](./r08-stc89-pinout-011.md) | 引脚映射 | stc89 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | STC89 引脚映射速查表：I2C OLED 地址与页刷新（STC89C52RC · R08-011） |
| [r08-stc89-pinout-012.md](./r08-stc89-pinout-012.md) | 引脚映射 | stc89 | 音频接口与采集：音频环形缓冲与更新 | STC89 引脚映射速查表：音频环形缓冲与更新（STC89C51RC · R08-012） |
| [r08-stc89-periph-001.md](./r08-stc89-periph-001.md) | 外设/寄存器 | stc89 | 摄像头采集与接口：摄像头模块时钟与帧同步 | STC89 外设/寄存器速查表：摄像头模块时钟与帧同步（STC89C51RC · R08-001） |
| [r08-stc89-periph-002.md](./r08-stc89-periph-002.md) | 外设/寄存器 | stc89 | 显示接口与图形：小屏显示输出配置 | STC89 外设/寄存器速查表：小屏显示输出配置（STC89C58RD+ · R08-002） |
| [r08-stc89-periph-003.md](./r08-stc89-periph-003.md) | 外设/寄存器 | stc89 | 边缘 AI 推理与加速：推理时延测量 | STC89 外设/寄存器速查表：推理时延测量（STC89LE52RC（3.3V） · R08-003） |
| [r08-stc89-periph-004.md](./r08-stc89-periph-004.md) | 外设/寄存器 | stc89 | SPI/I2C 屏与触摸：字库与位图存储布局 | STC89 外设/寄存器速查表：字库与位图存储布局（STC89C52 最小系统板 · R08-004） |
| [r08-stc89-periph-005.md](./r08-stc89-periph-005.md) | 外设/寄存器 | stc89 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | STC89 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC89C52RC · R08-005） |
| [r08-stc89-periph-006.md](./r08-stc89-periph-006.md) | 外设/寄存器 | stc89 | 摄像头采集与接口：帧缓冲与缓冲读取 | STC89 外设/寄存器速查表：帧缓冲与缓冲读取（STC89C51RC · R08-006） |
| [r08-stc89-periph-007.md](./r08-stc89-periph-007.md) | 外设/寄存器 | stc89 | 显示接口与图形：显示图层与窗口裁剪 | STC89 外设/寄存器速查表：显示图层与窗口裁剪（STC89C58RD+ · R08-007） |
| [r08-stc89-periph-008.md](./r08-stc89-periph-008.md) | 外设/寄存器 | stc89 | 边缘 AI 推理与加速：摄像头推理流水线 | STC89 外设/寄存器速查表：摄像头推理流水线（STC89LE52RC（3.3V） · R08-008） |
| [r08-stc89-periph-009.md](./r08-stc89-periph-009.md) | 外设/寄存器 | stc89 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | STC89 外设/寄存器速查表：LVGL 缓冲与刷新区域（STC89C52 最小系统板 · R08-009） |
| [r08-stc89-periph-010.md](./r08-stc89-periph-010.md) | 外设/寄存器 | stc89 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | STC89 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（STC89C52RC · R08-010） |
| [r08-stc89-periph-011.md](./r08-stc89-periph-011.md) | 外设/寄存器 | stc89 | 摄像头采集与接口：JPEG 帧获取与解码 | STC89 外设/寄存器速查表：JPEG 帧获取与解码（STC89C51RC · R08-011） |
| [r08-stc89-periph-012.md](./r08-stc89-periph-012.md) | 外设/寄存器 | stc89 | 显示接口与图形：缓冲/CPU 图形填充 | STC89 外设/寄存器速查表：缓冲/CPU 图形填充（STC89C58RD+ · R08-012） |
| [r08-stc89-wiring-001.md](./r08-stc89-wiring-001.md) | 模块接线 | stc89 | 边缘 AI 推理与加速：CPU/TinyML 推理 | STC89 模块接线速查表：CPU/TinyML 推理（STC89C58RD+ · R08-001） |
| [r08-stc89-wiring-002.md](./r08-stc89-wiring-002.md) | 模块接线 | stc89 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | STC89 模块接线速查表：背光 PWM 调光频率（STC89LE52RC（3.3V） · R08-002） |
| [r08-stc89-wiring-003.md](./r08-stc89-wiring-003.md) | 模块接线 | stc89 | 音频接口与采集：ADC 麦克风采样与偏置 | STC89 模块接线速查表：ADC 麦克风采样与偏置（STC89C52 最小系统板 · R08-003） |
| [r08-stc89-wiring-004.md](./r08-stc89-wiring-004.md) | 模块接线 | stc89 | 摄像头采集与接口：自动曝光与白平衡 | STC89 模块接线速查表：自动曝光与白平衡（STC89C52RC · R08-004） |
| [r08-stc89-wiring-005.md](./r08-stc89-wiring-005.md) | 模块接线 | stc89 | 显示接口与图形：帧缓冲双缓冲与撕裂 | STC89 模块接线速查表：帧缓冲双缓冲与撕裂（STC89C51RC · R08-005） |
| [r08-stc89-toolchain-001.md](./r08-stc89-toolchain-001.md) | 工具链命令 | stc89 | 音频接口与采集：音频采样率换算 | STC89 工具链命令速查表：音频采样率换算（STC89LE52RC（3.3V） · R08-001） |
| [r08-stc89-toolchain-002.md](./r08-stc89-toolchain-002.md) | 工具链命令 | stc89 | 摄像头采集与接口：摄像头供电与去耦 | STC89 工具链命令速查表：摄像头供电与去耦（STC89C52 最小系统板 · R08-002） |
| [r08-stc89-toolchain-003.md](./r08-stc89-toolchain-003.md) | 工具链命令 | stc89 | 显示接口与图形：显示电源上电时序 | STC89 工具链命令速查表：显示电源上电时序（STC89C52RC · R08-003） |
| [r08-stc89-toolchain-004.md](./r08-stc89-toolchain-004.md) | 工具链命令 | stc89 | 边缘 AI 推理与加速：关键词唤醒 KWS | STC89 工具链命令速查表：关键词唤醒 KWS（STC89C51RC · R08-004） |
| [r08-stc89-toolchain-005.md](./r08-stc89-toolchain-005.md) | 工具链命令 | stc89 | SPI/I2C 屏与触摸：SPI 屏 单字节轮询刷新 | STC89 工具链命令速查表：SPI 屏 单字节轮询刷新（STC89C58RD+ · R08-005） |
| [r08-stc89-toolchain-006.md](./r08-stc89-toolchain-006.md) | 工具链命令 | stc89 | 音频接口与采集：音频缓冲欠载处理 | STC89 工具链命令速查表：音频缓冲欠载处理（STC89LE52RC（3.3V） · R08-006） |
| [r08-stc89-toolchain-007.md](./r08-stc89-toolchain-007.md) | 工具链命令 | stc89 | 摄像头采集与接口：排线长度与信号完整性 | STC89 工具链命令速查表：排线长度与信号完整性（STC89C52 最小系统板 · R08-007） |
| [r08-stc89-toolchain-008.md](./r08-stc89-toolchain-008.md) | 工具链命令 | stc89 | 显示接口与图形：屏初始化命令序列 | STC89 工具链命令速查表：屏初始化命令序列（STC89C52RC · R08-008） |
| [r08-stc89-toolchain-009.md](./r08-stc89-toolchain-009.md) | 工具链命令 | stc89 | 边缘 AI 推理与加速：视觉唤醒词 | STC89 工具链命令速查表：视觉唤醒词（STC89C51RC · R08-009） |
| [r08-stc89-error-001.md](./r08-stc89-error-001.md) | 错误码 | stc89 | 显示接口与图形：窗口叠加与透明色 | STC89 错误码速查表：窗口叠加与透明色（STC89C52 最小系统板 · R08-001） |
| [r08-stc89-error-002.md](./r08-stc89-error-002.md) | 错误码 | stc89 | 边缘 AI 推理与加速：内存带宽与推理 | STC89 错误码速查表：内存带宽与推理（STC89C52RC · R08-002） |
| [r08-stc89-error-003.md](./r08-stc89-error-003.md) | 错误码 | stc89 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | STC89 错误码速查表：RGB565 颜色格式转换（STC89C51RC · R08-003） |
| [r08-stc89-error-004.md](./r08-stc89-error-004.md) | 错误码 | stc89 | 音频接口与采集：音频回环测试方法 | STC89 错误码速查表：音频回环测试方法（STC89C58RD+ · R08-004） |
| [r08-stc89-error-005.md](./r08-stc89-error-005.md) | 错误码 | stc89 | 摄像头采集与接口：摄像头帧丢弃排查 | STC89 错误码速查表：摄像头帧丢弃排查（STC89LE52RC（3.3V） · R08-005） |
| [r08-stc89-error-006.md](./r08-stc89-error-006.md) | 错误码 | stc89 | 显示接口与图形：显示色彩格式与色深 | STC89 错误码速查表：显示色彩格式与色深（STC89C52 最小系统板 · R08-006） |
| [r08-stc89-error-007.md](./r08-stc89-error-007.md) | 错误码 | stc89 | 边缘 AI 推理与加速：双缓冲采集推理 | STC89 错误码速查表：双缓冲采集推理（STC89C52RC · R08-007） |
| [r08-stc89-api-001.md](./r08-stc89-api-001.md) | API 对照 | stc89 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | STC89 API 对照速查表：OLED 对比度与偏压设置（STC89C52RC · R08-001） |
| [r08-stc89-api-002.md](./r08-stc89-api-002.md) | API 对照 | stc89 | 音频接口与采集：麦克风增益与高通滤波 | STC89 API 对照速查表：麦克风增益与高通滤波（STC89C51RC · R08-002） |
| [r08-stc89-api-003.md](./r08-stc89-api-003.md) | API 对照 | stc89 | 摄像头采集与接口：摄像头时钟干扰 | STC89 API 对照速查表：摄像头时钟干扰（STC89C58RD+ · R08-003） |
| [r08-stc89-api-004.md](./r08-stc89-api-004.md) | API 对照 | stc89 | 显示接口与图形：图形显示管线 | STC89 API 对照速查表：图形显示管线（STC89LE52RC（3.3V） · R08-004） |
| [r08-stc89-api-005.md](./r08-stc89-api-005.md) | API 对照 | stc89 | 边缘 AI 推理与加速：推理功耗与散热 | STC89 API 对照速查表：推理功耗与散热（STC89C52 最小系统板 · R08-005） |
| [r08-stc89-api-006.md](./r08-stc89-api-006.md) | API 对照 | stc89 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | STC89 API 对照速查表：TFT 复位与上电时序（STC89C52RC · R08-006） |
| [r08-stc89-porting-001.md](./r08-stc89-porting-001.md) | 移植/验证 | stc89 | 摄像头采集与接口：摄像头待机功耗 | STC89 移植/验证速查表：从 STM32F1 迁到 STC89——摄像头待机功耗（STM32F1 → STC89 · R08-001） |
| [r08-stc89-porting-002.md](./r08-stc89-porting-002.md) | 移植/验证 | stc89 | 显示接口与图形：显示撕裂与刷新同步 | STC89 移植/验证速查表：从 STC15 迁到 STC89——显示撕裂与刷新同步（STC15 → STC89 · R08-002） |
| [r08-stc89-porting-003.md](./r08-stc89-porting-003.md) | 移植/验证 | stc89 | 边缘 AI 推理与加速：边缘模型存储与加载 | STC89 移植/验证速查表：从 STC15 迁到 STC89——边缘模型存储与加载（STC15 → STC89 · R08-003） |
| [r08-stc89-porting-004.md](./r08-stc89-porting-004.md) | 移植/验证 | stc89 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——低功耗显示刷新策略（ATmega328P → STC89 · R08-004） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
