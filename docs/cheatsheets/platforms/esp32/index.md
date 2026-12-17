---
title: "ESP32 家族 硬件速查表（R01）"
sidebar_label: "ESP32 家族"
---

# ESP32 家族 硬件速查表（R01）

> 本组共 450 张速查表，覆盖 7 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| esp32-classic（ESP32 classic） | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 7、移植/验证 6 |
| esp32-s2（ESP32-S2） | 45 | 引脚映射 9、外设/寄存器 9、模块接线 6、工具链命令 6、错误码 6、API 对照 5、移植/验证 4 |
| esp32-s3（ESP32-S3） | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 13、错误码 11、API 对照 11、移植/验证 8 |
| esp32-c3（ESP32-C3） | 65 | 引脚映射 13、外设/寄存器 13、模块接线 8、工具链命令 9、错误码 8、API 对照 8、移植/验证 6 |
| esp32-c6（ESP32-C6） | 70 | 引脚映射 14、外设/寄存器 14、模块接线 9、工具链命令 10、错误码 8、API 对照 9、移植/验证 6 |
| esp32-others（ESP32-C2/C5/C61/H2/P4） | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 14、错误码 11、API 对照 11、移植/验证 7 |
| esp32-cross（ESP32 家族跨型号） | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-esp32-c3-api-001.md](./r01-esp32-c3-api-001.md) | API 对照 | ESP32-C3 | ESP32-C3 API 对照速查表：OTA 固件升级（ESP32-C3-WROOM-02 · R01-001） |
| [r01-esp32-c3-api-002.md](./r01-esp32-c3-api-002.md) | API 对照 | ESP32-C3 | ESP32-C3 API 对照速查表：PWM (LEDC)（ESP32-C3-DevKitM-1 · R01-002） |
| [r01-esp32-c3-api-003.md](./r01-esp32-c3-api-003.md) | API 对照 | ESP32-C3 | ESP32-C3 API 对照速查表：GPIO 输入/上下拉（ESP32-C3-SuperMini · R01-003） |
| [r01-esp32-c3-api-004.md](./r01-esp32-c3-api-004.md) | API 对照 | ESP32-C3 | ESP32-C3 API 对照速查表：RMT/WS2812（ESP32-C3-MINI-1 · R01-004） |
| [r01-esp32-c3-api-005.md](./r01-esp32-c3-api-005.md) | API 对照 | ESP32-C3 | ESP32-C3 API 对照速查表：ADC 单次读取（ESP32-C3-WROOM-02 · R01-005） |
| [r01-esp32-c3-api-006.md](./r01-esp32-c3-api-006.md) | API 对照 | ESP32-C3 | ESP32-C3 API 对照速查表：OTA 固件升级（ESP32-C3-DevKitM-1 · R01-006） |
| [r01-esp32-c3-api-007.md](./r01-esp32-c3-api-007.md) | API 对照 | ESP32-C3 | ESP32-C3 API 对照速查表：GPIO 初始化/输出（ESP32-C3-SuperMini · R01-007） |
| [r01-esp32-c3-api-008.md](./r01-esp32-c3-api-008.md) | API 对照 | ESP32-C3 | ESP32-C3 API 对照速查表：定时器/延时（ESP32-C3-MINI-1 · R01-008） |
| [r01-esp32-c3-error-001.md](./r01-esp32-c3-error-001.md) | 错误码 | ESP32-C3 | ESP32-C3 错误码速查表：E (xxx) esp_ota_ops: OTA image val…（ESP32-C3-WROOM-02 · R01-001） |
| [r01-esp32-c3-error-002.md](./r01-esp32-c3-error-002.md) | 错误码 | ESP32-C3 | ESP32-C3 错误码速查表：E (xxx) twai: bus-off / CAN 无数据（ESP32-C3-DevKitM-1 · R01-002） |
| [r01-esp32-c3-error-003.md](./r01-esp32-c3-error-003.md) | 错误码 | ESP32-C3 | ESP32-C3 错误码速查表：A fatal error occurred: Failed to …（ESP32-C3-SuperMini · R01-003） |
| [r01-esp32-c3-error-004.md](./r01-esp32-c3-error-004.md) | 错误码 | ESP32-C3 | ESP32-C3 错误码速查表：A fatal error occurred: Failed to …（ESP32-C3-MINI-1 · R01-004） |
| [r01-esp32-c3-error-005.md](./r01-esp32-c3-error-005.md) | 错误码 | ESP32-C3 | ESP32-C3 错误码速查表：E (xxx) SPI_FAST_FLASH_BOOT: Faile…（ESP32-C3-WROOM-02 · R01-005） |
| [r01-esp32-c3-error-006.md](./r01-esp32-c3-error-006.md) | 错误码 | ESP32-C3 | ESP32-C3 错误码速查表：invalid header: 0xffffffff（ESP32-C3-DevKitM-1 · R01-006） |
| [r01-esp32-c3-error-007.md](./r01-esp32-c3-error-007.md) | 错误码 | ESP32-C3 | ESP32-C3 错误码速查表：A fatal error occurred: MD5 of fil…（ESP32-C3-SuperMini · R01-007） |
| [r01-esp32-c3-error-008.md](./r01-esp32-c3-error-008.md) | 错误码 | ESP32-C3 | ESP32-C3 错误码速查表：invalid header: 0xffffffff（ESP32-C3-MINI-1 · R01-008） |
| [r01-esp32-c3-periph-001.md](./r01-esp32-c3-periph-001.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：USB OTG / Serial-JTAG（ESP32-C3-WROOM-02 · R01-001） |
| [r01-esp32-c3-periph-002.md](./r01-esp32-c3-periph-002.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：低功耗 RTC/LP（ESP32-C3-DevKitM-1 · R01-002） |
| [r01-esp32-c3-periph-003.md](./r01-esp32-c3-periph-003.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32-C3-SuperMini · R01-003） |
| [r01-esp32-c3-periph-004.md](./r01-esp32-c3-periph-004.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：eFuse（ESP32-C3-MINI-1 · R01-004） |
| [r01-esp32-c3-periph-005.md](./r01-esp32-c3-periph-005.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：LEDC / RMT（ESP32-C3-WROOM-02 · R01-005） |
| [r01-esp32-c3-periph-006.md](./r01-esp32-c3-periph-006.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：GPIO / IO_MUX（ESP32-C3-DevKitM-1 · R01-006） |
| [r01-esp32-c3-periph-007.md](./r01-esp32-c3-periph-007.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：eFuse（ESP32-C3-SuperMini · R01-007） |
| [r01-esp32-c3-periph-008.md](./r01-esp32-c3-periph-008.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：低功耗 RTC/LP（ESP32-C3-MINI-1 · R01-008） |
| [r01-esp32-c3-periph-009.md](./r01-esp32-c3-periph-009.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：eFuse（ESP32-C3-WROOM-02 · R01-009） |
| [r01-esp32-c3-periph-010.md](./r01-esp32-c3-periph-010.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-C3-DevKitM-1 · R01-010） |
| [r01-esp32-c3-periph-011.md](./r01-esp32-c3-periph-011.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：Bluetooth LE / Classic（ESP32-C3-SuperMini · R01-011） |
| [r01-esp32-c3-periph-012.md](./r01-esp32-c3-periph-012.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：HMAC / AES / SHA / RSA / RNG（ESP32-C3-MINI-1 · R01-012） |
| [r01-esp32-c3-periph-013.md](./r01-esp32-c3-periph-013.md) | 外设/寄存器 | ESP32-C3 | ESP32-C3 外设/寄存器速查表：RMT（ESP32-C3-WROOM-02 · R01-013） |
| [r01-esp32-c3-pinout-001.md](./r01-esp32-c3-pinout-001.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO2 / GPIO8 / GPIO9（ESP32-C3-WROOM-02 · R01-001） |
| [r01-esp32-c3-pinout-002.md](./r01-esp32-c3-pinout-002.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO0–GPIO5（ESP32-C3-DevKitM-1 · R01-002） |
| [r01-esp32-c3-pinout-003.md](./r01-esp32-c3-pinout-003.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO7（ESP32-C3-SuperMini · R01-003） |
| [r01-esp32-c3-pinout-004.md](./r01-esp32-c3-pinout-004.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：PWM/定时器资源（ESP32-C3）（ESP32-C3-MINI-1 · R01-004） |
| [r01-esp32-c3-pinout-005.md](./r01-esp32-c3-pinout-005.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO2（ESP32-C3-WROOM-02 · R01-005） |
| [r01-esp32-c3-pinout-006.md](./r01-esp32-c3-pinout-006.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO19（ESP32-C3-DevKitM-1 · R01-006） |
| [r01-esp32-c3-pinout-007.md](./r01-esp32-c3-pinout-007.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：EN / 3V3 / 5V / GND（ESP32-C3-SuperMini · R01-007） |
| [r01-esp32-c3-pinout-008.md](./r01-esp32-c3-pinout-008.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO2（ESP32-C3-MINI-1 · R01-008） |
| [r01-esp32-c3-pinout-009.md](./r01-esp32-c3-pinout-009.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO21（ESP32-C3-WROOM-02 · R01-009） |
| [r01-esp32-c3-pinout-010.md](./r01-esp32-c3-pinout-010.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：电源与去耦（ESP32-C3）（ESP32-C3-DevKitM-1 · R01-010） |
| [r01-esp32-c3-pinout-011.md](./r01-esp32-c3-pinout-011.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO0–GPIO5（ESP32-C3-SuperMini · R01-011） |
| [r01-esp32-c3-pinout-012.md](./r01-esp32-c3-pinout-012.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO8（ESP32-C3-MINI-1 · R01-012） |
| [r01-esp32-c3-pinout-013.md](./r01-esp32-c3-pinout-013.md) | 引脚映射 | ESP32-C3 | ESP32-C3 引脚映射速查表：GPIO18–GPIO21（ESP32-C3-WROOM-02 · R01-013） |
| [r01-esp32-c3-porting-001.md](./r01-esp32-c3-porting-001.md) | 移植/验证 | ESP32-C3 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：GPIO 与引脚映射（ESP32-C3-WROOM-02 · R01-001） |
| [r01-esp32-c3-porting-002.md](./r01-esp32-c3-porting-002.md) | 移植/验证 | ESP32-C3 | ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 RP2040：时钟与延时（ESP32-C3-DevKitM-1 · R01-002） |
| [r01-esp32-c3-porting-003.md](./r01-esp32-c3-porting-003.md) | 移植/验证 | ESP32-C3 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：UART/I2C/SPI 外设（ESP32-C3-SuperMini · R01-003） |
| [r01-esp32-c3-porting-004.md](./r01-esp32-c3-porting-004.md) | 移植/验证 | ESP32-C3 | ESP32-C3 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-C3-MINI-1 · R01-004） |
| [r01-esp32-c3-porting-005.md](./r01-esp32-c3-porting-005.md) | 移植/验证 | ESP32-C3 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：ADC/PWM 模拟外设（ESP32-C3-WROOM-02 · R01-005） |
| [r01-esp32-c3-porting-006.md](./r01-esp32-c3-porting-006.md) | 移植/验证 | ESP32-C3 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-C3-DevKitM-1 · R01-006） |
| [r01-esp32-c3-toolchain-001.md](./r01-esp32-c3-toolchain-001.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：esptool 识别芯片（ESP32-C3-WROOM-02 · R01-001） |
| [r01-esp32-c3-toolchain-002.md](./r01-esp32-c3-toolchain-002.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：烧录并监控（ESP32-C3-DevKitM-1 · R01-002） |
| [r01-esp32-c3-toolchain-003.md](./r01-esp32-c3-toolchain-003.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：eFuse 汇总（ESP32-C3-SuperMini · R01-003） |
| [r01-esp32-c3-toolchain-004.md](./r01-esp32-c3-toolchain-004.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：工程配置（ESP32-C3-MINI-1 · R01-004） |
| [r01-esp32-c3-toolchain-005.md](./r01-esp32-c3-toolchain-005.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：配置另存/对比（ESP32-C3-WROOM-02 · R01-005） |
| [r01-esp32-c3-toolchain-006.md](./r01-esp32-c3-toolchain-006.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：烧录分区表/引导（ESP32-C3-DevKitM-1 · R01-006） |
| [r01-esp32-c3-toolchain-007.md](./r01-esp32-c3-toolchain-007.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：安装/版本检查（ESP32-C3-SuperMini · R01-007） |
| [r01-esp32-c3-toolchain-008.md](./r01-esp32-c3-toolchain-008.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：OpenOCD JTAG 调试（ESP32-C3-MINI-1 · R01-008） |
| [r01-esp32-c3-toolchain-009.md](./r01-esp32-c3-toolchain-009.md) | 工具链命令 | ESP32-C3 | ESP32-C3 工具链命令速查表：创建工程（ESP32-C3-WROOM-02 · R01-009） |
| [r01-esp32-c3-wiring-001.md](./r01-esp32-c3-wiring-001.md) | 模块接线 | ESP32-C3 | ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-WROOM-02 · R01-001） |
| [r01-esp32-c3-wiring-002.md](./r01-esp32-c3-wiring-002.md) | 模块接线 | ESP32-C3 | ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-DevKitM-1 · R01-002） |
| [r01-esp32-c3-wiring-003.md](./r01-esp32-c3-wiring-003.md) | 模块接线 | ESP32-C3 | ESP32-C3 模块接线速查表：HC-SR501 PIR 人体红外（ESP32-C3-SuperMini · R01-003） |
| [r01-esp32-c3-wiring-004.md](./r01-esp32-c3-wiring-004.md) | 模块接线 | ESP32-C3 | ESP32-C3 模块接线速查表：有源/无源蜂鸣器（ESP32-C3-MINI-1 · R01-004） |
| [r01-esp32-c3-wiring-005.md](./r01-esp32-c3-wiring-005.md) | 模块接线 | ESP32-C3 | ESP32-C3 模块接线速查表：INA219 电流/电压监测（ESP32-C3-WROOM-02 · R01-005） |
| [r01-esp32-c3-wiring-006.md](./r01-esp32-c3-wiring-006.md) | 模块接线 | ESP32-C3 | ESP32-C3 模块接线速查表：继电器模块（1/2/4 路）（ESP32-C3-DevKitM-1 · R01-006） |
| [r01-esp32-c3-wiring-007.md](./r01-esp32-c3-wiring-007.md) | 模块接线 | ESP32-C3 | ESP32-C3 模块接线速查表：ILI9341 2.4/2.8寸 SPI TFT（ESP32-C3-SuperMini · R01-007） |
| [r01-esp32-c3-wiring-008.md](./r01-esp32-c3-wiring-008.md) | 模块接线 | ESP32-C3 | ESP32-C3 模块接线速查表：有源/无源蜂鸣器（ESP32-C3-MINI-1 · R01-008） |
| [r01-esp32-c6-api-001.md](./r01-esp32-c6-api-001.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：NVS 键值存储（ESP32-C6-WROOM-1 · R01-001） |
| [r01-esp32-c6-api-002.md](./r01-esp32-c6-api-002.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：分区表/文件系统（ESP32-C6-DevKitC-1 · R01-002） |
| [r01-esp32-c6-api-003.md](./r01-esp32-c6-api-003.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：GPIO 初始化/输出（ESP32-C6-DevKitM-1 · R01-003） |
| [r01-esp32-c6-api-004.md](./r01-esp32-c6-api-004.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：定时器/延时（ESP32-C6-MINI-1 · R01-004） |
| [r01-esp32-c6-api-005.md](./r01-esp32-c6-api-005.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：UART 初始化/收发（ESP32-C6-WROOM-1 · R01-005） |
| [r01-esp32-c6-api-006.md](./r01-esp32-c6-api-006.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：NVS 键值存储（ESP32-C6-DevKitC-1 · R01-006） |
| [r01-esp32-c6-api-007.md](./r01-esp32-c6-api-007.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：GPIO 初始化/输出（ESP32-C6-DevKitM-1 · R01-007） |
| [r01-esp32-c6-api-008.md](./r01-esp32-c6-api-008.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：TWAI/CAN（ESP32-C6-MINI-1 · R01-008） |
| [r01-esp32-c6-api-009.md](./r01-esp32-c6-api-009.md) | API 对照 | ESP32-C6 | ESP32-C6 API 对照速查表：Wi-Fi STA 连接（ESP32-C6-WROOM-1 · R01-009） |
| [r01-esp32-c6-error-001.md](./r01-esp32-c6-error-001.md) | 错误码 | ESP32-C6 | ESP32-C6 错误码速查表：E (xxx) esp_ota_ops: OTA image val…（ESP32-C6-WROOM-1 · R01-001） |
| [r01-esp32-c6-error-002.md](./r01-esp32-c6-error-002.md) | 错误码 | ESP32-C6 | ESP32-C6 错误码速查表：E (xxx) wifi: esp_wifi_connect fai…（ESP32-C6-DevKitC-1 · R01-002） |
| [r01-esp32-c6-error-003.md](./r01-esp32-c6-error-003.md) | 错误码 | ESP32-C6 | ESP32-C6 错误码速查表：A fatal error occurred: Failed to …（ESP32-C6-DevKitM-1 · R01-003） |
| [r01-esp32-c6-error-004.md](./r01-esp32-c6-error-004.md) | 错误码 | ESP32-C6 | ESP32-C6 错误码速查表：E (xxx) i2c: / i2c.master: I2C tra…（ESP32-C6-MINI-1 · R01-004） |
| [r01-esp32-c6-error-005.md](./r01-esp32-c6-error-005.md) | 错误码 | ESP32-C6 | ESP32-C6 错误码速查表：E (xxx) rmt: ... / WS2812 闪烁或无色（ESP32-C6-WROOM-1 · R01-005） |
| [r01-esp32-c6-error-006.md](./r01-esp32-c6-error-006.md) | 错误码 | ESP32-C6 | ESP32-C6 错误码速查表：rst:0x1 (POWERON_RESET),boot:0x8 (…（ESP32-C6-DevKitC-1 · R01-006） |
| [r01-esp32-c6-error-007.md](./r01-esp32-c6-error-007.md) | 错误码 | ESP32-C6 | ESP32-C6 错误码速查表：E (xxx) usb_serial_jtag: ... / USB…（ESP32-C6-DevKitM-1 · R01-007） |
| [r01-esp32-c6-error-008.md](./r01-esp32-c6-error-008.md) | 错误码 | ESP32-C6 | ESP32-C6 错误码速查表：A fatal error occurred: MD5 of fil…（ESP32-C6-MINI-1 · R01-008） |
| [r01-esp32-c6-periph-001.md](./r01-esp32-c6-periph-001.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：RMT（ESP32-C6-WROOM-1 · R01-001） |
| [r01-esp32-c6-periph-002.md](./r01-esp32-c6-periph-002.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：Wi-Fi 6 (802.11ax)（ESP32-C6-DevKitC-1 · R01-002） |
| [r01-esp32-c6-periph-003.md](./r01-esp32-c6-periph-003.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：GPIO / IO_MUX（ESP32-C6-DevKitM-1 · R01-003） |
| [r01-esp32-c6-periph-004.md](./r01-esp32-c6-periph-004.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：I2C（ESP32-C6-MINI-1 · R01-004） |
| [r01-esp32-c6-periph-005.md](./r01-esp32-c6-periph-005.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：eFuse（ESP32-C6-WROOM-1 · R01-005） |
| [r01-esp32-c6-periph-006.md](./r01-esp32-c6-periph-006.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：USB Serial/JTAG（ESP32-C6-DevKitC-1 · R01-006） |
| [r01-esp32-c6-periph-007.md](./r01-esp32-c6-periph-007.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：HMAC / AES / SHA / RSA / RNG（ESP32-C6-DevKitM-1 · R01-007） |
| [r01-esp32-c6-periph-008.md](./r01-esp32-c6-periph-008.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：GPIO / IO_MUX（ESP32-C6-MINI-1 · R01-008） |
| [r01-esp32-c6-periph-009.md](./r01-esp32-c6-periph-009.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：Wi-Fi 6 (802.11ax)（ESP32-C6-WROOM-1 · R01-009） |
| [r01-esp32-c6-periph-010.md](./r01-esp32-c6-periph-010.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：802.15.4（Thread/Zigbee）（ESP32-C6-DevKitC-1 · R01-010） |
| [r01-esp32-c6-periph-011.md](./r01-esp32-c6-periph-011.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：RMT（ESP32-C6-DevKitM-1 · R01-011） |
| [r01-esp32-c6-periph-012.md](./r01-esp32-c6-periph-012.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-C6-MINI-1 · R01-012） |
| [r01-esp32-c6-periph-013.md](./r01-esp32-c6-periph-013.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：ADC（ESP32-C6-WROOM-1 · R01-013） |
| [r01-esp32-c6-periph-014.md](./r01-esp32-c6-periph-014.md) | 外设/寄存器 | ESP32-C6 | ESP32-C6 外设/寄存器速查表：USB OTG / Serial-JTAG（ESP32-C6-DevKitC-1 · R01-014） |
| [r01-esp32-c6-pinout-001.md](./r01-esp32-c6-pinout-001.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：GPIO1（ESP32-C6-WROOM-1 · R01-001） |
| [r01-esp32-c6-pinout-002.md](./r01-esp32-c6-pinout-002.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：电气与驱动能力（ESP32-C6）（ESP32-C6-DevKitC-1 · R01-002） |
| [r01-esp32-c6-pinout-003.md](./r01-esp32-c6-pinout-003.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：ADC/模拟输入（ESP32-C6）（ESP32-C6-DevKitM-1 · R01-003） |
| [r01-esp32-c6-pinout-004.md](./r01-esp32-c6-pinout-004.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：GPIO13（ESP32-C6-MINI-1 · R01-004） |
| [r01-esp32-c6-pinout-005.md](./r01-esp32-c6-pinout-005.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：电源与去耦（ESP32-C6）（ESP32-C6-WROOM-1 · R01-005） |
| [r01-esp32-c6-pinout-006.md](./r01-esp32-c6-pinout-006.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：GPIO14（ESP32-C6-DevKitC-1 · R01-006） |
| [r01-esp32-c6-pinout-007.md](./r01-esp32-c6-pinout-007.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：GPIO8（ESP32-C6-DevKitM-1 · R01-007） |
| [r01-esp32-c6-pinout-008.md](./r01-esp32-c6-pinout-008.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：GPIO17（ESP32-C6-MINI-1 · R01-008） |
| [r01-esp32-c6-pinout-009.md](./r01-esp32-c6-pinout-009.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：电气与驱动能力（ESP32-C6）（ESP32-C6-WROOM-1 · R01-009） |
| [r01-esp32-c6-pinout-010.md](./r01-esp32-c6-pinout-010.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：GPIO11（ESP32-C6-DevKitC-1 · R01-010） |
| [r01-esp32-c6-pinout-011.md](./r01-esp32-c6-pinout-011.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：串口/总线默认引脚（ESP32-C6）（ESP32-C6-DevKitM-1 · R01-011） |
| [r01-esp32-c6-pinout-012.md](./r01-esp32-c6-pinout-012.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：GPIO3（ESP32-C6-MINI-1 · R01-012） |
| [r01-esp32-c6-pinout-013.md](./r01-esp32-c6-pinout-013.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：GPIO22 / GPIO23（ESP32-C6-WROOM-1 · R01-013） |
| [r01-esp32-c6-pinout-014.md](./r01-esp32-c6-pinout-014.md) | 引脚映射 | ESP32-C6 | ESP32-C6 引脚映射速查表：Flash/PSRAM/存储占用（ESP32-C6）（ESP32-C6-DevKitC-1 · R01-014） |
| [r01-esp32-c6-porting-001.md](./r01-esp32-c6-porting-001.md) | 移植/验证 | ESP32-C6 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：GPIO 与引脚映射（ESP32-C6-WROOM-1 · R01-001） |
| [r01-esp32-c6-porting-002.md](./r01-esp32-c6-porting-002.md) | 移植/验证 | ESP32-C6 | ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 RP2040：时钟与延时（ESP32-C6-DevKitC-1 · R01-002） |
| [r01-esp32-c6-porting-003.md](./r01-esp32-c6-porting-003.md) | 移植/验证 | ESP32-C6 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：UART/I2C/SPI 外设（ESP32-C6-DevKitM-1 · R01-003） |
| [r01-esp32-c6-porting-004.md](./r01-esp32-c6-porting-004.md) | 移植/验证 | ESP32-C6 | ESP32-C6 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-C6-MINI-1 · R01-004） |
| [r01-esp32-c6-porting-005.md](./r01-esp32-c6-porting-005.md) | 移植/验证 | ESP32-C6 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：ADC/PWM 模拟外设（ESP32-C6-WROOM-1 · R01-005） |
| [r01-esp32-c6-porting-006.md](./r01-esp32-c6-porting-006.md) | 移植/验证 | ESP32-C6 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-C6-DevKitC-1 · R01-006） |
| [r01-esp32-c6-toolchain-001.md](./r01-esp32-c6-toolchain-001.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：设置目标芯片（ESP32-C6-WROOM-1 · R01-001） |
| [r01-esp32-c6-toolchain-002.md](./r01-esp32-c6-toolchain-002.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：Arduino CLI 编译（ESP32-C6-DevKitC-1 · R01-002） |
| [r01-esp32-c6-toolchain-003.md](./r01-esp32-c6-toolchain-003.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：安装/版本检查（ESP32-C6-DevKitM-1 · R01-003） |
| [r01-esp32-c6-toolchain-004.md](./r01-esp32-c6-toolchain-004.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：设置目标芯片（ESP32-C6-MINI-1 · R01-004） |
| [r01-esp32-c6-toolchain-005.md](./r01-esp32-c6-toolchain-005.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：串口监控（ESP32-C6-WROOM-1 · R01-005） |
| [r01-esp32-c6-toolchain-006.md](./r01-esp32-c6-toolchain-006.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：OpenOCD JTAG 调试（ESP32-C6-DevKitC-1 · R01-006） |
| [r01-esp32-c6-toolchain-007.md](./r01-esp32-c6-toolchain-007.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：烧录分区表/引导（ESP32-C6-DevKitM-1 · R01-007） |
| [r01-esp32-c6-toolchain-008.md](./r01-esp32-c6-toolchain-008.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：GDB 调试（ESP32-C6-MINI-1 · R01-008） |
| [r01-esp32-c6-toolchain-009.md](./r01-esp32-c6-toolchain-009.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：esptool 写 Flash（ESP32-C6-WROOM-1 · R01-009） |
| [r01-esp32-c6-toolchain-010.md](./r01-esp32-c6-toolchain-010.md) | 工具链命令 | ESP32-C6 | ESP32-C6 工具链命令速查表：仅烧录 app（ESP32-C6-DevKitC-1 · R01-010） |
| [r01-esp32-c6-wiring-001.md](./r01-esp32-c6-wiring-001.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-WROOM-1 · R01-001） |
| [r01-esp32-c6-wiring-002.md](./r01-esp32-c6-wiring-002.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：SG90/MG996R 舵机（ESP32-C6-DevKitC-1 · R01-002） |
| [r01-esp32-c6-wiring-003.md](./r01-esp32-c6-wiring-003.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-DevKitM-1 · R01-003） |
| [r01-esp32-c6-wiring-004.md](./r01-esp32-c6-wiring-004.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：I2C OLED SSD1306 0.96寸（ESP32-C6-MINI-1 · R01-004） |
| [r01-esp32-c6-wiring-005.md](./r01-esp32-c6-wiring-005.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：ADS1115 16-bit ADC（ESP32-C6-WROOM-1 · R01-005） |
| [r01-esp32-c6-wiring-006.md](./r01-esp32-c6-wiring-006.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：ADS1115 16-bit ADC（ESP32-C6-DevKitC-1 · R01-006） |
| [r01-esp32-c6-wiring-007.md](./r01-esp32-c6-wiring-007.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：MPU6050 六轴 IMU（ESP32-C6-DevKitM-1 · R01-007） |
| [r01-esp32-c6-wiring-008.md](./r01-esp32-c6-wiring-008.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：BME280/BMP280 温湿度气压（ESP32-C6-MINI-1 · R01-008） |
| [r01-esp32-c6-wiring-009.md](./r01-esp32-c6-wiring-009.md) | 模块接线 | ESP32-C6 | ESP32-C6 模块接线速查表：INA219 电流/电压监测（ESP32-C6-WROOM-1 · R01-009） |
| [r01-esp32-classic-api-001.md](./r01-esp32-classic-api-001.md) | API 对照 | ESP32 classic | ESP32 classic API 对照速查表：TWAI/CAN（ESP32-WROOM-32E · R01-001） |
| [r01-esp32-classic-api-002.md](./r01-esp32-classic-api-002.md) | API 对照 | ESP32 classic | ESP32 classic API 对照速查表：I2C 初始化/读写（ESP32-WROVER-E · R01-002） |
| [r01-esp32-classic-api-003.md](./r01-esp32-classic-api-003.md) | API 对照 | ESP32 classic | ESP32 classic API 对照速查表：Wi-Fi STA 连接（ESP32-DevKitC V4 · R01-003） |
| [r01-esp32-classic-api-004.md](./r01-esp32-classic-api-004.md) | API 对照 | ESP32 classic | ESP32 classic API 对照速查表：GPIO 输入/上下拉（ESP32-PICO-D4 · R01-004） |
| [r01-esp32-classic-api-005.md](./r01-esp32-classic-api-005.md) | API 对照 | ESP32 classic | ESP32 classic API 对照速查表：定时器/延时（ESP32-WROOM-32E · R01-005） |
| [r01-esp32-classic-api-006.md](./r01-esp32-classic-api-006.md) | API 对照 | ESP32 classic | ESP32 classic API 对照速查表：I2C 初始化/读写（ESP32-WROVER-E · R01-006） |
| [r01-esp32-classic-api-007.md](./r01-esp32-classic-api-007.md) | API 对照 | ESP32 classic | ESP32 classic API 对照速查表：OTA 固件升级（ESP32-DevKitC V4 · R01-007） |
| [r01-esp32-classic-error-001.md](./r01-esp32-classic-error-001.md) | 错误码 | ESP32 classic | ESP32 classic 错误码速查表：E (xxx) nvs: ... / NVS partition f…（ESP32-WROOM-32E · R01-001） |
| [r01-esp32-classic-error-002.md](./r01-esp32-classic-error-002.md) | 错误码 | ESP32 classic | ESP32 classic 错误码速查表：E (xxx) SPI_FAST_FLASH_BOOT: Faile…（ESP32-WROVER-E · R01-002） |
| [r01-esp32-classic-error-003.md](./r01-esp32-classic-error-003.md) | 错误码 | ESP32 classic | ESP32 classic 错误码速查表：E (xxx) i2c: / i2c.master: I2C tra…（ESP32-DevKitC V4 · R01-003） |
| [r01-esp32-classic-error-004.md](./r01-esp32-classic-error-004.md) | 错误码 | ESP32 classic | ESP32 classic 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-PICO-D4 · R01-004） |
| [r01-esp32-classic-error-005.md](./r01-esp32-classic-error-005.md) | 错误码 | ESP32 classic | ESP32 classic 错误码速查表：Partition table not found / partit…（ESP32-WROOM-32E · R01-005） |
| [r01-esp32-classic-error-006.md](./r01-esp32-classic-error-006.md) | 错误码 | ESP32 classic | ESP32 classic 错误码速查表：E (xxx) wifi: esp_wifi_connect fai…（ESP32-WROVER-E · R01-006） |
| [r01-esp32-classic-error-007.md](./r01-esp32-classic-error-007.md) | 错误码 | ESP32 classic | ESP32 classic 错误码速查表：A fatal error occurred: MD5 of fil…（ESP32-DevKitC V4 · R01-007） |
| [r01-esp32-classic-periph-001.md](./r01-esp32-classic-periph-001.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：SPI (FSPI/HSPI/VSPI)（ESP32-WROOM-32E · R01-001） |
| [r01-esp32-classic-periph-002.md](./r01-esp32-classic-periph-002.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：I2C（ESP32-WROVER-E · R01-002） |
| [r01-esp32-classic-periph-003.md](./r01-esp32-classic-periph-003.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：TWAI (CAN 2.0)（ESP32-DevKitC V4 · R01-003） |
| [r01-esp32-classic-periph-004.md](./r01-esp32-classic-periph-004.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：RNG / 模拟比较器 / 温度（ESP32-PICO-D4 · R01-004） |
| [r01-esp32-classic-periph-005.md](./r01-esp32-classic-periph-005.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：SPI (FSPI/HSPI/VSPI)（ESP32-WROOM-32E · R01-005） |
| [r01-esp32-classic-periph-006.md](./r01-esp32-classic-periph-006.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：eFuse（ESP32-WROVER-E · R01-006） |
| [r01-esp32-classic-periph-007.md](./r01-esp32-classic-periph-007.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：DAC（classic/S2）（ESP32-DevKitC V4 · R01-007） |
| [r01-esp32-classic-periph-008.md](./r01-esp32-classic-periph-008.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：GPIO / IO_MUX（ESP32-PICO-D4 · R01-008） |
| [r01-esp32-classic-periph-009.md](./r01-esp32-classic-periph-009.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：DAC（classic/S2）（ESP32-WROOM-32E · R01-009） |
| [r01-esp32-classic-periph-010.md](./r01-esp32-classic-periph-010.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：WDT（ESP32-WROVER-E · R01-010） |
| [r01-esp32-classic-periph-011.md](./r01-esp32-classic-periph-011.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32-DevKitC V4 · R01-011） |
| [r01-esp32-classic-periph-012.md](./r01-esp32-classic-periph-012.md) | 外设/寄存器 | ESP32 classic | ESP32 classic 外设/寄存器速查表：I2C（ESP32-PICO-D4 · R01-012） |
| [r01-esp32-classic-pinout-001.md](./r01-esp32-classic-pinout-001.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROOM-32E · R01-001） |
| [r01-esp32-classic-pinout-002.md](./r01-esp32-classic-pinout-002.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO23（ESP32-WROVER-E · R01-002） |
| [r01-esp32-classic-pinout-003.md](./r01-esp32-classic-pinout-003.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO26（ESP32-DevKitC V4 · R01-003） |
| [r01-esp32-classic-pinout-004.md](./r01-esp32-classic-pinout-004.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO22（ESP32-PICO-D4 · R01-004） |
| [r01-esp32-classic-pinout-005.md](./r01-esp32-classic-pinout-005.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO17（ESP32-WROOM-32E · R01-005） |
| [r01-esp32-classic-pinout-006.md](./r01-esp32-classic-pinout-006.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROVER-E · R01-006） |
| [r01-esp32-classic-pinout-007.md](./r01-esp32-classic-pinout-007.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：引脚分配与 strapping 检查（ESP32 classic）（ESP32-DevKitC V4 · R01-007） |
| [r01-esp32-classic-pinout-008.md](./r01-esp32-classic-pinout-008.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO32（ESP32-PICO-D4 · R01-008） |
| [r01-esp32-classic-pinout-009.md](./r01-esp32-classic-pinout-009.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROOM-32E · R01-009） |
| [r01-esp32-classic-pinout-010.md](./r01-esp32-classic-pinout-010.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO16（ESP32-WROVER-E · R01-010） |
| [r01-esp32-classic-pinout-011.md](./r01-esp32-classic-pinout-011.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO22（ESP32-DevKitC V4 · R01-011） |
| [r01-esp32-classic-pinout-012.md](./r01-esp32-classic-pinout-012.md) | 引脚映射 | ESP32 classic | ESP32 classic 引脚映射速查表：GPIO21（ESP32-PICO-D4 · R01-012） |
| [r01-esp32-classic-porting-001.md](./r01-esp32-classic-porting-001.md) | 移植/验证 | ESP32 classic | ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 RP2040：GPIO 与引脚映射（ESP32-WROOM-32E · R01-001） |
| [r01-esp32-classic-porting-002.md](./r01-esp32-classic-porting-002.md) | 移植/验证 | ESP32 classic | ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 RP2040：时钟与延时（ESP32-WROVER-E · R01-002） |
| [r01-esp32-classic-porting-003.md](./r01-esp32-classic-porting-003.md) | 移植/验证 | ESP32 classic | ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3：UART/I2C/SPI 外设（ESP32-DevKitC V4 · R01-003） |
| [r01-esp32-classic-porting-004.md](./r01-esp32-classic-porting-004.md) | 移植/验证 | ESP32 classic | ESP32 classic 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-PICO-D4 · R01-004） |
| [r01-esp32-classic-porting-005.md](./r01-esp32-classic-porting-005.md) | 移植/验证 | ESP32 classic | ESP32 classic 移植/验证速查表：从 ESP32 classic 迁到 RP2040：ADC/PWM 模拟外设（ESP32-WROOM-32E · R01-005） |
| [r01-esp32-classic-porting-006.md](./r01-esp32-classic-porting-006.md) | 移植/验证 | ESP32 classic | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-WROVER-E · R01-006） |
| [r01-esp32-classic-toolchain-001.md](./r01-esp32-classic-toolchain-001.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：擦除整片 Flash（ESP32-WROOM-32E · R01-001） |
| [r01-esp32-classic-toolchain-002.md](./r01-esp32-classic-toolchain-002.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：工程配置（ESP32-WROVER-E · R01-002） |
| [r01-esp32-classic-toolchain-003.md](./r01-esp32-classic-toolchain-003.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：esptool 读 MAC（ESP32-DevKitC V4 · R01-003） |
| [r01-esp32-classic-toolchain-004.md](./r01-esp32-classic-toolchain-004.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：esptool 写 Flash（ESP32-PICO-D4 · R01-004） |
| [r01-esp32-classic-toolchain-005.md](./r01-esp32-classic-toolchain-005.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：仅烧录 app（ESP32-WROOM-32E · R01-005） |
| [r01-esp32-classic-toolchain-006.md](./r01-esp32-classic-toolchain-006.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：烧录并监控（ESP32-WROVER-E · R01-006） |
| [r01-esp32-classic-toolchain-007.md](./r01-esp32-classic-toolchain-007.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：eFuse 汇总（ESP32-DevKitC V4 · R01-007） |
| [r01-esp32-classic-toolchain-008.md](./r01-esp32-classic-toolchain-008.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：Arduino CLI 编译（ESP32-PICO-D4 · R01-008） |
| [r01-esp32-classic-toolchain-009.md](./r01-esp32-classic-toolchain-009.md) | 工具链命令 | ESP32 classic | ESP32 classic 工具链命令速查表：增量/清理构建（ESP32-WROOM-32E · R01-009） |
| [r01-esp32-classic-wiring-001.md](./r01-esp32-classic-wiring-001.md) | 模块接线 | ESP32 classic | ESP32 classic 模块接线速查表：ILI9341 2.4/2.8寸 SPI TFT（ESP32-WROOM-32E · R01-001） |
| [r01-esp32-classic-wiring-002.md](./r01-esp32-classic-wiring-002.md) | 模块接线 | ESP32 classic | ESP32 classic 模块接线速查表：HX711 称重模块（ESP32-WROVER-E · R01-002） |
| [r01-esp32-classic-wiring-003.md](./r01-esp32-classic-wiring-003.md) | 模块接线 | ESP32 classic | ESP32 classic 模块接线速查表：IR 接收头 TSOP38238（ESP32-DevKitC V4 · R01-003） |
| [r01-esp32-classic-wiring-004.md](./r01-esp32-classic-wiring-004.md) | 模块接线 | ESP32 classic | ESP32 classic 模块接线速查表：有源/无源蜂鸣器（ESP32-PICO-D4 · R01-004） |
| [r01-esp32-classic-wiring-005.md](./r01-esp32-classic-wiring-005.md) | 模块接线 | ESP32 classic | ESP32 classic 模块接线速查表：旋转编码器 EC11（ESP32-WROOM-32E · R01-005） |
| [r01-esp32-classic-wiring-006.md](./r01-esp32-classic-wiring-006.md) | 模块接线 | ESP32 classic | ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-WROVER-E · R01-006） |
| [r01-esp32-classic-wiring-007.md](./r01-esp32-classic-wiring-007.md) | 模块接线 | ESP32 classic | ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-DevKitC V4 · R01-007） |
| [r01-esp32-cross-api-001.md](./r01-esp32-cross-api-001.md) | API 对照 | ESP32 家族跨型号 | ESP32 家族跨型号 API 对照速查表：外部中断（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-001） |
| [r01-esp32-cross-api-002.md](./r01-esp32-cross-api-002.md) | API 对照 | ESP32 家族跨型号 | ESP32 家族跨型号 API 对照速查表：GPIO 输入/上下拉（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-002） |
| [r01-esp32-cross-api-003.md](./r01-esp32-cross-api-003.md) | API 对照 | ESP32 家族跨型号 | ESP32 家族跨型号 API 对照速查表：Bluetooth LE / 蓝牙（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-003） |
| [r01-esp32-cross-api-004.md](./r01-esp32-cross-api-004.md) | API 对照 | ESP32 家族跨型号 | ESP32 家族跨型号 API 对照速查表：ADC 单次读取（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-004） |
| [r01-esp32-cross-error-001.md](./r01-esp32-cross-error-001.md) | 错误码 | ESP32 家族跨型号 | ESP32 家族跨型号 错误码速查表：E (xxx) rmt: ... / WS2812 闪烁或无色（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-001） |
| [r01-esp32-cross-error-002.md](./r01-esp32-cross-error-002.md) | 错误码 | ESP32 家族跨型号 | ESP32 家族跨型号 错误码速查表：E (xxx) i2c: / i2c.master: I2C tra…（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-002） |
| [r01-esp32-cross-error-003.md](./r01-esp32-cross-error-003.md) | 错误码 | ESP32 家族跨型号 | ESP32 家族跨型号 错误码速查表：Partition table not found / partit…（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-003） |
| [r01-esp32-cross-error-004.md](./r01-esp32-cross-error-004.md) | 错误码 | ESP32 家族跨型号 | ESP32 家族跨型号 错误码速查表：E (xxx) gpio: GPIO can only be use…（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-004） |
| [r01-esp32-cross-periph-001.md](./r01-esp32-cross-periph-001.md) | 外设/寄存器 | ESP32 家族跨型号 | ESP32 家族跨型号 外设/寄存器速查表：Wi-Fi（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-001） |
| [r01-esp32-cross-periph-002.md](./r01-esp32-cross-periph-002.md) | 外设/寄存器 | ESP32 家族跨型号 | ESP32 家族跨型号 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-002） |
| [r01-esp32-cross-periph-003.md](./r01-esp32-cross-periph-003.md) | 外设/寄存器 | ESP32 家族跨型号 | ESP32 家族跨型号 外设/寄存器速查表：TWAI (CAN 2.0)（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-003） |
| [r01-esp32-cross-periph-004.md](./r01-esp32-cross-periph-004.md) | 外设/寄存器 | ESP32 家族跨型号 | ESP32 家族跨型号 外设/寄存器速查表：ESP-IDF 目标配置（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-004） |
| [r01-esp32-cross-periph-005.md](./r01-esp32-cross-periph-005.md) | 外设/寄存器 | ESP32 家族跨型号 | ESP32 家族跨型号 外设/寄存器速查表：模组/封装差异（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-005） |
| [r01-esp32-cross-periph-006.md](./r01-esp32-cross-periph-006.md) | 外设/寄存器 | ESP32 家族跨型号 | ESP32 家族跨型号 外设/寄存器速查表：SYSTIMER / TIMG（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-006） |
| [r01-esp32-cross-pinout-001.md](./r01-esp32-cross-pinout-001.md) | 引脚映射 | ESP32 家族跨型号 | ESP32 家族跨型号 引脚映射速查表：GPIO0（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-001） |
| [r01-esp32-cross-pinout-002.md](./r01-esp32-cross-pinout-002.md) | 引脚映射 | ESP32 家族跨型号 | ESP32 家族跨型号 引脚映射速查表：Flash/PSRAM/存储占用（ESP32 家族跨型号）（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-002） |
| [r01-esp32-cross-pinout-003.md](./r01-esp32-cross-pinout-003.md) | 引脚映射 | ESP32 家族跨型号 | ESP32 家族跨型号 引脚映射速查表：ADC 通道（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-003） |
| [r01-esp32-cross-pinout-004.md](./r01-esp32-cross-pinout-004.md) | 引脚映射 | ESP32 家族跨型号 | ESP32 家族跨型号 引脚映射速查表：调试接口对照（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-004） |
| [r01-esp32-cross-pinout-005.md](./r01-esp32-cross-pinout-005.md) | 引脚映射 | ESP32 家族跨型号 | ESP32 家族跨型号 引脚映射速查表：RF 天线/模组对照（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-005） |
| [r01-esp32-cross-pinout-006.md](./r01-esp32-cross-pinout-006.md) | 引脚映射 | ESP32 家族跨型号 | ESP32 家族跨型号 引脚映射速查表：串口/总线默认引脚（ESP32 家族跨型号）（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-006） |
| [r01-esp32-cross-porting-001.md](./r01-esp32-cross-porting-001.md) | 移植/验证 | ESP32 家族跨型号 | ESP32 家族跨型号 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：GPIO 与引脚映射（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-001） |
| [r01-esp32-cross-porting-002.md](./r01-esp32-cross-porting-002.md) | 移植/验证 | ESP32 家族跨型号 | ESP32 家族跨型号 移植/验证速查表：从 ESP32 classic 迁到 RP2040：时钟与延时（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-002） |
| [r01-esp32-cross-porting-003.md](./r01-esp32-cross-porting-003.md) | 移植/验证 | ESP32 家族跨型号 | ESP32 家族跨型号 移植/验证速查表：从 ESP32-S3 迁到 STM32F4：UART/I2C/SPI 外设（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-003） |
| [r01-esp32-cross-toolchain-001.md](./r01-esp32-cross-toolchain-001.md) | 工具链命令 | ESP32 家族跨型号 | ESP32 家族跨型号 工具链命令速查表：Arduino CLI 编译（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-001） |
| [r01-esp32-cross-toolchain-002.md](./r01-esp32-cross-toolchain-002.md) | 工具链命令 | ESP32 家族跨型号 | ESP32 家族跨型号 工具链命令速查表：擦除整片 Flash（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-002） |
| [r01-esp32-cross-toolchain-003.md](./r01-esp32-cross-toolchain-003.md) | 工具链命令 | ESP32 家族跨型号 | ESP32 家族跨型号 工具链命令速查表：查看 Flash/内存大小（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-003） |
| [r01-esp32-cross-toolchain-004.md](./r01-esp32-cross-toolchain-004.md) | 工具链命令 | ESP32 家族跨型号 | ESP32 家族跨型号 工具链命令速查表：esptool 擦除（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-004） |
| [r01-esp32-cross-wiring-001.md](./r01-esp32-cross-wiring-001.md) | 模块接线 | ESP32 家族跨型号 | ESP32 家族跨型号 模块接线速查表：DS18B20 温度传感器（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-001） |
| [r01-esp32-cross-wiring-002.md](./r01-esp32-cross-wiring-002.md) | 模块接线 | ESP32 家族跨型号 | ESP32 家族跨型号 模块接线速查表：GPS NEO-6M/GPS 模块（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-002） |
| [r01-esp32-cross-wiring-003.md](./r01-esp32-cross-wiring-003.md) | 模块接线 | ESP32 家族跨型号 | ESP32 家族跨型号 模块接线速查表：DHT22 温湿度（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 · R01-003） |
| [r01-esp32-others-api-001.md](./r01-esp32-others-api-001.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：Bluetooth LE / 蓝牙（ESP32-C2 · R01-001） |
| [r01-esp32-others-api-002.md](./r01-esp32-others-api-002.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：看门狗（ESP32-C5 · R01-002） |
| [r01-esp32-others-api-003.md](./r01-esp32-others-api-003.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：TWAI/CAN（ESP32-C61 · R01-003） |
| [r01-esp32-others-api-004.md](./r01-esp32-others-api-004.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化/收发（ESP32-H2 · R01-004） |
| [r01-esp32-others-api-005.md](./r01-esp32-others-api-005.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：RMT/WS2812（ESP32-P4 · R01-005） |
| [r01-esp32-others-api-006.md](./r01-esp32-others-api-006.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：NVS 键值存储（ESP32-C2 · R01-006） |
| [r01-esp32-others-api-007.md](./r01-esp32-others-api-007.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：定时器/延时（ESP32-C5 · R01-007） |
| [r01-esp32-others-api-008.md](./r01-esp32-others-api-008.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：ADC 单次读取（ESP32-C61 · R01-008） |
| [r01-esp32-others-api-009.md](./r01-esp32-others-api-009.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：efuse/芯片信息（ESP32-H2 · R01-009） |
| [r01-esp32-others-api-010.md](./r01-esp32-others-api-010.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化/收发（ESP32-P4 · R01-010） |
| [r01-esp32-others-api-011.md](./r01-esp32-others-api-011.md) | API 对照 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：FreeRTOS 任务（ESP32-C2 · R01-011） |
| [r01-esp32-others-error-001.md](./r01-esp32-others-error-001.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：Stack smashing protect failure!（ESP32-C2 · R01-001） |
| [r01-esp32-others-error-002.md](./r01-esp32-others-error-002.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) adc: ADC2 ... Wi-Fi confli…（ESP32-C5 · R01-002） |
| [r01-esp32-others-error-003.md](./r01-esp32-others-error-003.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) twai: bus-off / CAN 无数据（ESP32-C61 · R01-003） |
| [r01-esp32-others-error-004.md](./r01-esp32-others-error-004.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) twai: bus-off / CAN 无数据（ESP32-H2 · R01-004） |
| [r01-esp32-others-error-005.md](./r01-esp32-others-error-005.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-P4 · R01-005） |
| [r01-esp32-others-error-006.md](./r01-esp32-others-error-006.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：Brownout detector was triggered（ESP32-C2 · R01-006） |
| [r01-esp32-others-error-007.md](./r01-esp32-others-error-007.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：Stack smashing protect failure!（ESP32-C5 · R01-007） |
| [r01-esp32-others-error-008.md](./r01-esp32-others-error-008.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) esp_ota_ops: OTA image val…（ESP32-C61 · R01-008） |
| [r01-esp32-others-error-009.md](./r01-esp32-others-error-009.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) twai: bus-off / CAN 无数据（ESP32-H2 · R01-009） |
| [r01-esp32-others-error-010.md](./r01-esp32-others-error-010.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) rmt: ... / WS2812 闪烁或无色（ESP32-P4 · R01-010） |
| [r01-esp32-others-error-011.md](./r01-esp32-others-error-011.md) | 错误码 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 错误码速查表：Guru Meditation Error: Core 0 pani…（ESP32-C2 · R01-011） |
| [r01-esp32-others-periph-001.md](./r01-esp32-others-periph-001.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：RTC / PMU 低功耗（ESP32-C2 · R01-001） |
| [r01-esp32-others-periph-002.md](./r01-esp32-others-periph-002.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32-C5 · R01-002） |
| [r01-esp32-others-periph-003.md](./r01-esp32-others-periph-003.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：型号专属外设（ESP32-C61 · R01-003） |
| [r01-esp32-others-periph-004.md](./r01-esp32-others-periph-004.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：DAC（classic/S2）（ESP32-H2 · R01-004） |
| [r01-esp32-others-periph-005.md](./r01-esp32-others-periph-005.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：C2 精简低成本（ESP32-P4 · R01-005） |
| [r01-esp32-others-periph-006.md](./r01-esp32-others-periph-006.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：H2 802.15.4 / BLE（ESP32-C2 · R01-006） |
| [r01-esp32-others-periph-007.md](./r01-esp32-others-periph-007.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：eFuse（ESP32-C5 · R01-007） |
| [r01-esp32-others-periph-008.md](./r01-esp32-others-periph-008.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：型号专属外设（ESP32-C61 · R01-008） |
| [r01-esp32-others-periph-009.md](./r01-esp32-others-periph-009.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：eFuse（ESP32-H2 · R01-009） |
| [r01-esp32-others-periph-010.md](./r01-esp32-others-periph-010.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC (PWM)（ESP32-P4 · R01-010） |
| [r01-esp32-others-periph-011.md](./r01-esp32-others-periph-011.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GPIO / IO_MUX（ESP32-C2 · R01-011） |
| [r01-esp32-others-periph-012.md](./r01-esp32-others-periph-012.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GDMA（ESP32-C5 · R01-012） |
| [r01-esp32-others-periph-013.md](./r01-esp32-others-periph-013.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Bluetooth LE / Classic（ESP32-C61 · R01-013） |
| [r01-esp32-others-periph-014.md](./r01-esp32-others-periph-014.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：H2 802.15.4 / BLE（ESP32-H2 · R01-014） |
| [r01-esp32-others-periph-015.md](./r01-esp32-others-periph-015.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：DAC（classic/S2）（ESP32-P4 · R01-015） |
| [r01-esp32-others-periph-016.md](./r01-esp32-others-periph-016.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Wi-Fi（ESP32-C2 · R01-016） |
| [r01-esp32-others-periph-017.md](./r01-esp32-others-periph-017.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：P4 应用处理器特性（ESP32-C5 · R01-017） |
| [r01-esp32-others-periph-018.md](./r01-esp32-others-periph-018.md) | 外设/寄存器 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI (FSPI/HSPI/VSPI)（ESP32-C61 · R01-018） |
| [r01-esp32-others-pinout-001.md](./r01-esp32-others-pinout-001.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO18–GPIO23（ESP32-C2 · R01-001） |
| [r01-esp32-others-pinout-002.md](./r01-esp32-others-pinout-002.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO2（ESP32-C5 · R01-002） |
| [r01-esp32-others-pinout-003.md](./r01-esp32-others-pinout-003.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：封装/模组（ESP32-C61 · R01-003） |
| [r01-esp32-others-pinout-004.md](./r01-esp32-others-pinout-004.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO4（ESP32-H2 · R01-004） |
| [r01-esp32-others-pinout-005.md](./r01-esp32-others-pinout-005.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO12 / GPIO13（ESP32-P4 · R01-005） |
| [r01-esp32-others-pinout-006.md](./r01-esp32-others-pinout-006.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）（ESP32-C2 · R01-006） |
| [r01-esp32-others-pinout-007.md](./r01-esp32-others-pinout-007.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO2（ESP32-C5 · R01-007） |
| [r01-esp32-others-pinout-008.md](./r01-esp32-others-pinout-008.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO18–GPIO23（ESP32-C61 · R01-008） |
| [r01-esp32-others-pinout-009.md](./r01-esp32-others-pinout-009.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO10（ESP32-H2 · R01-009） |
| [r01-esp32-others-pinout-010.md](./r01-esp32-others-pinout-010.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ADC/模拟输入（ESP32-C2/C5/C61/H2/P4）（ESP32-P4 · R01-010） |
| [r01-esp32-others-pinout-011.md](./r01-esp32-others-pinout-011.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：C61 Wi-Fi 6 精简（ESP32-C2 · R01-011） |
| [r01-esp32-others-pinout-012.md](./r01-esp32-others-pinout-012.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：C2 精简 GPIO/ADC（ESP32-C5 · R01-012） |
| [r01-esp32-others-pinout-013.md](./r01-esp32-others-pinout-013.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：低功耗/唤醒（ESP32-C2/C5/C61/H2/P4）（ESP32-C61 · R01-013） |
| [r01-esp32-others-pinout-014.md](./r01-esp32-others-pinout-014.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ADC/模拟输入（ESP32-C2/C5/C61/H2/P4）（ESP32-H2 · R01-014） |
| [r01-esp32-others-pinout-015.md](./r01-esp32-others-pinout-015.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO0（ESP32-P4 · R01-015） |
| [r01-esp32-others-pinout-016.md](./r01-esp32-others-pinout-016.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电源与去耦（ESP32-C2/C5/C61/H2/P4）（ESP32-C2 · R01-016） |
| [r01-esp32-others-pinout-017.md](./r01-esp32-others-pinout-017.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：MIPI-DSI / CSI（P4）（ESP32-C5 · R01-017） |
| [r01-esp32-others-pinout-018.md](./r01-esp32-others-pinout-018.md) | 引脚映射 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO8（ESP32-C61 · R01-018） |
| [r01-esp32-others-porting-001.md](./r01-esp32-others-porting-001.md) | 移植/验证 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：GPIO 与引脚映射（ESP32-C2 · R01-001） |
| [r01-esp32-others-porting-002.md](./r01-esp32-others-porting-002.md) | 移植/验证 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 RP2040：时钟与延时（ESP32-C5 · R01-002） |
| [r01-esp32-others-porting-003.md](./r01-esp32-others-porting-003.md) | 移植/验证 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：UART/I2C/SPI 外设（ESP32-C61 · R01-003） |
| [r01-esp32-others-porting-004.md](./r01-esp32-others-porting-004.md) | 移植/验证 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-H2 · R01-004） |
| [r01-esp32-others-porting-005.md](./r01-esp32-others-porting-005.md) | 移植/验证 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：ADC/PWM 模拟外设（ESP32-P4 · R01-005） |
| [r01-esp32-others-porting-006.md](./r01-esp32-others-porting-006.md) | 移植/验证 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-C2 · R01-006） |
| [r01-esp32-others-porting-007.md](./r01-esp32-others-porting-007.md) | 移植/验证 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：低功耗与唤醒（ESP32-C5 · R01-007） |
| [r01-esp32-others-toolchain-001.md](./r01-esp32-others-toolchain-001.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 识别芯片（ESP32-C2 · R01-001） |
| [r01-esp32-others-toolchain-002.md](./r01-esp32-others-toolchain-002.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：工程配置（ESP32-C5 · R01-002） |
| [r01-esp32-others-toolchain-003.md](./r01-esp32-others-toolchain-003.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：增量/清理构建（ESP32-C61 · R01-003） |
| [r01-esp32-others-toolchain-004.md](./r01-esp32-others-toolchain-004.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：全量构建（ESP32-H2 · R01-004） |
| [r01-esp32-others-toolchain-005.md](./r01-esp32-others-toolchain-005.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：工程配置（ESP32-P4 · R01-005） |
| [r01-esp32-others-toolchain-006.md](./r01-esp32-others-toolchain-006.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：全量构建（ESP32-C2 · R01-006） |
| [r01-esp32-others-toolchain-007.md](./r01-esp32-others-toolchain-007.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 写 Flash（ESP32-C5 · R01-007） |
| [r01-esp32-others-toolchain-008.md](./r01-esp32-others-toolchain-008.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 读 Flash（ESP32-C61 · R01-008） |
| [r01-esp32-others-toolchain-009.md](./r01-esp32-others-toolchain-009.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 识别芯片（ESP32-H2 · R01-009） |
| [r01-esp32-others-toolchain-010.md](./r01-esp32-others-toolchain-010.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：设置目标芯片（ESP32-P4 · R01-010） |
| [r01-esp32-others-toolchain-011.md](./r01-esp32-others-toolchain-011.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：增量/清理构建（ESP32-C2 · R01-011） |
| [r01-esp32-others-toolchain-012.md](./r01-esp32-others-toolchain-012.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：全量构建（ESP32-C5 · R01-012） |
| [r01-esp32-others-toolchain-013.md](./r01-esp32-others-toolchain-013.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：设置目标芯片（ESP32-C61 · R01-013） |
| [r01-esp32-others-toolchain-014.md](./r01-esp32-others-toolchain-014.md) | 工具链命令 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 识别芯片（ESP32-H2 · R01-014） |
| [r01-esp32-others-wiring-001.md](./r01-esp32-others-wiring-001.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：INA219 电流/电压监测（ESP32-C2 · R01-001） |
| [r01-esp32-others-wiring-002.md](./r01-esp32-others-wiring-002.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：WS2812B RGB 灯带（ESP32-C5 · R01-002） |
| [r01-esp32-others-wiring-003.md](./r01-esp32-others-wiring-003.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ESP32-C61 · R01-003） |
| [r01-esp32-others-wiring-004.md](./r01-esp32-others-wiring-004.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SN65HVD230 CAN 收发器（ESP32-H2 · R01-004） |
| [r01-esp32-others-wiring-005.md](./r01-esp32-others-wiring-005.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ESP32-P4 · R01-005） |
| [r01-esp32-others-wiring-006.md](./r01-esp32-others-wiring-006.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SX1278 LoRa 模块（SPI）（ESP32-C2 · R01-006） |
| [r01-esp32-others-wiring-007.md](./r01-esp32-others-wiring-007.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：WS2812B RGB 灯带（ESP32-C5 · R01-007） |
| [r01-esp32-others-wiring-008.md](./r01-esp32-others-wiring-008.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：IR 接收头 TSOP38238（ESP32-C61 · R01-008） |
| [r01-esp32-others-wiring-009.md](./r01-esp32-others-wiring-009.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：BME280/BMP280 温湿度气压（ESP32-H2 · R01-009） |
| [r01-esp32-others-wiring-010.md](./r01-esp32-others-wiring-010.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：MPU6050 六轴 IMU（ESP32-P4 · R01-010） |
| [r01-esp32-others-wiring-011.md](./r01-esp32-others-wiring-011.md) | 模块接线 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：L298N / TB6612 电机驱动（ESP32-C2 · R01-011） |
| [r01-esp32-s2-api-001.md](./r01-esp32-s2-api-001.md) | API 对照 | ESP32-S2 | ESP32-S2 API 对照速查表：I2C 初始化/读写（ESP32-S2-WROOM · R01-001） |
| [r01-esp32-s2-api-002.md](./r01-esp32-s2-api-002.md) | API 对照 | ESP32-S2 | ESP32-S2 API 对照速查表：OTA 固件升级（ESP32-S2-Saola-1 · R01-002） |
| [r01-esp32-s2-api-003.md](./r01-esp32-s2-api-003.md) | API 对照 | ESP32-S2 | ESP32-S2 API 对照速查表：定时器/延时（ESP32-S2-DevKitM-1 · R01-003） |
| [r01-esp32-s2-api-004.md](./r01-esp32-s2-api-004.md) | API 对照 | ESP32-S2 | ESP32-S2 API 对照速查表：Wi-Fi STA 连接（ESP32-S2-MINI-1 · R01-004） |
| [r01-esp32-s2-api-005.md](./r01-esp32-s2-api-005.md) | API 对照 | ESP32-S2 | ESP32-S2 API 对照速查表：Bluetooth LE / 蓝牙（ESP32-S2-WROOM · R01-005） |
| [r01-esp32-s2-error-001.md](./r01-esp32-s2-error-001.md) | 错误码 | ESP32-S2 | ESP32-S2 错误码速查表：E (xxx) gpio: GPIO can only be use…（ESP32-S2-WROOM · R01-001） |
| [r01-esp32-s2-error-002.md](./r01-esp32-s2-error-002.md) | 错误码 | ESP32-S2 | ESP32-S2 错误码速查表：Brownout detector was triggered（ESP32-S2-Saola-1 · R01-002） |
| [r01-esp32-s2-error-003.md](./r01-esp32-s2-error-003.md) | 错误码 | ESP32-S2 | ESP32-S2 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-S2-DevKitM-1 · R01-003） |
| [r01-esp32-s2-error-004.md](./r01-esp32-s2-error-004.md) | 错误码 | ESP32-S2 | ESP32-S2 错误码速查表：A fatal error occurred: Failed to …（ESP32-S2-MINI-1 · R01-004） |
| [r01-esp32-s2-error-005.md](./r01-esp32-s2-error-005.md) | 错误码 | ESP32-S2 | ESP32-S2 错误码速查表：E (xxx) rmt: ... / WS2812 闪烁或无色（ESP32-S2-WROOM · R01-005） |
| [r01-esp32-s2-error-006.md](./r01-esp32-s2-error-006.md) | 错误码 | ESP32-S2 | ESP32-S2 错误码速查表：Guru Meditation Error: Core 0 pani…（ESP32-S2-Saola-1 · R01-006） |
| [r01-esp32-s2-periph-001.md](./r01-esp32-s2-periph-001.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：UART（ESP32-S2-WROOM · R01-001） |
| [r01-esp32-s2-periph-002.md](./r01-esp32-s2-periph-002.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：I2C（ESP32-S2-Saola-1 · R01-002） |
| [r01-esp32-s2-periph-003.md](./r01-esp32-s2-periph-003.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：USB OTG 1.1（ESP32-S2-DevKitM-1 · R01-003） |
| [r01-esp32-s2-periph-004.md](./r01-esp32-s2-periph-004.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-S2-MINI-1 · R01-004） |
| [r01-esp32-s2-periph-005.md](./r01-esp32-s2-periph-005.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32-S2-WROOM · R01-005） |
| [r01-esp32-s2-periph-006.md](./r01-esp32-s2-periph-006.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：DAC（ESP32-S2-Saola-1 · R01-006） |
| [r01-esp32-s2-periph-007.md](./r01-esp32-s2-periph-007.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：Touch / PCNT / MCPWM / LCD_CAM（ESP32-S2-DevKitM-1 · R01-007） |
| [r01-esp32-s2-periph-008.md](./r01-esp32-s2-periph-008.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：RTC / PMU 低功耗（ESP32-S2-MINI-1 · R01-008） |
| [r01-esp32-s2-periph-009.md](./r01-esp32-s2-periph-009.md) | 外设/寄存器 | ESP32-S2 | ESP32-S2 外设/寄存器速查表：GDMA（ESP32-S2-WROOM · R01-009） |
| [r01-esp32-s2-pinout-001.md](./r01-esp32-s2-pinout-001.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：串口/总线默认引脚（ESP32-S2）（ESP32-S2-WROOM · R01-001） |
| [r01-esp32-s2-pinout-002.md](./r01-esp32-s2-pinout-002.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：PWM/定时器资源（ESP32-S2）（ESP32-S2-Saola-1 · R01-002） |
| [r01-esp32-s2-pinout-003.md](./r01-esp32-s2-pinout-003.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：下载与调试接口（ESP32-S2）（ESP32-S2-DevKitM-1 · R01-003） |
| [r01-esp32-s2-pinout-004.md](./r01-esp32-s2-pinout-004.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：电源与去耦（ESP32-S2）（ESP32-S2-MINI-1 · R01-004） |
| [r01-esp32-s2-pinout-005.md](./r01-esp32-s2-pinout-005.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：GPIO20（ESP32-S2-WROOM · R01-005） |
| [r01-esp32-s2-pinout-006.md](./r01-esp32-s2-pinout-006.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：GPIO26–GPIO32（ESP32-S2-Saola-1 · R01-006） |
| [r01-esp32-s2-pinout-007.md](./r01-esp32-s2-pinout-007.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：GPIO4（ESP32-S2-DevKitM-1 · R01-007） |
| [r01-esp32-s2-pinout-008.md](./r01-esp32-s2-pinout-008.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：PWM/定时器资源（ESP32-S2）（ESP32-S2-MINI-1 · R01-008） |
| [r01-esp32-s2-pinout-009.md](./r01-esp32-s2-pinout-009.md) | 引脚映射 | ESP32-S2 | ESP32-S2 引脚映射速查表：GPIO14（ESP32-S2-WROOM · R01-009） |
| [r01-esp32-s2-porting-001.md](./r01-esp32-s2-porting-001.md) | 移植/验证 | ESP32-S2 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：GPIO 与引脚映射（ESP32-S2-WROOM · R01-001） |
| [r01-esp32-s2-porting-002.md](./r01-esp32-s2-porting-002.md) | 移植/验证 | ESP32-S2 | ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 RP2040：时钟与延时（ESP32-S2-Saola-1 · R01-002） |
| [r01-esp32-s2-porting-003.md](./r01-esp32-s2-porting-003.md) | 移植/验证 | ESP32-S2 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 STM32F4：UART/I2C/SPI 外设（ESP32-S2-DevKitM-1 · R01-003） |
| [r01-esp32-s2-porting-004.md](./r01-esp32-s2-porting-004.md) | 移植/验证 | ESP32-S2 | ESP32-S2 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-S2-MINI-1 · R01-004） |
| [r01-esp32-s2-toolchain-001.md](./r01-esp32-s2-toolchain-001.md) | 工具链命令 | ESP32-S2 | ESP32-S2 工具链命令速查表：设置目标芯片（ESP32-S2-WROOM · R01-001） |
| [r01-esp32-s2-toolchain-002.md](./r01-esp32-s2-toolchain-002.md) | 工具链命令 | ESP32-S2 | ESP32-S2 工具链命令速查表：烧录并监控（ESP32-S2-Saola-1 · R01-002） |
| [r01-esp32-s2-toolchain-003.md](./r01-esp32-s2-toolchain-003.md) | 工具链命令 | ESP32-S2 | ESP32-S2 工具链命令速查表：串口监控（ESP32-S2-DevKitM-1 · R01-003） |
| [r01-esp32-s2-toolchain-004.md](./r01-esp32-s2-toolchain-004.md) | 工具链命令 | ESP32-S2 | ESP32-S2 工具链命令速查表：GDB 调试（ESP32-S2-MINI-1 · R01-004） |
| [r01-esp32-s2-toolchain-005.md](./r01-esp32-s2-toolchain-005.md) | 工具链命令 | ESP32-S2 | ESP32-S2 工具链命令速查表：esptool 识别芯片（ESP32-S2-WROOM · R01-005） |
| [r01-esp32-s2-toolchain-006.md](./r01-esp32-s2-toolchain-006.md) | 工具链命令 | ESP32-S2 | ESP32-S2 工具链命令速查表：查看 Flash/内存大小（ESP32-S2-Saola-1 · R01-006） |
| [r01-esp32-s2-wiring-001.md](./r01-esp32-s2-wiring-001.md) | 模块接线 | ESP32-S2 | ESP32-S2 模块接线速查表：继电器模块（1/2/4 路）（ESP32-S2-WROOM · R01-001） |
| [r01-esp32-s2-wiring-002.md](./r01-esp32-s2-wiring-002.md) | 模块接线 | ESP32-S2 | ESP32-S2 模块接线速查表：HC-SR04 超声波测距（ESP32-S2-Saola-1 · R01-002） |
| [r01-esp32-s2-wiring-003.md](./r01-esp32-s2-wiring-003.md) | 模块接线 | ESP32-S2 | ESP32-S2 模块接线速查表：INA219 电流/电压监测（ESP32-S2-DevKitM-1 · R01-003） |
| [r01-esp32-s2-wiring-004.md](./r01-esp32-s2-wiring-004.md) | 模块接线 | ESP32-S2 | ESP32-S2 模块接线速查表：WS2812B RGB 灯带（ESP32-S2-MINI-1 · R01-004） |
| [r01-esp32-s2-wiring-005.md](./r01-esp32-s2-wiring-005.md) | 模块接线 | ESP32-S2 | ESP32-S2 模块接线速查表：GPS NEO-6M/GPS 模块（ESP32-S2-WROOM · R01-005） |
| [r01-esp32-s2-wiring-006.md](./r01-esp32-s2-wiring-006.md) | 模块接线 | ESP32-S2 | ESP32-S2 模块接线速查表：MPU6050 六轴 IMU（ESP32-S2-Saola-1 · R01-006） |
| [r01-esp32-s3-api-001.md](./r01-esp32-s3-api-001.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：外部中断（ESP32-S3-WROOM-1 N16R8 · R01-001） |
| [r01-esp32-s3-api-002.md](./r01-esp32-s3-api-002.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：定时器/延时（ESP32-S3-DevKitC-1 · R01-002） |
| [r01-esp32-s3-api-003.md](./r01-esp32-s3-api-003.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：I2C 初始化/读写（ESP32-S3-DevKitM-1 · R01-003） |
| [r01-esp32-s3-api-004.md](./r01-esp32-s3-api-004.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：看门狗（ESP32-S3-Zero · R01-004） |
| [r01-esp32-s3-api-005.md](./r01-esp32-s3-api-005.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：TWAI/CAN（ESP32-S3-WROOM-1 N16R8 · R01-005） |
| [r01-esp32-s3-api-006.md](./r01-esp32-s3-api-006.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：efuse/芯片信息（ESP32-S3-DevKitC-1 · R01-006） |
| [r01-esp32-s3-api-007.md](./r01-esp32-s3-api-007.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：OTA 固件升级（ESP32-S3-DevKitM-1 · R01-007） |
| [r01-esp32-s3-api-008.md](./r01-esp32-s3-api-008.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：外部中断（ESP32-S3-Zero · R01-008） |
| [r01-esp32-s3-api-009.md](./r01-esp32-s3-api-009.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：分区表/文件系统（ESP32-S3-WROOM-1 N16R8 · R01-009） |
| [r01-esp32-s3-api-010.md](./r01-esp32-s3-api-010.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：Bluetooth LE / 蓝牙（ESP32-S3-DevKitC-1 · R01-010） |
| [r01-esp32-s3-api-011.md](./r01-esp32-s3-api-011.md) | API 对照 | ESP32-S3 | ESP32-S3 API 对照速查表：PWM (LEDC)（ESP32-S3-DevKitM-1 · R01-011） |
| [r01-esp32-s3-error-001.md](./r01-esp32-s3-error-001.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：Partition table not found / partit…（ESP32-S3-WROOM-1 N16R8 · R01-001） |
| [r01-esp32-s3-error-002.md](./r01-esp32-s3-error-002.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：E (xxx) esp_image: invalid segment…（ESP32-S3-DevKitC-1 · R01-002） |
| [r01-esp32-s3-error-003.md](./r01-esp32-s3-error-003.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：E (xxx) esp_image: invalid segment…（ESP32-S3-DevKitM-1 · R01-003） |
| [r01-esp32-s3-error-004.md](./r01-esp32-s3-error-004.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：Brownout detector was triggered（ESP32-S3-Zero · R01-004） |
| [r01-esp32-s3-error-005.md](./r01-esp32-s3-error-005.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：E (xxx) nvs: ... / NVS partition f…（ESP32-S3-WROOM-1 N16R8 · R01-005） |
| [r01-esp32-s3-error-006.md](./r01-esp32-s3-error-006.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：rst:0x1 (POWERON_RESET),boot:0x8 (…（ESP32-S3-DevKitC-1 · R01-006） |
| [r01-esp32-s3-error-007.md](./r01-esp32-s3-error-007.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：E (xxx) rmt: ... / WS2812 闪烁或无色（ESP32-S3-DevKitM-1 · R01-007） |
| [r01-esp32-s3-error-008.md](./r01-esp32-s3-error-008.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-S3-Zero · R01-008） |
| [r01-esp32-s3-error-009.md](./r01-esp32-s3-error-009.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：rst:0x1 (POWERON_RESET),boot:0x8 (…（ESP32-S3-WROOM-1 N16R8 · R01-009） |
| [r01-esp32-s3-error-010.md](./r01-esp32-s3-error-010.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：USB Serial/JTAG 端口不出现/无法下载（ESP32-S3-DevKitC-1 · R01-010） |
| [r01-esp32-s3-error-011.md](./r01-esp32-s3-error-011.md) | 错误码 | ESP32-S3 | ESP32-S3 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-S3-DevKitM-1 · R01-011） |
| [r01-esp32-s3-periph-001.md](./r01-esp32-s3-periph-001.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：I2S（ESP32-S3-WROOM-1 N16R8 · R01-001） |
| [r01-esp32-s3-periph-002.md](./r01-esp32-s3-periph-002.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：USB OTG / Serial-JTAG（ESP32-S3-DevKitC-1 · R01-002） |
| [r01-esp32-s3-periph-003.md](./r01-esp32-s3-periph-003.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：GPIO / IO_MUX（ESP32-S3-DevKitM-1 · R01-003） |
| [r01-esp32-s3-periph-004.md](./r01-esp32-s3-periph-004.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：PIE 向量指令 / AI（ESP32-S3-Zero · R01-004） |
| [r01-esp32-s3-periph-005.md](./r01-esp32-s3-periph-005.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：I2S（ESP32-S3-WROOM-1 N16R8 · R01-005） |
| [r01-esp32-s3-periph-006.md](./r01-esp32-s3-periph-006.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：WDT（ESP32-S3-DevKitC-1 · R01-006） |
| [r01-esp32-s3-periph-007.md](./r01-esp32-s3-periph-007.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：Touch / PCNT / MCPWM / LCD_CAM（ESP32-S3-DevKitM-1 · R01-007） |
| [r01-esp32-s3-periph-008.md](./r01-esp32-s3-periph-008.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：RTC_GPIO（ESP32-S3-Zero · R01-008） |
| [r01-esp32-s3-periph-009.md](./r01-esp32-s3-periph-009.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：LCD_CAM / DVP 摄像头（ESP32-S3-WROOM-1 N16R8 · R01-009） |
| [r01-esp32-s3-periph-010.md](./r01-esp32-s3-periph-010.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：HMAC / AES / SHA / RSA / RNG（ESP32-S3-DevKitC-1 · R01-010） |
| [r01-esp32-s3-periph-011.md](./r01-esp32-s3-periph-011.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：USB OTG / Serial-JTAG（ESP32-S3-DevKitM-1 · R01-011） |
| [r01-esp32-s3-periph-012.md](./r01-esp32-s3-periph-012.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：HMAC / AES / SHA / RSA / RNG（ESP32-S3-Zero · R01-012） |
| [r01-esp32-s3-periph-013.md](./r01-esp32-s3-periph-013.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：GPIO / IO_MUX（ESP32-S3-WROOM-1 N16R8 · R01-013） |
| [r01-esp32-s3-periph-014.md](./r01-esp32-s3-periph-014.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：UART（ESP32-S3-DevKitC-1 · R01-014） |
| [r01-esp32-s3-periph-015.md](./r01-esp32-s3-periph-015.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：ADC（ESP32-S3-DevKitM-1 · R01-015） |
| [r01-esp32-s3-periph-016.md](./r01-esp32-s3-periph-016.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-S3-Zero · R01-016） |
| [r01-esp32-s3-periph-017.md](./r01-esp32-s3-periph-017.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：HMAC / AES / SHA / RSA / RNG（ESP32-S3-WROOM-1 N16R8 · R01-017） |
| [r01-esp32-s3-periph-018.md](./r01-esp32-s3-periph-018.md) | 外设/寄存器 | ESP32-S3 | ESP32-S3 外设/寄存器速查表：HMAC / AES / SHA / RSA / RNG（ESP32-S3-DevKitC-1 · R01-018） |
| [r01-esp32-s3-pinout-001.md](./r01-esp32-s3-pinout-001.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO26–GPIO32（ESP32-S3-WROOM-1 N16R8 · R01-001） |
| [r01-esp32-s3-pinout-002.md](./r01-esp32-s3-pinout-002.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO33–GPIO37（ESP32-S3-DevKitC-1 · R01-002） |
| [r01-esp32-s3-pinout-003.md](./r01-esp32-s3-pinout-003.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO0（ESP32-S3-DevKitM-1 · R01-003） |
| [r01-esp32-s3-pinout-004.md](./r01-esp32-s3-pinout-004.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO45 / GPIO46（ESP32-S3-Zero · R01-004） |
| [r01-esp32-s3-pinout-005.md](./r01-esp32-s3-pinout-005.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO38–GPIO42（ESP32-S3-WROOM-1 N16R8 · R01-005） |
| [r01-esp32-s3-pinout-006.md](./r01-esp32-s3-pinout-006.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO16（ESP32-S3-DevKitC-1 · R01-006） |
| [r01-esp32-s3-pinout-007.md](./r01-esp32-s3-pinout-007.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO19（ESP32-S3-DevKitM-1 · R01-007） |
| [r01-esp32-s3-pinout-008.md](./r01-esp32-s3-pinout-008.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO17（ESP32-S3-Zero · R01-008） |
| [r01-esp32-s3-pinout-009.md](./r01-esp32-s3-pinout-009.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO19（ESP32-S3-WROOM-1 N16R8 · R01-009） |
| [r01-esp32-s3-pinout-010.md](./r01-esp32-s3-pinout-010.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：ADC/模拟输入（ESP32-S3）（ESP32-S3-DevKitC-1 · R01-010） |
| [r01-esp32-s3-pinout-011.md](./r01-esp32-s3-pinout-011.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：电气与驱动能力（ESP32-S3）（ESP32-S3-DevKitM-1 · R01-011） |
| [r01-esp32-s3-pinout-012.md](./r01-esp32-s3-pinout-012.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO21（ESP32-S3-Zero · R01-012） |
| [r01-esp32-s3-pinout-013.md](./r01-esp32-s3-pinout-013.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO6（ESP32-S3-WROOM-1 N16R8 · R01-013） |
| [r01-esp32-s3-pinout-014.md](./r01-esp32-s3-pinout-014.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO18（ESP32-S3-DevKitC-1 · R01-014） |
| [r01-esp32-s3-pinout-015.md](./r01-esp32-s3-pinout-015.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO12（ESP32-S3-DevKitM-1 · R01-015） |
| [r01-esp32-s3-pinout-016.md](./r01-esp32-s3-pinout-016.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：Flash/PSRAM/存储占用（ESP32-S3）（ESP32-S3-Zero · R01-016） |
| [r01-esp32-s3-pinout-017.md](./r01-esp32-s3-pinout-017.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：GPIO18（ESP32-S3-WROOM-1 N16R8 · R01-017） |
| [r01-esp32-s3-pinout-018.md](./r01-esp32-s3-pinout-018.md) | 引脚映射 | ESP32-S3 | ESP32-S3 引脚映射速查表：下载与调试接口（ESP32-S3）（ESP32-S3-DevKitC-1 · R01-018） |
| [r01-esp32-s3-porting-001.md](./r01-esp32-s3-porting-001.md) | 移植/验证 | ESP32-S3 | ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：GPIO 与引脚映射（ESP32-S3-WROOM-1 N16R8 · R01-001） |
| [r01-esp32-s3-porting-002.md](./r01-esp32-s3-porting-002.md) | 移植/验证 | ESP32-S3 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 RP2040：时钟与延时（ESP32-S3-DevKitC-1 · R01-002） |
| [r01-esp32-s3-porting-003.md](./r01-esp32-s3-porting-003.md) | 移植/验证 | ESP32-S3 | ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：UART/I2C/SPI 外设（ESP32-S3-DevKitM-1 · R01-003） |
| [r01-esp32-s3-porting-004.md](./r01-esp32-s3-porting-004.md) | 移植/验证 | ESP32-S3 | ESP32-S3 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：中断与定时器（ESP32-S3-Zero · R01-004） |
| [r01-esp32-s3-porting-005.md](./r01-esp32-s3-porting-005.md) | 移植/验证 | ESP32-S3 | ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 STM32F4：ADC/PWM 模拟外设（ESP32-S3-WROOM-1 N16R8 · R01-005） |
| [r01-esp32-s3-porting-006.md](./r01-esp32-s3-porting-006.md) | 移植/验证 | ESP32-S3 | ESP32-S3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3：DMA 与缓冲（ESP32-S3-DevKitC-1 · R01-006） |
| [r01-esp32-s3-porting-007.md](./r01-esp32-s3-porting-007.md) | 移植/验证 | ESP32-S3 | ESP32-S3 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：低功耗与唤醒（ESP32-S3-DevKitM-1 · R01-007） |
| [r01-esp32-s3-porting-008.md](./r01-esp32-s3-porting-008.md) | 移植/验证 | ESP32-S3 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 RP2040：存储/NVS 与掉电保护（ESP32-S3-Zero · R01-008） |
| [r01-esp32-s3-toolchain-001.md](./r01-esp32-s3-toolchain-001.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：串口监控（ESP32-S3-WROOM-1 N16R8 · R01-001） |
| [r01-esp32-s3-toolchain-002.md](./r01-esp32-s3-toolchain-002.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：安装/版本检查（ESP32-S3-DevKitC-1 · R01-002） |
| [r01-esp32-s3-toolchain-003.md](./r01-esp32-s3-toolchain-003.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：仅烧录 app（ESP32-S3-DevKitM-1 · R01-003） |
| [r01-esp32-s3-toolchain-004.md](./r01-esp32-s3-toolchain-004.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：esptool 读 Flash（ESP32-S3-Zero · R01-004） |
| [r01-esp32-s3-toolchain-005.md](./r01-esp32-s3-toolchain-005.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：esptool 识别芯片（ESP32-S3-WROOM-1 N16R8 · R01-005） |
| [r01-esp32-s3-toolchain-006.md](./r01-esp32-s3-toolchain-006.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：烧录并监控（ESP32-S3-DevKitC-1 · R01-006） |
| [r01-esp32-s3-toolchain-007.md](./r01-esp32-s3-toolchain-007.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：esptool 读 MAC（ESP32-S3-DevKitM-1 · R01-007） |
| [r01-esp32-s3-toolchain-008.md](./r01-esp32-s3-toolchain-008.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：esptool 读 MAC（ESP32-S3-Zero · R01-008） |
| [r01-esp32-s3-toolchain-009.md](./r01-esp32-s3-toolchain-009.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：OpenOCD JTAG 调试（ESP32-S3-WROOM-1 N16R8 · R01-009） |
| [r01-esp32-s3-toolchain-010.md](./r01-esp32-s3-toolchain-010.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：Arduino CLI 编译（ESP32-S3-DevKitC-1 · R01-010） |
| [r01-esp32-s3-toolchain-011.md](./r01-esp32-s3-toolchain-011.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：OpenOCD JTAG 调试（ESP32-S3-DevKitM-1 · R01-011） |
| [r01-esp32-s3-toolchain-012.md](./r01-esp32-s3-toolchain-012.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：esptool 识别芯片（ESP32-S3-Zero · R01-012） |
| [r01-esp32-s3-toolchain-013.md](./r01-esp32-s3-toolchain-013.md) | 工具链命令 | ESP32-S3 | ESP32-S3 工具链命令速查表：串口监控（ESP32-S3-WROOM-1 N16R8 · R01-013） |
| [r01-esp32-s3-wiring-001.md](./r01-esp32-s3-wiring-001.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：I2C OLED SSD1306 0.96寸（ESP32-S3-WROOM-1 N16R8 · R01-001） |
| [r01-esp32-s3-wiring-002.md](./r01-esp32-s3-wiring-002.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：MAX485 RS485 模块（ESP32-S3-DevKitC-1 · R01-002） |
| [r01-esp32-s3-wiring-003.md](./r01-esp32-s3-wiring-003.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：GPS NEO-6M/GPS 模块（ESP32-S3-DevKitM-1 · R01-003） |
| [r01-esp32-s3-wiring-004.md](./r01-esp32-s3-wiring-004.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：SGP30/TVOC 气体传感器（ESP32-S3-Zero · R01-004） |
| [r01-esp32-s3-wiring-005.md](./r01-esp32-s3-wiring-005.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：有源/无源蜂鸣器（ESP32-S3-WROOM-1 N16R8 · R01-005） |
| [r01-esp32-s3-wiring-006.md](./r01-esp32-s3-wiring-006.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：INA219 电流/电压监测（ESP32-S3-DevKitC-1 · R01-006） |
| [r01-esp32-s3-wiring-007.md](./r01-esp32-s3-wiring-007.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：L298N / TB6612 电机驱动（ESP32-S3-DevKitM-1 · R01-007） |
| [r01-esp32-s3-wiring-008.md](./r01-esp32-s3-wiring-008.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：BME280/BMP280 温湿度气压（ESP32-S3-Zero · R01-008） |
| [r01-esp32-s3-wiring-009.md](./r01-esp32-s3-wiring-009.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：旋转编码器 EC11（ESP32-S3-WROOM-1 N16R8 · R01-009） |
| [r01-esp32-s3-wiring-010.md](./r01-esp32-s3-wiring-010.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：有源/无源蜂鸣器（ESP32-S3-DevKitC-1 · R01-010） |
| [r01-esp32-s3-wiring-011.md](./r01-esp32-s3-wiring-011.md) | 模块接线 | ESP32-S3 | ESP32-S3 模块接线速查表：SG90/MG996R 舵机（ESP32-S3-DevKitM-1 · R01-011） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 450 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 7 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| esp32-classic | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 7、移植/验证 6 |
| esp32-s2 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 6、工具链命令 6、错误码 6、API 对照 5、移植/验证 4 |
| esp32-s3 | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 13、错误码 11、API 对照 11、移植/验证 8 |
| esp32-c3 | 65 | 引脚映射 13、外设/寄存器 13、模块接线 8、工具链命令 9、错误码 8、API 对照 8、移植/验证 6 |
| esp32-c6 | 70 | 引脚映射 14、外设/寄存器 14、模块接线 9、工具链命令 10、错误码 8、API 对照 9、移植/验证 6 |
| esp32-others | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 14、错误码 11、API 对照 11、移植/验证 7 |
| esp32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-esp32-c3-pinout-001.md](./r02-esp32-c3-pinout-001.md) | 引脚映射 | esp32-c3 | GPIO 输入输出与上下拉 | ESP32-C3 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-C3-WROOM-02 · R02-001） |
| [r02-esp32-c3-pinout-002.md](./r02-esp32-c3-pinout-002.md) | 引脚映射 | esp32-c3 | 中断引脚与边沿触发映射 | ESP32-C3 引脚映射速查表：中断引脚与边沿触发映射（ESP32-C3-DevKitM-1 · R02-002） |
| [r02-esp32-c3-pinout-003.md](./r02-esp32-c3-pinout-003.md) | 引脚映射 | esp32-c3 | 定时器通道与 PWM 输出引脚 | ESP32-C3 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-C3-SuperMini · R02-003） |
| [r02-esp32-c3-pinout-004.md](./r02-esp32-c3-pinout-004.md) | 引脚映射 | esp32-c3 | IO_MUX 复用与调试引脚 | ESP32-C3 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-C3-MINI-1 · R02-004） |
| [r02-esp32-c3-pinout-005.md](./r02-esp32-c3-pinout-005.md) | 引脚映射 | esp32-c3 | 低功耗唤醒引脚 | ESP32-C3 引脚映射速查表：低功耗唤醒引脚（ESP32-C3-DevKitC-02 · R02-005） |
| [r02-esp32-c3-pinout-006.md](./r02-esp32-c3-pinout-006.md) | 引脚映射 | esp32-c3 | 启动/Strapping 与复位引脚 | ESP32-C3 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-C3-WROOM-02 · R02-006） |
| [r02-esp32-c3-pinout-007.md](./r02-esp32-c3-pinout-007.md) | 引脚映射 | esp32-c3 | ADC/模拟输入与参考电压 | ESP32-C3 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-C3-DevKitM-1 · R02-007） |
| [r02-esp32-c3-pinout-008.md](./r02-esp32-c3-pinout-008.md) | 引脚映射 | esp32-c3 | I2C/SPI/UART 复用引脚 | ESP32-C3 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-C3-SuperMini · R02-008） |
| [r02-esp32-c3-pinout-009.md](./r02-esp32-c3-pinout-009.md) | 引脚映射 | esp32-c3 | 板载 LED 与按键引脚 | ESP32-C3 引脚映射速查表：板载 LED 与按键引脚（ESP32-C3-MINI-1 · R02-009） |
| [r02-esp32-c3-pinout-010.md](./r02-esp32-c3-pinout-010.md) | 引脚映射 | esp32-c3 | 电源、地与去耦引脚 | ESP32-C3 引脚映射速查表：电源、地与去耦引脚（ESP32-C3-DevKitC-02 · R02-010） |
| [r02-esp32-c3-pinout-011.md](./r02-esp32-c3-pinout-011.md) | 引脚映射 | esp32-c3 | 晶振与时钟引脚 | ESP32-C3 引脚映射速查表：晶振与时钟引脚（ESP32-C3-WROOM-02 · R02-011） |
| [r02-esp32-c3-pinout-012.md](./r02-esp32-c3-pinout-012.md) | 引脚映射 | esp32-c3 | USB/SWD/JTAG/ISP 调试接口 | ESP32-C3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C3-DevKitM-1 · R02-012） |
| [r02-esp32-c3-pinout-013.md](./r02-esp32-c3-pinout-013.md) | 引脚映射 | esp32-c3 | Flash/PSRAM 占用引脚 | ESP32-C3 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C3-SuperMini · R02-013） |
| [r02-esp32-c3-periph-001.md](./r02-esp32-c3-periph-001.md) | 外设/寄存器 | esp32-c3 | LEDC 通道与占空比寄存器 | ESP32-C3 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-C3-WROOM-02 · R02-001） |
| [r02-esp32-c3-periph-002.md](./r02-esp32-c3-periph-002.md) | 外设/寄存器 | esp32-c3 | LEDC 淡入淡出与故障保护边界 | ESP32-C3 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-C3-DevKitM-1 · R02-002） |
| [r02-esp32-c3-periph-003.md](./r02-esp32-c3-periph-003.md) | 外设/寄存器 | esp32-c3 | 低功耗模式与唤醒寄存器 | ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-C3-SuperMini · R02-003） |
| [r02-esp32-c3-periph-004.md](./r02-esp32-c3-periph-004.md) | 外设/寄存器 | esp32-c3 | TWDT/RTC WDT 看门狗寄存器 | ESP32-C3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-C3-MINI-1 · R02-004） |
| [r02-esp32-c3-periph-005.md](./r02-esp32-c3-periph-005.md) | 外设/寄存器 | esp32-c3 | 外设时钟使能与复位 | ESP32-C3 外设/寄存器速查表：外设时钟使能与复位（ESP32-C3-DevKitC-02 · R02-005） |
| [r02-esp32-c3-periph-006.md](./r02-esp32-c3-periph-006.md) | 外设/寄存器 | esp32-c3 | IO_MUX 与 GPIO 矩阵复用 | ESP32-C3 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-C3-WROOM-02 · R02-006） |
| [r02-esp32-c3-periph-007.md](./r02-esp32-c3-periph-007.md) | 外设/寄存器 | esp32-c3 | PCNT 脉冲计数与输入捕获 | ESP32-C3 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-C3-DevKitM-1 · R02-007） |
| [r02-esp32-c3-periph-008.md](./r02-esp32-c3-periph-008.md) | 外设/寄存器 | esp32-c3 | ADC/比较器触发与采样寄存器 | ESP32-C3 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-C3-SuperMini · R02-008） |
| [r02-esp32-c3-periph-009.md](./r02-esp32-c3-periph-009.md) | 外设/寄存器 | esp32-c3 | RTC/LP 定时器寄存器 | ESP32-C3 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-C3-MINI-1 · R02-009） |
| [r02-esp32-c3-periph-010.md](./r02-esp32-c3-periph-010.md) | 外设/寄存器 | esp32-c3 | GDMA 与 TIMG/LEDC 联动 | ESP32-C3 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-C3-DevKitC-02 · R02-010） |
| [r02-esp32-c3-periph-011.md](./r02-esp32-c3-periph-011.md) | 外设/寄存器 | esp32-c3 | 中断优先级与向量表配置 | ESP32-C3 外设/寄存器速查表：中断优先级与向量表配置（ESP32-C3-WROOM-02 · R02-011） |
| [r02-esp32-c3-periph-012.md](./r02-esp32-c3-periph-012.md) | 外设/寄存器 | esp32-c3 | 复位源/启动配置/BOOT 寄存器 | ESP32-C3 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-C3-DevKitM-1 · R02-012） |
| [r02-esp32-c3-periph-013.md](./r02-esp32-c3-periph-013.md) | 外设/寄存器 | esp32-c3 | 调试寄存器与断点观测 | ESP32-C3 外设/寄存器速查表：调试寄存器与断点观测（ESP32-C3-SuperMini · R02-013） |
| [r02-esp32-c3-wiring-001.md](./r02-esp32-c3-wiring-001.md) | 模块接线 | esp32-c3 | 光敏/LDR 与 ADC 分压 | ESP32-C3 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-C3-WROOM-02 · R02-001） |
| [r02-esp32-c3-wiring-002.md](./r02-esp32-c3-wiring-002.md) | 模块接线 | esp32-c3 | 1-Wire DS18B20 温度传感器 | ESP32-C3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-C3-DevKitM-1 · R02-002） |
| [r02-esp32-c3-wiring-003.md](./r02-esp32-c3-wiring-003.md) | 模块接线 | esp32-c3 | 电机驱动 A4988/TB6612 | ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-C3-SuperMini · R02-003） |
| [r02-esp32-c3-wiring-004.md](./r02-esp32-c3-wiring-004.md) | 模块接线 | esp32-c3 | 旋转编码器 + 定时器正交解码 | ESP32-C3 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-C3-MINI-1 · R02-004） |
| [r02-esp32-c3-wiring-005.md](./r02-esp32-c3-wiring-005.md) | 模块接线 | esp32-c3 | 中断按键与低功耗唤醒 | ESP32-C3 模块接线速查表：中断按键与低功耗唤醒（ESP32-C3-DevKitC-02 · R02-005） |
| [r02-esp32-c3-wiring-006.md](./r02-esp32-c3-wiring-006.md) | 模块接线 | esp32-c3 | 多模块共地与电源分配 | ESP32-C3 模块接线速查表：多模块共地与电源分配（ESP32-C3-WROOM-02 · R02-006） |
| [r02-esp32-c3-wiring-007.md](./r02-esp32-c3-wiring-007.md) | 模块接线 | esp32-c3 | 电平转换 3.3V/5V 模块 | ESP32-C3 模块接线速查表：电平转换 3.3V/5V 模块（ESP32-C3-DevKitM-1 · R02-007） |
| [r02-esp32-c3-wiring-008.md](./r02-esp32-c3-wiring-008.md) | 模块接线 | esp32-c3 | 看门狗复位与外部复位电路 | ESP32-C3 模块接线速查表：看门狗复位与外部复位电路（ESP32-C3-SuperMini · R02-008） |
| [r02-esp32-c3-toolchain-001.md](./r02-esp32-c3-toolchain-001.md) | 工具链命令 | esp32-c3 | CMake/Kconfig 配置 | ESP32-C3 工具链命令速查表：CMake/Kconfig 配置（ESP32-C3-WROOM-02 · R02-001） |
| [r02-esp32-c3-toolchain-002.md](./r02-esp32-c3-toolchain-002.md) | 工具链命令 | esp32-c3 | OpenOCD/GDB 脚本 | ESP32-C3 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3-DevKitM-1 · R02-002） |
| [r02-esp32-c3-toolchain-003.md](./r02-esp32-c3-toolchain-003.md) | 工具链命令 | esp32-c3 | USB/串口设备权限排查 | ESP32-C3 工具链命令速查表：USB/串口设备权限排查（ESP32-C3-SuperMini · R02-003） |
| [r02-esp32-c3-toolchain-004.md](./r02-esp32-c3-toolchain-004.md) | 工具链命令 | esp32-c3 | 批量编译与复现构建 | ESP32-C3 工具链命令速查表：批量编译与复现构建（ESP32-C3-MINI-1 · R02-004） |
| [r02-esp32-c3-toolchain-005.md](./r02-esp32-c3-toolchain-005.md) | 工具链命令 | esp32-c3 | 迁移后的工具链切换 | ESP32-C3 工具链命令速查表：迁移后的工具链切换（ESP32-C3-DevKitC-02 · R02-005） |
| [r02-esp32-c3-toolchain-006.md](./r02-esp32-c3-toolchain-006.md) | 工具链命令 | esp32-c3 | SDK 安装与版本检查 | ESP32-C3 工具链命令速查表：SDK 安装与版本检查（ESP32-C3-WROOM-02 · R02-006） |
| [r02-esp32-c3-toolchain-007.md](./r02-esp32-c3-toolchain-007.md) | 工具链命令 | esp32-c3 | 目标芯片/板级选择 | ESP32-C3 工具链命令速查表：目标芯片/板级选择（ESP32-C3-DevKitM-1 · R02-007） |
| [r02-esp32-c3-toolchain-008.md](./r02-esp32-c3-toolchain-008.md) | 工具链命令 | esp32-c3 | 构建与编译命令 | ESP32-C3 工具链命令速查表：构建与编译命令（ESP32-C3-SuperMini · R02-008） |
| [r02-esp32-c3-toolchain-009.md](./r02-esp32-c3-toolchain-009.md) | 工具链命令 | esp32-c3 | 烧录与下载命令 | ESP32-C3 工具链命令速查表：烧录与下载命令（ESP32-C3-MINI-1 · R02-009） |
| [r02-esp32-c3-error-001.md](./r02-esp32-c3-error-001.md) | 错误码 | esp32-c3 | Panic/崩溃与栈溢出 | ESP32-C3 错误码速查表：Panic/崩溃与栈溢出（ESP32-C3-WROOM-02 · R02-001） |
| [r02-esp32-c3-error-002.md](./r02-esp32-c3-error-002.md) | 错误码 | esp32-c3 | GPIO 输出无效/引脚占用 | ESP32-C3 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C3-DevKitM-1 · R02-002） |
| [r02-esp32-c3-error-003.md](./r02-esp32-c3-error-003.md) | 错误码 | esp32-c3 | 中断不进与中断风暴 | ESP32-C3 错误码速查表：中断不进与中断风暴（ESP32-C3-SuperMini · R02-003） |
| [r02-esp32-c3-error-004.md](./r02-esp32-c3-error-004.md) | 错误码 | esp32-c3 | 定时器/PWM 无输出 | ESP32-C3 错误码速查表：定时器/PWM 无输出（ESP32-C3-MINI-1 · R02-004） |
| [r02-esp32-c3-error-005.md](./r02-esp32-c3-error-005.md) | 错误码 | esp32-c3 | 时钟/波特率偏差 | ESP32-C3 错误码速查表：时钟/波特率偏差（ESP32-C3-DevKitC-02 · R02-005） |
| [r02-esp32-c3-error-006.md](./r02-esp32-c3-error-006.md) | 错误码 | esp32-c3 | 低功耗无法唤醒/电流偏高 | ESP32-C3 错误码速查表：低功耗无法唤醒/电流偏高（ESP32-C3-WROOM-02 · R02-006） |
| [r02-esp32-c3-error-007.md](./r02-esp32-c3-error-007.md) | 错误码 | esp32-c3 | 看门狗复位循环 | ESP32-C3 错误码速查表：看门狗复位循环（ESP32-C3-DevKitM-1 · R02-007） |
| [r02-esp32-c3-error-008.md](./r02-esp32-c3-error-008.md) | 错误码 | esp32-c3 | 烧录/下载连接失败 | ESP32-C3 错误码速查表：烧录/下载连接失败（ESP32-C3-SuperMini · R02-008） |
| [r02-esp32-c3-api-001.md](./r02-esp32-c3-api-001.md) | API 对照 | esp32-c3 | 低功耗进入与唤醒 API | ESP32-C3 API 对照速查表：低功耗进入与唤醒 API（ESP32-C3-WROOM-02 · R02-001） |
| [r02-esp32-c3-api-002.md](./r02-esp32-c3-api-002.md) | API 对照 | esp32-c3 | 看门狗 API | ESP32-C3 API 对照速查表：看门狗 API（ESP32-C3-DevKitM-1 · R02-002） |
| [r02-esp32-c3-api-003.md](./r02-esp32-c3-api-003.md) | API 对照 | esp32-c3 | RTC/低功耗定时 API | ESP32-C3 API 对照速查表：RTC/低功耗定时 API（ESP32-C3-SuperMini · R02-003） |
| [r02-esp32-c3-api-004.md](./r02-esp32-c3-api-004.md) | API 对照 | esp32-c3 | 外设时钟配置 API | ESP32-C3 API 对照速查表：外设时钟配置 API（ESP32-C3-MINI-1 · R02-004） |
| [r02-esp32-c3-api-005.md](./r02-esp32-c3-api-005.md) | API 对照 | esp32-c3 | GPIO 复用/引脚配置 API | ESP32-C3 API 对照速查表：GPIO 复用/引脚配置 API（ESP32-C3-DevKitC-02 · R02-005） |
| [r02-esp32-c3-api-006.md](./r02-esp32-c3-api-006.md) | API 对照 | esp32-c3 | 中断分配与优先级 API | ESP32-C3 API 对照速查表：中断分配与优先级 API（ESP32-C3-WROOM-02 · R02-006） |
| [r02-esp32-c3-api-007.md](./r02-esp32-c3-api-007.md) | API 对照 | esp32-c3 | 延时/系统时基 API | ESP32-C3 API 对照速查表：延时/系统时基 API（ESP32-C3-DevKitM-1 · R02-007） |
| [r02-esp32-c3-api-008.md](./r02-esp32-c3-api-008.md) | API 对照 | esp32-c3 | ADC 触发定时器 API | ESP32-C3 API 对照速查表：ADC 触发定时器 API（ESP32-C3-SuperMini · R02-008） |
| [r02-esp32-c3-porting-001.md](./r02-esp32-c3-porting-001.md) | 移植/验证 | esp32-c3 | 引脚复用与启动约束迁移 | ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——引脚复用与启动约束迁移（ESP32 classic → ESP32-C3 · R02-001） |
| [r02-esp32-c3-porting-002.md](./r02-esp32-c3-porting-002.md) | 移植/验证 | esp32-c3 | RTOS/SDK 适配迁移 | ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——RTOS/SDK 适配迁移（ESP32-S2 → ESP32-C3 · R02-002） |
| [r02-esp32-c3-porting-003.md](./r02-esp32-c3-porting-003.md) | 移植/验证 | esp32-c3 | 调试引脚与烧录接口迁移 | ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——调试引脚与烧录接口迁移（ESP32-S2 → ESP32-C3 · R02-003） |
| [r02-esp32-c3-porting-004.md](./r02-esp32-c3-porting-004.md) | 移植/验证 | esp32-c3 | RTC/低功耗定时迁移 | ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——RTC/低功耗定时迁移（STM32F4 → ESP32-C3 · R02-004） |
| [r02-esp32-c3-porting-005.md](./r02-esp32-c3-porting-005.md) | 移植/验证 | esp32-c3 | ADC/比较器迁移 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——ADC/比较器迁移（ESP32-S3 → ESP32-C3 · R02-005） |
| [r02-esp32-c3-porting-006.md](./r02-esp32-c3-porting-006.md) | 移植/验证 | esp32-c3 | DMA/缓存一致性迁移 | ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——DMA/缓存一致性迁移（ESP32 classic → ESP32-C3 · R02-006） |
| [r02-esp32-c6-pinout-001.md](./r02-esp32-c6-pinout-001.md) | 引脚映射 | esp32-c6 | GPIO 输入输出与上下拉 | ESP32-C6 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-C6-DevKitC-1 · R02-001） |
| [r02-esp32-c6-pinout-002.md](./r02-esp32-c6-pinout-002.md) | 引脚映射 | esp32-c6 | 中断引脚与边沿触发映射 | ESP32-C6 引脚映射速查表：中断引脚与边沿触发映射（ESP32-C6-WROOM-1 · R02-002） |
| [r02-esp32-c6-pinout-003.md](./r02-esp32-c6-pinout-003.md) | 引脚映射 | esp32-c6 | 定时器通道与 PWM 输出引脚 | ESP32-C6 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-C6-DevKitM-1 · R02-003） |
| [r02-esp32-c6-pinout-004.md](./r02-esp32-c6-pinout-004.md) | 引脚映射 | esp32-c6 | IO_MUX 复用与调试引脚 | ESP32-C6 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-C6-MINI-1 · R02-004） |
| [r02-esp32-c6-pinout-005.md](./r02-esp32-c6-pinout-005.md) | 引脚映射 | esp32-c6 | 低功耗唤醒引脚 | ESP32-C6 引脚映射速查表：低功耗唤醒引脚（ESP32-C6-WROOM-1-N8 · R02-005） |
| [r02-esp32-c6-pinout-006.md](./r02-esp32-c6-pinout-006.md) | 引脚映射 | esp32-c6 | 启动/Strapping 与复位引脚 | ESP32-C6 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-C6-DevKitC-1 · R02-006） |
| [r02-esp32-c6-pinout-007.md](./r02-esp32-c6-pinout-007.md) | 引脚映射 | esp32-c6 | ADC/模拟输入与参考电压 | ESP32-C6 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-C6-WROOM-1 · R02-007） |
| [r02-esp32-c6-pinout-008.md](./r02-esp32-c6-pinout-008.md) | 引脚映射 | esp32-c6 | I2C/SPI/UART 复用引脚 | ESP32-C6 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-C6-DevKitM-1 · R02-008） |
| [r02-esp32-c6-pinout-009.md](./r02-esp32-c6-pinout-009.md) | 引脚映射 | esp32-c6 | 板载 LED 与按键引脚 | ESP32-C6 引脚映射速查表：板载 LED 与按键引脚（ESP32-C6-MINI-1 · R02-009） |
| [r02-esp32-c6-pinout-010.md](./r02-esp32-c6-pinout-010.md) | 引脚映射 | esp32-c6 | 电源、地与去耦引脚 | ESP32-C6 引脚映射速查表：电源、地与去耦引脚（ESP32-C6-WROOM-1-N8 · R02-010） |
| [r02-esp32-c6-pinout-011.md](./r02-esp32-c6-pinout-011.md) | 引脚映射 | esp32-c6 | 晶振与时钟引脚 | ESP32-C6 引脚映射速查表：晶振与时钟引脚（ESP32-C6-DevKitC-1 · R02-011） |
| [r02-esp32-c6-pinout-012.md](./r02-esp32-c6-pinout-012.md) | 引脚映射 | esp32-c6 | USB/SWD/JTAG/ISP 调试接口 | ESP32-C6 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C6-WROOM-1 · R02-012） |
| [r02-esp32-c6-pinout-013.md](./r02-esp32-c6-pinout-013.md) | 引脚映射 | esp32-c6 | Flash/PSRAM 占用引脚 | ESP32-C6 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C6-DevKitM-1 · R02-013） |
| [r02-esp32-c6-pinout-014.md](./r02-esp32-c6-pinout-014.md) | 引脚映射 | esp32-c6 | 外部中断引脚优先级与分组 | ESP32-C6 引脚映射速查表：外部中断引脚优先级与分组（ESP32-C6-MINI-1 · R02-014） |
| [r02-esp32-c6-periph-001.md](./r02-esp32-c6-periph-001.md) | 外设/寄存器 | esp32-c6 | LEDC 通道与占空比寄存器 | ESP32-C6 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-C6-DevKitC-1 · R02-001） |
| [r02-esp32-c6-periph-002.md](./r02-esp32-c6-periph-002.md) | 外设/寄存器 | esp32-c6 | LEDC 淡入淡出与故障保护边界 | ESP32-C6 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-C6-WROOM-1 · R02-002） |
| [r02-esp32-c6-periph-003.md](./r02-esp32-c6-periph-003.md) | 外设/寄存器 | esp32-c6 | 低功耗模式与唤醒寄存器 | ESP32-C6 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-C6-DevKitM-1 · R02-003） |
| [r02-esp32-c6-periph-004.md](./r02-esp32-c6-periph-004.md) | 外设/寄存器 | esp32-c6 | TWDT/RTC WDT 看门狗寄存器 | ESP32-C6 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-C6-MINI-1 · R02-004） |
| [r02-esp32-c6-periph-005.md](./r02-esp32-c6-periph-005.md) | 外设/寄存器 | esp32-c6 | 外设时钟使能与复位 | ESP32-C6 外设/寄存器速查表：外设时钟使能与复位（ESP32-C6-WROOM-1-N8 · R02-005） |
| [r02-esp32-c6-periph-006.md](./r02-esp32-c6-periph-006.md) | 外设/寄存器 | esp32-c6 | IO_MUX 与 GPIO 矩阵复用 | ESP32-C6 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-C6-DevKitC-1 · R02-006） |
| [r02-esp32-c6-periph-007.md](./r02-esp32-c6-periph-007.md) | 外设/寄存器 | esp32-c6 | PCNT 脉冲计数与输入捕获 | ESP32-C6 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-C6-WROOM-1 · R02-007） |
| [r02-esp32-c6-periph-008.md](./r02-esp32-c6-periph-008.md) | 外设/寄存器 | esp32-c6 | ADC/比较器触发与采样寄存器 | ESP32-C6 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-C6-DevKitM-1 · R02-008） |
| [r02-esp32-c6-periph-009.md](./r02-esp32-c6-periph-009.md) | 外设/寄存器 | esp32-c6 | RTC/LP 定时器寄存器 | ESP32-C6 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-C6-MINI-1 · R02-009） |
| [r02-esp32-c6-periph-010.md](./r02-esp32-c6-periph-010.md) | 外设/寄存器 | esp32-c6 | GDMA 与 TIMG/LEDC 联动 | ESP32-C6 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-C6-WROOM-1-N8 · R02-010） |
| [r02-esp32-c6-periph-011.md](./r02-esp32-c6-periph-011.md) | 外设/寄存器 | esp32-c6 | 中断优先级与向量表配置 | ESP32-C6 外设/寄存器速查表：中断优先级与向量表配置（ESP32-C6-DevKitC-1 · R02-011） |
| [r02-esp32-c6-periph-012.md](./r02-esp32-c6-periph-012.md) | 外设/寄存器 | esp32-c6 | 复位源/启动配置/BOOT 寄存器 | ESP32-C6 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-C6-WROOM-1 · R02-012） |
| [r02-esp32-c6-periph-013.md](./r02-esp32-c6-periph-013.md) | 外设/寄存器 | esp32-c6 | 调试寄存器与断点观测 | ESP32-C6 外设/寄存器速查表：调试寄存器与断点观测（ESP32-C6-DevKitM-1 · R02-013） |
| [r02-esp32-c6-periph-014.md](./r02-esp32-c6-periph-014.md) | 外设/寄存器 | esp32-c6 | GPIO 原子置位/翻转寄存器 | ESP32-C6 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（ESP32-C6-MINI-1 · R02-014） |
| [r02-esp32-c6-wiring-001.md](./r02-esp32-c6-wiring-001.md) | 模块接线 | esp32-c6 | 光敏/LDR 与 ADC 分压 | ESP32-C6 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-C6-DevKitC-1 · R02-001） |
| [r02-esp32-c6-wiring-002.md](./r02-esp32-c6-wiring-002.md) | 模块接线 | esp32-c6 | 1-Wire DS18B20 温度传感器 | ESP32-C6 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-C6-WROOM-1 · R02-002） |
| [r02-esp32-c6-wiring-003.md](./r02-esp32-c6-wiring-003.md) | 模块接线 | esp32-c6 | 电机驱动 A4988/TB6612 | ESP32-C6 模块接线速查表：电机驱动 A4988/TB6612（ESP32-C6-DevKitM-1 · R02-003） |
| [r02-esp32-c6-wiring-004.md](./r02-esp32-c6-wiring-004.md) | 模块接线 | esp32-c6 | 旋转编码器 + 定时器正交解码 | ESP32-C6 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-C6-MINI-1 · R02-004） |
| [r02-esp32-c6-wiring-005.md](./r02-esp32-c6-wiring-005.md) | 模块接线 | esp32-c6 | 中断按键与低功耗唤醒 | ESP32-C6 模块接线速查表：中断按键与低功耗唤醒（ESP32-C6-WROOM-1-N8 · R02-005） |
| [r02-esp32-c6-wiring-006.md](./r02-esp32-c6-wiring-006.md) | 模块接线 | esp32-c6 | 多模块共地与电源分配 | ESP32-C6 模块接线速查表：多模块共地与电源分配（ESP32-C6-DevKitC-1 · R02-006） |
| [r02-esp32-c6-wiring-007.md](./r02-esp32-c6-wiring-007.md) | 模块接线 | esp32-c6 | 电平转换 3.3V/5V 模块 | ESP32-C6 模块接线速查表：电平转换 3.3V/5V 模块（ESP32-C6-WROOM-1 · R02-007） |
| [r02-esp32-c6-wiring-008.md](./r02-esp32-c6-wiring-008.md) | 模块接线 | esp32-c6 | 看门狗复位与外部复位电路 | ESP32-C6 模块接线速查表：看门狗复位与外部复位电路（ESP32-C6-DevKitM-1 · R02-008） |
| [r02-esp32-c6-wiring-009.md](./r02-esp32-c6-wiring-009.md) | 模块接线 | esp32-c6 | 模拟传感器 I2C/SPI 读取 | ESP32-C6 模块接线速查表：模拟传感器 I2C/SPI 读取（ESP32-C6-MINI-1 · R02-009） |
| [r02-esp32-c6-toolchain-001.md](./r02-esp32-c6-toolchain-001.md) | 工具链命令 | esp32-c6 | CMake/Kconfig 配置 | ESP32-C6 工具链命令速查表：CMake/Kconfig 配置（ESP32-C6-DevKitC-1 · R02-001） |
| [r02-esp32-c6-toolchain-002.md](./r02-esp32-c6-toolchain-002.md) | 工具链命令 | esp32-c6 | OpenOCD/GDB 脚本 | ESP32-C6 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C6-WROOM-1 · R02-002） |
| [r02-esp32-c6-toolchain-003.md](./r02-esp32-c6-toolchain-003.md) | 工具链命令 | esp32-c6 | USB/串口设备权限排查 | ESP32-C6 工具链命令速查表：USB/串口设备权限排查（ESP32-C6-DevKitM-1 · R02-003） |
| [r02-esp32-c6-toolchain-004.md](./r02-esp32-c6-toolchain-004.md) | 工具链命令 | esp32-c6 | 批量编译与复现构建 | ESP32-C6 工具链命令速查表：批量编译与复现构建（ESP32-C6-MINI-1 · R02-004） |
| [r02-esp32-c6-toolchain-005.md](./r02-esp32-c6-toolchain-005.md) | 工具链命令 | esp32-c6 | 迁移后的工具链切换 | ESP32-C6 工具链命令速查表：迁移后的工具链切换（ESP32-C6-WROOM-1-N8 · R02-005） |
| [r02-esp32-c6-toolchain-006.md](./r02-esp32-c6-toolchain-006.md) | 工具链命令 | esp32-c6 | SDK 安装与版本检查 | ESP32-C6 工具链命令速查表：SDK 安装与版本检查（ESP32-C6-DevKitC-1 · R02-006） |
| [r02-esp32-c6-toolchain-007.md](./r02-esp32-c6-toolchain-007.md) | 工具链命令 | esp32-c6 | 目标芯片/板级选择 | ESP32-C6 工具链命令速查表：目标芯片/板级选择（ESP32-C6-WROOM-1 · R02-007） |
| [r02-esp32-c6-toolchain-008.md](./r02-esp32-c6-toolchain-008.md) | 工具链命令 | esp32-c6 | 构建与编译命令 | ESP32-C6 工具链命令速查表：构建与编译命令（ESP32-C6-DevKitM-1 · R02-008） |
| [r02-esp32-c6-toolchain-009.md](./r02-esp32-c6-toolchain-009.md) | 工具链命令 | esp32-c6 | 烧录与下载命令 | ESP32-C6 工具链命令速查表：烧录与下载命令（ESP32-C6-MINI-1 · R02-009） |
| [r02-esp32-c6-toolchain-010.md](./r02-esp32-c6-toolchain-010.md) | 工具链命令 | esp32-c6 | 调试器连接与 GDB | ESP32-C6 工具链命令速查表：调试器连接与 GDB（ESP32-C6-WROOM-1-N8 · R02-010） |
| [r02-esp32-c6-error-001.md](./r02-esp32-c6-error-001.md) | 错误码 | esp32-c6 | Panic/崩溃与栈溢出 | ESP32-C6 错误码速查表：Panic/崩溃与栈溢出（ESP32-C6-DevKitC-1 · R02-001） |
| [r02-esp32-c6-error-002.md](./r02-esp32-c6-error-002.md) | 错误码 | esp32-c6 | GPIO 输出无效/引脚占用 | ESP32-C6 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C6-WROOM-1 · R02-002） |
| [r02-esp32-c6-error-003.md](./r02-esp32-c6-error-003.md) | 错误码 | esp32-c6 | 中断不进与中断风暴 | ESP32-C6 错误码速查表：中断不进与中断风暴（ESP32-C6-DevKitM-1 · R02-003） |
| [r02-esp32-c6-error-004.md](./r02-esp32-c6-error-004.md) | 错误码 | esp32-c6 | 定时器/PWM 无输出 | ESP32-C6 错误码速查表：定时器/PWM 无输出（ESP32-C6-MINI-1 · R02-004） |
| [r02-esp32-c6-error-005.md](./r02-esp32-c6-error-005.md) | 错误码 | esp32-c6 | 时钟/波特率偏差 | ESP32-C6 错误码速查表：时钟/波特率偏差（ESP32-C6-WROOM-1-N8 · R02-005） |
| [r02-esp32-c6-error-006.md](./r02-esp32-c6-error-006.md) | 错误码 | esp32-c6 | 低功耗无法唤醒/电流偏高 | ESP32-C6 错误码速查表：低功耗无法唤醒/电流偏高（ESP32-C6-DevKitC-1 · R02-006） |
| [r02-esp32-c6-error-007.md](./r02-esp32-c6-error-007.md) | 错误码 | esp32-c6 | 看门狗复位循环 | ESP32-C6 错误码速查表：看门狗复位循环（ESP32-C6-WROOM-1 · R02-007） |
| [r02-esp32-c6-error-008.md](./r02-esp32-c6-error-008.md) | 错误码 | esp32-c6 | 烧录/下载连接失败 | ESP32-C6 错误码速查表：烧录/下载连接失败（ESP32-C6-DevKitM-1 · R02-008） |
| [r02-esp32-c6-api-001.md](./r02-esp32-c6-api-001.md) | API 对照 | esp32-c6 | 低功耗进入与唤醒 API | ESP32-C6 API 对照速查表：低功耗进入与唤醒 API（ESP32-C6-DevKitC-1 · R02-001） |
| [r02-esp32-c6-api-002.md](./r02-esp32-c6-api-002.md) | API 对照 | esp32-c6 | 看门狗 API | ESP32-C6 API 对照速查表：看门狗 API（ESP32-C6-WROOM-1 · R02-002） |
| [r02-esp32-c6-api-003.md](./r02-esp32-c6-api-003.md) | API 对照 | esp32-c6 | RTC/低功耗定时 API | ESP32-C6 API 对照速查表：RTC/低功耗定时 API（ESP32-C6-DevKitM-1 · R02-003） |
| [r02-esp32-c6-api-004.md](./r02-esp32-c6-api-004.md) | API 对照 | esp32-c6 | 外设时钟配置 API | ESP32-C6 API 对照速查表：外设时钟配置 API（ESP32-C6-MINI-1 · R02-004） |
| [r02-esp32-c6-api-005.md](./r02-esp32-c6-api-005.md) | API 对照 | esp32-c6 | GPIO 复用/引脚配置 API | ESP32-C6 API 对照速查表：GPIO 复用/引脚配置 API（ESP32-C6-WROOM-1-N8 · R02-005） |
| [r02-esp32-c6-api-006.md](./r02-esp32-c6-api-006.md) | API 对照 | esp32-c6 | 中断分配与优先级 API | ESP32-C6 API 对照速查表：中断分配与优先级 API（ESP32-C6-DevKitC-1 · R02-006） |
| [r02-esp32-c6-api-007.md](./r02-esp32-c6-api-007.md) | API 对照 | esp32-c6 | 延时/系统时基 API | ESP32-C6 API 对照速查表：延时/系统时基 API（ESP32-C6-WROOM-1 · R02-007） |
| [r02-esp32-c6-api-008.md](./r02-esp32-c6-api-008.md) | API 对照 | esp32-c6 | ADC 触发定时器 API | ESP32-C6 API 对照速查表：ADC 触发定时器 API（ESP32-C6-DevKitM-1 · R02-008） |
| [r02-esp32-c6-api-009.md](./r02-esp32-c6-api-009.md) | API 对照 | esp32-c6 | DMA 与定时器联动 API | ESP32-C6 API 对照速查表：DMA 与定时器联动 API（ESP32-C6-MINI-1 · R02-009） |
| [r02-esp32-c6-porting-001.md](./r02-esp32-c6-porting-001.md) | 移植/验证 | esp32-c6 | 引脚复用与启动约束迁移 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——引脚复用与启动约束迁移（ESP32-S3 → ESP32-C6 · R02-001） |
| [r02-esp32-c6-porting-002.md](./r02-esp32-c6-porting-002.md) | 移植/验证 | esp32-c6 | RTOS/SDK 适配迁移 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——RTOS/SDK 适配迁移（ESP32-S3 → ESP32-C6 · R02-002） |
| [r02-esp32-c6-porting-003.md](./r02-esp32-c6-porting-003.md) | 移植/验证 | esp32-c6 | 调试引脚与烧录接口迁移 | ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——调试引脚与烧录接口迁移（RP2040 → ESP32-C6 · R02-003） |
| [r02-esp32-c6-porting-004.md](./r02-esp32-c6-porting-004.md) | 移植/验证 | esp32-c6 | RTC/低功耗定时迁移 | ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——RTC/低功耗定时迁移（ESP32-C3 → ESP32-C6 · R02-004） |
| [r02-esp32-c6-porting-005.md](./r02-esp32-c6-porting-005.md) | 移植/验证 | esp32-c6 | ADC/比较器迁移 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——ADC/比较器迁移（ESP32-S3 → ESP32-C6 · R02-005） |
| [r02-esp32-c6-porting-006.md](./r02-esp32-c6-porting-006.md) | 移植/验证 | esp32-c6 | DMA/缓存一致性迁移 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——DMA/缓存一致性迁移（ESP32-S3 → ESP32-C6 · R02-006） |
| [r02-esp32-classic-pinout-001.md](./r02-esp32-classic-pinout-001.md) | 引脚映射 | esp32-classic | GPIO 输入输出与上下拉 | ESP32 classic 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-WROOM-32E · R02-001） |
| [r02-esp32-classic-pinout-002.md](./r02-esp32-classic-pinout-002.md) | 引脚映射 | esp32-classic | 中断引脚与边沿触发映射 | ESP32 classic 引脚映射速查表：中断引脚与边沿触发映射（ESP32-WROVER-E · R02-002） |
| [r02-esp32-classic-pinout-003.md](./r02-esp32-classic-pinout-003.md) | 引脚映射 | esp32-classic | 定时器通道与 PWM 输出引脚 | ESP32 classic 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-DevKitC V4 · R02-003） |
| [r02-esp32-classic-pinout-004.md](./r02-esp32-classic-pinout-004.md) | 引脚映射 | esp32-classic | IO_MUX 复用与调试引脚 | ESP32 classic 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-PICO-D4 · R02-004） |
| [r02-esp32-classic-pinout-005.md](./r02-esp32-classic-pinout-005.md) | 引脚映射 | esp32-classic | 低功耗唤醒引脚 | ESP32 classic 引脚映射速查表：低功耗唤醒引脚（ESP32-WROOM-32UE · R02-005） |
| [r02-esp32-classic-pinout-006.md](./r02-esp32-classic-pinout-006.md) | 引脚映射 | esp32-classic | 启动/Strapping 与复位引脚 | ESP32 classic 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-WROOM-32E · R02-006） |
| [r02-esp32-classic-pinout-007.md](./r02-esp32-classic-pinout-007.md) | 引脚映射 | esp32-classic | ADC/模拟输入与参考电压 | ESP32 classic 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-WROVER-E · R02-007） |
| [r02-esp32-classic-pinout-008.md](./r02-esp32-classic-pinout-008.md) | 引脚映射 | esp32-classic | I2C/SPI/UART 复用引脚 | ESP32 classic 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-DevKitC V4 · R02-008） |
| [r02-esp32-classic-pinout-009.md](./r02-esp32-classic-pinout-009.md) | 引脚映射 | esp32-classic | 板载 LED 与按键引脚 | ESP32 classic 引脚映射速查表：板载 LED 与按键引脚（ESP32-PICO-D4 · R02-009） |
| [r02-esp32-classic-pinout-010.md](./r02-esp32-classic-pinout-010.md) | 引脚映射 | esp32-classic | 电源、地与去耦引脚 | ESP32 classic 引脚映射速查表：电源、地与去耦引脚（ESP32-WROOM-32UE · R02-010） |
| [r02-esp32-classic-pinout-011.md](./r02-esp32-classic-pinout-011.md) | 引脚映射 | esp32-classic | 晶振与时钟引脚 | ESP32 classic 引脚映射速查表：晶振与时钟引脚（ESP32-WROOM-32E · R02-011） |
| [r02-esp32-classic-pinout-012.md](./r02-esp32-classic-pinout-012.md) | 引脚映射 | esp32-classic | USB/SWD/JTAG/ISP 调试接口 | ESP32 classic 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-WROVER-E · R02-012） |
| [r02-esp32-classic-periph-001.md](./r02-esp32-classic-periph-001.md) | 外设/寄存器 | esp32-classic | LEDC 通道与占空比寄存器 | ESP32 classic 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-WROOM-32E · R02-001） |
| [r02-esp32-classic-periph-002.md](./r02-esp32-classic-periph-002.md) | 外设/寄存器 | esp32-classic | LEDC 淡入淡出与故障保护边界 | ESP32 classic 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-WROVER-E · R02-002） |
| [r02-esp32-classic-periph-003.md](./r02-esp32-classic-periph-003.md) | 外设/寄存器 | esp32-classic | 低功耗模式与唤醒寄存器 | ESP32 classic 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-DevKitC V4 · R02-003） |
| [r02-esp32-classic-periph-004.md](./r02-esp32-classic-periph-004.md) | 外设/寄存器 | esp32-classic | TWDT/RTC WDT 看门狗寄存器 | ESP32 classic 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-PICO-D4 · R02-004） |
| [r02-esp32-classic-periph-005.md](./r02-esp32-classic-periph-005.md) | 外设/寄存器 | esp32-classic | 外设时钟使能与复位 | ESP32 classic 外设/寄存器速查表：外设时钟使能与复位（ESP32-WROOM-32UE · R02-005） |
| [r02-esp32-classic-periph-006.md](./r02-esp32-classic-periph-006.md) | 外设/寄存器 | esp32-classic | IO_MUX 与 GPIO 矩阵复用 | ESP32 classic 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-WROOM-32E · R02-006） |
| [r02-esp32-classic-periph-007.md](./r02-esp32-classic-periph-007.md) | 外设/寄存器 | esp32-classic | PCNT 脉冲计数与输入捕获 | ESP32 classic 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-WROVER-E · R02-007） |
| [r02-esp32-classic-periph-008.md](./r02-esp32-classic-periph-008.md) | 外设/寄存器 | esp32-classic | ADC/比较器触发与采样寄存器 | ESP32 classic 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-DevKitC V4 · R02-008） |
| [r02-esp32-classic-periph-009.md](./r02-esp32-classic-periph-009.md) | 外设/寄存器 | esp32-classic | RTC/LP 定时器寄存器 | ESP32 classic 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-PICO-D4 · R02-009） |
| [r02-esp32-classic-periph-010.md](./r02-esp32-classic-periph-010.md) | 外设/寄存器 | esp32-classic | GDMA 与 TIMG/LEDC 联动 | ESP32 classic 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-WROOM-32UE · R02-010） |
| [r02-esp32-classic-periph-011.md](./r02-esp32-classic-periph-011.md) | 外设/寄存器 | esp32-classic | 中断优先级与向量表配置 | ESP32 classic 外设/寄存器速查表：中断优先级与向量表配置（ESP32-WROOM-32E · R02-011） |
| [r02-esp32-classic-periph-012.md](./r02-esp32-classic-periph-012.md) | 外设/寄存器 | esp32-classic | 复位源/启动配置/BOOT 寄存器 | ESP32 classic 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-WROVER-E · R02-012） |
| [r02-esp32-classic-wiring-001.md](./r02-esp32-classic-wiring-001.md) | 模块接线 | esp32-classic | 光敏/LDR 与 ADC 分压 | ESP32 classic 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-WROOM-32E · R02-001） |
| [r02-esp32-classic-wiring-002.md](./r02-esp32-classic-wiring-002.md) | 模块接线 | esp32-classic | 1-Wire DS18B20 温度传感器 | ESP32 classic 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-WROVER-E · R02-002） |
| [r02-esp32-classic-wiring-003.md](./r02-esp32-classic-wiring-003.md) | 模块接线 | esp32-classic | 电机驱动 A4988/TB6612 | ESP32 classic 模块接线速查表：电机驱动 A4988/TB6612（ESP32-DevKitC V4 · R02-003） |
| [r02-esp32-classic-wiring-004.md](./r02-esp32-classic-wiring-004.md) | 模块接线 | esp32-classic | 旋转编码器 + 定时器正交解码 | ESP32 classic 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-PICO-D4 · R02-004） |
| [r02-esp32-classic-wiring-005.md](./r02-esp32-classic-wiring-005.md) | 模块接线 | esp32-classic | 中断按键与低功耗唤醒 | ESP32 classic 模块接线速查表：中断按键与低功耗唤醒（ESP32-WROOM-32UE · R02-005） |
| [r02-esp32-classic-wiring-006.md](./r02-esp32-classic-wiring-006.md) | 模块接线 | esp32-classic | 多模块共地与电源分配 | ESP32 classic 模块接线速查表：多模块共地与电源分配（ESP32-WROOM-32E · R02-006） |
| [r02-esp32-classic-wiring-007.md](./r02-esp32-classic-wiring-007.md) | 模块接线 | esp32-classic | 电平转换 3.3V/5V 模块 | ESP32 classic 模块接线速查表：电平转换 3.3V/5V 模块（ESP32-WROVER-E · R02-007） |
| [r02-esp32-classic-toolchain-001.md](./r02-esp32-classic-toolchain-001.md) | 工具链命令 | esp32-classic | CMake/Kconfig 配置 | ESP32 classic 工具链命令速查表：CMake/Kconfig 配置（ESP32-WROOM-32E · R02-001） |
| [r02-esp32-classic-toolchain-002.md](./r02-esp32-classic-toolchain-002.md) | 工具链命令 | esp32-classic | OpenOCD/GDB 脚本 | ESP32 classic 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-WROVER-E · R02-002） |
| [r02-esp32-classic-toolchain-003.md](./r02-esp32-classic-toolchain-003.md) | 工具链命令 | esp32-classic | USB/串口设备权限排查 | ESP32 classic 工具链命令速查表：USB/串口设备权限排查（ESP32-DevKitC V4 · R02-003） |
| [r02-esp32-classic-toolchain-004.md](./r02-esp32-classic-toolchain-004.md) | 工具链命令 | esp32-classic | 批量编译与复现构建 | ESP32 classic 工具链命令速查表：批量编译与复现构建（ESP32-PICO-D4 · R02-004） |
| [r02-esp32-classic-toolchain-005.md](./r02-esp32-classic-toolchain-005.md) | 工具链命令 | esp32-classic | 迁移后的工具链切换 | ESP32 classic 工具链命令速查表：迁移后的工具链切换（ESP32-WROOM-32UE · R02-005） |
| [r02-esp32-classic-toolchain-006.md](./r02-esp32-classic-toolchain-006.md) | 工具链命令 | esp32-classic | SDK 安装与版本检查 | ESP32 classic 工具链命令速查表：SDK 安装与版本检查（ESP32-WROOM-32E · R02-006） |
| [r02-esp32-classic-toolchain-007.md](./r02-esp32-classic-toolchain-007.md) | 工具链命令 | esp32-classic | 目标芯片/板级选择 | ESP32 classic 工具链命令速查表：目标芯片/板级选择（ESP32-WROVER-E · R02-007） |
| [r02-esp32-classic-toolchain-008.md](./r02-esp32-classic-toolchain-008.md) | 工具链命令 | esp32-classic | 构建与编译命令 | ESP32 classic 工具链命令速查表：构建与编译命令（ESP32-DevKitC V4 · R02-008） |
| [r02-esp32-classic-toolchain-009.md](./r02-esp32-classic-toolchain-009.md) | 工具链命令 | esp32-classic | 烧录与下载命令 | ESP32 classic 工具链命令速查表：烧录与下载命令（ESP32-PICO-D4 · R02-009） |
| [r02-esp32-classic-error-001.md](./r02-esp32-classic-error-001.md) | 错误码 | esp32-classic | Panic/崩溃与栈溢出 | ESP32 classic 错误码速查表：Panic/崩溃与栈溢出（ESP32-WROOM-32E · R02-001） |
| [r02-esp32-classic-error-002.md](./r02-esp32-classic-error-002.md) | 错误码 | esp32-classic | GPIO 输出无效/引脚占用 | ESP32 classic 错误码速查表：GPIO 输出无效/引脚占用（ESP32-WROVER-E · R02-002） |
| [r02-esp32-classic-error-003.md](./r02-esp32-classic-error-003.md) | 错误码 | esp32-classic | 中断不进与中断风暴 | ESP32 classic 错误码速查表：中断不进与中断风暴（ESP32-DevKitC V4 · R02-003） |
| [r02-esp32-classic-error-004.md](./r02-esp32-classic-error-004.md) | 错误码 | esp32-classic | 定时器/PWM 无输出 | ESP32 classic 错误码速查表：定时器/PWM 无输出（ESP32-PICO-D4 · R02-004） |
| [r02-esp32-classic-error-005.md](./r02-esp32-classic-error-005.md) | 错误码 | esp32-classic | 时钟/波特率偏差 | ESP32 classic 错误码速查表：时钟/波特率偏差（ESP32-WROOM-32UE · R02-005） |
| [r02-esp32-classic-error-006.md](./r02-esp32-classic-error-006.md) | 错误码 | esp32-classic | 低功耗无法唤醒/电流偏高 | ESP32 classic 错误码速查表：低功耗无法唤醒/电流偏高（ESP32-WROOM-32E · R02-006） |
| [r02-esp32-classic-error-007.md](./r02-esp32-classic-error-007.md) | 错误码 | esp32-classic | 看门狗复位循环 | ESP32 classic 错误码速查表：看门狗复位循环（ESP32-WROVER-E · R02-007） |
| [r02-esp32-classic-api-001.md](./r02-esp32-classic-api-001.md) | API 对照 | esp32-classic | 低功耗进入与唤醒 API | ESP32 classic API 对照速查表：低功耗进入与唤醒 API（ESP32-WROOM-32E · R02-001） |
| [r02-esp32-classic-api-002.md](./r02-esp32-classic-api-002.md) | API 对照 | esp32-classic | 看门狗 API | ESP32 classic API 对照速查表：看门狗 API（ESP32-WROVER-E · R02-002） |
| [r02-esp32-classic-api-003.md](./r02-esp32-classic-api-003.md) | API 对照 | esp32-classic | RTC/低功耗定时 API | ESP32 classic API 对照速查表：RTC/低功耗定时 API（ESP32-DevKitC V4 · R02-003） |
| [r02-esp32-classic-api-004.md](./r02-esp32-classic-api-004.md) | API 对照 | esp32-classic | 外设时钟配置 API | ESP32 classic API 对照速查表：外设时钟配置 API（ESP32-PICO-D4 · R02-004） |
| [r02-esp32-classic-api-005.md](./r02-esp32-classic-api-005.md) | API 对照 | esp32-classic | GPIO 复用/引脚配置 API | ESP32 classic API 对照速查表：GPIO 复用/引脚配置 API（ESP32-WROOM-32UE · R02-005） |
| [r02-esp32-classic-api-006.md](./r02-esp32-classic-api-006.md) | API 对照 | esp32-classic | 中断分配与优先级 API | ESP32 classic API 对照速查表：中断分配与优先级 API（ESP32-WROOM-32E · R02-006） |
| [r02-esp32-classic-api-007.md](./r02-esp32-classic-api-007.md) | API 对照 | esp32-classic | 延时/系统时基 API | ESP32 classic API 对照速查表：延时/系统时基 API（ESP32-WROVER-E · R02-007） |
| [r02-esp32-classic-porting-001.md](./r02-esp32-classic-porting-001.md) | 移植/验证 | esp32-classic | 引脚复用与启动约束迁移 | ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——引脚复用与启动约束迁移（ESP32-S2 → ESP32 classic · R02-001） |
| [r02-esp32-classic-porting-002.md](./r02-esp32-classic-porting-002.md) | 移植/验证 | esp32-classic | RTOS/SDK 适配迁移 | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——RTOS/SDK 适配迁移（RP2040 → ESP32 classic · R02-002） |
| [r02-esp32-classic-porting-003.md](./r02-esp32-classic-porting-003.md) | 移植/验证 | esp32-classic | 调试引脚与烧录接口迁移 | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——调试引脚与烧录接口迁移（RP2040 → ESP32 classic · R02-003） |
| [r02-esp32-classic-porting-004.md](./r02-esp32-classic-porting-004.md) | 移植/验证 | esp32-classic | RTC/低功耗定时迁移 | ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——RTC/低功耗定时迁移（ESP32-S2 → ESP32 classic · R02-004） |
| [r02-esp32-classic-porting-005.md](./r02-esp32-classic-porting-005.md) | 移植/验证 | esp32-classic | ADC/比较器迁移 | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——ADC/比较器迁移（STM32F4 → ESP32 classic · R02-005） |
| [r02-esp32-classic-porting-006.md](./r02-esp32-classic-porting-006.md) | 移植/验证 | esp32-classic | DMA/缓存一致性迁移 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——DMA/缓存一致性迁移（ESP32-S3 → ESP32 classic · R02-006） |
| [r02-esp32-cross-pinout-001.md](./r02-esp32-cross-pinout-001.md) | 引脚映射 | esp32-cross | GPIO 输入输出与上下拉 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：GPIO 输入输出与上下拉（ESP32 classic ↔ ESP32-S2 · R02-001） |
| [r02-esp32-cross-pinout-002.md](./r02-esp32-cross-pinout-002.md) | 引脚映射 | esp32-cross | 中断引脚与边沿触发映射 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：中断引脚与边沿触发映射（ESP32 classic ↔ ESP32-S3 · R02-002） |
| [r02-esp32-cross-pinout-003.md](./r02-esp32-cross-pinout-003.md) | 引脚映射 | esp32-cross | 定时器通道与 PWM 输出引脚 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32 classic ↔ ESP32-C3 · R02-003） |
| [r02-esp32-cross-pinout-004.md](./r02-esp32-cross-pinout-004.md) | 引脚映射 | esp32-cross | IO_MUX 复用与调试引脚 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32 classic ↔ ESP32-C6 · R02-004） |
| [r02-esp32-cross-pinout-005.md](./r02-esp32-cross-pinout-005.md) | 引脚映射 | esp32-cross | 低功耗唤醒引脚 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：低功耗唤醒引脚（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R02-005） |
| [r02-esp32-cross-pinout-006.md](./r02-esp32-cross-pinout-006.md) | 引脚映射 | esp32-cross | 启动/Strapping 与复位引脚 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S2 ↔ ESP32-S3 · R02-006） |
| [r02-esp32-cross-periph-001.md](./r02-esp32-cross-periph-001.md) | 外设/寄存器 | esp32-cross | LEDC 通道与占空比寄存器 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32 classic ↔ ESP32-C3 · R02-001） |
| [r02-esp32-cross-periph-002.md](./r02-esp32-cross-periph-002.md) | 外设/寄存器 | esp32-cross | LEDC 淡入淡出与故障保护边界 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32 classic ↔ ESP32-C6 · R02-002） |
| [r02-esp32-cross-periph-003.md](./r02-esp32-cross-periph-003.md) | 外设/寄存器 | esp32-cross | 低功耗模式与唤醒寄存器 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R02-003） |
| [r02-esp32-cross-periph-004.md](./r02-esp32-cross-periph-004.md) | 外设/寄存器 | esp32-cross | TWDT/RTC WDT 看门狗寄存器 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-S2 ↔ ESP32-S3 · R02-004） |
| [r02-esp32-cross-periph-005.md](./r02-esp32-cross-periph-005.md) | 外设/寄存器 | esp32-cross | 外设时钟使能与复位 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：外设时钟使能与复位（ESP32-S2 ↔ ESP32-C3 · R02-005） |
| [r02-esp32-cross-periph-006.md](./r02-esp32-cross-periph-006.md) | 外设/寄存器 | esp32-cross | IO_MUX 与 GPIO 矩阵复用 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S2 ↔ ESP32-C6 · R02-006） |
| [r02-esp32-cross-wiring-001.md](./r02-esp32-cross-wiring-001.md) | 模块接线 | esp32-cross | 光敏/LDR 与 ADC 分压 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R02-001） |
| [r02-esp32-cross-wiring-002.md](./r02-esp32-cross-wiring-002.md) | 模块接线 | esp32-cross | 1-Wire DS18B20 温度传感器 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-S2 ↔ ESP32-S3 · R02-002） |
| [r02-esp32-cross-wiring-003.md](./r02-esp32-cross-wiring-003.md) | 模块接线 | esp32-cross | 电机驱动 A4988/TB6612 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-S2 ↔ ESP32-C3 · R02-003） |
| [r02-esp32-cross-toolchain-001.md](./r02-esp32-cross-toolchain-001.md) | 工具链命令 | esp32-cross | CMake/Kconfig 配置 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 工具链命令速查表：CMake/Kconfig 配置（ESP32-S2 ↔ ESP32-C3 · R02-001） |
| [r02-esp32-cross-toolchain-002.md](./r02-esp32-cross-toolchain-002.md) | 工具链命令 | esp32-cross | OpenOCD/GDB 脚本 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-S2 ↔ ESP32-C6 · R02-002） |
| [r02-esp32-cross-toolchain-003.md](./r02-esp32-cross-toolchain-003.md) | 工具链命令 | esp32-cross | USB/串口设备权限排查 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 工具链命令速查表：USB/串口设备权限排查（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R02-003） |
| [r02-esp32-cross-toolchain-004.md](./r02-esp32-cross-toolchain-004.md) | 工具链命令 | esp32-cross | 批量编译与复现构建 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：批量编译与复现构建（ESP32-S3 ↔ ESP32-C3 · R02-004） |
| [r02-esp32-cross-error-001.md](./r02-esp32-cross-error-001.md) | 错误码 | esp32-cross | Panic/崩溃与栈溢出 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：Panic/崩溃与栈溢出（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R02-001） |
| [r02-esp32-cross-error-002.md](./r02-esp32-cross-error-002.md) | 错误码 | esp32-cross | GPIO 输出无效/引脚占用 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 错误码速查表：GPIO 输出无效/引脚占用（ESP32-S3 ↔ ESP32-C3 · R02-002） |
| [r02-esp32-cross-error-003.md](./r02-esp32-cross-error-003.md) | 错误码 | esp32-cross | 中断不进与中断风暴 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：中断不进与中断风暴（ESP32-S3 ↔ ESP32-C6 · R02-003） |
| [r02-esp32-cross-error-004.md](./r02-esp32-cross-error-004.md) | 错误码 | esp32-cross | 定时器/PWM 无输出 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：定时器/PWM 无输出（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R02-004） |
| [r02-esp32-cross-api-001.md](./r02-esp32-cross-api-001.md) | API 对照 | esp32-cross | 低功耗进入与唤醒 API | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：低功耗进入与唤醒 API（ESP32-S3 ↔ ESP32-C6 · R02-001） |
| [r02-esp32-cross-api-002.md](./r02-esp32-cross-api-002.md) | API 对照 | esp32-cross | 看门狗 API | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：看门狗 API（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R02-002） |
| [r02-esp32-cross-api-003.md](./r02-esp32-cross-api-003.md) | API 对照 | esp32-cross | RTC/低功耗定时 API | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：RTC/低功耗定时 API（ESP32-C3 ↔ ESP32-C6 · R02-003） |
| [r02-esp32-cross-api-004.md](./r02-esp32-cross-api-004.md) | API 对照 | esp32-cross | 外设时钟配置 API | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：外设时钟配置 API（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R02-004） |
| [r02-esp32-cross-porting-001.md](./r02-esp32-cross-porting-001.md) | 移植/验证 | esp32-cross | 引脚复用与启动约束迁移 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——引脚复用与启动约束迁移（ESP32-C3 ↔ ESP32-C6 · R02-001） |
| [r02-esp32-cross-porting-002.md](./r02-esp32-cross-porting-002.md) | 移植/验证 | esp32-cross | RTOS/SDK 适配迁移 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——RTOS/SDK 适配迁移（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R02-002） |
| [r02-esp32-cross-porting-003.md](./r02-esp32-cross-porting-003.md) | 移植/验证 | esp32-cross | 调试引脚与烧录接口迁移 | ESP32 家族跨型号｜ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C2/C5/C61/H2/P4——调试引脚与烧录接口迁移（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 · R02-003） |
| [r02-esp32-others-pinout-001.md](./r02-esp32-others-pinout-001.md) | 引脚映射 | esp32-others | GPIO 输入输出与上下拉 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-C2-DevKitM-1 · R02-001） |
| [r02-esp32-others-pinout-002.md](./r02-esp32-others-pinout-002.md) | 引脚映射 | esp32-others | 中断引脚与边沿触发映射 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：中断引脚与边沿触发映射（ESP32-C5-DevKitC-1 · R02-002） |
| [r02-esp32-others-pinout-003.md](./r02-esp32-others-pinout-003.md) | 引脚映射 | esp32-others | 定时器通道与 PWM 输出引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-C61-DevKitC-1 · R02-003） |
| [r02-esp32-others-pinout-004.md](./r02-esp32-others-pinout-004.md) | 引脚映射 | esp32-others | IO_MUX 复用与调试引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-H2-DevKitM-1 · R02-004） |
| [r02-esp32-others-pinout-005.md](./r02-esp32-others-pinout-005.md) | 引脚映射 | esp32-others | 低功耗唤醒引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：低功耗唤醒引脚（ESP32-P4-Function-EV-Board · R02-005） |
| [r02-esp32-others-pinout-006.md](./r02-esp32-others-pinout-006.md) | 引脚映射 | esp32-others | 启动/Strapping 与复位引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-C2-DevKitM-1 · R02-006） |
| [r02-esp32-others-pinout-007.md](./r02-esp32-others-pinout-007.md) | 引脚映射 | esp32-others | ADC/模拟输入与参考电压 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-C5-DevKitC-1 · R02-007） |
| [r02-esp32-others-pinout-008.md](./r02-esp32-others-pinout-008.md) | 引脚映射 | esp32-others | I2C/SPI/UART 复用引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-C61-DevKitC-1 · R02-008） |
| [r02-esp32-others-pinout-009.md](./r02-esp32-others-pinout-009.md) | 引脚映射 | esp32-others | 板载 LED 与按键引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：板载 LED 与按键引脚（ESP32-H2-DevKitM-1 · R02-009） |
| [r02-esp32-others-pinout-010.md](./r02-esp32-others-pinout-010.md) | 引脚映射 | esp32-others | 电源、地与去耦引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电源、地与去耦引脚（ESP32-P4-Function-EV-Board · R02-010） |
| [r02-esp32-others-pinout-011.md](./r02-esp32-others-pinout-011.md) | 引脚映射 | esp32-others | 晶振与时钟引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：晶振与时钟引脚（ESP32-C2-DevKitM-1 · R02-011） |
| [r02-esp32-others-pinout-012.md](./r02-esp32-others-pinout-012.md) | 引脚映射 | esp32-others | USB/SWD/JTAG/ISP 调试接口 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C5-DevKitC-1 · R02-012） |
| [r02-esp32-others-pinout-013.md](./r02-esp32-others-pinout-013.md) | 引脚映射 | esp32-others | Flash/PSRAM 占用引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C61-DevKitC-1 · R02-013） |
| [r02-esp32-others-pinout-014.md](./r02-esp32-others-pinout-014.md) | 引脚映射 | esp32-others | 外部中断引脚优先级与分组 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外部中断引脚优先级与分组（ESP32-H2-DevKitM-1 · R02-014） |
| [r02-esp32-others-pinout-015.md](./r02-esp32-others-pinout-015.md) | 引脚映射 | esp32-others | 定时器输入捕获/编码器引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：定时器输入捕获/编码器引脚（ESP32-P4-Function-EV-Board · R02-015） |
| [r02-esp32-others-pinout-016.md](./r02-esp32-others-pinout-016.md) | 引脚映射 | esp32-others | 看门狗与低功耗定时引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：看门狗与低功耗定时引脚（ESP32-C2-DevKitM-1 · R02-016） |
| [r02-esp32-others-pinout-017.md](./r02-esp32-others-pinout-017.md) | 引脚映射 | esp32-others | 电机驱动/舵机 PWM 引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电机驱动/舵机 PWM 引脚（ESP32-C5-DevKitC-1 · R02-017） |
| [r02-esp32-others-pinout-018.md](./r02-esp32-others-pinout-018.md) | 引脚映射 | esp32-others | LCD/射频/高速接口占用 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：LCD/射频/高速接口占用（ESP32-C61-DevKitC-1 · R02-018） |
| [r02-esp32-others-periph-001.md](./r02-esp32-others-periph-001.md) | 外设/寄存器 | esp32-others | LEDC 通道与占空比寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-C2-DevKitM-1 · R02-001） |
| [r02-esp32-others-periph-002.md](./r02-esp32-others-periph-002.md) | 外设/寄存器 | esp32-others | LEDC 淡入淡出与故障保护边界 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-C5-DevKitC-1 · R02-002） |
| [r02-esp32-others-periph-003.md](./r02-esp32-others-periph-003.md) | 外设/寄存器 | esp32-others | 低功耗模式与唤醒寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-C61-DevKitC-1 · R02-003） |
| [r02-esp32-others-periph-004.md](./r02-esp32-others-periph-004.md) | 外设/寄存器 | esp32-others | TWDT/RTC WDT 看门狗寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-H2-DevKitM-1 · R02-004） |
| [r02-esp32-others-periph-005.md](./r02-esp32-others-periph-005.md) | 外设/寄存器 | esp32-others | 外设时钟使能与复位 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外设时钟使能与复位（ESP32-P4-Function-EV-Board · R02-005） |
| [r02-esp32-others-periph-006.md](./r02-esp32-others-periph-006.md) | 外设/寄存器 | esp32-others | IO_MUX 与 GPIO 矩阵复用 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-C2-DevKitM-1 · R02-006） |
| [r02-esp32-others-periph-007.md](./r02-esp32-others-periph-007.md) | 外设/寄存器 | esp32-others | PCNT 脉冲计数与输入捕获 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-C5-DevKitC-1 · R02-007） |
| [r02-esp32-others-periph-008.md](./r02-esp32-others-periph-008.md) | 外设/寄存器 | esp32-others | ADC/比较器触发与采样寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-C61-DevKitC-1 · R02-008） |
| [r02-esp32-others-periph-009.md](./r02-esp32-others-periph-009.md) | 外设/寄存器 | esp32-others | RTC/LP 定时器寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-H2-DevKitM-1 · R02-009） |
| [r02-esp32-others-periph-010.md](./r02-esp32-others-periph-010.md) | 外设/寄存器 | esp32-others | GDMA 与 TIMG/LEDC 联动 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-P4-Function-EV-Board · R02-010） |
| [r02-esp32-others-periph-011.md](./r02-esp32-others-periph-011.md) | 外设/寄存器 | esp32-others | 中断优先级与向量表配置 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：中断优先级与向量表配置（ESP32-C2-DevKitM-1 · R02-011） |
| [r02-esp32-others-periph-012.md](./r02-esp32-others-periph-012.md) | 外设/寄存器 | esp32-others | 复位源/启动配置/BOOT 寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-C5-DevKitC-1 · R02-012） |
| [r02-esp32-others-periph-013.md](./r02-esp32-others-periph-013.md) | 外设/寄存器 | esp32-others | 调试寄存器与断点观测 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：调试寄存器与断点观测（ESP32-C61-DevKitC-1 · R02-013） |
| [r02-esp32-others-periph-014.md](./r02-esp32-others-periph-014.md) | 外设/寄存器 | esp32-others | GPIO 原子置位/翻转寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（ESP32-H2-DevKitM-1 · R02-014） |
| [r02-esp32-others-periph-015.md](./r02-esp32-others-periph-015.md) | 外设/寄存器 | esp32-others | 寄存器读写宽度与保留位 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：寄存器读写宽度与保留位（ESP32-P4-Function-EV-Board · R02-015） |
| [r02-esp32-others-periph-016.md](./r02-esp32-others-periph-016.md) | 外设/寄存器 | esp32-others | GPIO 模式与数据寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GPIO 模式与数据寄存器（ESP32-C2-DevKitM-1 · R02-016） |
| [r02-esp32-others-periph-017.md](./r02-esp32-others-periph-017.md) | 外设/寄存器 | esp32-others | 上下拉/开漏/驱动强度配置 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：上下拉/开漏/驱动强度配置（ESP32-C5-DevKitC-1 · R02-017） |
| [r02-esp32-others-periph-018.md](./r02-esp32-others-periph-018.md) | 外设/寄存器 | esp32-others | GPIO 中断使能与标志清除 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GPIO 中断使能与标志清除（ESP32-C61-DevKitC-1 · R02-018） |
| [r02-esp32-others-wiring-001.md](./r02-esp32-others-wiring-001.md) | 模块接线 | esp32-others | 光敏/LDR 与 ADC 分压 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-C2-DevKitM-1 · R02-001） |
| [r02-esp32-others-wiring-002.md](./r02-esp32-others-wiring-002.md) | 模块接线 | esp32-others | 1-Wire DS18B20 温度传感器 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-C5-DevKitC-1 · R02-002） |
| [r02-esp32-others-wiring-003.md](./r02-esp32-others-wiring-003.md) | 模块接线 | esp32-others | 电机驱动 A4988/TB6612 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：电机驱动 A4988/TB6612（ESP32-C61-DevKitC-1 · R02-003） |
| [r02-esp32-others-wiring-004.md](./r02-esp32-others-wiring-004.md) | 模块接线 | esp32-others | 旋转编码器 + 定时器正交解码 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-H2-DevKitM-1 · R02-004） |
| [r02-esp32-others-wiring-005.md](./r02-esp32-others-wiring-005.md) | 模块接线 | esp32-others | 中断按键与低功耗唤醒 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：中断按键与低功耗唤醒（ESP32-P4-Function-EV-Board · R02-005） |
| [r02-esp32-others-wiring-006.md](./r02-esp32-others-wiring-006.md) | 模块接线 | esp32-others | 多模块共地与电源分配 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：多模块共地与电源分配（ESP32-C2-DevKitM-1 · R02-006） |
| [r02-esp32-others-wiring-007.md](./r02-esp32-others-wiring-007.md) | 模块接线 | esp32-others | 电平转换 3.3V/5V 模块 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：电平转换 3.3V/5V 模块（ESP32-C5-DevKitC-1 · R02-007） |
| [r02-esp32-others-wiring-008.md](./r02-esp32-others-wiring-008.md) | 模块接线 | esp32-others | 看门狗复位与外部复位电路 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：看门狗复位与外部复位电路（ESP32-C61-DevKitC-1 · R02-008） |
| [r02-esp32-others-wiring-009.md](./r02-esp32-others-wiring-009.md) | 模块接线 | esp32-others | 模拟传感器 I2C/SPI 读取 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：模拟传感器 I2C/SPI 读取（ESP32-H2-DevKitM-1 · R02-009） |
| [r02-esp32-others-wiring-010.md](./r02-esp32-others-wiring-010.md) | 模块接线 | esp32-others | RTC/时钟模块与唤醒接线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：RTC/时钟模块与唤醒接线（ESP32-P4-Function-EV-Board · R02-010） |
| [r02-esp32-others-wiring-011.md](./r02-esp32-others-wiring-011.md) | 模块接线 | esp32-others | 按键上拉与硬件去抖 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：按键上拉与硬件去抖（ESP32-C2-DevKitM-1 · R02-011） |
| [r02-esp32-others-toolchain-001.md](./r02-esp32-others-toolchain-001.md) | 工具链命令 | esp32-others | CMake/Kconfig 配置 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：CMake/Kconfig 配置（ESP32-C2-DevKitM-1 · R02-001） |
| [r02-esp32-others-toolchain-002.md](./r02-esp32-others-toolchain-002.md) | 工具链命令 | esp32-others | OpenOCD/GDB 脚本 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C5-DevKitC-1 · R02-002） |
| [r02-esp32-others-toolchain-003.md](./r02-esp32-others-toolchain-003.md) | 工具链命令 | esp32-others | USB/串口设备权限排查 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：USB/串口设备权限排查（ESP32-C61-DevKitC-1 · R02-003） |
| [r02-esp32-others-toolchain-004.md](./r02-esp32-others-toolchain-004.md) | 工具链命令 | esp32-others | 批量编译与复现构建 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：批量编译与复现构建（ESP32-H2-DevKitM-1 · R02-004） |
| [r02-esp32-others-toolchain-005.md](./r02-esp32-others-toolchain-005.md) | 工具链命令 | esp32-others | 迁移后的工具链切换 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：迁移后的工具链切换（ESP32-P4-Function-EV-Board · R02-005） |
| [r02-esp32-others-toolchain-006.md](./r02-esp32-others-toolchain-006.md) | 工具链命令 | esp32-others | SDK 安装与版本检查 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：SDK 安装与版本检查（ESP32-C2-DevKitM-1 · R02-006） |
| [r02-esp32-others-toolchain-007.md](./r02-esp32-others-toolchain-007.md) | 工具链命令 | esp32-others | 目标芯片/板级选择 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：目标芯片/板级选择（ESP32-C5-DevKitC-1 · R02-007） |
| [r02-esp32-others-toolchain-008.md](./r02-esp32-others-toolchain-008.md) | 工具链命令 | esp32-others | 构建与编译命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：构建与编译命令（ESP32-C61-DevKitC-1 · R02-008） |
| [r02-esp32-others-toolchain-009.md](./r02-esp32-others-toolchain-009.md) | 工具链命令 | esp32-others | 烧录与下载命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：烧录与下载命令（ESP32-H2-DevKitM-1 · R02-009） |
| [r02-esp32-others-toolchain-010.md](./r02-esp32-others-toolchain-010.md) | 工具链命令 | esp32-others | 调试器连接与 GDB | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：调试器连接与 GDB（ESP32-P4-Function-EV-Board · R02-010） |
| [r02-esp32-others-toolchain-011.md](./r02-esp32-others-toolchain-011.md) | 工具链命令 | esp32-others | GPIO/寄存器查看命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：GPIO/寄存器查看命令（ESP32-C2-DevKitM-1 · R02-011） |
| [r02-esp32-others-toolchain-012.md](./r02-esp32-others-toolchain-012.md) | 工具链命令 | esp32-others | 构建产物大小分析 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：构建产物大小分析（ESP32-C5-DevKitC-1 · R02-012） |
| [r02-esp32-others-toolchain-013.md](./r02-esp32-others-toolchain-013.md) | 工具链命令 | esp32-others | 配置菜单与宏开关 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：配置菜单与宏开关（ESP32-C61-DevKitC-1 · R02-013） |
| [r02-esp32-others-toolchain-014.md](./r02-esp32-others-toolchain-014.md) | 工具链命令 | esp32-others | 串口监视与日志过滤 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：串口监视与日志过滤（ESP32-H2-DevKitM-1 · R02-014） |
| [r02-esp32-others-error-001.md](./r02-esp32-others-error-001.md) | 错误码 | esp32-others | Panic/崩溃与栈溢出 | ESP32-C2/C5/C61/H2/P4 错误码速查表：Panic/崩溃与栈溢出（ESP32-C2-DevKitM-1 · R02-001） |
| [r02-esp32-others-error-002.md](./r02-esp32-others-error-002.md) | 错误码 | esp32-others | GPIO 输出无效/引脚占用 | ESP32-C2/C5/C61/H2/P4 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C5-DevKitC-1 · R02-002） |
| [r02-esp32-others-error-003.md](./r02-esp32-others-error-003.md) | 错误码 | esp32-others | 中断不进与中断风暴 | ESP32-C2/C5/C61/H2/P4 错误码速查表：中断不进与中断风暴（ESP32-C61-DevKitC-1 · R02-003） |
| [r02-esp32-others-error-004.md](./r02-esp32-others-error-004.md) | 错误码 | esp32-others | 定时器/PWM 无输出 | ESP32-C2/C5/C61/H2/P4 错误码速查表：定时器/PWM 无输出（ESP32-H2-DevKitM-1 · R02-004） |
| [r02-esp32-others-error-005.md](./r02-esp32-others-error-005.md) | 错误码 | esp32-others | 时钟/波特率偏差 | ESP32-C2/C5/C61/H2/P4 错误码速查表：时钟/波特率偏差（ESP32-P4-Function-EV-Board · R02-005） |
| [r02-esp32-others-error-006.md](./r02-esp32-others-error-006.md) | 错误码 | esp32-others | 低功耗无法唤醒/电流偏高 | ESP32-C2/C5/C61/H2/P4 错误码速查表：低功耗无法唤醒/电流偏高（ESP32-C2-DevKitM-1 · R02-006） |
| [r02-esp32-others-error-007.md](./r02-esp32-others-error-007.md) | 错误码 | esp32-others | 看门狗复位循环 | ESP32-C2/C5/C61/H2/P4 错误码速查表：看门狗复位循环（ESP32-C5-DevKitC-1 · R02-007） |
| [r02-esp32-others-error-008.md](./r02-esp32-others-error-008.md) | 错误码 | esp32-others | 烧录/下载连接失败 | ESP32-C2/C5/C61/H2/P4 错误码速查表：烧录/下载连接失败（ESP32-C61-DevKitC-1 · R02-008） |
| [r02-esp32-others-error-009.md](./r02-esp32-others-error-009.md) | 错误码 | esp32-others | Flash/FRAM/EEPROM 读写错误 | ESP32-C2/C5/C61/H2/P4 错误码速查表：Flash/FRAM/EEPROM 读写错误（ESP32-H2-DevKitM-1 · R02-009） |
| [r02-esp32-others-error-010.md](./r02-esp32-others-error-010.md) | 错误码 | esp32-others | I2C/SPI 通信 NACK/超时 | ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C/SPI 通信 NACK/超时（ESP32-P4-Function-EV-Board · R02-010） |
| [r02-esp32-others-error-011.md](./r02-esp32-others-error-011.md) | 错误码 | esp32-others | ADC/模拟采样异常 | ESP32-C2/C5/C61/H2/P4 错误码速查表：ADC/模拟采样异常（ESP32-C2-DevKitM-1 · R02-011） |
| [r02-esp32-others-api-001.md](./r02-esp32-others-api-001.md) | API 对照 | esp32-others | 低功耗进入与唤醒 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：低功耗进入与唤醒 API（ESP32-C2-DevKitM-1 · R02-001） |
| [r02-esp32-others-api-002.md](./r02-esp32-others-api-002.md) | API 对照 | esp32-others | 看门狗 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：看门狗 API（ESP32-C5-DevKitC-1 · R02-002） |
| [r02-esp32-others-api-003.md](./r02-esp32-others-api-003.md) | API 对照 | esp32-others | RTC/低功耗定时 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：RTC/低功耗定时 API（ESP32-C61-DevKitC-1 · R02-003） |
| [r02-esp32-others-api-004.md](./r02-esp32-others-api-004.md) | API 对照 | esp32-others | 外设时钟配置 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：外设时钟配置 API（ESP32-H2-DevKitM-1 · R02-004） |
| [r02-esp32-others-api-005.md](./r02-esp32-others-api-005.md) | API 对照 | esp32-others | GPIO 复用/引脚配置 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：GPIO 复用/引脚配置 API（ESP32-P4-Function-EV-Board · R02-005） |
| [r02-esp32-others-api-006.md](./r02-esp32-others-api-006.md) | API 对照 | esp32-others | 中断分配与优先级 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：中断分配与优先级 API（ESP32-C2-DevKitM-1 · R02-006） |
| [r02-esp32-others-api-007.md](./r02-esp32-others-api-007.md) | API 对照 | esp32-others | 延时/系统时基 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：延时/系统时基 API（ESP32-C5-DevKitC-1 · R02-007） |
| [r02-esp32-others-api-008.md](./r02-esp32-others-api-008.md) | API 对照 | esp32-others | ADC 触发定时器 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：ADC 触发定时器 API（ESP32-C61-DevKitC-1 · R02-008） |
| [r02-esp32-others-api-009.md](./r02-esp32-others-api-009.md) | API 对照 | esp32-others | DMA 与定时器联动 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：DMA 与定时器联动 API（ESP32-H2-DevKitM-1 · R02-009） |
| [r02-esp32-others-api-010.md](./r02-esp32-others-api-010.md) | API 对照 | esp32-others | 错误处理/返回码 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：错误处理/返回码 API（ESP32-P4-Function-EV-Board · R02-010） |
| [r02-esp32-others-api-011.md](./r02-esp32-others-api-011.md) | API 对照 | esp32-others | 不同 SDK 版本 API 差异 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：不同 SDK 版本 API 差异（ESP32-C2-DevKitM-1 · R02-011） |
| [r02-esp32-others-porting-001.md](./r02-esp32-others-porting-001.md) | 移植/验证 | esp32-others | 引脚复用与启动约束迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——引脚复用与启动约束迁移（ESP32-C3 → ESP32-C2/C5/C61/H2/P4 · R02-001） |
| [r02-esp32-others-porting-002.md](./r02-esp32-others-porting-002.md) | 移植/验证 | esp32-others | RTOS/SDK 适配迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——RTOS/SDK 适配迁移（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R02-002） |
| [r02-esp32-others-porting-003.md](./r02-esp32-others-porting-003.md) | 移植/验证 | esp32-others | 调试引脚与烧录接口迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——调试引脚与烧录接口迁移（RP2040 → ESP32-C2/C5/C61/H2/P4 · R02-003） |
| [r02-esp32-others-porting-004.md](./r02-esp32-others-porting-004.md) | 移植/验证 | esp32-others | RTC/低功耗定时迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——RTC/低功耗定时迁移（RP2040 → ESP32-C2/C5/C61/H2/P4 · R02-004） |
| [r02-esp32-others-porting-005.md](./r02-esp32-others-porting-005.md) | 移植/验证 | esp32-others | ADC/比较器迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 STM32F4 迁到 ESP32-C2/C5/C61/H2/P4——ADC/比较器迁移（STM32F4 → ESP32-C2/C5/C61/H2/P4 · R02-005） |
| [r02-esp32-others-porting-006.md](./r02-esp32-others-porting-006.md) | 移植/验证 | esp32-others | DMA/缓存一致性迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 STM32F4 迁到 ESP32-C2/C5/C61/H2/P4——DMA/缓存一致性迁移（STM32F4 → ESP32-C2/C5/C61/H2/P4 · R02-006） |
| [r02-esp32-others-porting-007.md](./r02-esp32-others-porting-007.md) | 移植/验证 | esp32-others | 错误码/日志语义迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——错误码/日志语义迁移（ESP32-C3 → ESP32-C2/C5/C61/H2/P4 · R02-007） |
| [r02-esp32-s2-pinout-001.md](./r02-esp32-s2-pinout-001.md) | 引脚映射 | esp32-s2 | GPIO 输入输出与上下拉 | ESP32-S2 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S2-WROVER · R02-001） |
| [r02-esp32-s2-pinout-002.md](./r02-esp32-s2-pinout-002.md) | 引脚映射 | esp32-s2 | 中断引脚与边沿触发映射 | ESP32-S2 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S2-Saola-1 · R02-002） |
| [r02-esp32-s2-pinout-003.md](./r02-esp32-s2-pinout-003.md) | 引脚映射 | esp32-s2 | 定时器通道与 PWM 输出引脚 | ESP32-S2 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S2-DevKitM-1 · R02-003） |
| [r02-esp32-s2-pinout-004.md](./r02-esp32-s2-pinout-004.md) | 引脚映射 | esp32-s2 | IO_MUX 复用与调试引脚 | ESP32-S2 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-S2-MINI-1 · R02-004） |
| [r02-esp32-s2-pinout-005.md](./r02-esp32-s2-pinout-005.md) | 引脚映射 | esp32-s2 | 低功耗唤醒引脚 | ESP32-S2 引脚映射速查表：低功耗唤醒引脚（ESP32-S2-Kaluga-1 · R02-005） |
| [r02-esp32-s2-pinout-006.md](./r02-esp32-s2-pinout-006.md) | 引脚映射 | esp32-s2 | 启动/Strapping 与复位引脚 | ESP32-S2 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S2-WROVER · R02-006） |
| [r02-esp32-s2-pinout-007.md](./r02-esp32-s2-pinout-007.md) | 引脚映射 | esp32-s2 | ADC/模拟输入与参考电压 | ESP32-S2 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-S2-Saola-1 · R02-007） |
| [r02-esp32-s2-pinout-008.md](./r02-esp32-s2-pinout-008.md) | 引脚映射 | esp32-s2 | I2C/SPI/UART 复用引脚 | ESP32-S2 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-S2-DevKitM-1 · R02-008） |
| [r02-esp32-s2-pinout-009.md](./r02-esp32-s2-pinout-009.md) | 引脚映射 | esp32-s2 | 板载 LED 与按键引脚 | ESP32-S2 引脚映射速查表：板载 LED 与按键引脚（ESP32-S2-MINI-1 · R02-009） |
| [r02-esp32-s2-periph-001.md](./r02-esp32-s2-periph-001.md) | 外设/寄存器 | esp32-s2 | LEDC 通道与占空比寄存器 | ESP32-S2 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-S2-WROVER · R02-001） |
| [r02-esp32-s2-periph-002.md](./r02-esp32-s2-periph-002.md) | 外设/寄存器 | esp32-s2 | LEDC 淡入淡出与故障保护边界 | ESP32-S2 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-S2-Saola-1 · R02-002） |
| [r02-esp32-s2-periph-003.md](./r02-esp32-s2-periph-003.md) | 外设/寄存器 | esp32-s2 | 低功耗模式与唤醒寄存器 | ESP32-S2 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S2-DevKitM-1 · R02-003） |
| [r02-esp32-s2-periph-004.md](./r02-esp32-s2-periph-004.md) | 外设/寄存器 | esp32-s2 | TWDT/RTC WDT 看门狗寄存器 | ESP32-S2 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-S2-MINI-1 · R02-004） |
| [r02-esp32-s2-periph-005.md](./r02-esp32-s2-periph-005.md) | 外设/寄存器 | esp32-s2 | 外设时钟使能与复位 | ESP32-S2 外设/寄存器速查表：外设时钟使能与复位（ESP32-S2-Kaluga-1 · R02-005） |
| [r02-esp32-s2-periph-006.md](./r02-esp32-s2-periph-006.md) | 外设/寄存器 | esp32-s2 | IO_MUX 与 GPIO 矩阵复用 | ESP32-S2 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S2-WROVER · R02-006） |
| [r02-esp32-s2-periph-007.md](./r02-esp32-s2-periph-007.md) | 外设/寄存器 | esp32-s2 | PCNT 脉冲计数与输入捕获 | ESP32-S2 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-S2-Saola-1 · R02-007） |
| [r02-esp32-s2-periph-008.md](./r02-esp32-s2-periph-008.md) | 外设/寄存器 | esp32-s2 | ADC/比较器触发与采样寄存器 | ESP32-S2 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-S2-DevKitM-1 · R02-008） |
| [r02-esp32-s2-periph-009.md](./r02-esp32-s2-periph-009.md) | 外设/寄存器 | esp32-s2 | RTC/LP 定时器寄存器 | ESP32-S2 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-S2-MINI-1 · R02-009） |
| [r02-esp32-s2-wiring-001.md](./r02-esp32-s2-wiring-001.md) | 模块接线 | esp32-s2 | 光敏/LDR 与 ADC 分压 | ESP32-S2 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-S2-WROVER · R02-001） |
| [r02-esp32-s2-wiring-002.md](./r02-esp32-s2-wiring-002.md) | 模块接线 | esp32-s2 | 1-Wire DS18B20 温度传感器 | ESP32-S2 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-S2-Saola-1 · R02-002） |
| [r02-esp32-s2-wiring-003.md](./r02-esp32-s2-wiring-003.md) | 模块接线 | esp32-s2 | 电机驱动 A4988/TB6612 | ESP32-S2 模块接线速查表：电机驱动 A4988/TB6612（ESP32-S2-DevKitM-1 · R02-003） |
| [r02-esp32-s2-wiring-004.md](./r02-esp32-s2-wiring-004.md) | 模块接线 | esp32-s2 | 旋转编码器 + 定时器正交解码 | ESP32-S2 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-S2-MINI-1 · R02-004） |
| [r02-esp32-s2-wiring-005.md](./r02-esp32-s2-wiring-005.md) | 模块接线 | esp32-s2 | 中断按键与低功耗唤醒 | ESP32-S2 模块接线速查表：中断按键与低功耗唤醒（ESP32-S2-Kaluga-1 · R02-005） |
| [r02-esp32-s2-wiring-006.md](./r02-esp32-s2-wiring-006.md) | 模块接线 | esp32-s2 | 多模块共地与电源分配 | ESP32-S2 模块接线速查表：多模块共地与电源分配（ESP32-S2-WROVER · R02-006） |
| [r02-esp32-s2-toolchain-001.md](./r02-esp32-s2-toolchain-001.md) | 工具链命令 | esp32-s2 | CMake/Kconfig 配置 | ESP32-S2 工具链命令速查表：CMake/Kconfig 配置（ESP32-S2-WROVER · R02-001） |
| [r02-esp32-s2-toolchain-002.md](./r02-esp32-s2-toolchain-002.md) | 工具链命令 | esp32-s2 | OpenOCD/GDB 脚本 | ESP32-S2 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-S2-Saola-1 · R02-002） |
| [r02-esp32-s2-toolchain-003.md](./r02-esp32-s2-toolchain-003.md) | 工具链命令 | esp32-s2 | USB/串口设备权限排查 | ESP32-S2 工具链命令速查表：USB/串口设备权限排查（ESP32-S2-DevKitM-1 · R02-003） |
| [r02-esp32-s2-toolchain-004.md](./r02-esp32-s2-toolchain-004.md) | 工具链命令 | esp32-s2 | 批量编译与复现构建 | ESP32-S2 工具链命令速查表：批量编译与复现构建（ESP32-S2-MINI-1 · R02-004） |
| [r02-esp32-s2-toolchain-005.md](./r02-esp32-s2-toolchain-005.md) | 工具链命令 | esp32-s2 | 迁移后的工具链切换 | ESP32-S2 工具链命令速查表：迁移后的工具链切换（ESP32-S2-Kaluga-1 · R02-005） |
| [r02-esp32-s2-toolchain-006.md](./r02-esp32-s2-toolchain-006.md) | 工具链命令 | esp32-s2 | SDK 安装与版本检查 | ESP32-S2 工具链命令速查表：SDK 安装与版本检查（ESP32-S2-WROVER · R02-006） |
| [r02-esp32-s2-error-001.md](./r02-esp32-s2-error-001.md) | 错误码 | esp32-s2 | Panic/崩溃与栈溢出 | ESP32-S2 错误码速查表：Panic/崩溃与栈溢出（ESP32-S2-WROVER · R02-001） |
| [r02-esp32-s2-error-002.md](./r02-esp32-s2-error-002.md) | 错误码 | esp32-s2 | GPIO 输出无效/引脚占用 | ESP32-S2 错误码速查表：GPIO 输出无效/引脚占用（ESP32-S2-Saola-1 · R02-002） |
| [r02-esp32-s2-error-003.md](./r02-esp32-s2-error-003.md) | 错误码 | esp32-s2 | 中断不进与中断风暴 | ESP32-S2 错误码速查表：中断不进与中断风暴（ESP32-S2-DevKitM-1 · R02-003） |
| [r02-esp32-s2-error-004.md](./r02-esp32-s2-error-004.md) | 错误码 | esp32-s2 | 定时器/PWM 无输出 | ESP32-S2 错误码速查表：定时器/PWM 无输出（ESP32-S2-MINI-1 · R02-004） |
| [r02-esp32-s2-error-005.md](./r02-esp32-s2-error-005.md) | 错误码 | esp32-s2 | 时钟/波特率偏差 | ESP32-S2 错误码速查表：时钟/波特率偏差（ESP32-S2-Kaluga-1 · R02-005） |
| [r02-esp32-s2-error-006.md](./r02-esp32-s2-error-006.md) | 错误码 | esp32-s2 | 低功耗无法唤醒/电流偏高 | ESP32-S2 错误码速查表：低功耗无法唤醒/电流偏高（ESP32-S2-WROVER · R02-006） |
| [r02-esp32-s2-api-001.md](./r02-esp32-s2-api-001.md) | API 对照 | esp32-s2 | 低功耗进入与唤醒 API | ESP32-S2 API 对照速查表：低功耗进入与唤醒 API（ESP32-S2-WROVER · R02-001） |
| [r02-esp32-s2-api-002.md](./r02-esp32-s2-api-002.md) | API 对照 | esp32-s2 | 看门狗 API | ESP32-S2 API 对照速查表：看门狗 API（ESP32-S2-Saola-1 · R02-002） |
| [r02-esp32-s2-api-003.md](./r02-esp32-s2-api-003.md) | API 对照 | esp32-s2 | RTC/低功耗定时 API | ESP32-S2 API 对照速查表：RTC/低功耗定时 API（ESP32-S2-DevKitM-1 · R02-003） |
| [r02-esp32-s2-api-004.md](./r02-esp32-s2-api-004.md) | API 对照 | esp32-s2 | 外设时钟配置 API | ESP32-S2 API 对照速查表：外设时钟配置 API（ESP32-S2-MINI-1 · R02-004） |
| [r02-esp32-s2-api-005.md](./r02-esp32-s2-api-005.md) | API 对照 | esp32-s2 | GPIO 复用/引脚配置 API | ESP32-S2 API 对照速查表：GPIO 复用/引脚配置 API（ESP32-S2-Kaluga-1 · R02-005） |
| [r02-esp32-s2-porting-001.md](./r02-esp32-s2-porting-001.md) | 移植/验证 | esp32-s2 | 引脚复用与启动约束迁移 | ESP32-S2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S2——引脚复用与启动约束迁移（ESP32-C3 → ESP32-S2 · R02-001） |
| [r02-esp32-s2-porting-002.md](./r02-esp32-s2-porting-002.md) | 移植/验证 | esp32-s2 | RTOS/SDK 适配迁移 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——RTOS/SDK 适配迁移（ESP32-S3 → ESP32-S2 · R02-002） |
| [r02-esp32-s2-porting-003.md](./r02-esp32-s2-porting-003.md) | 移植/验证 | esp32-s2 | 调试引脚与烧录接口迁移 | ESP32-S2 移植/验证速查表：从 STM32F4 迁到 ESP32-S2——调试引脚与烧录接口迁移（STM32F4 → ESP32-S2 · R02-003） |
| [r02-esp32-s2-porting-004.md](./r02-esp32-s2-porting-004.md) | 移植/验证 | esp32-s2 | RTC/低功耗定时迁移 | ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——RTC/低功耗定时迁移（ESP32 classic → ESP32-S2 · R02-004） |
| [r02-esp32-s3-pinout-001.md](./r02-esp32-s3-pinout-001.md) | 引脚映射 | esp32-s3 | GPIO 输入输出与上下拉 | ESP32-S3 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3-WROOM-1 N16R8 · R02-001） |
| [r02-esp32-s3-pinout-002.md](./r02-esp32-s3-pinout-002.md) | 引脚映射 | esp32-s3 | 中断引脚与边沿触发映射 | ESP32-S3 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3-DevKitC-1 · R02-002） |
| [r02-esp32-s3-pinout-003.md](./r02-esp32-s3-pinout-003.md) | 引脚映射 | esp32-s3 | 定时器通道与 PWM 输出引脚 | ESP32-S3 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-S3-DevKitM-1 · R02-003） |
| [r02-esp32-s3-pinout-004.md](./r02-esp32-s3-pinout-004.md) | 引脚映射 | esp32-s3 | IO_MUX 复用与调试引脚 | ESP32-S3 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-S3-Zero · R02-004） |
| [r02-esp32-s3-pinout-005.md](./r02-esp32-s3-pinout-005.md) | 引脚映射 | esp32-s3 | 低功耗唤醒引脚 | ESP32-S3 引脚映射速查表：低功耗唤醒引脚（ESP32-S3-WROOM-1U · R02-005） |
| [r02-esp32-s3-pinout-006.md](./r02-esp32-s3-pinout-006.md) | 引脚映射 | esp32-s3 | 启动/Strapping 与复位引脚 | ESP32-S3 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3-WROOM-1 N16R8 · R02-006） |
| [r02-esp32-s3-pinout-007.md](./r02-esp32-s3-pinout-007.md) | 引脚映射 | esp32-s3 | ADC/模拟输入与参考电压 | ESP32-S3 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-S3-DevKitC-1 · R02-007） |
| [r02-esp32-s3-pinout-008.md](./r02-esp32-s3-pinout-008.md) | 引脚映射 | esp32-s3 | I2C/SPI/UART 复用引脚 | ESP32-S3 引脚映射速查表：I2C/SPI/UART 复用引脚（ESP32-S3-DevKitM-1 · R02-008） |
| [r02-esp32-s3-pinout-009.md](./r02-esp32-s3-pinout-009.md) | 引脚映射 | esp32-s3 | 板载 LED 与按键引脚 | ESP32-S3 引脚映射速查表：板载 LED 与按键引脚（ESP32-S3-Zero · R02-009） |
| [r02-esp32-s3-pinout-010.md](./r02-esp32-s3-pinout-010.md) | 引脚映射 | esp32-s3 | 电源、地与去耦引脚 | ESP32-S3 引脚映射速查表：电源、地与去耦引脚（ESP32-S3-WROOM-1U · R02-010） |
| [r02-esp32-s3-pinout-011.md](./r02-esp32-s3-pinout-011.md) | 引脚映射 | esp32-s3 | 晶振与时钟引脚 | ESP32-S3 引脚映射速查表：晶振与时钟引脚（ESP32-S3-WROOM-1 N16R8 · R02-011） |
| [r02-esp32-s3-pinout-012.md](./r02-esp32-s3-pinout-012.md) | 引脚映射 | esp32-s3 | USB/SWD/JTAG/ISP 调试接口 | ESP32-S3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-S3-DevKitC-1 · R02-012） |
| [r02-esp32-s3-pinout-013.md](./r02-esp32-s3-pinout-013.md) | 引脚映射 | esp32-s3 | Flash/PSRAM 占用引脚 | ESP32-S3 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-S3-DevKitM-1 · R02-013） |
| [r02-esp32-s3-pinout-014.md](./r02-esp32-s3-pinout-014.md) | 引脚映射 | esp32-s3 | 外部中断引脚优先级与分组 | ESP32-S3 引脚映射速查表：外部中断引脚优先级与分组（ESP32-S3-Zero · R02-014） |
| [r02-esp32-s3-pinout-015.md](./r02-esp32-s3-pinout-015.md) | 引脚映射 | esp32-s3 | 定时器输入捕获/编码器引脚 | ESP32-S3 引脚映射速查表：定时器输入捕获/编码器引脚（ESP32-S3-WROOM-1U · R02-015） |
| [r02-esp32-s3-pinout-016.md](./r02-esp32-s3-pinout-016.md) | 引脚映射 | esp32-s3 | 看门狗与低功耗定时引脚 | ESP32-S3 引脚映射速查表：看门狗与低功耗定时引脚（ESP32-S3-WROOM-1 N16R8 · R02-016） |
| [r02-esp32-s3-pinout-017.md](./r02-esp32-s3-pinout-017.md) | 引脚映射 | esp32-s3 | 电机驱动/舵机 PWM 引脚 | ESP32-S3 引脚映射速查表：电机驱动/舵机 PWM 引脚（ESP32-S3-DevKitC-1 · R02-017） |
| [r02-esp32-s3-pinout-018.md](./r02-esp32-s3-pinout-018.md) | 引脚映射 | esp32-s3 | LCD/射频/高速接口占用 | ESP32-S3 引脚映射速查表：LCD/射频/高速接口占用（ESP32-S3-DevKitM-1 · R02-018） |
| [r02-esp32-s3-periph-001.md](./r02-esp32-s3-periph-001.md) | 外设/寄存器 | esp32-s3 | LEDC 通道与占空比寄存器 | ESP32-S3 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-S3-WROOM-1 N16R8 · R02-001） |
| [r02-esp32-s3-periph-002.md](./r02-esp32-s3-periph-002.md) | 外设/寄存器 | esp32-s3 | LEDC 淡入淡出与故障保护边界 | ESP32-S3 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-S3-DevKitC-1 · R02-002） |
| [r02-esp32-s3-periph-003.md](./r02-esp32-s3-periph-003.md) | 外设/寄存器 | esp32-s3 | 低功耗模式与唤醒寄存器 | ESP32-S3 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S3-DevKitM-1 · R02-003） |
| [r02-esp32-s3-periph-004.md](./r02-esp32-s3-periph-004.md) | 外设/寄存器 | esp32-s3 | TWDT/RTC WDT 看门狗寄存器 | ESP32-S3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-S3-Zero · R02-004） |
| [r02-esp32-s3-periph-005.md](./r02-esp32-s3-periph-005.md) | 外设/寄存器 | esp32-s3 | 外设时钟使能与复位 | ESP32-S3 外设/寄存器速查表：外设时钟使能与复位（ESP32-S3-WROOM-1U · R02-005） |
| [r02-esp32-s3-periph-006.md](./r02-esp32-s3-periph-006.md) | 外设/寄存器 | esp32-s3 | IO_MUX 与 GPIO 矩阵复用 | ESP32-S3 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S3-WROOM-1 N16R8 · R02-006） |
| [r02-esp32-s3-periph-007.md](./r02-esp32-s3-periph-007.md) | 外设/寄存器 | esp32-s3 | PCNT 脉冲计数与输入捕获 | ESP32-S3 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-S3-DevKitC-1 · R02-007） |
| [r02-esp32-s3-periph-008.md](./r02-esp32-s3-periph-008.md) | 外设/寄存器 | esp32-s3 | ADC/比较器触发与采样寄存器 | ESP32-S3 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-S3-DevKitM-1 · R02-008） |
| [r02-esp32-s3-periph-009.md](./r02-esp32-s3-periph-009.md) | 外设/寄存器 | esp32-s3 | RTC/LP 定时器寄存器 | ESP32-S3 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-S3-Zero · R02-009） |
| [r02-esp32-s3-periph-010.md](./r02-esp32-s3-periph-010.md) | 外设/寄存器 | esp32-s3 | GDMA 与 TIMG/LEDC 联动 | ESP32-S3 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-S3-WROOM-1U · R02-010） |
| [r02-esp32-s3-periph-011.md](./r02-esp32-s3-periph-011.md) | 外设/寄存器 | esp32-s3 | 中断优先级与向量表配置 | ESP32-S3 外设/寄存器速查表：中断优先级与向量表配置（ESP32-S3-WROOM-1 N16R8 · R02-011） |
| [r02-esp32-s3-periph-012.md](./r02-esp32-s3-periph-012.md) | 外设/寄存器 | esp32-s3 | 复位源/启动配置/BOOT 寄存器 | ESP32-S3 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-S3-DevKitC-1 · R02-012） |
| [r02-esp32-s3-periph-013.md](./r02-esp32-s3-periph-013.md) | 外设/寄存器 | esp32-s3 | 调试寄存器与断点观测 | ESP32-S3 外设/寄存器速查表：调试寄存器与断点观测（ESP32-S3-DevKitM-1 · R02-013） |
| [r02-esp32-s3-periph-014.md](./r02-esp32-s3-periph-014.md) | 外设/寄存器 | esp32-s3 | GPIO 原子置位/翻转寄存器 | ESP32-S3 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（ESP32-S3-Zero · R02-014） |
| [r02-esp32-s3-periph-015.md](./r02-esp32-s3-periph-015.md) | 外设/寄存器 | esp32-s3 | 寄存器读写宽度与保留位 | ESP32-S3 外设/寄存器速查表：寄存器读写宽度与保留位（ESP32-S3-WROOM-1U · R02-015） |
| [r02-esp32-s3-periph-016.md](./r02-esp32-s3-periph-016.md) | 外设/寄存器 | esp32-s3 | GPIO 模式与数据寄存器 | ESP32-S3 外设/寄存器速查表：GPIO 模式与数据寄存器（ESP32-S3-WROOM-1 N16R8 · R02-016） |
| [r02-esp32-s3-periph-017.md](./r02-esp32-s3-periph-017.md) | 外设/寄存器 | esp32-s3 | 上下拉/开漏/驱动强度配置 | ESP32-S3 外设/寄存器速查表：上下拉/开漏/驱动强度配置（ESP32-S3-DevKitC-1 · R02-017） |
| [r02-esp32-s3-periph-018.md](./r02-esp32-s3-periph-018.md) | 外设/寄存器 | esp32-s3 | GPIO 中断使能与标志清除 | ESP32-S3 外设/寄存器速查表：GPIO 中断使能与标志清除（ESP32-S3-DevKitM-1 · R02-018） |
| [r02-esp32-s3-wiring-001.md](./r02-esp32-s3-wiring-001.md) | 模块接线 | esp32-s3 | 光敏/LDR 与 ADC 分压 | ESP32-S3 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-S3-WROOM-1 N16R8 · R02-001） |
| [r02-esp32-s3-wiring-002.md](./r02-esp32-s3-wiring-002.md) | 模块接线 | esp32-s3 | 1-Wire DS18B20 温度传感器 | ESP32-S3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-S3-DevKitC-1 · R02-002） |
| [r02-esp32-s3-wiring-003.md](./r02-esp32-s3-wiring-003.md) | 模块接线 | esp32-s3 | 电机驱动 A4988/TB6612 | ESP32-S3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-S3-DevKitM-1 · R02-003） |
| [r02-esp32-s3-wiring-004.md](./r02-esp32-s3-wiring-004.md) | 模块接线 | esp32-s3 | 旋转编码器 + 定时器正交解码 | ESP32-S3 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-S3-Zero · R02-004） |
| [r02-esp32-s3-wiring-005.md](./r02-esp32-s3-wiring-005.md) | 模块接线 | esp32-s3 | 中断按键与低功耗唤醒 | ESP32-S3 模块接线速查表：中断按键与低功耗唤醒（ESP32-S3-WROOM-1U · R02-005） |
| [r02-esp32-s3-wiring-006.md](./r02-esp32-s3-wiring-006.md) | 模块接线 | esp32-s3 | 多模块共地与电源分配 | ESP32-S3 模块接线速查表：多模块共地与电源分配（ESP32-S3-WROOM-1 N16R8 · R02-006） |
| [r02-esp32-s3-wiring-007.md](./r02-esp32-s3-wiring-007.md) | 模块接线 | esp32-s3 | 电平转换 3.3V/5V 模块 | ESP32-S3 模块接线速查表：电平转换 3.3V/5V 模块（ESP32-S3-DevKitC-1 · R02-007） |
| [r02-esp32-s3-wiring-008.md](./r02-esp32-s3-wiring-008.md) | 模块接线 | esp32-s3 | 看门狗复位与外部复位电路 | ESP32-S3 模块接线速查表：看门狗复位与外部复位电路（ESP32-S3-DevKitM-1 · R02-008） |
| [r02-esp32-s3-wiring-009.md](./r02-esp32-s3-wiring-009.md) | 模块接线 | esp32-s3 | 模拟传感器 I2C/SPI 读取 | ESP32-S3 模块接线速查表：模拟传感器 I2C/SPI 读取（ESP32-S3-Zero · R02-009） |
| [r02-esp32-s3-wiring-010.md](./r02-esp32-s3-wiring-010.md) | 模块接线 | esp32-s3 | RTC/时钟模块与唤醒接线 | ESP32-S3 模块接线速查表：RTC/时钟模块与唤醒接线（ESP32-S3-WROOM-1U · R02-010） |
| [r02-esp32-s3-wiring-011.md](./r02-esp32-s3-wiring-011.md) | 模块接线 | esp32-s3 | 按键上拉与硬件去抖 | ESP32-S3 模块接线速查表：按键上拉与硬件去抖（ESP32-S3-WROOM-1 N16R8 · R02-011） |
| [r02-esp32-s3-toolchain-001.md](./r02-esp32-s3-toolchain-001.md) | 工具链命令 | esp32-s3 | CMake/Kconfig 配置 | ESP32-S3 工具链命令速查表：CMake/Kconfig 配置（ESP32-S3-WROOM-1 N16R8 · R02-001） |
| [r02-esp32-s3-toolchain-002.md](./r02-esp32-s3-toolchain-002.md) | 工具链命令 | esp32-s3 | OpenOCD/GDB 脚本 | ESP32-S3 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-S3-DevKitC-1 · R02-002） |
| [r02-esp32-s3-toolchain-003.md](./r02-esp32-s3-toolchain-003.md) | 工具链命令 | esp32-s3 | USB/串口设备权限排查 | ESP32-S3 工具链命令速查表：USB/串口设备权限排查（ESP32-S3-DevKitM-1 · R02-003） |
| [r02-esp32-s3-toolchain-004.md](./r02-esp32-s3-toolchain-004.md) | 工具链命令 | esp32-s3 | 批量编译与复现构建 | ESP32-S3 工具链命令速查表：批量编译与复现构建（ESP32-S3-Zero · R02-004） |
| [r02-esp32-s3-toolchain-005.md](./r02-esp32-s3-toolchain-005.md) | 工具链命令 | esp32-s3 | 迁移后的工具链切换 | ESP32-S3 工具链命令速查表：迁移后的工具链切换（ESP32-S3-WROOM-1U · R02-005） |
| [r02-esp32-s3-toolchain-006.md](./r02-esp32-s3-toolchain-006.md) | 工具链命令 | esp32-s3 | SDK 安装与版本检查 | ESP32-S3 工具链命令速查表：SDK 安装与版本检查（ESP32-S3-WROOM-1 N16R8 · R02-006） |
| [r02-esp32-s3-toolchain-007.md](./r02-esp32-s3-toolchain-007.md) | 工具链命令 | esp32-s3 | 目标芯片/板级选择 | ESP32-S3 工具链命令速查表：目标芯片/板级选择（ESP32-S3-DevKitC-1 · R02-007） |
| [r02-esp32-s3-toolchain-008.md](./r02-esp32-s3-toolchain-008.md) | 工具链命令 | esp32-s3 | 构建与编译命令 | ESP32-S3 工具链命令速查表：构建与编译命令（ESP32-S3-DevKitM-1 · R02-008） |
| [r02-esp32-s3-toolchain-009.md](./r02-esp32-s3-toolchain-009.md) | 工具链命令 | esp32-s3 | 烧录与下载命令 | ESP32-S3 工具链命令速查表：烧录与下载命令（ESP32-S3-Zero · R02-009） |
| [r02-esp32-s3-toolchain-010.md](./r02-esp32-s3-toolchain-010.md) | 工具链命令 | esp32-s3 | 调试器连接与 GDB | ESP32-S3 工具链命令速查表：调试器连接与 GDB（ESP32-S3-WROOM-1U · R02-010） |
| [r02-esp32-s3-toolchain-011.md](./r02-esp32-s3-toolchain-011.md) | 工具链命令 | esp32-s3 | GPIO/寄存器查看命令 | ESP32-S3 工具链命令速查表：GPIO/寄存器查看命令（ESP32-S3-WROOM-1 N16R8 · R02-011） |
| [r02-esp32-s3-toolchain-012.md](./r02-esp32-s3-toolchain-012.md) | 工具链命令 | esp32-s3 | 构建产物大小分析 | ESP32-S3 工具链命令速查表：构建产物大小分析（ESP32-S3-DevKitC-1 · R02-012） |
| [r02-esp32-s3-toolchain-013.md](./r02-esp32-s3-toolchain-013.md) | 工具链命令 | esp32-s3 | 配置菜单与宏开关 | ESP32-S3 工具链命令速查表：配置菜单与宏开关（ESP32-S3-DevKitM-1 · R02-013） |
| [r02-esp32-s3-error-001.md](./r02-esp32-s3-error-001.md) | 错误码 | esp32-s3 | Panic/崩溃与栈溢出 | ESP32-S3 错误码速查表：Panic/崩溃与栈溢出（ESP32-S3-WROOM-1 N16R8 · R02-001） |
| [r02-esp32-s3-error-002.md](./r02-esp32-s3-error-002.md) | 错误码 | esp32-s3 | GPIO 输出无效/引脚占用 | ESP32-S3 错误码速查表：GPIO 输出无效/引脚占用（ESP32-S3-DevKitC-1 · R02-002） |
| [r02-esp32-s3-error-003.md](./r02-esp32-s3-error-003.md) | 错误码 | esp32-s3 | 中断不进与中断风暴 | ESP32-S3 错误码速查表：中断不进与中断风暴（ESP32-S3-DevKitM-1 · R02-003） |
| [r02-esp32-s3-error-004.md](./r02-esp32-s3-error-004.md) | 错误码 | esp32-s3 | 定时器/PWM 无输出 | ESP32-S3 错误码速查表：定时器/PWM 无输出（ESP32-S3-Zero · R02-004） |
| [r02-esp32-s3-error-005.md](./r02-esp32-s3-error-005.md) | 错误码 | esp32-s3 | 时钟/波特率偏差 | ESP32-S3 错误码速查表：时钟/波特率偏差（ESP32-S3-WROOM-1U · R02-005） |
| [r02-esp32-s3-error-006.md](./r02-esp32-s3-error-006.md) | 错误码 | esp32-s3 | 低功耗无法唤醒/电流偏高 | ESP32-S3 错误码速查表：低功耗无法唤醒/电流偏高（ESP32-S3-WROOM-1 N16R8 · R02-006） |
| [r02-esp32-s3-error-007.md](./r02-esp32-s3-error-007.md) | 错误码 | esp32-s3 | 看门狗复位循环 | ESP32-S3 错误码速查表：看门狗复位循环（ESP32-S3-DevKitC-1 · R02-007） |
| [r02-esp32-s3-error-008.md](./r02-esp32-s3-error-008.md) | 错误码 | esp32-s3 | 烧录/下载连接失败 | ESP32-S3 错误码速查表：烧录/下载连接失败（ESP32-S3-DevKitM-1 · R02-008） |
| [r02-esp32-s3-error-009.md](./r02-esp32-s3-error-009.md) | 错误码 | esp32-s3 | Flash/FRAM/EEPROM 读写错误 | ESP32-S3 错误码速查表：Flash/FRAM/EEPROM 读写错误（ESP32-S3-Zero · R02-009） |
| [r02-esp32-s3-error-010.md](./r02-esp32-s3-error-010.md) | 错误码 | esp32-s3 | I2C/SPI 通信 NACK/超时 | ESP32-S3 错误码速查表：I2C/SPI 通信 NACK/超时（ESP32-S3-WROOM-1U · R02-010） |
| [r02-esp32-s3-error-011.md](./r02-esp32-s3-error-011.md) | 错误码 | esp32-s3 | ADC/模拟采样异常 | ESP32-S3 错误码速查表：ADC/模拟采样异常（ESP32-S3-WROOM-1 N16R8 · R02-011） |
| [r02-esp32-s3-api-001.md](./r02-esp32-s3-api-001.md) | API 对照 | esp32-s3 | 低功耗进入与唤醒 API | ESP32-S3 API 对照速查表：低功耗进入与唤醒 API（ESP32-S3-WROOM-1 N16R8 · R02-001） |
| [r02-esp32-s3-api-002.md](./r02-esp32-s3-api-002.md) | API 对照 | esp32-s3 | 看门狗 API | ESP32-S3 API 对照速查表：看门狗 API（ESP32-S3-DevKitC-1 · R02-002） |
| [r02-esp32-s3-api-003.md](./r02-esp32-s3-api-003.md) | API 对照 | esp32-s3 | RTC/低功耗定时 API | ESP32-S3 API 对照速查表：RTC/低功耗定时 API（ESP32-S3-DevKitM-1 · R02-003） |
| [r02-esp32-s3-api-004.md](./r02-esp32-s3-api-004.md) | API 对照 | esp32-s3 | 外设时钟配置 API | ESP32-S3 API 对照速查表：外设时钟配置 API（ESP32-S3-Zero · R02-004） |
| [r02-esp32-s3-api-005.md](./r02-esp32-s3-api-005.md) | API 对照 | esp32-s3 | GPIO 复用/引脚配置 API | ESP32-S3 API 对照速查表：GPIO 复用/引脚配置 API（ESP32-S3-WROOM-1U · R02-005） |
| [r02-esp32-s3-api-006.md](./r02-esp32-s3-api-006.md) | API 对照 | esp32-s3 | 中断分配与优先级 API | ESP32-S3 API 对照速查表：中断分配与优先级 API（ESP32-S3-WROOM-1 N16R8 · R02-006） |
| [r02-esp32-s3-api-007.md](./r02-esp32-s3-api-007.md) | API 对照 | esp32-s3 | 延时/系统时基 API | ESP32-S3 API 对照速查表：延时/系统时基 API（ESP32-S3-DevKitC-1 · R02-007） |
| [r02-esp32-s3-api-008.md](./r02-esp32-s3-api-008.md) | API 对照 | esp32-s3 | ADC 触发定时器 API | ESP32-S3 API 对照速查表：ADC 触发定时器 API（ESP32-S3-DevKitM-1 · R02-008） |
| [r02-esp32-s3-api-009.md](./r02-esp32-s3-api-009.md) | API 对照 | esp32-s3 | DMA 与定时器联动 API | ESP32-S3 API 对照速查表：DMA 与定时器联动 API（ESP32-S3-Zero · R02-009） |
| [r02-esp32-s3-api-010.md](./r02-esp32-s3-api-010.md) | API 对照 | esp32-s3 | 错误处理/返回码 API | ESP32-S3 API 对照速查表：错误处理/返回码 API（ESP32-S3-WROOM-1U · R02-010） |
| [r02-esp32-s3-api-011.md](./r02-esp32-s3-api-011.md) | API 对照 | esp32-s3 | 不同 SDK 版本 API 差异 | ESP32-S3 API 对照速查表：不同 SDK 版本 API 差异（ESP32-S3-WROOM-1 N16R8 · R02-011） |
| [r02-esp32-s3-porting-001.md](./r02-esp32-s3-porting-001.md) | 移植/验证 | esp32-s3 | 引脚复用与启动约束迁移 | ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——引脚复用与启动约束迁移（STM32F4 → ESP32-S3 · R02-001） |
| [r02-esp32-s3-porting-002.md](./r02-esp32-s3-porting-002.md) | 移植/验证 | esp32-s3 | RTOS/SDK 适配迁移 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——RTOS/SDK 适配迁移（ESP32-S2 → ESP32-S3 · R02-002） |
| [r02-esp32-s3-porting-003.md](./r02-esp32-s3-porting-003.md) | 移植/验证 | esp32-s3 | 调试引脚与烧录接口迁移 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——调试引脚与烧录接口迁移（ESP32 classic → ESP32-S3 · R02-003） |
| [r02-esp32-s3-porting-004.md](./r02-esp32-s3-porting-004.md) | 移植/验证 | esp32-s3 | RTC/低功耗定时迁移 | ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——RTC/低功耗定时迁移（STM32F4 → ESP32-S3 · R02-004） |
| [r02-esp32-s3-porting-005.md](./r02-esp32-s3-porting-005.md) | 移植/验证 | esp32-s3 | ADC/比较器迁移 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——ADC/比较器迁移（ESP32 classic → ESP32-S3 · R02-005） |
| [r02-esp32-s3-porting-006.md](./r02-esp32-s3-porting-006.md) | 移植/验证 | esp32-s3 | DMA/缓存一致性迁移 | ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——DMA/缓存一致性迁移（STM32F4 → ESP32-S3 · R02-006） |
| [r02-esp32-s3-porting-007.md](./r02-esp32-s3-porting-007.md) | 移植/验证 | esp32-s3 | 错误码/日志语义迁移 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——错误码/日志语义迁移（ESP32 classic → ESP32-S3 · R02-007） |
| [r02-esp32-s3-porting-008.md](./r02-esp32-s3-porting-008.md) | 移植/验证 | esp32-s3 | 看门狗/复位源迁移 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——看门狗/复位源迁移（ESP32 classic → ESP32-S3 · R02-008） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 450 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 7 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| esp32-classic | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 7、移植/验证 6 |
| esp32-s2 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 6、工具链命令 6、错误码 6、API 对照 5、移植/验证 4 |
| esp32-s3 | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 13、错误码 11、API 对照 11、移植/验证 8 |
| esp32-c3 | 65 | 引脚映射 13、外设/寄存器 13、模块接线 8、工具链命令 9、错误码 8、API 对照 8、移植/验证 6 |
| esp32-c6 | 70 | 引脚映射 14、外设/寄存器 14、模块接线 9、工具链命令 10、错误码 8、API 对照 9、移植/验证 6 |
| esp32-others | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 14、错误码 11、API 对照 11、移植/验证 7 |
| esp32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-esp32-c3-pinout-001.md](./r03-esp32-c3-pinout-001.md) | 引脚映射 | esp32-c3 | I2C：I2C 主机/从机引脚角色与地址脚 | ESP32-C3 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（ESP32-C3-WROOM-02 · R03-001） |
| [r03-esp32-c3-pinout-002.md](./r03-esp32-c3-pinout-002.md) | 引脚映射 | esp32-c3 | I2C：I2C 总线电容与上拉电阻核算 | ESP32-C3 引脚映射速查表：I2C 总线电容与上拉电阻核算（ESP32-C3-DevKitM-1 · R03-002） |
| [r03-esp32-c3-pinout-003.md](./r03-esp32-c3-pinout-003.md) | 引脚映射 | esp32-c3 | I2C：I2C 400kHz/1MHz 模式引脚电气 | ESP32-C3 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（ESP32-C3-SuperMini · R03-003） |
| [r03-esp32-c3-pinout-004.md](./r03-esp32-c3-pinout-004.md) | 引脚映射 | esp32-c3 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | ESP32-C3 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-C3-MINI-1 · R03-004） |
| [r03-esp32-c3-pinout-005.md](./r03-esp32-c3-pinout-005.md) | 引脚映射 | esp32-c3 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | ESP32-C3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ESP32-C3-DevKitC-02 · R03-005） |
| [r03-esp32-c3-pinout-006.md](./r03-esp32-c3-pinout-006.md) | 引脚映射 | esp32-c3 | SPI：SPI 多从机 CS 引脚与片选扩展 | ESP32-C3 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（ESP32-C3-WROOM-02 · R03-006） |
| [r03-esp32-c3-pinout-007.md](./r03-esp32-c3-pinout-007.md) | 引脚映射 | esp32-c3 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | ESP32-C3 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（ESP32-C3-DevKitM-1 · R03-007） |
| [r03-esp32-c3-pinout-008.md](./r03-esp32-c3-pinout-008.md) | 引脚映射 | esp32-c3 | SPI：SPI DMA 通道与引脚复用 | ESP32-C3 引脚映射速查表：SPI DMA 通道与引脚复用（ESP32-C3-SuperMini · R03-008） |
| [r03-esp32-c3-pinout-009.md](./r03-esp32-c3-pinout-009.md) | 引脚映射 | esp32-c3 | SPI：SPI Flash/存储启动占用引脚避让 | ESP32-C3 引脚映射速查表：SPI Flash/存储启动占用引脚避让（ESP32-C3-MINI-1 · R03-009） |
| [r03-esp32-c3-pinout-010.md](./r03-esp32-c3-pinout-010.md) | 引脚映射 | esp32-c3 | SPI：SPI 串联电阻与电平转换引脚 | ESP32-C3 引脚映射速查表：SPI 串联电阻与电平转换引脚（ESP32-C3-DevKitC-02 · R03-010） |
| [r03-esp32-c3-pinout-011.md](./r03-esp32-c3-pinout-011.md) | 引脚映射 | esp32-c3 | SPI：SPI 菊花链与移位寄存器接线引脚 | ESP32-C3 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（ESP32-C3-WROOM-02 · R03-011） |
| [r03-esp32-c3-pinout-012.md](./r03-esp32-c3-pinout-012.md) | 引脚映射 | esp32-c3 | UART：UART TX/RX 交叉与调试串口引脚 | ESP32-C3 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（ESP32-C3-DevKitM-1 · R03-012） |
| [r03-esp32-c3-pinout-013.md](./r03-esp32-c3-pinout-013.md) | 引脚映射 | esp32-c3 | UART：UART RTS/CTS 硬件流控引脚 | ESP32-C3 引脚映射速查表：UART RTS/CTS 硬件流控引脚（ESP32-C3-SuperMini · R03-013） |
| [r03-esp32-c3-periph-001.md](./r03-esp32-c3-periph-001.md) | 外设/寄存器 | esp32-c3 | SPI：SPI 片选软件/硬件管理与 MODF | ESP32-C3 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（ESP32-C3-WROOM-02 · R03-001） |
| [r03-esp32-c3-periph-002.md](./r03-esp32-c3-periph-002.md) | 外设/寄存器 | esp32-c3 | SPI：SPI CRC/校验与错误标志寄存器 | ESP32-C3 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（ESP32-C3-DevKitM-1 · R03-002） |
| [r03-esp32-c3-periph-003.md](./r03-esp32-c3-periph-003.md) | 外设/寄存器 | esp32-c3 | SPI：SPI 四线 QSPI 控制与地址模式 | ESP32-C3 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（ESP32-C3-SuperMini · R03-003） |
| [r03-esp32-c3-periph-004.md](./r03-esp32-c3-periph-004.md) | 外设/寄存器 | esp32-c3 | UART：UART 控制寄存器与使能位配置 | ESP32-C3 外设/寄存器速查表：UART 控制寄存器与使能位配置（ESP32-C3-MINI-1 · R03-004） |
| [r03-esp32-c3-periph-005.md](./r03-esp32-c3-periph-005.md) | 外设/寄存器 | esp32-c3 | UART：UART 波特率寄存器与误差计算 | ESP32-C3 外设/寄存器速查表：UART 波特率寄存器与误差计算（ESP32-C3-DevKitC-02 · R03-005） |
| [r03-esp32-c3-periph-006.md](./r03-esp32-c3-periph-006.md) | 外设/寄存器 | esp32-c3 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | ESP32-C3 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（ESP32-C3-WROOM-02 · R03-006） |
| [r03-esp32-c3-periph-007.md](./r03-esp32-c3-periph-007.md) | 外设/寄存器 | esp32-c3 | UART：UART 中断使能与接收/发送中断 | ESP32-C3 外设/寄存器速查表：UART 中断使能与接收/发送中断（ESP32-C3-DevKitM-1 · R03-007） |
| [r03-esp32-c3-periph-008.md](./r03-esp32-c3-periph-008.md) | 外设/寄存器 | esp32-c3 | UART：UART DMA 与 IDLE 断帧寄存器 | ESP32-C3 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（ESP32-C3-SuperMini · R03-008） |
| [r03-esp32-c3-periph-009.md](./r03-esp32-c3-periph-009.md) | 外设/寄存器 | esp32-c3 | UART：UART 硬件流控 RTS/CTS 寄存器 | ESP32-C3 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（ESP32-C3-MINI-1 · R03-009） |
| [r03-esp32-c3-periph-010.md](./r03-esp32-c3-periph-010.md) | 外设/寄存器 | esp32-c3 | UART：UART RS485 方向控制寄存器 | ESP32-C3 外设/寄存器速查表：UART RS485 方向控制寄存器（ESP32-C3-DevKitC-02 · R03-010） |
| [r03-esp32-c3-periph-011.md](./r03-esp32-c3-periph-011.md) | 外设/寄存器 | esp32-c3 | UART：LPUART 低功耗时钟与唤醒寄存器 | ESP32-C3 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（ESP32-C3-WROOM-02 · R03-011） |
| [r03-esp32-c3-periph-012.md](./r03-esp32-c3-periph-012.md) | 外设/寄存器 | esp32-c3 | CAN：CAN 模式寄存器与初始化/正常模式 | ESP32-C3 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（ESP32-C3-DevKitM-1 · R03-012） |
| [r03-esp32-c3-periph-013.md](./r03-esp32-c3-periph-013.md) | 外设/寄存器 | esp32-c3 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | ESP32-C3 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-C3-SuperMini · R03-013） |
| [r03-esp32-c3-wiring-001.md](./r03-esp32-c3-wiring-001.md) | 模块接线 | esp32-c3 | UART：UART 隔离串口与浪涌保护 | ESP32-C3 模块接线速查表：UART 隔离串口与浪涌保护（ESP32-C3-WROOM-02 · R03-001） |
| [r03-esp32-c3-wiring-002.md](./r03-esp32-c3-wiring-002.md) | 模块接线 | esp32-c3 | UART：UART 逻辑分析仪解码接线 | ESP32-C3 模块接线速查表：UART 逻辑分析仪解码接线（ESP32-C3-DevKitM-1 · R03-002） |
| [r03-esp32-c3-wiring-003.md](./r03-esp32-c3-wiring-003.md) | 模块接线 | esp32-c3 | UART：UART 多机通信与地址接线 | ESP32-C3 模块接线速查表：UART 多机通信与地址接线（ESP32-C3-SuperMini · R03-003） |
| [r03-esp32-c3-wiring-004.md](./r03-esp32-c3-wiring-004.md) | 模块接线 | esp32-c3 | CAN：CAN 收发器模块与 120Ω 终端 | ESP32-C3 模块接线速查表：CAN 收发器模块与 120Ω 终端（ESP32-C3-MINI-1 · R03-004） |
| [r03-esp32-c3-wiring-005.md](./r03-esp32-c3-wiring-005.md) | 模块接线 | esp32-c3 | CAN：CAN 2.0B 收发器与分裂终端接线 | ESP32-C3 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ESP32-C3-DevKitC-02 · R03-005） |
| [r03-esp32-c3-wiring-006.md](./r03-esp32-c3-wiring-006.md) | 模块接线 | esp32-c3 | CAN：CAN 隔离收发器与隔离电源接线 | ESP32-C3 模块接线速查表：CAN 隔离收发器与隔离电源接线（ESP32-C3-WROOM-02 · R03-006） |
| [r03-esp32-c3-wiring-007.md](./r03-esp32-c3-wiring-007.md) | 模块接线 | esp32-c3 | CAN：CAN 逻辑分析仪/分析仪抓包接线 | ESP32-C3 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（ESP32-C3-DevKitM-1 · R03-007） |
| [r03-esp32-c3-wiring-008.md](./r03-esp32-c3-wiring-008.md) | 模块接线 | esp32-c3 | CAN：CAN 分支拓扑与终端电阻测量 | ESP32-C3 模块接线速查表：CAN 分支拓扑与终端电阻测量（ESP32-C3-SuperMini · R03-008） |
| [r03-esp32-c3-toolchain-001.md](./r03-esp32-c3-toolchain-001.md) | 工具链命令 | esp32-c3 | CAN：CAN 终端电阻测量与拓扑检查 | ESP32-C3 工具链命令速查表：CAN 终端电阻测量与拓扑检查（ESP32-C3-WROOM-02 · R03-001） |
| [r03-esp32-c3-toolchain-002.md](./r03-esp32-c3-toolchain-002.md) | 工具链命令 | esp32-c3 | CAN：CAN 日志回放与总线负载测试 | ESP32-C3 工具链命令速查表：CAN 日志回放与总线负载测试（ESP32-C3-DevKitM-1 · R03-002） |
| [r03-esp32-c3-toolchain-003.md](./r03-esp32-c3-toolchain-003.md) | 工具链命令 | esp32-c3 | CAN：CAN 固件烧录与回环测试命令 | ESP32-C3 工具链命令速查表：CAN 固件烧录与回环测试命令（ESP32-C3-SuperMini · R03-003） |
| [r03-esp32-c3-toolchain-004.md](./r03-esp32-c3-toolchain-004.md) | 工具链命令 | esp32-c3 | I2C：I2C 扫描与寄存器读写命令 | ESP32-C3 工具链命令速查表：I2C 扫描与寄存器读写命令（ESP32-C3-MINI-1 · R03-004） |
| [r03-esp32-c3-toolchain-005.md](./r03-esp32-c3-toolchain-005.md) | 工具链命令 | esp32-c3 | I2C：I2C SDK 初始化与设备探测命令 | ESP32-C3 工具链命令速查表：I2C SDK 初始化与设备探测命令（ESP32-C3-DevKitC-02 · R03-005） |
| [r03-esp32-c3-toolchain-006.md](./r03-esp32-c3-toolchain-006.md) | 工具链命令 | esp32-c3 | I2C：I2C 时钟/上拉测量与波形捕获 | ESP32-C3 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（ESP32-C3-WROOM-02 · R03-006） |
| [r03-esp32-c3-toolchain-007.md](./r03-esp32-c3-toolchain-007.md) | 工具链命令 | esp32-c3 | I2C：I2C 总线恢复 9 时钟命令与脚本 | ESP32-C3 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（ESP32-C3-DevKitM-1 · R03-007） |
| [r03-esp32-c3-toolchain-008.md](./r03-esp32-c3-toolchain-008.md) | 工具链命令 | esp32-c3 | I2C：I2C 逻辑分析仪解码与导出 | ESP32-C3 工具链命令速查表：I2C 逻辑分析仪解码与导出（ESP32-C3-SuperMini · R03-008） |
| [r03-esp32-c3-toolchain-009.md](./r03-esp32-c3-toolchain-009.md) | 工具链命令 | esp32-c3 | I2C：I2C 驱动编译与日志过滤命令 | ESP32-C3 工具链命令速查表：I2C 驱动编译与日志过滤命令（ESP32-C3-MINI-1 · R03-009） |
| [r03-esp32-c3-error-001.md](./r03-esp32-c3-error-001.md) | 错误码 | esp32-c3 | I2C：I2C 引脚复用/上拉导致的电平错误 | ESP32-C3 错误码速查表：I2C 引脚复用/上拉导致的电平错误（ESP32-C3-WROOM-02 · R03-001） |
| [r03-esp32-c3-error-002.md](./r03-esp32-c3-error-002.md) | 错误码 | esp32-c3 | I2C：I2C DMA/中断标志未清错误 | ESP32-C3 错误码速查表：I2C DMA/中断标志未清错误（ESP32-C3-DevKitM-1 · R03-002） |
| [r03-esp32-c3-error-003.md](./r03-esp32-c3-error-003.md) | 错误码 | esp32-c3 | I2C：I2C 电平/ESD 导致的随机错误 | ESP32-C3 错误码速查表：I2C 电平/ESD 导致的随机错误（ESP32-C3-SuperMini · R03-003） |
| [r03-esp32-c3-error-004.md](./r03-esp32-c3-error-004.md) | 错误码 | esp32-c3 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | ESP32-C3 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（ESP32-C3-MINI-1 · R03-004） |
| [r03-esp32-c3-error-005.md](./r03-esp32-c3-error-005.md) | 错误码 | esp32-c3 | SPI：SPI 片选 CS 错误与 MODF | ESP32-C3 错误码速查表：SPI 片选 CS 错误与 MODF（ESP32-C3-DevKitC-02 · R03-005） |
| [r03-esp32-c3-error-006.md](./r03-esp32-c3-error-006.md) | 错误码 | esp32-c3 | SPI：SPI 时钟过高/走线导致的误码 | ESP32-C3 错误码速查表：SPI 时钟过高/走线导致的误码（ESP32-C3-WROOM-02 · R03-006） |
| [r03-esp32-c3-error-007.md](./r03-esp32-c3-error-007.md) | 错误码 | esp32-c3 | SPI：SPI 接收溢出 OVR 与数据丢失 | ESP32-C3 错误码速查表：SPI 接收溢出 OVR 与数据丢失（ESP32-C3-DevKitM-1 · R03-007） |
| [r03-esp32-c3-error-008.md](./r03-esp32-c3-error-008.md) | 错误码 | esp32-c3 | SPI：SPI DMA 缓冲/缓存一致性错误 | ESP32-C3 错误码速查表：SPI DMA 缓冲/缓存一致性错误（ESP32-C3-SuperMini · R03-008） |
| [r03-esp32-c3-api-001.md](./r03-esp32-c3-api-001.md) | API 对照 | esp32-c3 | SPI：SPI QSPI/四线模式 API | ESP32-C3 API 对照速查表：SPI QSPI/四线模式 API（ESP32-C3-WROOM-02 · R03-001） |
| [r03-esp32-c3-api-002.md](./r03-esp32-c3-api-002.md) | API 对照 | esp32-c3 | SPI：SPI 从机模式 API | ESP32-C3 API 对照速查表：SPI 从机模式 API（ESP32-C3-DevKitM-1 · R03-002） |
| [r03-esp32-c3-api-003.md](./r03-esp32-c3-api-003.md) | API 对照 | esp32-c3 | SPI：SPI 不同 SDK 版本 API 差异 | ESP32-C3 API 对照速查表：SPI 不同 SDK 版本 API 差异（ESP32-C3-SuperMini · R03-003） |
| [r03-esp32-c3-api-004.md](./r03-esp32-c3-api-004.md) | API 对照 | esp32-c3 | UART：UART 初始化与引脚配置 API | ESP32-C3 API 对照速查表：UART 初始化与引脚配置 API（ESP32-C3-MINI-1 · R03-004） |
| [r03-esp32-c3-api-005.md](./r03-esp32-c3-api-005.md) | API 对照 | esp32-c3 | UART：UART 轮询/中断收发 API | ESP32-C3 API 对照速查表：UART 轮询/中断收发 API（ESP32-C3-DevKitC-02 · R03-005） |
| [r03-esp32-c3-api-006.md](./r03-esp32-c3-api-006.md) | API 对照 | esp32-c3 | UART：UART DMA 收发与空闲检测 API | ESP32-C3 API 对照速查表：UART DMA 收发与空闲检测 API（ESP32-C3-WROOM-02 · R03-006） |
| [r03-esp32-c3-api-007.md](./r03-esp32-c3-api-007.md) | API 对照 | esp32-c3 | UART：UART 流控/RS485 方向 API | ESP32-C3 API 对照速查表：UART 流控/RS485 方向 API（ESP32-C3-DevKitM-1 · R03-007） |
| [r03-esp32-c3-api-008.md](./r03-esp32-c3-api-008.md) | API 对照 | esp32-c3 | UART：UART 错误回调与标志清除 API | ESP32-C3 API 对照速查表：UART 错误回调与标志清除 API（ESP32-C3-SuperMini · R03-008） |
| [r03-esp32-c3-porting-001.md](./r03-esp32-c3-porting-001.md) | 移植/验证 | esp32-c3 | UART：UART 日志/协议栈迁移 | ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——UART 日志/协议栈迁移（ESP32 classic → ESP32-C3 · R03-001） |
| [r03-esp32-c3-porting-002.md](./r03-esp32-c3-porting-002.md) | 移植/验证 | esp32-c3 | UART：UART 自动下载/调试口迁移 | ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——UART 自动下载/调试口迁移（STM32F4 → ESP32-C3 · R03-002） |
| [r03-esp32-c3-porting-003.md](./r03-esp32-c3-porting-003.md) | 移植/验证 | esp32-c3 | UART：UART 低功耗/LPUART 迁移 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——UART 低功耗/LPUART 迁移（ESP32-S3 → ESP32-C3 · R03-003） |
| [r03-esp32-c3-porting-004.md](./r03-esp32-c3-porting-004.md) | 移植/验证 | esp32-c3 | CAN：CAN 控制器/BTR 位定时迁移 | ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——CAN 控制器/BTR 位定时迁移（ESP32 classic → ESP32-C3 · R03-004） |
| [r03-esp32-c3-porting-005.md](./r03-esp32-c3-porting-005.md) | 移植/验证 | esp32-c3 | CAN：CAN 过滤器/邮箱/FIFO 迁移 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——CAN 过滤器/邮箱/FIFO 迁移（ESP32-S3 → ESP32-C3 · R03-005） |
| [r03-esp32-c3-porting-006.md](./r03-esp32-c3-porting-006.md) | 移植/验证 | esp32-c3 | CAN：CAN 收发器/终端/隔离迁移 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——CAN 收发器/终端/隔离迁移（ESP32-S3 → ESP32-C3 · R03-006） |
| [r03-esp32-c6-pinout-001.md](./r03-esp32-c6-pinout-001.md) | 引脚映射 | esp32-c6 | UART：UART RTS/CTS 硬件流控引脚 | ESP32-C6 引脚映射速查表：UART RTS/CTS 硬件流控引脚（ESP32-C6-DevKitC-1 · R03-001） |
| [r03-esp32-c6-pinout-002.md](./r03-esp32-c6-pinout-002.md) | 引脚映射 | esp32-c6 | UART：UART RS232/RS485 收发器与方向引脚 | ESP32-C6 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（ESP32-C6-WROOM-1 · R03-002） |
| [r03-esp32-c6-pinout-003.md](./r03-esp32-c6-pinout-003.md) | 引脚映射 | esp32-c6 | UART：UART 自动下载与 BOOT 控制引脚 | ESP32-C6 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（ESP32-C6-DevKitM-1 · R03-003） |
| [r03-esp32-c6-pinout-004.md](./r03-esp32-c6-pinout-004.md) | 引脚映射 | esp32-c6 | UART：LPUART/低功耗串口引脚与唤醒 | ESP32-C6 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（ESP32-C6-MINI-1 · R03-004） |
| [r03-esp32-c6-pinout-005.md](./r03-esp32-c6-pinout-005.md) | 引脚映射 | esp32-c6 | UART：UART 多实例复用与引脚重映射 | ESP32-C6 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-C6-WROOM-1-N8 · R03-005） |
| [r03-esp32-c6-pinout-006.md](./r03-esp32-c6-pinout-006.md) | 引脚映射 | esp32-c6 | UART：UART 隔离/浪涌保护与共地引脚 | ESP32-C6 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-C6-DevKitC-1 · R03-006） |
| [r03-esp32-c6-pinout-007.md](./r03-esp32-c6-pinout-007.md) | 引脚映射 | esp32-c6 | UART：UART 波特率误差与晶振时钟引脚 | ESP32-C6 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-C6-WROOM-1 · R03-007） |
| [r03-esp32-c6-pinout-008.md](./r03-esp32-c6-pinout-008.md) | 引脚映射 | esp32-c6 | CAN：CAN TX/RX 收发器引脚与终端电阻 | ESP32-C6 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-C6-DevKitM-1 · R03-008） |
| [r03-esp32-c6-pinout-009.md](./r03-esp32-c6-pinout-009.md) | 引脚映射 | esp32-c6 | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | ESP32-C6 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（ESP32-C6-MINI-1 · R03-009） |
| [r03-esp32-c6-pinout-010.md](./r03-esp32-c6-pinout-010.md) | 引脚映射 | esp32-c6 | CAN：CAN 隔离收发器与共模电感引脚 | ESP32-C6 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ESP32-C6-WROOM-1-N8 · R03-010） |
| [r03-esp32-c6-pinout-011.md](./r03-esp32-c6-pinout-011.md) | 引脚映射 | esp32-c6 | CAN：CAN 位定时与采样点时钟源引脚 | ESP32-C6 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-C6-DevKitC-1 · R03-011） |
| [r03-esp32-c6-pinout-012.md](./r03-esp32-c6-pinout-012.md) | 引脚映射 | esp32-c6 | CAN：CAN 过滤器与接收引脚复用 | ESP32-C6 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-C6-WROOM-1 · R03-012） |
| [r03-esp32-c6-pinout-013.md](./r03-esp32-c6-pinout-013.md) | 引脚映射 | esp32-c6 | CAN：CAN 低功耗唤醒与待机控制引脚 | ESP32-C6 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ESP32-C6-DevKitM-1 · R03-013） |
| [r03-esp32-c6-pinout-014.md](./r03-esp32-c6-pinout-014.md) | 引脚映射 | esp32-c6 | CAN：CAN 总线拓扑、分支长度与终端测量 | ESP32-C6 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ESP32-C6-MINI-1 · R03-014） |
| [r03-esp32-c6-periph-001.md](./r03-esp32-c6-periph-001.md) | 外设/寄存器 | esp32-c6 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | ESP32-C6 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-C6-DevKitC-1 · R03-001） |
| [r03-esp32-c6-periph-002.md](./r03-esp32-c6-periph-002.md) | 外设/寄存器 | esp32-c6 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | ESP32-C6 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（ESP32-C6-WROOM-1 · R03-002） |
| [r03-esp32-c6-periph-003.md](./r03-esp32-c6-periph-003.md) | 外设/寄存器 | esp32-c6 | CAN：CAN 接收过滤器与 FIFO 寄存器 | ESP32-C6 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32-C6-DevKitM-1 · R03-003） |
| [r03-esp32-c6-periph-004.md](./r03-esp32-c6-periph-004.md) | 外设/寄存器 | esp32-c6 | CAN：CAN 中断使能与错误状态寄存器 | ESP32-C6 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（ESP32-C6-MINI-1 · R03-004） |
| [r03-esp32-c6-periph-005.md](./r03-esp32-c6-periph-005.md) | 外设/寄存器 | esp32-c6 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | ESP32-C6 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（ESP32-C6-WROOM-1-N8 · R03-005） |
| [r03-esp32-c6-periph-006.md](./r03-esp32-c6-periph-006.md) | 外设/寄存器 | esp32-c6 | CAN：CAN 2.0B 位定时与帧格式 | ESP32-C6 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（ESP32-C6-DevKitC-1 · R03-006） |
| [r03-esp32-c6-periph-007.md](./r03-esp32-c6-periph-007.md) | 外设/寄存器 | esp32-c6 | CAN：CAN 收发器待机/使能与唤醒寄存器 | ESP32-C6 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-C6-WROOM-1 · R03-007） |
| [r03-esp32-c6-periph-008.md](./r03-esp32-c6-periph-008.md) | 外设/寄存器 | esp32-c6 | I2C：I2C 控制寄存器与 START/STOP 命令序列 | ESP32-C6 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-C6-DevKitM-1 · R03-008） |
| [r03-esp32-c6-periph-009.md](./r03-esp32-c6-periph-009.md) | 外设/寄存器 | esp32-c6 | I2C：I2C 地址寄存器与读写位配置 | ESP32-C6 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-C6-MINI-1 · R03-009） |
| [r03-esp32-c6-periph-010.md](./r03-esp32-c6-periph-010.md) | 外设/寄存器 | esp32-c6 | I2C：I2C 时钟分频/时序寄存器计算 | ESP32-C6 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32-C6-WROOM-1-N8 · R03-010） |
| [r03-esp32-c6-periph-011.md](./r03-esp32-c6-periph-011.md) | 外设/寄存器 | esp32-c6 | I2C：I2C 状态寄存器与 NACK/仲裁标志 | ESP32-C6 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32-C6-DevKitC-1 · R03-011） |
| [r03-esp32-c6-periph-012.md](./r03-esp32-c6-periph-012.md) | 外设/寄存器 | esp32-c6 | I2C：I2C 中断使能、标志清除与服务函数 | ESP32-C6 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ESP32-C6-WROOM-1 · R03-012） |
| [r03-esp32-c6-periph-013.md](./r03-esp32-c6-periph-013.md) | 外设/寄存器 | esp32-c6 | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | ESP32-C6 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32-C6-DevKitM-1 · R03-013） |
| [r03-esp32-c6-periph-014.md](./r03-esp32-c6-periph-014.md) | 外设/寄存器 | esp32-c6 | I2C：I2C 时钟拉伸与超时恢复寄存器 | ESP32-C6 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（ESP32-C6-MINI-1 · R03-014） |
| [r03-esp32-c6-wiring-001.md](./r03-esp32-c6-wiring-001.md) | 模块接线 | esp32-c6 | I2C：I2C 多从机并联与地址冲突 | ESP32-C6 模块接线速查表：I2C 多从机并联与地址冲突（ESP32-C6-DevKitC-1 · R03-001） |
| [r03-esp32-c6-wiring-002.md](./r03-esp32-c6-wiring-002.md) | 模块接线 | esp32-c6 | I2C：I2C 电平转换模块 3.3V/5V 接线 | ESP32-C6 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（ESP32-C6-WROOM-1 · R03-002） |
| [r03-esp32-c6-wiring-003.md](./r03-esp32-c6-wiring-003.md) | 模块接线 | esp32-c6 | I2C：I2C 长线延长器/缓冲器接线 | ESP32-C6 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32-C6-DevKitM-1 · R03-003） |
| [r03-esp32-c6-wiring-004.md](./r03-esp32-c6-wiring-004.md) | 模块接线 | esp32-c6 | I2C：I2C 隔离器与共地处理 | ESP32-C6 模块接线速查表：I2C 隔离器与共地处理（ESP32-C6-MINI-1 · R03-004） |
| [r03-esp32-c6-wiring-005.md](./r03-esp32-c6-wiring-005.md) | 模块接线 | esp32-c6 | I2C：I2C 时钟拉伸模块与挂死恢复 | ESP32-C6 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32-C6-WROOM-1-N8 · R03-005） |
| [r03-esp32-c6-wiring-006.md](./r03-esp32-c6-wiring-006.md) | 模块接线 | esp32-c6 | I2C：I2C 上拉电阻选型与总线电容 | ESP32-C6 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32-C6-DevKitC-1 · R03-006） |
| [r03-esp32-c6-wiring-007.md](./r03-esp32-c6-wiring-007.md) | 模块接线 | esp32-c6 | I2C：I2C 逻辑分析仪抓包接线 | ESP32-C6 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32-C6-WROOM-1 · R03-007） |
| [r03-esp32-c6-wiring-008.md](./r03-esp32-c6-wiring-008.md) | 模块接线 | esp32-c6 | SPI：SPI TFT/OLED 屏模块接线 | ESP32-C6 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32-C6-DevKitM-1 · R03-008） |
| [r03-esp32-c6-wiring-009.md](./r03-esp32-c6-wiring-009.md) | 模块接线 | esp32-c6 | SPI：SPI Flash/EEPROM 模块接线 | ESP32-C6 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32-C6-MINI-1 · R03-009） |
| [r03-esp32-c6-toolchain-001.md](./r03-esp32-c6-toolchain-001.md) | 工具链命令 | esp32-c6 | SPI：SPI SDK 主机初始化与传输命令 | ESP32-C6 工具链命令速查表：SPI SDK 主机初始化与传输命令（ESP32-C6-DevKitC-1 · R03-001） |
| [r03-esp32-c6-toolchain-002.md](./r03-esp32-c6-toolchain-002.md) | 工具链命令 | esp32-c6 | SPI：SPI 逻辑分析仪模式解码命令 | ESP32-C6 工具链命令速查表：SPI 逻辑分析仪模式解码命令（ESP32-C6-WROOM-1 · R03-002） |
| [r03-esp32-c6-toolchain-003.md](./r03-esp32-c6-toolchain-003.md) | 工具链命令 | esp32-c6 | SPI：SPI Flash ID/读写擦除命令 | ESP32-C6 工具链命令速查表：SPI Flash ID/读写擦除命令（ESP32-C6-DevKitM-1 · R03-003） |
| [r03-esp32-c6-toolchain-004.md](./r03-esp32-c6-toolchain-004.md) | 工具链命令 | esp32-c6 | SPI：SPI 时钟/CS 波形与示波器测量 | ESP32-C6 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（ESP32-C6-MINI-1 · R03-004） |
| [r03-esp32-c6-toolchain-005.md](./r03-esp32-c6-toolchain-005.md) | 工具链命令 | esp32-c6 | SPI：SPI DMA 吞吐测试与性能命令 | ESP32-C6 工具链命令速查表：SPI DMA 吞吐测试与性能命令（ESP32-C6-WROOM-1-N8 · R03-005） |
| [r03-esp32-c6-toolchain-006.md](./r03-esp32-c6-toolchain-006.md) | 工具链命令 | esp32-c6 | SPI：SPI 设备树/spidev 测试命令 | ESP32-C6 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C6-DevKitC-1 · R03-006） |
| [r03-esp32-c6-toolchain-007.md](./r03-esp32-c6-toolchain-007.md) | 工具链命令 | esp32-c6 | SPI：SPI 错误日志与寄存器 dump 命令 | ESP32-C6 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C6-WROOM-1 · R03-007） |
| [r03-esp32-c6-toolchain-008.md](./r03-esp32-c6-toolchain-008.md) | 工具链命令 | esp32-c6 | UART：UART 串口工具与波特率测试命令 | ESP32-C6 工具链命令速查表：UART 串口工具与波特率测试命令（ESP32-C6-DevKitM-1 · R03-008） |
| [r03-esp32-c6-toolchain-009.md](./r03-esp32-c6-toolchain-009.md) | 工具链命令 | esp32-c6 | UART：UART 日志捕获与时间戳命令 | ESP32-C6 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C6-MINI-1 · R03-009） |
| [r03-esp32-c6-toolchain-010.md](./r03-esp32-c6-toolchain-010.md) | 工具链命令 | esp32-c6 | UART：UART 回环/收发压力测试命令 | ESP32-C6 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C6-WROOM-1-N8 · R03-010） |
| [r03-esp32-c6-error-001.md](./r03-esp32-c6-error-001.md) | 错误码 | esp32-c6 | UART：UART 溢出 ORE/接收丢失 | ESP32-C6 错误码速查表：UART 溢出 ORE/接收丢失（ESP32-C6-DevKitC-1 · R03-001） |
| [r03-esp32-c6-error-002.md](./r03-esp32-c6-error-002.md) | 错误码 | esp32-c6 | UART：UART 校验错误 PE 与配置不匹配 | ESP32-C6 错误码速查表：UART 校验错误 PE 与配置不匹配（ESP32-C6-WROOM-1 · R03-002） |
| [r03-esp32-c6-error-003.md](./r03-esp32-c6-error-003.md) | 错误码 | esp32-c6 | UART：UART 波特率误差/乱码错误 | ESP32-C6 错误码速查表：UART 波特率误差/乱码错误（ESP32-C6-DevKitM-1 · R03-003） |
| [r03-esp32-c6-error-004.md](./r03-esp32-c6-error-004.md) | 错误码 | esp32-c6 | UART：UART TX/RX 接反/未共地错误 | ESP32-C6 错误码速查表：UART TX/RX 接反/未共地错误（ESP32-C6-MINI-1 · R03-004） |
| [r03-esp32-c6-error-005.md](./r03-esp32-c6-error-005.md) | 错误码 | esp32-c6 | UART：UART 流控 CTS 阻塞/死锁 | ESP32-C6 错误码速查表：UART 流控 CTS 阻塞/死锁（ESP32-C6-WROOM-1-N8 · R03-005） |
| [r03-esp32-c6-error-006.md](./r03-esp32-c6-error-006.md) | 错误码 | esp32-c6 | UART：UART DMA+IDLE 丢帧/分包错误 | ESP32-C6 错误码速查表：UART DMA+IDLE 丢帧/分包错误（ESP32-C6-DevKitC-1 · R03-006） |
| [r03-esp32-c6-error-007.md](./r03-esp32-c6-error-007.md) | 错误码 | esp32-c6 | UART：UART RS485 方向切换丢包错误 | ESP32-C6 错误码速查表：UART RS485 方向切换丢包错误（ESP32-C6-WROOM-1 · R03-007） |
| [r03-esp32-c6-error-008.md](./r03-esp32-c6-error-008.md) | 错误码 | esp32-c6 | CAN：CAN 无 ACK/错误帧与总线关闭 | ESP32-C6 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C6-DevKitM-1 · R03-008） |
| [r03-esp32-c6-api-001.md](./r03-esp32-c6-api-001.md) | API 对照 | esp32-c6 | CAN：CAN 报文发送 API | ESP32-C6 API 对照速查表：CAN 报文发送 API（ESP32-C6-DevKitC-1 · R03-001） |
| [r03-esp32-c6-api-002.md](./r03-esp32-c6-api-002.md) | API 对照 | esp32-c6 | CAN：CAN 报文接收与过滤器 API | ESP32-C6 API 对照速查表：CAN 报文接收与过滤器 API（ESP32-C6-WROOM-1 · R03-002） |
| [r03-esp32-c6-api-003.md](./r03-esp32-c6-api-003.md) | API 对照 | esp32-c6 | CAN：CAN 中断/回调与错误处理 API | ESP32-C6 API 对照速查表：CAN 中断/回调与错误处理 API（ESP32-C6-DevKitM-1 · R03-003） |
| [r03-esp32-c6-api-004.md](./r03-esp32-c6-api-004.md) | API 对照 | esp32-c6 | CAN：CAN 错误状态/恢复 API | ESP32-C6 API 对照速查表：CAN 错误状态/恢复 API（ESP32-C6-MINI-1 · R03-004） |
| [r03-esp32-c6-api-005.md](./r03-esp32-c6-api-005.md) | API 对照 | esp32-c6 | CAN：CAN 2.0B 帧格式与发送 API | ESP32-C6 API 对照速查表：CAN 2.0B 帧格式与发送 API（ESP32-C6-WROOM-1-N8 · R03-005） |
| [r03-esp32-c6-api-006.md](./r03-esp32-c6-api-006.md) | API 对照 | esp32-c6 | CAN：CAN 收发器控制/低功耗 API | ESP32-C6 API 对照速查表：CAN 收发器控制/低功耗 API（ESP32-C6-DevKitC-1 · R03-006） |
| [r03-esp32-c6-api-007.md](./r03-esp32-c6-api-007.md) | API 对照 | esp32-c6 | CAN：CAN 不同 SDK/协议栈 API 差异 | ESP32-C6 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（ESP32-C6-WROOM-1 · R03-007） |
| [r03-esp32-c6-api-008.md](./r03-esp32-c6-api-008.md) | API 对照 | esp32-c6 | I2C：I2C 主机初始化与写寄存器 API | ESP32-C6 API 对照速查表：I2C 主机初始化与写寄存器 API（ESP32-C6-DevKitM-1 · R03-008） |
| [r03-esp32-c6-api-009.md](./r03-esp32-c6-api-009.md) | API 对照 | esp32-c6 | I2C：I2C 读寄存器/批量读写 API | ESP32-C6 API 对照速查表：I2C 读寄存器/批量读写 API（ESP32-C6-MINI-1 · R03-009） |
| [r03-esp32-c6-porting-001.md](./r03-esp32-c6-porting-001.md) | 移植/验证 | esp32-c6 | I2C：I2C 引脚/上拉/电平迁移 | ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——I2C 引脚/上拉/电平迁移（STM32F4 → ESP32-C6 · R03-001） |
| [r03-esp32-c6-porting-002.md](./r03-esp32-c6-porting-002.md) | 移植/验证 | esp32-c6 | I2C：I2C 时钟/时序与地址迁移 | ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——I2C 时钟/时序与地址迁移（ESP32-C3 → ESP32-C6 · R03-002） |
| [r03-esp32-c6-porting-003.md](./r03-esp32-c6-porting-003.md) | 移植/验证 | esp32-c6 | I2C：I2C 中断/DMA 迁移 | ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——I2C 中断/DMA 迁移（STM32F4 → ESP32-C6 · R03-003） |
| [r03-esp32-c6-porting-004.md](./r03-esp32-c6-porting-004.md) | 移植/验证 | esp32-c6 | I2C：I2C 错误码与恢复逻辑迁移 | ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——I2C 错误码与恢复逻辑迁移（RP2040 → ESP32-C6 · R03-004） |
| [r03-esp32-c6-porting-005.md](./r03-esp32-c6-porting-005.md) | 移植/验证 | esp32-c6 | I2C：I2C 从机模式迁移 | ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——I2C 从机模式迁移（ESP32-S2 → ESP32-C6 · R03-005） |
| [r03-esp32-c6-porting-006.md](./r03-esp32-c6-porting-006.md) | 移植/验证 | esp32-c6 | I2C：I2C 驱动分层与测试迁移 | ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——I2C 驱动分层与测试迁移（RP2040 → ESP32-C6 · R03-006） |
| [r03-esp32-classic-pinout-001.md](./r03-esp32-classic-pinout-001.md) | 引脚映射 | esp32-classic | I2C：I2C SDA/SCL 引脚映射与上拉位置 | ESP32 classic 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（ESP32-WROOM-32E · R03-001） |
| [r03-esp32-classic-pinout-002.md](./r03-esp32-classic-pinout-002.md) | 引脚映射 | esp32-classic | I2C：I2C 多实例引脚复用与重映射 | ESP32 classic 引脚映射速查表：I2C 多实例引脚复用与重映射（ESP32-WROVER-E · R03-002） |
| [r03-esp32-classic-pinout-003.md](./r03-esp32-classic-pinout-003.md) | 引脚映射 | esp32-classic | I2C：I2C 开漏输出与 5V 电平转换引脚 | ESP32 classic 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ESP32-DevKitC V4 · R03-003） |
| [r03-esp32-classic-pinout-004.md](./r03-esp32-classic-pinout-004.md) | 引脚映射 | esp32-classic | I2C：I2C 时钟拉伸与总线恢复引脚 | ESP32 classic 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ESP32-PICO-D4 · R03-004） |
| [r03-esp32-classic-pinout-005.md](./r03-esp32-classic-pinout-005.md) | 引脚映射 | esp32-classic | I2C：I2C 地址扫描与冲突排查引脚 | ESP32 classic 引脚映射速查表：I2C 地址扫描与冲突排查引脚（ESP32-WROOM-32UE · R03-005） |
| [r03-esp32-classic-pinout-006.md](./r03-esp32-classic-pinout-006.md) | 引脚映射 | esp32-classic | I2C：I2C 主机/从机引脚角色与地址脚 | ESP32 classic 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（ESP32-WROOM-32E · R03-006） |
| [r03-esp32-classic-pinout-007.md](./r03-esp32-classic-pinout-007.md) | 引脚映射 | esp32-classic | I2C：I2C 总线电容与上拉电阻核算 | ESP32 classic 引脚映射速查表：I2C 总线电容与上拉电阻核算（ESP32-WROVER-E · R03-007） |
| [r03-esp32-classic-pinout-008.md](./r03-esp32-classic-pinout-008.md) | 引脚映射 | esp32-classic | I2C：I2C 400kHz/1MHz 模式引脚电气 | ESP32 classic 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（ESP32-DevKitC V4 · R03-008） |
| [r03-esp32-classic-pinout-009.md](./r03-esp32-classic-pinout-009.md) | 引脚映射 | esp32-classic | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | ESP32 classic 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-PICO-D4 · R03-009） |
| [r03-esp32-classic-pinout-010.md](./r03-esp32-classic-pinout-010.md) | 引脚映射 | esp32-classic | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | ESP32 classic 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ESP32-WROOM-32UE · R03-010） |
| [r03-esp32-classic-pinout-011.md](./r03-esp32-classic-pinout-011.md) | 引脚映射 | esp32-classic | SPI：SPI 多从机 CS 引脚与片选扩展 | ESP32 classic 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（ESP32-WROOM-32E · R03-011） |
| [r03-esp32-classic-pinout-012.md](./r03-esp32-classic-pinout-012.md) | 引脚映射 | esp32-classic | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | ESP32 classic 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（ESP32-WROVER-E · R03-012） |
| [r03-esp32-classic-periph-001.md](./r03-esp32-classic-periph-001.md) | 外设/寄存器 | esp32-classic | SPI：SPI 控制寄存器 CR1/CR2 配置 | ESP32 classic 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ESP32-WROOM-32E · R03-001） |
| [r03-esp32-classic-periph-002.md](./r03-esp32-classic-periph-002.md) | 外设/寄存器 | esp32-classic | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | ESP32 classic 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ESP32-WROVER-E · R03-002） |
| [r03-esp32-classic-periph-003.md](./r03-esp32-classic-periph-003.md) | 外设/寄存器 | esp32-classic | SPI：SPI 波特率预分频与时钟模式 | ESP32 classic 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ESP32-DevKitC V4 · R03-003） |
| [r03-esp32-classic-periph-004.md](./r03-esp32-classic-periph-004.md) | 外设/寄存器 | esp32-classic | SPI：SPI 数据寄存器与 8/16 位帧 | ESP32 classic 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（ESP32-PICO-D4 · R03-004） |
| [r03-esp32-classic-periph-005.md](./r03-esp32-classic-periph-005.md) | 外设/寄存器 | esp32-classic | SPI：SPI DMA 发送/接收与中断标志 | ESP32 classic 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（ESP32-WROOM-32UE · R03-005） |
| [r03-esp32-classic-periph-006.md](./r03-esp32-classic-periph-006.md) | 外设/寄存器 | esp32-classic | SPI：SPI 片选软件/硬件管理与 MODF | ESP32 classic 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（ESP32-WROOM-32E · R03-006） |
| [r03-esp32-classic-periph-007.md](./r03-esp32-classic-periph-007.md) | 外设/寄存器 | esp32-classic | SPI：SPI CRC/校验与错误标志寄存器 | ESP32 classic 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（ESP32-WROVER-E · R03-007） |
| [r03-esp32-classic-periph-008.md](./r03-esp32-classic-periph-008.md) | 外设/寄存器 | esp32-classic | SPI：SPI 四线 QSPI 控制与地址模式 | ESP32 classic 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（ESP32-DevKitC V4 · R03-008） |
| [r03-esp32-classic-periph-009.md](./r03-esp32-classic-periph-009.md) | 外设/寄存器 | esp32-classic | UART：UART 控制寄存器与使能位配置 | ESP32 classic 外设/寄存器速查表：UART 控制寄存器与使能位配置（ESP32-PICO-D4 · R03-009） |
| [r03-esp32-classic-periph-010.md](./r03-esp32-classic-periph-010.md) | 外设/寄存器 | esp32-classic | UART：UART 波特率寄存器与误差计算 | ESP32 classic 外设/寄存器速查表：UART 波特率寄存器与误差计算（ESP32-WROOM-32UE · R03-010） |
| [r03-esp32-classic-periph-011.md](./r03-esp32-classic-periph-011.md) | 外设/寄存器 | esp32-classic | UART：UART 状态寄存器与 ORE/FE/PE 标志 | ESP32 classic 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（ESP32-WROOM-32E · R03-011） |
| [r03-esp32-classic-periph-012.md](./r03-esp32-classic-periph-012.md) | 外设/寄存器 | esp32-classic | UART：UART 中断使能与接收/发送中断 | ESP32 classic 外设/寄存器速查表：UART 中断使能与接收/发送中断（ESP32-WROVER-E · R03-012） |
| [r03-esp32-classic-wiring-001.md](./r03-esp32-classic-wiring-001.md) | 模块接线 | esp32-classic | UART：USB-TTL 串口模块接线与共地 | ESP32 classic 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32-WROOM-32E · R03-001） |
| [r03-esp32-classic-wiring-002.md](./r03-esp32-classic-wiring-002.md) | 模块接线 | esp32-classic | UART：UART GPS/蓝牙模块接线 | ESP32 classic 模块接线速查表：UART GPS/蓝牙模块接线（ESP32-WROVER-E · R03-002） |
| [r03-esp32-classic-wiring-003.md](./r03-esp32-classic-wiring-003.md) | 模块接线 | esp32-classic | UART：UART RS232 电平转换接线 | ESP32 classic 模块接线速查表：UART RS232 电平转换接线（ESP32-DevKitC V4 · R03-003） |
| [r03-esp32-classic-wiring-004.md](./r03-esp32-classic-wiring-004.md) | 模块接线 | esp32-classic | UART：UART RS485 半双工接线与终端 | ESP32 classic 模块接线速查表：UART RS485 半双工接线与终端（ESP32-PICO-D4 · R03-004） |
| [r03-esp32-classic-wiring-005.md](./r03-esp32-classic-wiring-005.md) | 模块接线 | esp32-classic | UART：UART 自动下载/一键烧录接线 | ESP32 classic 模块接线速查表：UART 自动下载/一键烧录接线（ESP32-WROOM-32UE · R03-005） |
| [r03-esp32-classic-wiring-006.md](./r03-esp32-classic-wiring-006.md) | 模块接线 | esp32-classic | UART：UART 隔离串口与浪涌保护 | ESP32 classic 模块接线速查表：UART 隔离串口与浪涌保护（ESP32-WROOM-32E · R03-006） |
| [r03-esp32-classic-wiring-007.md](./r03-esp32-classic-wiring-007.md) | 模块接线 | esp32-classic | UART：UART 逻辑分析仪解码接线 | ESP32 classic 模块接线速查表：UART 逻辑分析仪解码接线（ESP32-WROVER-E · R03-007） |
| [r03-esp32-classic-toolchain-001.md](./r03-esp32-classic-toolchain-001.md) | 工具链命令 | esp32-classic | CAN：CAN 接口配置与 bitrate 设置命令 | ESP32 classic 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（ESP32-WROOM-32E · R03-001） |
| [r03-esp32-classic-toolchain-002.md](./r03-esp32-classic-toolchain-002.md) | 工具链命令 | esp32-classic | CAN：CAN 报文收发 candump/cansend 命令 | ESP32 classic 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ESP32-WROVER-E · R03-002） |
| [r03-esp32-classic-toolchain-003.md](./r03-esp32-classic-toolchain-003.md) | 工具链命令 | esp32-classic | CAN：CAN 错误计数与状态查询命令 | ESP32 classic 工具链命令速查表：CAN 错误计数与状态查询命令（ESP32-DevKitC V4 · R03-003） |
| [r03-esp32-classic-toolchain-004.md](./r03-esp32-classic-toolchain-004.md) | 工具链命令 | esp32-classic | CAN：CAN 2.0B 配置与 mtu 设置命令 | ESP32 classic 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（ESP32-PICO-D4 · R03-004） |
| [r03-esp32-classic-toolchain-005.md](./r03-esp32-classic-toolchain-005.md) | 工具链命令 | esp32-classic | CAN：CAN 位定时/采样点计算命令 | ESP32 classic 工具链命令速查表：CAN 位定时/采样点计算命令（ESP32-WROOM-32UE · R03-005） |
| [r03-esp32-classic-toolchain-006.md](./r03-esp32-classic-toolchain-006.md) | 工具链命令 | esp32-classic | CAN：CAN 终端电阻测量与拓扑检查 | ESP32 classic 工具链命令速查表：CAN 终端电阻测量与拓扑检查（ESP32-WROOM-32E · R03-006） |
| [r03-esp32-classic-toolchain-007.md](./r03-esp32-classic-toolchain-007.md) | 工具链命令 | esp32-classic | CAN：CAN 日志回放与总线负载测试 | ESP32 classic 工具链命令速查表：CAN 日志回放与总线负载测试（ESP32-WROVER-E · R03-007） |
| [r03-esp32-classic-toolchain-008.md](./r03-esp32-classic-toolchain-008.md) | 工具链命令 | esp32-classic | CAN：CAN 固件烧录与回环测试命令 | ESP32 classic 工具链命令速查表：CAN 固件烧录与回环测试命令（ESP32-DevKitC V4 · R03-008） |
| [r03-esp32-classic-toolchain-009.md](./r03-esp32-classic-toolchain-009.md) | 工具链命令 | esp32-classic | I2C：I2C 扫描与寄存器读写命令 | ESP32 classic 工具链命令速查表：I2C 扫描与寄存器读写命令（ESP32-PICO-D4 · R03-009） |
| [r03-esp32-classic-error-001.md](./r03-esp32-classic-error-001.md) | 错误码 | esp32-classic | I2C：I2C NACK/地址无应答错误 | ESP32 classic 错误码速查表：I2C NACK/地址无应答错误（ESP32-WROOM-32E · R03-001） |
| [r03-esp32-classic-error-002.md](./r03-esp32-classic-error-002.md) | 错误码 | esp32-classic | I2C：I2C 仲裁丢失与多主冲突 | ESP32 classic 错误码速查表：I2C 仲裁丢失与多主冲突（ESP32-WROVER-E · R03-002） |
| [r03-esp32-classic-error-003.md](./r03-esp32-classic-error-003.md) | 错误码 | esp32-classic | I2C：I2C 总线忙/SCL 被拉低超时 | ESP32 classic 错误码速查表：I2C 总线忙/SCL 被拉低超时（ESP32-DevKitC V4 · R03-003） |
| [r03-esp32-classic-error-004.md](./r03-esp32-classic-error-004.md) | 错误码 | esp32-classic | I2C：I2C 时钟拉伸超时与恢复失败 | ESP32 classic 错误码速查表：I2C 时钟拉伸超时与恢复失败（ESP32-PICO-D4 · R03-004） |
| [r03-esp32-classic-error-005.md](./r03-esp32-classic-error-005.md) | 错误码 | esp32-classic | I2C：I2C FIFO 溢出/接收丢失 | ESP32 classic 错误码速查表：I2C FIFO 溢出/接收丢失（ESP32-WROOM-32UE · R03-005） |
| [r03-esp32-classic-error-006.md](./r03-esp32-classic-error-006.md) | 错误码 | esp32-classic | I2C：I2C 引脚复用/上拉导致的电平错误 | ESP32 classic 错误码速查表：I2C 引脚复用/上拉导致的电平错误（ESP32-WROOM-32E · R03-006） |
| [r03-esp32-classic-error-007.md](./r03-esp32-classic-error-007.md) | 错误码 | esp32-classic | I2C：I2C DMA/中断标志未清错误 | ESP32 classic 错误码速查表：I2C DMA/中断标志未清错误（ESP32-WROVER-E · R03-007） |
| [r03-esp32-classic-api-001.md](./r03-esp32-classic-api-001.md) | API 对照 | esp32-classic | SPI：SPI 主机初始化与模式 API | ESP32 classic API 对照速查表：SPI 主机初始化与模式 API（ESP32-WROOM-32E · R03-001） |
| [r03-esp32-classic-api-002.md](./r03-esp32-classic-api-002.md) | API 对照 | esp32-classic | SPI：SPI 阻塞发送/接收/全双工 API | ESP32 classic API 对照速查表：SPI 阻塞发送/接收/全双工 API（ESP32-WROVER-E · R03-002） |
| [r03-esp32-classic-api-003.md](./r03-esp32-classic-api-003.md) | API 对照 | esp32-classic | SPI：SPI DMA/中断传输 API | ESP32 classic API 对照速查表：SPI DMA/中断传输 API（ESP32-DevKitC V4 · R03-003） |
| [r03-esp32-classic-api-004.md](./r03-esp32-classic-api-004.md) | API 对照 | esp32-classic | SPI：SPI 多从机设备添加/片选 API | ESP32 classic API 对照速查表：SPI 多从机设备添加/片选 API（ESP32-PICO-D4 · R03-004） |
| [r03-esp32-classic-api-005.md](./r03-esp32-classic-api-005.md) | API 对照 | esp32-classic | SPI：SPI 传输超时/错误处理 API | ESP32 classic API 对照速查表：SPI 传输超时/错误处理 API（ESP32-WROOM-32UE · R03-005） |
| [r03-esp32-classic-api-006.md](./r03-esp32-classic-api-006.md) | API 对照 | esp32-classic | SPI：SPI QSPI/四线模式 API | ESP32 classic API 对照速查表：SPI QSPI/四线模式 API（ESP32-WROOM-32E · R03-006） |
| [r03-esp32-classic-api-007.md](./r03-esp32-classic-api-007.md) | API 对照 | esp32-classic | SPI：SPI 从机模式 API | ESP32 classic API 对照速查表：SPI 从机模式 API（ESP32-WROVER-E · R03-007） |
| [r03-esp32-classic-porting-001.md](./r03-esp32-classic-porting-001.md) | 移植/验证 | esp32-classic | UART：UART 初始化/波特率迁移 | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——UART 初始化/波特率迁移（STM32F4 → ESP32 classic · R03-001） |
| [r03-esp32-classic-porting-002.md](./r03-esp32-classic-porting-002.md) | 移植/验证 | esp32-classic | UART：UART 引脚/流控迁移 | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——UART 引脚/流控迁移（RP2040 → ESP32 classic · R03-002） |
| [r03-esp32-classic-porting-003.md](./r03-esp32-classic-porting-003.md) | 移植/验证 | esp32-classic | UART：UART 中断/DMA/IDLE 迁移 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——UART 中断/DMA/IDLE 迁移（ESP32-S3 → ESP32 classic · R03-003） |
| [r03-esp32-classic-porting-004.md](./r03-esp32-classic-porting-004.md) | 移植/验证 | esp32-classic | UART：UART RS485 方向控制迁移 | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——UART RS485 方向控制迁移（STM32F4 → ESP32 classic · R03-004） |
| [r03-esp32-classic-porting-005.md](./r03-esp32-classic-porting-005.md) | 移植/验证 | esp32-classic | UART：UART 错误回调迁移 | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——UART 错误回调迁移（RP2040 → ESP32 classic · R03-005） |
| [r03-esp32-classic-porting-006.md](./r03-esp32-classic-porting-006.md) | 移植/验证 | esp32-classic | UART：UART 日志/协议栈迁移 | ESP32 classic 移植/验证速查表：从 ESP32-C6 迁到 ESP32 classic——UART 日志/协议栈迁移（ESP32-C6 → ESP32 classic · R03-006） |
| [r03-esp32-cross-pinout-001.md](./r03-esp32-cross-pinout-001.md) | 引脚映射 | esp32-cross | I2C：I2C 400kHz/1MHz 模式引脚电气 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（ESP32 classic ↔ ESP32-S2 · R03-001） |
| [r03-esp32-cross-pinout-002.md](./r03-esp32-cross-pinout-002.md) | 引脚映射 | esp32-cross | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32 classic ↔ ESP32-S3 · R03-002） |
| [r03-esp32-cross-pinout-003.md](./r03-esp32-cross-pinout-003.md) | 引脚映射 | esp32-cross | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ESP32 classic ↔ ESP32-C3 · R03-003） |
| [r03-esp32-cross-pinout-004.md](./r03-esp32-cross-pinout-004.md) | 引脚映射 | esp32-cross | SPI：SPI 多从机 CS 引脚与片选扩展 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（ESP32 classic ↔ ESP32-C6 · R03-004） |
| [r03-esp32-cross-pinout-005.md](./r03-esp32-cross-pinout-005.md) | 引脚映射 | esp32-cross | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-005） |
| [r03-esp32-cross-pinout-006.md](./r03-esp32-cross-pinout-006.md) | 引脚映射 | esp32-cross | SPI：SPI DMA 通道与引脚复用 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：SPI DMA 通道与引脚复用（ESP32-S2 ↔ ESP32-S3 · R03-006） |
| [r03-esp32-cross-periph-001.md](./r03-esp32-cross-periph-001.md) | 外设/寄存器 | esp32-cross | SPI：SPI 四线 QSPI 控制与地址模式 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（ESP32 classic ↔ ESP32-C3 · R03-001） |
| [r03-esp32-cross-periph-002.md](./r03-esp32-cross-periph-002.md) | 外设/寄存器 | esp32-cross | UART：UART 控制寄存器与使能位配置 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：UART 控制寄存器与使能位配置（ESP32 classic ↔ ESP32-C6 · R03-002） |
| [r03-esp32-cross-periph-003.md](./r03-esp32-cross-periph-003.md) | 外设/寄存器 | esp32-cross | UART：UART 波特率寄存器与误差计算 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：UART 波特率寄存器与误差计算（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-003） |
| [r03-esp32-cross-periph-004.md](./r03-esp32-cross-periph-004.md) | 外设/寄存器 | esp32-cross | UART：UART 状态寄存器与 ORE/FE/PE 标志 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（ESP32-S2 ↔ ESP32-S3 · R03-004） |
| [r03-esp32-cross-periph-005.md](./r03-esp32-cross-periph-005.md) | 外设/寄存器 | esp32-cross | UART：UART 中断使能与接收/发送中断 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：UART 中断使能与接收/发送中断（ESP32-S2 ↔ ESP32-C3 · R03-005） |
| [r03-esp32-cross-periph-006.md](./r03-esp32-cross-periph-006.md) | 外设/寄存器 | esp32-cross | UART：UART DMA 与 IDLE 断帧寄存器 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（ESP32-S2 ↔ ESP32-C6 · R03-006） |
| [r03-esp32-cross-wiring-001.md](./r03-esp32-cross-wiring-001.md) | 模块接线 | esp32-cross | UART：UART 多机通信与地址接线 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：UART 多机通信与地址接线（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-001） |
| [r03-esp32-cross-wiring-002.md](./r03-esp32-cross-wiring-002.md) | 模块接线 | esp32-cross | CAN：CAN 收发器模块与 120Ω 终端 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：CAN 收发器模块与 120Ω 终端（ESP32-S2 ↔ ESP32-S3 · R03-002） |
| [r03-esp32-cross-wiring-003.md](./r03-esp32-cross-wiring-003.md) | 模块接线 | esp32-cross | CAN：CAN/CAN FD 收发器与分裂终端接线 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（ESP32-S2 ↔ ESP32-C3 · R03-003） |
| [r03-esp32-cross-toolchain-001.md](./r03-esp32-cross-toolchain-001.md) | 工具链命令 | esp32-cross | CAN：CAN 固件烧录与回环测试命令 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 工具链命令速查表：CAN 固件烧录与回环测试命令（ESP32-S2 ↔ ESP32-C3 · R03-001） |
| [r03-esp32-cross-toolchain-002.md](./r03-esp32-cross-toolchain-002.md) | 工具链命令 | esp32-cross | I2C：I2C 扫描与寄存器读写命令 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 工具链命令速查表：I2C 扫描与寄存器读写命令（ESP32-S2 ↔ ESP32-C6 · R03-002） |
| [r03-esp32-cross-toolchain-003.md](./r03-esp32-cross-toolchain-003.md) | 工具链命令 | esp32-cross | I2C：I2C SDK 初始化与设备探测命令 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 工具链命令速查表：I2C SDK 初始化与设备探测命令（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R03-003） |
| [r03-esp32-cross-toolchain-004.md](./r03-esp32-cross-toolchain-004.md) | 工具链命令 | esp32-cross | I2C：I2C 时钟/上拉测量与波形捕获 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（ESP32-S3 ↔ ESP32-C3 · R03-004） |
| [r03-esp32-cross-error-001.md](./r03-esp32-cross-error-001.md) | 错误码 | esp32-cross | I2C：I2C 电平/ESD 导致的随机错误 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C 电平/ESD 导致的随机错误（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R03-001） |
| [r03-esp32-cross-error-002.md](./r03-esp32-cross-error-002.md) | 错误码 | esp32-cross | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（ESP32-S3 ↔ ESP32-C3 · R03-002） |
| [r03-esp32-cross-error-003.md](./r03-esp32-cross-error-003.md) | 错误码 | esp32-cross | SPI：SPI 片选 CS 错误与 MODF | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：SPI 片选 CS 错误与 MODF（ESP32-S3 ↔ ESP32-C6 · R03-003） |
| [r03-esp32-cross-error-004.md](./r03-esp32-cross-error-004.md) | 错误码 | esp32-cross | SPI：SPI 时钟过高/走线导致的误码 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：SPI 时钟过高/走线导致的误码（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R03-004） |
| [r03-esp32-cross-api-001.md](./r03-esp32-cross-api-001.md) | API 对照 | esp32-cross | SPI：SPI 不同 SDK 版本 API 差异 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：SPI 不同 SDK 版本 API 差异（ESP32-S3 ↔ ESP32-C6 · R03-001） |
| [r03-esp32-cross-api-002.md](./r03-esp32-cross-api-002.md) | API 对照 | esp32-cross | UART：UART 初始化与引脚配置 API | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化与引脚配置 API（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R03-002） |
| [r03-esp32-cross-api-003.md](./r03-esp32-cross-api-003.md) | API 对照 | esp32-cross | UART：UART 轮询/中断收发 API | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：UART 轮询/中断收发 API（ESP32-C3 ↔ ESP32-C6 · R03-003） |
| [r03-esp32-cross-api-004.md](./r03-esp32-cross-api-004.md) | API 对照 | esp32-cross | UART：UART DMA 收发与空闲检测 API | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART DMA 收发与空闲检测 API（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R03-004） |
| [r03-esp32-cross-porting-001.md](./r03-esp32-cross-porting-001.md) | 移植/验证 | esp32-cross | UART：UART 低功耗/LPUART 迁移 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——UART 低功耗/LPUART 迁移（ESP32-C3 ↔ ESP32-C6 · R03-001） |
| [r03-esp32-cross-porting-002.md](./r03-esp32-cross-porting-002.md) | 移植/验证 | esp32-cross | CAN：CAN 控制器/BTR 位定时迁移 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——CAN 控制器/BTR 位定时迁移（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R03-002） |
| [r03-esp32-cross-porting-003.md](./r03-esp32-cross-porting-003.md) | 移植/验证 | esp32-cross | CAN：CAN 过滤器/邮箱/FIFO 迁移 | ESP32 家族跨型号｜ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C2/C5/C61/H2/P4——CAN 过滤器/邮箱/FIFO 迁移（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 · R03-003） |
| [r03-esp32-others-pinout-001.md](./r03-esp32-others-pinout-001.md) | 引脚映射 | esp32-others | UART：UART 波特率误差与晶振时钟引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-C2-DevKitM-1 · R03-001） |
| [r03-esp32-others-pinout-002.md](./r03-esp32-others-pinout-002.md) | 引脚映射 | esp32-others | CAN：CAN TX/RX 收发器引脚与终端电阻 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-C5-DevKitC-1 · R03-002） |
| [r03-esp32-others-pinout-003.md](./r03-esp32-others-pinout-003.md) | 引脚映射 | esp32-others | CAN：CAN 2.0B 收发器与 120Ω 终端引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（ESP32-C61-DevKitC-1 · R03-003） |
| [r03-esp32-others-pinout-004.md](./r03-esp32-others-pinout-004.md) | 引脚映射 | esp32-others | CAN：CAN 隔离收发器与共模电感引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ESP32-H2-DevKitM-1 · R03-004） |
| [r03-esp32-others-pinout-005.md](./r03-esp32-others-pinout-005.md) | 引脚映射 | esp32-others | CAN：CAN 位定时与采样点时钟源引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-P4-Function-EV-Board · R03-005） |
| [r03-esp32-others-pinout-006.md](./r03-esp32-others-pinout-006.md) | 引脚映射 | esp32-others | CAN：CAN 过滤器与接收引脚复用 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-C2-DevKitM-1 · R03-006） |
| [r03-esp32-others-pinout-007.md](./r03-esp32-others-pinout-007.md) | 引脚映射 | esp32-others | CAN：CAN 低功耗唤醒与待机控制引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ESP32-C5-DevKitC-1 · R03-007） |
| [r03-esp32-others-pinout-008.md](./r03-esp32-others-pinout-008.md) | 引脚映射 | esp32-others | CAN：CAN 总线拓扑、分支长度与终端测量 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ESP32-C61-DevKitC-1 · R03-008） |
| [r03-esp32-others-pinout-009.md](./r03-esp32-others-pinout-009.md) | 引脚映射 | esp32-others | CAN：CAN 错误帧与总线故障引脚排查 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ESP32-H2-DevKitM-1 · R03-009） |
| [r03-esp32-others-pinout-010.md](./r03-esp32-others-pinout-010.md) | 引脚映射 | esp32-others | I2C：I2C SDA/SCL 引脚映射与上拉位置 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（ESP32-P4-Function-EV-Board · R03-010） |
| [r03-esp32-others-pinout-011.md](./r03-esp32-others-pinout-011.md) | 引脚映射 | esp32-others | I2C：I2C 多实例引脚复用与重映射 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 多实例引脚复用与重映射（ESP32-C2-DevKitM-1 · R03-011） |
| [r03-esp32-others-pinout-012.md](./r03-esp32-others-pinout-012.md) | 引脚映射 | esp32-others | I2C：I2C 开漏输出与 5V 电平转换引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ESP32-C5-DevKitC-1 · R03-012） |
| [r03-esp32-others-pinout-013.md](./r03-esp32-others-pinout-013.md) | 引脚映射 | esp32-others | I2C：I2C 时钟拉伸与总线恢复引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ESP32-C61-DevKitC-1 · R03-013） |
| [r03-esp32-others-pinout-014.md](./r03-esp32-others-pinout-014.md) | 引脚映射 | esp32-others | I2C：I2C 地址扫描与冲突排查引脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（ESP32-H2-DevKitM-1 · R03-014） |
| [r03-esp32-others-pinout-015.md](./r03-esp32-others-pinout-015.md) | 引脚映射 | esp32-others | I2C：I2C 主机/从机引脚角色与地址脚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（ESP32-P4-Function-EV-Board · R03-015） |
| [r03-esp32-others-pinout-016.md](./r03-esp32-others-pinout-016.md) | 引脚映射 | esp32-others | I2C：I2C 总线电容与上拉电阻核算 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 总线电容与上拉电阻核算（ESP32-C2-DevKitM-1 · R03-016） |
| [r03-esp32-others-pinout-017.md](./r03-esp32-others-pinout-017.md) | 引脚映射 | esp32-others | I2C：I2C 400kHz/1MHz 模式引脚电气 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（ESP32-C5-DevKitC-1 · R03-017） |
| [r03-esp32-others-pinout-018.md](./r03-esp32-others-pinout-018.md) | 引脚映射 | esp32-others | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-C61-DevKitC-1 · R03-018） |
| [r03-esp32-others-periph-001.md](./r03-esp32-others-periph-001.md) | 外设/寄存器 | esp32-others | CAN：CAN 收发器待机/使能与唤醒寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-C2-DevKitM-1 · R03-001） |
| [r03-esp32-others-periph-002.md](./r03-esp32-others-periph-002.md) | 外设/寄存器 | esp32-others | I2C：I2C 控制寄存器与 START/STOP 命令序列 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-C5-DevKitC-1 · R03-002） |
| [r03-esp32-others-periph-003.md](./r03-esp32-others-periph-003.md) | 外设/寄存器 | esp32-others | I2C：I2C 地址寄存器与读写位配置 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-C61-DevKitC-1 · R03-003） |
| [r03-esp32-others-periph-004.md](./r03-esp32-others-periph-004.md) | 外设/寄存器 | esp32-others | I2C：I2C 时钟分频/时序寄存器计算 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32-H2-DevKitM-1 · R03-004） |
| [r03-esp32-others-periph-005.md](./r03-esp32-others-periph-005.md) | 外设/寄存器 | esp32-others | I2C：I2C 状态寄存器与 NACK/仲裁标志 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32-P4-Function-EV-Board · R03-005） |
| [r03-esp32-others-periph-006.md](./r03-esp32-others-periph-006.md) | 外设/寄存器 | esp32-others | I2C：I2C 中断使能、标志清除与服务函数 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（ESP32-C2-DevKitM-1 · R03-006） |
| [r03-esp32-others-periph-007.md](./r03-esp32-others-periph-007.md) | 外设/寄存器 | esp32-others | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32-C5-DevKitC-1 · R03-007） |
| [r03-esp32-others-periph-008.md](./r03-esp32-others-periph-008.md) | 外设/寄存器 | esp32-others | I2C：I2C 时钟拉伸与超时恢复寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（ESP32-C61-DevKitC-1 · R03-008） |
| [r03-esp32-others-periph-009.md](./r03-esp32-others-periph-009.md) | 外设/寄存器 | esp32-others | I2C：I2C 从机地址过滤与双地址配置 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ESP32-H2-DevKitM-1 · R03-009） |
| [r03-esp32-others-periph-010.md](./r03-esp32-others-periph-010.md) | 外设/寄存器 | esp32-others | SPI：SPI 控制寄存器 CR1/CR2 配置 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ESP32-P4-Function-EV-Board · R03-010） |
| [r03-esp32-others-periph-011.md](./r03-esp32-others-periph-011.md) | 外设/寄存器 | esp32-others | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ESP32-C2-DevKitM-1 · R03-011） |
| [r03-esp32-others-periph-012.md](./r03-esp32-others-periph-012.md) | 外设/寄存器 | esp32-others | SPI：SPI 波特率预分频与时钟模式 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ESP32-C5-DevKitC-1 · R03-012） |
| [r03-esp32-others-periph-013.md](./r03-esp32-others-periph-013.md) | 外设/寄存器 | esp32-others | SPI：SPI 数据寄存器与 8/16 位帧 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（ESP32-C61-DevKitC-1 · R03-013） |
| [r03-esp32-others-periph-014.md](./r03-esp32-others-periph-014.md) | 外设/寄存器 | esp32-others | SPI：SPI DMA 发送/接收与中断标志 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（ESP32-H2-DevKitM-1 · R03-014） |
| [r03-esp32-others-periph-015.md](./r03-esp32-others-periph-015.md) | 外设/寄存器 | esp32-others | SPI：SPI 片选软件/硬件管理与 MODF | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（ESP32-P4-Function-EV-Board · R03-015） |
| [r03-esp32-others-periph-016.md](./r03-esp32-others-periph-016.md) | 外设/寄存器 | esp32-others | SPI：SPI CRC/校验与错误标志寄存器 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（ESP32-C2-DevKitM-1 · R03-016） |
| [r03-esp32-others-periph-017.md](./r03-esp32-others-periph-017.md) | 外设/寄存器 | esp32-others | SPI：SPI 四线 QSPI 控制与地址模式 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（ESP32-C5-DevKitC-1 · R03-017） |
| [r03-esp32-others-periph-018.md](./r03-esp32-others-periph-018.md) | 外设/寄存器 | esp32-others | UART：UART 控制寄存器与使能位配置 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：UART 控制寄存器与使能位配置（ESP32-C61-DevKitC-1 · R03-018） |
| [r03-esp32-others-wiring-001.md](./r03-esp32-others-wiring-001.md) | 模块接线 | esp32-others | I2C：I2C 逻辑分析仪抓包接线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32-C2-DevKitM-1 · R03-001） |
| [r03-esp32-others-wiring-002.md](./r03-esp32-others-wiring-002.md) | 模块接线 | esp32-others | SPI：SPI TFT/OLED 屏模块接线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32-C5-DevKitC-1 · R03-002） |
| [r03-esp32-others-wiring-003.md](./r03-esp32-others-wiring-003.md) | 模块接线 | esp32-others | SPI：SPI Flash/EEPROM 模块接线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32-C61-DevKitC-1 · R03-003） |
| [r03-esp32-others-wiring-004.md](./r03-esp32-others-wiring-004.md) | 模块接线 | esp32-others | SPI：SPI 多从机片选与共用总线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 多从机片选与共用总线（ESP32-H2-DevKitM-1 · R03-004） |
| [r03-esp32-others-wiring-005.md](./r03-esp32-others-wiring-005.md) | 模块接线 | esp32-others | SPI：SPI 电平转换与串联电阻接线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 电平转换与串联电阻接线（ESP32-P4-Function-EV-Board · R03-005） |
| [r03-esp32-others-wiring-006.md](./r03-esp32-others-wiring-006.md) | 模块接线 | esp32-others | SPI：SPI 逻辑分析仪与示波器接线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 逻辑分析仪与示波器接线（ESP32-C2-DevKitM-1 · R03-006） |
| [r03-esp32-others-wiring-007.md](./r03-esp32-others-wiring-007.md) | 模块接线 | esp32-others | SPI：SPI 长线/背板与时钟完整性 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32-C5-DevKitC-1 · R03-007） |
| [r03-esp32-others-wiring-008.md](./r03-esp32-others-wiring-008.md) | 模块接线 | esp32-others | SPI：SPI 移位寄存器/数码管扩展接线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 移位寄存器/数码管扩展接线（ESP32-C61-DevKitC-1 · R03-008） |
| [r03-esp32-others-wiring-009.md](./r03-esp32-others-wiring-009.md) | 模块接线 | esp32-others | SPI：SPI SD 卡模块接线与电平 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI SD 卡模块接线与电平（ESP32-H2-DevKitM-1 · R03-009） |
| [r03-esp32-others-wiring-010.md](./r03-esp32-others-wiring-010.md) | 模块接线 | esp32-others | UART：USB-TTL 串口模块接线与共地 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32-P4-Function-EV-Board · R03-010） |
| [r03-esp32-others-wiring-011.md](./r03-esp32-others-wiring-011.md) | 模块接线 | esp32-others | UART：UART GPS/蓝牙模块接线 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：UART GPS/蓝牙模块接线（ESP32-C2-DevKitM-1 · R03-011） |
| [r03-esp32-others-toolchain-001.md](./r03-esp32-others-toolchain-001.md) | 工具链命令 | esp32-others | SPI：SPI 错误日志与寄存器 dump 命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C2-DevKitM-1 · R03-001） |
| [r03-esp32-others-toolchain-002.md](./r03-esp32-others-toolchain-002.md) | 工具链命令 | esp32-others | UART：UART 串口工具与波特率测试命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART 串口工具与波特率测试命令（ESP32-C5-DevKitC-1 · R03-002） |
| [r03-esp32-others-toolchain-003.md](./r03-esp32-others-toolchain-003.md) | 工具链命令 | esp32-others | UART：UART 日志捕获与时间戳命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C61-DevKitC-1 · R03-003） |
| [r03-esp32-others-toolchain-004.md](./r03-esp32-others-toolchain-004.md) | 工具链命令 | esp32-others | UART：UART 回环/收发压力测试命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-H2-DevKitM-1 · R03-004） |
| [r03-esp32-others-toolchain-005.md](./r03-esp32-others-toolchain-005.md) | 工具链命令 | esp32-others | UART：UART RS485 方向切换测试命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART RS485 方向切换测试命令（ESP32-P4-Function-EV-Board · R03-005） |
| [r03-esp32-others-toolchain-006.md](./r03-esp32-others-toolchain-006.md) | 工具链命令 | esp32-others | UART：UART DMA/中断吞吐测试命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART DMA/中断吞吐测试命令（ESP32-C2-DevKitM-1 · R03-006） |
| [r03-esp32-others-toolchain-007.md](./r03-esp32-others-toolchain-007.md) | 工具链命令 | esp32-others | UART：UART 固件烧录与自动下载命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART 固件烧录与自动下载命令（ESP32-C5-DevKitC-1 · R03-007） |
| [r03-esp32-others-toolchain-008.md](./r03-esp32-others-toolchain-008.md) | 工具链命令 | esp32-others | UART：UART 线序/电平测量命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART 线序/电平测量命令（ESP32-C61-DevKitC-1 · R03-008） |
| [r03-esp32-others-toolchain-009.md](./r03-esp32-others-toolchain-009.md) | 工具链命令 | esp32-others | UART：UART 协议解析与校验脚本命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART 协议解析与校验脚本命令（ESP32-H2-DevKitM-1 · R03-009） |
| [r03-esp32-others-toolchain-010.md](./r03-esp32-others-toolchain-010.md) | 工具链命令 | esp32-others | CAN：CAN 接口配置与 bitrate 设置命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（ESP32-P4-Function-EV-Board · R03-010） |
| [r03-esp32-others-toolchain-011.md](./r03-esp32-others-toolchain-011.md) | 工具链命令 | esp32-others | CAN：CAN 报文收发 candump/cansend 命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ESP32-C2-DevKitM-1 · R03-011） |
| [r03-esp32-others-toolchain-012.md](./r03-esp32-others-toolchain-012.md) | 工具链命令 | esp32-others | CAN：CAN 错误计数与状态查询命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：CAN 错误计数与状态查询命令（ESP32-C5-DevKitC-1 · R03-012） |
| [r03-esp32-others-toolchain-013.md](./r03-esp32-others-toolchain-013.md) | 工具链命令 | esp32-others | CAN：CAN 2.0B 配置与 mtu 设置命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（ESP32-C61-DevKitC-1 · R03-013） |
| [r03-esp32-others-toolchain-014.md](./r03-esp32-others-toolchain-014.md) | 工具链命令 | esp32-others | CAN：CAN 位定时/采样点计算命令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：CAN 位定时/采样点计算命令（ESP32-H2-DevKitM-1 · R03-014） |
| [r03-esp32-others-error-001.md](./r03-esp32-others-error-001.md) | 错误码 | esp32-others | UART：UART RS485 方向切换丢包错误 | ESP32-C2/C5/C61/H2/P4 错误码速查表：UART RS485 方向切换丢包错误（ESP32-C2-DevKitM-1 · R03-001） |
| [r03-esp32-others-error-002.md](./r03-esp32-others-error-002.md) | 错误码 | esp32-others | CAN：CAN 无 ACK/错误帧与总线关闭 | ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C5-DevKitC-1 · R03-002） |
| [r03-esp32-others-error-003.md](./r03-esp32-others-error-003.md) | 错误码 | esp32-others | CAN：CAN 终端缺失与反射错误 | ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 终端缺失与反射错误（ESP32-C61-DevKitC-1 · R03-003） |
| [r03-esp32-others-error-004.md](./r03-esp32-others-error-004.md) | 错误码 | esp32-others | CAN：CAN 位定时/采样点不匹配错误 | ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 位定时/采样点不匹配错误（ESP32-H2-DevKitM-1 · R03-004） |
| [r03-esp32-others-error-005.md](./r03-esp32-others-error-005.md) | 错误码 | esp32-others | CAN：CAN 波特率不匹配与错误被动 | ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 波特率不匹配与错误被动（ESP32-P4-Function-EV-Board · R03-005） |
| [r03-esp32-others-error-006.md](./r03-esp32-others-error-006.md) | 错误码 | esp32-others | CAN：CAN 过滤器/FIFO 溢出丢帧 | ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（ESP32-C2-DevKitM-1 · R03-006） |
| [r03-esp32-others-error-007.md](./r03-esp32-others-error-007.md) | 错误码 | esp32-others | CAN：CAN 仲裁丢失与优先级反转 | ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 仲裁丢失与优先级反转（ESP32-C5-DevKitC-1 · R03-007） |
| [r03-esp32-others-error-008.md](./r03-esp32-others-error-008.md) | 错误码 | esp32-others | CAN：CAN 收发器待机/电平错误 | ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 收发器待机/电平错误（ESP32-C61-DevKitC-1 · R03-008） |
| [r03-esp32-others-error-009.md](./r03-esp32-others-error-009.md) | 错误码 | esp32-others | CAN：CAN 隔离器/共模干扰错误 | ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 隔离器/共模干扰错误（ESP32-H2-DevKitM-1 · R03-009） |
| [r03-esp32-others-error-010.md](./r03-esp32-others-error-010.md) | 错误码 | esp32-others | I2C：I2C NACK/地址无应答错误 | ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C NACK/地址无应答错误（ESP32-P4-Function-EV-Board · R03-010） |
| [r03-esp32-others-error-011.md](./r03-esp32-others-error-011.md) | 错误码 | esp32-others | I2C：I2C 仲裁丢失与多主冲突 | ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C 仲裁丢失与多主冲突（ESP32-C2-DevKitM-1 · R03-011） |
| [r03-esp32-others-api-001.md](./r03-esp32-others-api-001.md) | API 对照 | esp32-others | CAN：CAN 不同 SDK/协议栈 API 差异 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（ESP32-C2-DevKitM-1 · R03-001） |
| [r03-esp32-others-api-002.md](./r03-esp32-others-api-002.md) | API 对照 | esp32-others | I2C：I2C 主机初始化与写寄存器 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 主机初始化与写寄存器 API（ESP32-C5-DevKitC-1 · R03-002） |
| [r03-esp32-others-api-003.md](./r03-esp32-others-api-003.md) | API 对照 | esp32-others | I2C：I2C 读寄存器/批量读写 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 读寄存器/批量读写 API（ESP32-C61-DevKitC-1 · R03-003） |
| [r03-esp32-others-api-004.md](./r03-esp32-others-api-004.md) | API 对照 | esp32-others | I2C：I2C 设备探测/地址扫描 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 设备探测/地址扫描 API（ESP32-H2-DevKitM-1 · R03-004） |
| [r03-esp32-others-api-005.md](./r03-esp32-others-api-005.md) | API 对照 | esp32-others | I2C：I2C 中断/回调与异步传输 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 中断/回调与异步传输 API（ESP32-P4-Function-EV-Board · R03-005） |
| [r03-esp32-others-api-006.md](./r03-esp32-others-api-006.md) | API 对照 | esp32-others | I2C：I2C DMA 传输与超时 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C DMA 传输与超时 API（ESP32-C2-DevKitM-1 · R03-006） |
| [r03-esp32-others-api-007.md](./r03-esp32-others-api-007.md) | API 对照 | esp32-others | I2C：I2C 从机模式与回调 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 从机模式与回调 API（ESP32-C5-DevKitC-1 · R03-007） |
| [r03-esp32-others-api-008.md](./r03-esp32-others-api-008.md) | API 对照 | esp32-others | I2C：I2C 总线复位/错误恢复 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 总线复位/错误恢复 API（ESP32-C61-DevKitC-1 · R03-008） |
| [r03-esp32-others-api-009.md](./r03-esp32-others-api-009.md) | API 对照 | esp32-others | I2C：I2C 不同 SDK 版本 API 差异 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 不同 SDK 版本 API 差异（ESP32-H2-DevKitM-1 · R03-009） |
| [r03-esp32-others-api-010.md](./r03-esp32-others-api-010.md) | API 对照 | esp32-others | SPI：SPI 主机初始化与模式 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：SPI 主机初始化与模式 API（ESP32-P4-Function-EV-Board · R03-010） |
| [r03-esp32-others-api-011.md](./r03-esp32-others-api-011.md) | API 对照 | esp32-others | SPI：SPI 阻塞发送/接收/全双工 API | ESP32-C2/C5/C61/H2/P4 API 对照速查表：SPI 阻塞发送/接收/全双工 API（ESP32-C2-DevKitM-1 · R03-011） |
| [r03-esp32-others-porting-001.md](./r03-esp32-others-porting-001.md) | 移植/验证 | esp32-others | I2C：I2C 多从机/总线拓扑迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——I2C 多从机/总线拓扑迁移（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R03-001） |
| [r03-esp32-others-porting-002.md](./r03-esp32-others-porting-002.md) | 移植/验证 | esp32-others | SPI：SPI 主机/模式配置迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——SPI 主机/模式配置迁移（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R03-002） |
| [r03-esp32-others-porting-003.md](./r03-esp32-others-porting-003.md) | 移植/验证 | esp32-others | SPI：SPI 引脚/CS/电平迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——SPI 引脚/CS/电平迁移（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R03-003） |
| [r03-esp32-others-porting-004.md](./r03-esp32-others-porting-004.md) | 移植/验证 | esp32-others | SPI：SPI 时钟/CPOL/CPHA 迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C2/C5/C61/H2/P4——SPI 时钟/CPOL/CPHA 迁移（ESP32-S3 → ESP32-C2/C5/C61/H2/P4 · R03-004） |
| [r03-esp32-others-porting-005.md](./r03-esp32-others-porting-005.md) | 移植/验证 | esp32-others | SPI：SPI DMA/中断迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——SPI DMA/中断迁移（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R03-005） |
| [r03-esp32-others-porting-006.md](./r03-esp32-others-porting-006.md) | 移植/验证 | esp32-others | SPI：SPI 多从机/设备模型迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——SPI 多从机/设备模型迁移（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R03-006） |
| [r03-esp32-others-porting-007.md](./r03-esp32-others-porting-007.md) | 移植/验证 | esp32-others | SPI：SPI Flash/屏驱动迁移 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——SPI Flash/屏驱动迁移（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R03-007） |
| [r03-esp32-s2-pinout-001.md](./r03-esp32-s2-pinout-001.md) | 引脚映射 | esp32-s2 | SPI：SPI 菊花链与移位寄存器接线引脚 | ESP32-S2 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（ESP32-S2-WROVER · R03-001） |
| [r03-esp32-s2-pinout-002.md](./r03-esp32-s2-pinout-002.md) | 引脚映射 | esp32-s2 | UART：UART TX/RX 交叉与调试串口引脚 | ESP32-S2 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（ESP32-S2-Saola-1 · R03-002） |
| [r03-esp32-s2-pinout-003.md](./r03-esp32-s2-pinout-003.md) | 引脚映射 | esp32-s2 | UART：UART RTS/CTS 硬件流控引脚 | ESP32-S2 引脚映射速查表：UART RTS/CTS 硬件流控引脚（ESP32-S2-DevKitM-1 · R03-003） |
| [r03-esp32-s2-pinout-004.md](./r03-esp32-s2-pinout-004.md) | 引脚映射 | esp32-s2 | UART：UART RS232/RS485 收发器与方向引脚 | ESP32-S2 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（ESP32-S2-MINI-1 · R03-004） |
| [r03-esp32-s2-pinout-005.md](./r03-esp32-s2-pinout-005.md) | 引脚映射 | esp32-s2 | UART：UART 自动下载与 BOOT 控制引脚 | ESP32-S2 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（ESP32-S2-Kaluga-1 · R03-005） |
| [r03-esp32-s2-pinout-006.md](./r03-esp32-s2-pinout-006.md) | 引脚映射 | esp32-s2 | UART：LPUART/低功耗串口引脚与唤醒 | ESP32-S2 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（ESP32-S2-WROVER · R03-006） |
| [r03-esp32-s2-pinout-007.md](./r03-esp32-s2-pinout-007.md) | 引脚映射 | esp32-s2 | UART：UART 多实例复用与引脚重映射 | ESP32-S2 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-S2-Saola-1 · R03-007） |
| [r03-esp32-s2-pinout-008.md](./r03-esp32-s2-pinout-008.md) | 引脚映射 | esp32-s2 | UART：UART 隔离/浪涌保护与共地引脚 | ESP32-S2 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S2-DevKitM-1 · R03-008） |
| [r03-esp32-s2-pinout-009.md](./r03-esp32-s2-pinout-009.md) | 引脚映射 | esp32-s2 | UART：UART 波特率误差与晶振时钟引脚 | ESP32-S2 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S2-MINI-1 · R03-009） |
| [r03-esp32-s2-periph-001.md](./r03-esp32-s2-periph-001.md) | 外设/寄存器 | esp32-s2 | UART：LPUART 低功耗时钟与唤醒寄存器 | ESP32-S2 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（ESP32-S2-WROVER · R03-001） |
| [r03-esp32-s2-periph-002.md](./r03-esp32-s2-periph-002.md) | 外设/寄存器 | esp32-s2 | CAN：CAN 模式寄存器与初始化/正常模式 | ESP32-S2 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（ESP32-S2-Saola-1 · R03-002） |
| [r03-esp32-s2-periph-003.md](./r03-esp32-s2-periph-003.md) | 外设/寄存器 | esp32-s2 | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | ESP32-S2 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-S2-DevKitM-1 · R03-003） |
| [r03-esp32-s2-periph-004.md](./r03-esp32-s2-periph-004.md) | 外设/寄存器 | esp32-s2 | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | ESP32-S2 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（ESP32-S2-MINI-1 · R03-004） |
| [r03-esp32-s2-periph-005.md](./r03-esp32-s2-periph-005.md) | 外设/寄存器 | esp32-s2 | CAN：CAN 接收过滤器与 FIFO 寄存器 | ESP32-S2 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32-S2-Kaluga-1 · R03-005） |
| [r03-esp32-s2-periph-006.md](./r03-esp32-s2-periph-006.md) | 外设/寄存器 | esp32-s2 | CAN：CAN 中断使能与错误状态寄存器 | ESP32-S2 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（ESP32-S2-WROVER · R03-006） |
| [r03-esp32-s2-periph-007.md](./r03-esp32-s2-periph-007.md) | 外设/寄存器 | esp32-s2 | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | ESP32-S2 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（ESP32-S2-Saola-1 · R03-007） |
| [r03-esp32-s2-periph-008.md](./r03-esp32-s2-periph-008.md) | 外设/寄存器 | esp32-s2 | CAN：CAN 2.0B 位定时与帧格式 | ESP32-S2 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（ESP32-S2-DevKitM-1 · R03-008） |
| [r03-esp32-s2-periph-009.md](./r03-esp32-s2-periph-009.md) | 外设/寄存器 | esp32-s2 | CAN：CAN 收发器待机/使能与唤醒寄存器 | ESP32-S2 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-S2-MINI-1 · R03-009） |
| [r03-esp32-s2-wiring-001.md](./r03-esp32-s2-wiring-001.md) | 模块接线 | esp32-s2 | CAN：CAN 唤醒/待机控制脚接线 | ESP32-S2 模块接线速查表：CAN 唤醒/待机控制脚接线（ESP32-S2-WROVER · R03-001） |
| [r03-esp32-s2-wiring-002.md](./r03-esp32-s2-wiring-002.md) | 模块接线 | esp32-s2 | I2C：I2C OLED/传感器模块接线与上拉 | ESP32-S2 模块接线速查表：I2C OLED/传感器模块接线与上拉（ESP32-S2-Saola-1 · R03-002） |
| [r03-esp32-s2-wiring-003.md](./r03-esp32-s2-wiring-003.md) | 模块接线 | esp32-s2 | I2C：I2C 多从机并联与地址冲突 | ESP32-S2 模块接线速查表：I2C 多从机并联与地址冲突（ESP32-S2-DevKitM-1 · R03-003） |
| [r03-esp32-s2-wiring-004.md](./r03-esp32-s2-wiring-004.md) | 模块接线 | esp32-s2 | I2C：I2C 电平转换模块 3.3V/5V 接线 | ESP32-S2 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（ESP32-S2-MINI-1 · R03-004） |
| [r03-esp32-s2-wiring-005.md](./r03-esp32-s2-wiring-005.md) | 模块接线 | esp32-s2 | I2C：I2C 长线延长器/缓冲器接线 | ESP32-S2 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32-S2-Kaluga-1 · R03-005） |
| [r03-esp32-s2-wiring-006.md](./r03-esp32-s2-wiring-006.md) | 模块接线 | esp32-s2 | I2C：I2C 隔离器与共地处理 | ESP32-S2 模块接线速查表：I2C 隔离器与共地处理（ESP32-S2-WROVER · R03-006） |
| [r03-esp32-s2-toolchain-001.md](./r03-esp32-s2-toolchain-001.md) | 工具链命令 | esp32-s2 | I2C：I2C 超时/错误码回归测试命令 | ESP32-S2 工具链命令速查表：I2C 超时/错误码回归测试命令（ESP32-S2-WROVER · R03-001） |
| [r03-esp32-s2-toolchain-002.md](./r03-esp32-s2-toolchain-002.md) | 工具链命令 | esp32-s2 | SPI：SPI 回环/读写测试命令 | ESP32-S2 工具链命令速查表：SPI 回环/读写测试命令（ESP32-S2-Saola-1 · R03-002） |
| [r03-esp32-s2-toolchain-003.md](./r03-esp32-s2-toolchain-003.md) | 工具链命令 | esp32-s2 | SPI：SPI SDK 主机初始化与传输命令 | ESP32-S2 工具链命令速查表：SPI SDK 主机初始化与传输命令（ESP32-S2-DevKitM-1 · R03-003） |
| [r03-esp32-s2-toolchain-004.md](./r03-esp32-s2-toolchain-004.md) | 工具链命令 | esp32-s2 | SPI：SPI 逻辑分析仪模式解码命令 | ESP32-S2 工具链命令速查表：SPI 逻辑分析仪模式解码命令（ESP32-S2-MINI-1 · R03-004） |
| [r03-esp32-s2-toolchain-005.md](./r03-esp32-s2-toolchain-005.md) | 工具链命令 | esp32-s2 | SPI：SPI Flash ID/读写擦除命令 | ESP32-S2 工具链命令速查表：SPI Flash ID/读写擦除命令（ESP32-S2-Kaluga-1 · R03-005） |
| [r03-esp32-s2-toolchain-006.md](./r03-esp32-s2-toolchain-006.md) | 工具链命令 | esp32-s2 | SPI：SPI 时钟/CS 波形与示波器测量 | ESP32-S2 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（ESP32-S2-WROVER · R03-006） |
| [r03-esp32-s2-error-001.md](./r03-esp32-s2-error-001.md) | 错误码 | esp32-s2 | SPI：SPI 电平转换/供电导致读回 0xFF | ESP32-S2 错误码速查表：SPI 电平转换/供电导致读回 0xFF（ESP32-S2-WROVER · R03-001） |
| [r03-esp32-s2-error-002.md](./r03-esp32-s2-error-002.md) | 错误码 | esp32-s2 | UART：UART 帧错误 FE/噪声 NE 错误 | ESP32-S2 错误码速查表：UART 帧错误 FE/噪声 NE 错误（ESP32-S2-Saola-1 · R03-002） |
| [r03-esp32-s2-error-003.md](./r03-esp32-s2-error-003.md) | 错误码 | esp32-s2 | UART：UART 溢出 ORE/接收丢失 | ESP32-S2 错误码速查表：UART 溢出 ORE/接收丢失（ESP32-S2-DevKitM-1 · R03-003） |
| [r03-esp32-s2-error-004.md](./r03-esp32-s2-error-004.md) | 错误码 | esp32-s2 | UART：UART 校验错误 PE 与配置不匹配 | ESP32-S2 错误码速查表：UART 校验错误 PE 与配置不匹配（ESP32-S2-MINI-1 · R03-004） |
| [r03-esp32-s2-error-005.md](./r03-esp32-s2-error-005.md) | 错误码 | esp32-s2 | UART：UART 波特率误差/乱码错误 | ESP32-S2 错误码速查表：UART 波特率误差/乱码错误（ESP32-S2-Kaluga-1 · R03-005） |
| [r03-esp32-s2-error-006.md](./r03-esp32-s2-error-006.md) | 错误码 | esp32-s2 | UART：UART TX/RX 接反/未共地错误 | ESP32-S2 错误码速查表：UART TX/RX 接反/未共地错误（ESP32-S2-WROVER · R03-006） |
| [r03-esp32-s2-api-001.md](./r03-esp32-s2-api-001.md) | API 对照 | esp32-s2 | UART：UART 不同 SDK 版本 API 差异 | ESP32-S2 API 对照速查表：UART 不同 SDK 版本 API 差异（ESP32-S2-WROVER · R03-001） |
| [r03-esp32-s2-api-002.md](./r03-esp32-s2-api-002.md) | API 对照 | esp32-s2 | CAN：CAN 控制器初始化与位定时 API | ESP32-S2 API 对照速查表：CAN 控制器初始化与位定时 API（ESP32-S2-Saola-1 · R03-002） |
| [r03-esp32-s2-api-003.md](./r03-esp32-s2-api-003.md) | API 对照 | esp32-s2 | CAN：CAN 报文发送 API | ESP32-S2 API 对照速查表：CAN 报文发送 API（ESP32-S2-DevKitM-1 · R03-003） |
| [r03-esp32-s2-api-004.md](./r03-esp32-s2-api-004.md) | API 对照 | esp32-s2 | CAN：CAN 报文接收与过滤器 API | ESP32-S2 API 对照速查表：CAN 报文接收与过滤器 API（ESP32-S2-MINI-1 · R03-004） |
| [r03-esp32-s2-api-005.md](./r03-esp32-s2-api-005.md) | API 对照 | esp32-s2 | CAN：CAN 中断/回调与错误处理 API | ESP32-S2 API 对照速查表：CAN 中断/回调与错误处理 API（ESP32-S2-Kaluga-1 · R03-005） |
| [r03-esp32-s2-porting-001.md](./r03-esp32-s2-porting-001.md) | 移植/验证 | esp32-s2 | CAN：CAN 错误恢复/总线关闭迁移 | ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——CAN 错误恢复/总线关闭迁移（ESP32 classic → ESP32-S2 · R03-001） |
| [r03-esp32-s2-porting-002.md](./r03-esp32-s2-porting-002.md) | 移植/验证 | esp32-s2 | I2C：I2C 主机 API/寄存器迁移 | ESP32-S2 移植/验证速查表：从 RP2040 迁到 ESP32-S2——I2C 主机 API/寄存器迁移（RP2040 → ESP32-S2 · R03-002） |
| [r03-esp32-s2-porting-003.md](./r03-esp32-s2-porting-003.md) | 移植/验证 | esp32-s2 | I2C：I2C 引脚/上拉/电平迁移 | ESP32-S2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S2——I2C 引脚/上拉/电平迁移（ESP32-C3 → ESP32-S2 · R03-003） |
| [r03-esp32-s2-porting-004.md](./r03-esp32-s2-porting-004.md) | 移植/验证 | esp32-s2 | I2C：I2C 时钟/时序与地址迁移 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——I2C 时钟/时序与地址迁移（ESP32-S3 → ESP32-S2 · R03-004） |
| [r03-esp32-s3-pinout-001.md](./r03-esp32-s3-pinout-001.md) | 引脚映射 | esp32-s3 | CAN：CAN 错误帧与总线故障引脚排查 | ESP32-S3 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ESP32-S3-WROOM-1 N16R8 · R03-001） |
| [r03-esp32-s3-pinout-002.md](./r03-esp32-s3-pinout-002.md) | 引脚映射 | esp32-s3 | I2C：I2C SDA/SCL 引脚映射与上拉位置 | ESP32-S3 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（ESP32-S3-DevKitC-1 · R03-002） |
| [r03-esp32-s3-pinout-003.md](./r03-esp32-s3-pinout-003.md) | 引脚映射 | esp32-s3 | I2C：I2C 多实例引脚复用与重映射 | ESP32-S3 引脚映射速查表：I2C 多实例引脚复用与重映射（ESP32-S3-DevKitM-1 · R03-003） |
| [r03-esp32-s3-pinout-004.md](./r03-esp32-s3-pinout-004.md) | 引脚映射 | esp32-s3 | I2C：I2C 开漏输出与 5V 电平转换引脚 | ESP32-S3 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ESP32-S3-Zero · R03-004） |
| [r03-esp32-s3-pinout-005.md](./r03-esp32-s3-pinout-005.md) | 引脚映射 | esp32-s3 | I2C：I2C 时钟拉伸与总线恢复引脚 | ESP32-S3 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ESP32-S3-WROOM-1U · R03-005） |
| [r03-esp32-s3-pinout-006.md](./r03-esp32-s3-pinout-006.md) | 引脚映射 | esp32-s3 | I2C：I2C 地址扫描与冲突排查引脚 | ESP32-S3 引脚映射速查表：I2C 地址扫描与冲突排查引脚（ESP32-S3-WROOM-1 N16R8 · R03-006） |
| [r03-esp32-s3-pinout-007.md](./r03-esp32-s3-pinout-007.md) | 引脚映射 | esp32-s3 | I2C：I2C 主机/从机引脚角色与地址脚 | ESP32-S3 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（ESP32-S3-DevKitC-1 · R03-007） |
| [r03-esp32-s3-pinout-008.md](./r03-esp32-s3-pinout-008.md) | 引脚映射 | esp32-s3 | I2C：I2C 总线电容与上拉电阻核算 | ESP32-S3 引脚映射速查表：I2C 总线电容与上拉电阻核算（ESP32-S3-DevKitM-1 · R03-008） |
| [r03-esp32-s3-pinout-009.md](./r03-esp32-s3-pinout-009.md) | 引脚映射 | esp32-s3 | I2C：I2C 400kHz/1MHz 模式引脚电气 | ESP32-S3 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（ESP32-S3-Zero · R03-009） |
| [r03-esp32-s3-pinout-010.md](./r03-esp32-s3-pinout-010.md) | 引脚映射 | esp32-s3 | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | ESP32-S3 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-S3-WROOM-1U · R03-010） |
| [r03-esp32-s3-pinout-011.md](./r03-esp32-s3-pinout-011.md) | 引脚映射 | esp32-s3 | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | ESP32-S3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ESP32-S3-WROOM-1 N16R8 · R03-011） |
| [r03-esp32-s3-pinout-012.md](./r03-esp32-s3-pinout-012.md) | 引脚映射 | esp32-s3 | SPI：SPI 多从机 CS 引脚与片选扩展 | ESP32-S3 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（ESP32-S3-DevKitC-1 · R03-012） |
| [r03-esp32-s3-pinout-013.md](./r03-esp32-s3-pinout-013.md) | 引脚映射 | esp32-s3 | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | ESP32-S3 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（ESP32-S3-DevKitM-1 · R03-013） |
| [r03-esp32-s3-pinout-014.md](./r03-esp32-s3-pinout-014.md) | 引脚映射 | esp32-s3 | SPI：SPI DMA 通道与引脚复用 | ESP32-S3 引脚映射速查表：SPI DMA 通道与引脚复用（ESP32-S3-Zero · R03-014） |
| [r03-esp32-s3-pinout-015.md](./r03-esp32-s3-pinout-015.md) | 引脚映射 | esp32-s3 | SPI：SPI Flash/存储启动占用引脚避让 | ESP32-S3 引脚映射速查表：SPI Flash/存储启动占用引脚避让（ESP32-S3-WROOM-1U · R03-015） |
| [r03-esp32-s3-pinout-016.md](./r03-esp32-s3-pinout-016.md) | 引脚映射 | esp32-s3 | SPI：SPI 串联电阻与电平转换引脚 | ESP32-S3 引脚映射速查表：SPI 串联电阻与电平转换引脚（ESP32-S3-WROOM-1 N16R8 · R03-016） |
| [r03-esp32-s3-pinout-017.md](./r03-esp32-s3-pinout-017.md) | 引脚映射 | esp32-s3 | SPI：SPI 菊花链与移位寄存器接线引脚 | ESP32-S3 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（ESP32-S3-DevKitC-1 · R03-017） |
| [r03-esp32-s3-pinout-018.md](./r03-esp32-s3-pinout-018.md) | 引脚映射 | esp32-s3 | UART：UART TX/RX 交叉与调试串口引脚 | ESP32-S3 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（ESP32-S3-DevKitM-1 · R03-018） |
| [r03-esp32-s3-periph-001.md](./r03-esp32-s3-periph-001.md) | 外设/寄存器 | esp32-s3 | I2C：I2C 从机地址过滤与双地址配置 | ESP32-S3 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ESP32-S3-WROOM-1 N16R8 · R03-001） |
| [r03-esp32-s3-periph-002.md](./r03-esp32-s3-periph-002.md) | 外设/寄存器 | esp32-s3 | SPI：SPI 控制寄存器 CR1/CR2 配置 | ESP32-S3 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ESP32-S3-DevKitC-1 · R03-002） |
| [r03-esp32-s3-periph-003.md](./r03-esp32-s3-periph-003.md) | 外设/寄存器 | esp32-s3 | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | ESP32-S3 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ESP32-S3-DevKitM-1 · R03-003） |
| [r03-esp32-s3-periph-004.md](./r03-esp32-s3-periph-004.md) | 外设/寄存器 | esp32-s3 | SPI：SPI 波特率预分频与时钟模式 | ESP32-S3 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ESP32-S3-Zero · R03-004） |
| [r03-esp32-s3-periph-005.md](./r03-esp32-s3-periph-005.md) | 外设/寄存器 | esp32-s3 | SPI：SPI 数据寄存器与 8/16 位帧 | ESP32-S3 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（ESP32-S3-WROOM-1U · R03-005） |
| [r03-esp32-s3-periph-006.md](./r03-esp32-s3-periph-006.md) | 外设/寄存器 | esp32-s3 | SPI：SPI DMA 发送/接收与中断标志 | ESP32-S3 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（ESP32-S3-WROOM-1 N16R8 · R03-006） |
| [r03-esp32-s3-periph-007.md](./r03-esp32-s3-periph-007.md) | 外设/寄存器 | esp32-s3 | SPI：SPI 片选软件/硬件管理与 MODF | ESP32-S3 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（ESP32-S3-DevKitC-1 · R03-007） |
| [r03-esp32-s3-periph-008.md](./r03-esp32-s3-periph-008.md) | 外设/寄存器 | esp32-s3 | SPI：SPI CRC/校验与错误标志寄存器 | ESP32-S3 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（ESP32-S3-DevKitM-1 · R03-008） |
| [r03-esp32-s3-periph-009.md](./r03-esp32-s3-periph-009.md) | 外设/寄存器 | esp32-s3 | SPI：SPI 四线 QSPI 控制与地址模式 | ESP32-S3 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（ESP32-S3-Zero · R03-009） |
| [r03-esp32-s3-periph-010.md](./r03-esp32-s3-periph-010.md) | 外设/寄存器 | esp32-s3 | UART：UART 控制寄存器与使能位配置 | ESP32-S3 外设/寄存器速查表：UART 控制寄存器与使能位配置（ESP32-S3-WROOM-1U · R03-010） |
| [r03-esp32-s3-periph-011.md](./r03-esp32-s3-periph-011.md) | 外设/寄存器 | esp32-s3 | UART：UART 波特率寄存器与误差计算 | ESP32-S3 外设/寄存器速查表：UART 波特率寄存器与误差计算（ESP32-S3-WROOM-1 N16R8 · R03-011） |
| [r03-esp32-s3-periph-012.md](./r03-esp32-s3-periph-012.md) | 外设/寄存器 | esp32-s3 | UART：UART 状态寄存器与 ORE/FE/PE 标志 | ESP32-S3 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（ESP32-S3-DevKitC-1 · R03-012） |
| [r03-esp32-s3-periph-013.md](./r03-esp32-s3-periph-013.md) | 外设/寄存器 | esp32-s3 | UART：UART 中断使能与接收/发送中断 | ESP32-S3 外设/寄存器速查表：UART 中断使能与接收/发送中断（ESP32-S3-DevKitM-1 · R03-013） |
| [r03-esp32-s3-periph-014.md](./r03-esp32-s3-periph-014.md) | 外设/寄存器 | esp32-s3 | UART：UART DMA 与 IDLE 断帧寄存器 | ESP32-S3 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（ESP32-S3-Zero · R03-014） |
| [r03-esp32-s3-periph-015.md](./r03-esp32-s3-periph-015.md) | 外设/寄存器 | esp32-s3 | UART：UART 硬件流控 RTS/CTS 寄存器 | ESP32-S3 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（ESP32-S3-WROOM-1U · R03-015） |
| [r03-esp32-s3-periph-016.md](./r03-esp32-s3-periph-016.md) | 外设/寄存器 | esp32-s3 | UART：UART RS485 方向控制寄存器 | ESP32-S3 外设/寄存器速查表：UART RS485 方向控制寄存器（ESP32-S3-WROOM-1 N16R8 · R03-016） |
| [r03-esp32-s3-periph-017.md](./r03-esp32-s3-periph-017.md) | 外设/寄存器 | esp32-s3 | UART：LPUART 低功耗时钟与唤醒寄存器 | ESP32-S3 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（ESP32-S3-DevKitC-1 · R03-017） |
| [r03-esp32-s3-periph-018.md](./r03-esp32-s3-periph-018.md) | 外设/寄存器 | esp32-s3 | CAN：CAN 模式寄存器与初始化/正常模式 | ESP32-S3 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（ESP32-S3-DevKitM-1 · R03-018） |
| [r03-esp32-s3-wiring-001.md](./r03-esp32-s3-wiring-001.md) | 模块接线 | esp32-s3 | SPI：SPI SD 卡模块接线与电平 | ESP32-S3 模块接线速查表：SPI SD 卡模块接线与电平（ESP32-S3-WROOM-1 N16R8 · R03-001） |
| [r03-esp32-s3-wiring-002.md](./r03-esp32-s3-wiring-002.md) | 模块接线 | esp32-s3 | UART：USB-TTL 串口模块接线与共地 | ESP32-S3 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32-S3-DevKitC-1 · R03-002） |
| [r03-esp32-s3-wiring-003.md](./r03-esp32-s3-wiring-003.md) | 模块接线 | esp32-s3 | UART：UART GPS/蓝牙模块接线 | ESP32-S3 模块接线速查表：UART GPS/蓝牙模块接线（ESP32-S3-DevKitM-1 · R03-003） |
| [r03-esp32-s3-wiring-004.md](./r03-esp32-s3-wiring-004.md) | 模块接线 | esp32-s3 | UART：UART RS232 电平转换接线 | ESP32-S3 模块接线速查表：UART RS232 电平转换接线（ESP32-S3-Zero · R03-004） |
| [r03-esp32-s3-wiring-005.md](./r03-esp32-s3-wiring-005.md) | 模块接线 | esp32-s3 | UART：UART RS485 半双工接线与终端 | ESP32-S3 模块接线速查表：UART RS485 半双工接线与终端（ESP32-S3-WROOM-1U · R03-005） |
| [r03-esp32-s3-wiring-006.md](./r03-esp32-s3-wiring-006.md) | 模块接线 | esp32-s3 | UART：UART 自动下载/一键烧录接线 | ESP32-S3 模块接线速查表：UART 自动下载/一键烧录接线（ESP32-S3-WROOM-1 N16R8 · R03-006） |
| [r03-esp32-s3-wiring-007.md](./r03-esp32-s3-wiring-007.md) | 模块接线 | esp32-s3 | UART：UART 隔离串口与浪涌保护 | ESP32-S3 模块接线速查表：UART 隔离串口与浪涌保护（ESP32-S3-DevKitC-1 · R03-007） |
| [r03-esp32-s3-wiring-008.md](./r03-esp32-s3-wiring-008.md) | 模块接线 | esp32-s3 | UART：UART 逻辑分析仪解码接线 | ESP32-S3 模块接线速查表：UART 逻辑分析仪解码接线（ESP32-S3-DevKitM-1 · R03-008） |
| [r03-esp32-s3-wiring-009.md](./r03-esp32-s3-wiring-009.md) | 模块接线 | esp32-s3 | UART：UART 多机通信与地址接线 | ESP32-S3 模块接线速查表：UART 多机通信与地址接线（ESP32-S3-Zero · R03-009） |
| [r03-esp32-s3-wiring-010.md](./r03-esp32-s3-wiring-010.md) | 模块接线 | esp32-s3 | CAN：CAN 收发器模块与 120Ω 终端 | ESP32-S3 模块接线速查表：CAN 收发器模块与 120Ω 终端（ESP32-S3-WROOM-1U · R03-010） |
| [r03-esp32-s3-wiring-011.md](./r03-esp32-s3-wiring-011.md) | 模块接线 | esp32-s3 | CAN：CAN 2.0B 收发器与分裂终端接线 | ESP32-S3 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ESP32-S3-WROOM-1 N16R8 · R03-011） |
| [r03-esp32-s3-toolchain-001.md](./r03-esp32-s3-toolchain-001.md) | 工具链命令 | esp32-s3 | UART：UART 协议解析与校验脚本命令 | ESP32-S3 工具链命令速查表：UART 协议解析与校验脚本命令（ESP32-S3-WROOM-1 N16R8 · R03-001） |
| [r03-esp32-s3-toolchain-002.md](./r03-esp32-s3-toolchain-002.md) | 工具链命令 | esp32-s3 | CAN：CAN 接口配置与 bitrate 设置命令 | ESP32-S3 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（ESP32-S3-DevKitC-1 · R03-002） |
| [r03-esp32-s3-toolchain-003.md](./r03-esp32-s3-toolchain-003.md) | 工具链命令 | esp32-s3 | CAN：CAN 报文收发 candump/cansend 命令 | ESP32-S3 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ESP32-S3-DevKitM-1 · R03-003） |
| [r03-esp32-s3-toolchain-004.md](./r03-esp32-s3-toolchain-004.md) | 工具链命令 | esp32-s3 | CAN：CAN 错误计数与状态查询命令 | ESP32-S3 工具链命令速查表：CAN 错误计数与状态查询命令（ESP32-S3-Zero · R03-004） |
| [r03-esp32-s3-toolchain-005.md](./r03-esp32-s3-toolchain-005.md) | 工具链命令 | esp32-s3 | CAN：CAN 2.0B 配置与 mtu 设置命令 | ESP32-S3 工具链命令速查表：CAN 2.0B 配置与 mtu 设置命令（ESP32-S3-WROOM-1U · R03-005） |
| [r03-esp32-s3-toolchain-006.md](./r03-esp32-s3-toolchain-006.md) | 工具链命令 | esp32-s3 | CAN：CAN 位定时/采样点计算命令 | ESP32-S3 工具链命令速查表：CAN 位定时/采样点计算命令（ESP32-S3-WROOM-1 N16R8 · R03-006） |
| [r03-esp32-s3-toolchain-007.md](./r03-esp32-s3-toolchain-007.md) | 工具链命令 | esp32-s3 | CAN：CAN 终端电阻测量与拓扑检查 | ESP32-S3 工具链命令速查表：CAN 终端电阻测量与拓扑检查（ESP32-S3-DevKitC-1 · R03-007） |
| [r03-esp32-s3-toolchain-008.md](./r03-esp32-s3-toolchain-008.md) | 工具链命令 | esp32-s3 | CAN：CAN 日志回放与总线负载测试 | ESP32-S3 工具链命令速查表：CAN 日志回放与总线负载测试（ESP32-S3-DevKitM-1 · R03-008） |
| [r03-esp32-s3-toolchain-009.md](./r03-esp32-s3-toolchain-009.md) | 工具链命令 | esp32-s3 | CAN：CAN 固件烧录与回环测试命令 | ESP32-S3 工具链命令速查表：CAN 固件烧录与回环测试命令（ESP32-S3-Zero · R03-009） |
| [r03-esp32-s3-toolchain-010.md](./r03-esp32-s3-toolchain-010.md) | 工具链命令 | esp32-s3 | I2C：I2C 扫描与寄存器读写命令 | ESP32-S3 工具链命令速查表：I2C 扫描与寄存器读写命令（ESP32-S3-WROOM-1U · R03-010） |
| [r03-esp32-s3-toolchain-011.md](./r03-esp32-s3-toolchain-011.md) | 工具链命令 | esp32-s3 | I2C：I2C SDK 初始化与设备探测命令 | ESP32-S3 工具链命令速查表：I2C SDK 初始化与设备探测命令（ESP32-S3-WROOM-1 N16R8 · R03-011） |
| [r03-esp32-s3-toolchain-012.md](./r03-esp32-s3-toolchain-012.md) | 工具链命令 | esp32-s3 | I2C：I2C 时钟/上拉测量与波形捕获 | ESP32-S3 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（ESP32-S3-DevKitC-1 · R03-012） |
| [r03-esp32-s3-toolchain-013.md](./r03-esp32-s3-toolchain-013.md) | 工具链命令 | esp32-s3 | I2C：I2C 总线恢复 9 时钟命令与脚本 | ESP32-S3 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（ESP32-S3-DevKitM-1 · R03-013） |
| [r03-esp32-s3-error-001.md](./r03-esp32-s3-error-001.md) | 错误码 | esp32-s3 | CAN：CAN 隔离器/共模干扰错误 | ESP32-S3 错误码速查表：CAN 隔离器/共模干扰错误（ESP32-S3-WROOM-1 N16R8 · R03-001） |
| [r03-esp32-s3-error-002.md](./r03-esp32-s3-error-002.md) | 错误码 | esp32-s3 | I2C：I2C NACK/地址无应答错误 | ESP32-S3 错误码速查表：I2C NACK/地址无应答错误（ESP32-S3-DevKitC-1 · R03-002） |
| [r03-esp32-s3-error-003.md](./r03-esp32-s3-error-003.md) | 错误码 | esp32-s3 | I2C：I2C 仲裁丢失与多主冲突 | ESP32-S3 错误码速查表：I2C 仲裁丢失与多主冲突（ESP32-S3-DevKitM-1 · R03-003） |
| [r03-esp32-s3-error-004.md](./r03-esp32-s3-error-004.md) | 错误码 | esp32-s3 | I2C：I2C 总线忙/SCL 被拉低超时 | ESP32-S3 错误码速查表：I2C 总线忙/SCL 被拉低超时（ESP32-S3-Zero · R03-004） |
| [r03-esp32-s3-error-005.md](./r03-esp32-s3-error-005.md) | 错误码 | esp32-s3 | I2C：I2C 时钟拉伸超时与恢复失败 | ESP32-S3 错误码速查表：I2C 时钟拉伸超时与恢复失败（ESP32-S3-WROOM-1U · R03-005） |
| [r03-esp32-s3-error-006.md](./r03-esp32-s3-error-006.md) | 错误码 | esp32-s3 | I2C：I2C FIFO 溢出/接收丢失 | ESP32-S3 错误码速查表：I2C FIFO 溢出/接收丢失（ESP32-S3-WROOM-1 N16R8 · R03-006） |
| [r03-esp32-s3-error-007.md](./r03-esp32-s3-error-007.md) | 错误码 | esp32-s3 | I2C：I2C 引脚复用/上拉导致的电平错误 | ESP32-S3 错误码速查表：I2C 引脚复用/上拉导致的电平错误（ESP32-S3-DevKitC-1 · R03-007） |
| [r03-esp32-s3-error-008.md](./r03-esp32-s3-error-008.md) | 错误码 | esp32-s3 | I2C：I2C DMA/中断标志未清错误 | ESP32-S3 错误码速查表：I2C DMA/中断标志未清错误（ESP32-S3-DevKitM-1 · R03-008） |
| [r03-esp32-s3-error-009.md](./r03-esp32-s3-error-009.md) | 错误码 | esp32-s3 | I2C：I2C 电平/ESD 导致的随机错误 | ESP32-S3 错误码速查表：I2C 电平/ESD 导致的随机错误（ESP32-S3-Zero · R03-009） |
| [r03-esp32-s3-error-010.md](./r03-esp32-s3-error-010.md) | 错误码 | esp32-s3 | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | ESP32-S3 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（ESP32-S3-WROOM-1U · R03-010） |
| [r03-esp32-s3-error-011.md](./r03-esp32-s3-error-011.md) | 错误码 | esp32-s3 | SPI：SPI 片选 CS 错误与 MODF | ESP32-S3 错误码速查表：SPI 片选 CS 错误与 MODF（ESP32-S3-WROOM-1 N16R8 · R03-011） |
| [r03-esp32-s3-api-001.md](./r03-esp32-s3-api-001.md) | API 对照 | esp32-s3 | I2C：I2C 不同 SDK 版本 API 差异 | ESP32-S3 API 对照速查表：I2C 不同 SDK 版本 API 差异（ESP32-S3-WROOM-1 N16R8 · R03-001） |
| [r03-esp32-s3-api-002.md](./r03-esp32-s3-api-002.md) | API 对照 | esp32-s3 | SPI：SPI 主机初始化与模式 API | ESP32-S3 API 对照速查表：SPI 主机初始化与模式 API（ESP32-S3-DevKitC-1 · R03-002） |
| [r03-esp32-s3-api-003.md](./r03-esp32-s3-api-003.md) | API 对照 | esp32-s3 | SPI：SPI 阻塞发送/接收/全双工 API | ESP32-S3 API 对照速查表：SPI 阻塞发送/接收/全双工 API（ESP32-S3-DevKitM-1 · R03-003） |
| [r03-esp32-s3-api-004.md](./r03-esp32-s3-api-004.md) | API 对照 | esp32-s3 | SPI：SPI DMA/中断传输 API | ESP32-S3 API 对照速查表：SPI DMA/中断传输 API（ESP32-S3-Zero · R03-004） |
| [r03-esp32-s3-api-005.md](./r03-esp32-s3-api-005.md) | API 对照 | esp32-s3 | SPI：SPI 多从机设备添加/片选 API | ESP32-S3 API 对照速查表：SPI 多从机设备添加/片选 API（ESP32-S3-WROOM-1U · R03-005） |
| [r03-esp32-s3-api-006.md](./r03-esp32-s3-api-006.md) | API 对照 | esp32-s3 | SPI：SPI 传输超时/错误处理 API | ESP32-S3 API 对照速查表：SPI 传输超时/错误处理 API（ESP32-S3-WROOM-1 N16R8 · R03-006） |
| [r03-esp32-s3-api-007.md](./r03-esp32-s3-api-007.md) | API 对照 | esp32-s3 | SPI：SPI QSPI/四线模式 API | ESP32-S3 API 对照速查表：SPI QSPI/四线模式 API（ESP32-S3-DevKitC-1 · R03-007） |
| [r03-esp32-s3-api-008.md](./r03-esp32-s3-api-008.md) | API 对照 | esp32-s3 | SPI：SPI 从机模式 API | ESP32-S3 API 对照速查表：SPI 从机模式 API（ESP32-S3-DevKitM-1 · R03-008） |
| [r03-esp32-s3-api-009.md](./r03-esp32-s3-api-009.md) | API 对照 | esp32-s3 | SPI：SPI 不同 SDK 版本 API 差异 | ESP32-S3 API 对照速查表：SPI 不同 SDK 版本 API 差异（ESP32-S3-Zero · R03-009） |
| [r03-esp32-s3-api-010.md](./r03-esp32-s3-api-010.md) | API 对照 | esp32-s3 | UART：UART 初始化与引脚配置 API | ESP32-S3 API 对照速查表：UART 初始化与引脚配置 API（ESP32-S3-WROOM-1U · R03-010） |
| [r03-esp32-s3-api-011.md](./r03-esp32-s3-api-011.md) | API 对照 | esp32-s3 | UART：UART 轮询/中断收发 API | ESP32-S3 API 对照速查表：UART 轮询/中断收发 API（ESP32-S3-WROOM-1 N16R8 · R03-011） |
| [r03-esp32-s3-porting-001.md](./r03-esp32-s3-porting-001.md) | 移植/验证 | esp32-s3 | SPI：SPI 四线 QSPI 迁移 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——SPI 四线 QSPI 迁移（ESP32-S2 → ESP32-S3 · R03-001） |
| [r03-esp32-s3-porting-002.md](./r03-esp32-s3-porting-002.md) | 移植/验证 | esp32-s3 | UART：UART 初始化/波特率迁移 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——UART 初始化/波特率迁移（ESP32 classic → ESP32-S3 · R03-002） |
| [r03-esp32-s3-porting-003.md](./r03-esp32-s3-porting-003.md) | 移植/验证 | esp32-s3 | UART：UART 引脚/流控迁移 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——UART 引脚/流控迁移（ESP32 classic → ESP32-S3 · R03-003） |
| [r03-esp32-s3-porting-004.md](./r03-esp32-s3-porting-004.md) | 移植/验证 | esp32-s3 | UART：UART 中断/DMA/IDLE 迁移 | ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——UART 中断/DMA/IDLE 迁移（RP2040 → ESP32-S3 · R03-004） |
| [r03-esp32-s3-porting-005.md](./r03-esp32-s3-porting-005.md) | 移植/验证 | esp32-s3 | UART：UART RS485 方向控制迁移 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——UART RS485 方向控制迁移（ESP32-S2 → ESP32-S3 · R03-005） |
| [r03-esp32-s3-porting-006.md](./r03-esp32-s3-porting-006.md) | 移植/验证 | esp32-s3 | UART：UART 错误回调迁移 | ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——UART 错误回调迁移（RP2040 → ESP32-S3 · R03-006） |
| [r03-esp32-s3-porting-007.md](./r03-esp32-s3-porting-007.md) | 移植/验证 | esp32-s3 | UART：UART 日志/协议栈迁移 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——UART 日志/协议栈迁移（ESP32-S2 → ESP32-S3 · R03-007） |
| [r03-esp32-s3-porting-008.md](./r03-esp32-s3-porting-008.md) | 移植/验证 | esp32-s3 | UART：UART 自动下载/调试口迁移 | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——UART 自动下载/调试口迁移（ESP32-C3 → ESP32-S3 · R03-008） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 450 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 7 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 74 |
| PWM/定时输出 | 104 |
| 电源/低功耗 | 100 |
| 电机/执行器 | 87 |
| 电池/充电管理 | 85 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| esp32-classic | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 7、移植/验证 6 |
| esp32-s2 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 6、工具链命令 6、错误码 6、API 对照 5、移植/验证 4 |
| esp32-s3 | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 13、错误码 11、API 对照 11、移植/验证 8 |
| esp32-c3 | 65 | 引脚映射 13、外设/寄存器 13、模块接线 8、工具链命令 9、错误码 8、API 对照 8、移植/验证 6 |
| esp32-c6 | 70 | 引脚映射 14、外设/寄存器 14、模块接线 9、工具链命令 10、错误码 8、API 对照 9、移植/验证 6 |
| esp32-others | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 14、错误码 11、API 对照 11、移植/验证 7 |
| esp32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-esp32-c3-pinout-001.md](./r04-esp32-c3-pinout-001.md) | 引脚映射 | esp32-c3 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | ESP32-C3 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-C3-WROOM-02 · R04-001） |
| [r04-esp32-c3-pinout-002.md](./r04-esp32-c3-pinout-002.md) | 引脚映射 | esp32-c3 | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | ESP32-C3 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ESP32-C3-DevKitM-1 · R04-002） |
| [r04-esp32-c3-pinout-003.md](./r04-esp32-c3-pinout-003.md) | 引脚映射 | esp32-c3 | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | ESP32-C3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-C3-SuperMini · R04-003） |
| [r04-esp32-c3-pinout-004.md](./r04-esp32-c3-pinout-004.md) | 引脚映射 | esp32-c3 | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | ESP32-C3 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-C3-MINI-1 · R04-004） |
| [r04-esp32-c3-pinout-005.md](./r04-esp32-c3-pinout-005.md) | 引脚映射 | esp32-c3 | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | ESP32-C3 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-C3-DevKitC-02 · R04-005） |
| [r04-esp32-c3-pinout-006.md](./r04-esp32-c3-pinout-006.md) | 引脚映射 | esp32-c3 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | ESP32-C3 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-C3-WROOM-02 · R04-006） |
| [r04-esp32-c3-pinout-007.md](./r04-esp32-c3-pinout-007.md) | 引脚映射 | esp32-c3 | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | ESP32-C3 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-C3-DevKitM-1 · R04-007） |
| [r04-esp32-c3-pinout-008.md](./r04-esp32-c3-pinout-008.md) | 引脚映射 | esp32-c3 | PWM/定时输出：PWM 调光与限流（引脚与电气） | ESP32-C3 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-C3-SuperMini · R04-008） |
| [r04-esp32-c3-pinout-009.md](./r04-esp32-c3-pinout-009.md) | 引脚映射 | esp32-c3 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | ESP32-C3 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ESP32-C3-MINI-1 · R04-009） |
| [r04-esp32-c3-pinout-010.md](./r04-esp32-c3-pinout-010.md) | 引脚映射 | esp32-c3 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | ESP32-C3 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-C3-DevKitC-02 · R04-010） |
| [r04-esp32-c3-pinout-011.md](./r04-esp32-c3-pinout-011.md) | 引脚映射 | esp32-c3 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | ESP32-C3 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ESP32-C3-WROOM-02 · R04-011） |
| [r04-esp32-c3-pinout-012.md](./r04-esp32-c3-pinout-012.md) | 引脚映射 | esp32-c3 | 电源/低功耗：主电源输入与稳压（引脚与电气） | ESP32-C3 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-C3-DevKitM-1 · R04-012） |
| [r04-esp32-c3-pinout-013.md](./r04-esp32-c3-pinout-013.md) | 引脚映射 | esp32-c3 | 电源/低功耗：电源去耦与地回流（引脚与电气） | ESP32-C3 引脚映射速查表：电源去耦与地回流（引脚与电气）（ESP32-C3-SuperMini · R04-013） |
| [r04-esp32-c3-periph-001.md](./r04-esp32-c3-periph-001.md) | 外设/寄存器 | esp32-c3 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | ESP32-C3 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（ESP32-C3-WROOM-02 · R04-001） |
| [r04-esp32-c3-periph-002.md](./r04-esp32-c3-periph-002.md) | 外设/寄存器 | esp32-c3 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | ESP32-C3 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（ESP32-C3-DevKitM-1 · R04-002） |
| [r04-esp32-c3-periph-003.md](./r04-esp32-c3-periph-003.md) | 外设/寄存器 | esp32-c3 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | ESP32-C3 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-C3-SuperMini · R04-003） |
| [r04-esp32-c3-periph-004.md](./r04-esp32-c3-periph-004.md) | 外设/寄存器 | esp32-c3 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | ESP32-C3 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32-C3-MINI-1 · R04-004） |
| [r04-esp32-c3-periph-005.md](./r04-esp32-c3-periph-005.md) | 外设/寄存器 | esp32-c3 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | ESP32-C3 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（ESP32-C3-DevKitC-02 · R04-005） |
| [r04-esp32-c3-periph-006.md](./r04-esp32-c3-periph-006.md) | 外设/寄存器 | esp32-c3 | 电源/低功耗：复位与上电时序（寄存器与配置） | ESP32-C3 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-C3-WROOM-02 · R04-006） |
| [r04-esp32-c3-periph-007.md](./r04-esp32-c3-periph-007.md) | 外设/寄存器 | esp32-c3 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | ESP32-C3 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-C3-DevKitM-1 · R04-007） |
| [r04-esp32-c3-periph-008.md](./r04-esp32-c3-periph-008.md) | 外设/寄存器 | esp32-c3 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-C3-SuperMini · R04-008） |
| [r04-esp32-c3-periph-009.md](./r04-esp32-c3-periph-009.md) | 外设/寄存器 | esp32-c3 | 电源/低功耗：核心电压与电源域（寄存器与配置） | ESP32-C3 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ESP32-C3-MINI-1 · R04-009） |
| [r04-esp32-c3-periph-010.md](./r04-esp32-c3-periph-010.md) | 外设/寄存器 | esp32-c3 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | ESP32-C3 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-C3-DevKitC-02 · R04-010） |
| [r04-esp32-c3-periph-011.md](./r04-esp32-c3-periph-011.md) | 外设/寄存器 | esp32-c3 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | ESP32-C3 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32-C3-WROOM-02 · R04-011） |
| [r04-esp32-c3-periph-012.md](./r04-esp32-c3-periph-012.md) | 外设/寄存器 | esp32-c3 | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | ESP32-C3 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32-C3-DevKitM-1 · R04-012） |
| [r04-esp32-c3-periph-013.md](./r04-esp32-c3-periph-013.md) | 外设/寄存器 | esp32-c3 | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | ESP32-C3 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32-C3-SuperMini · R04-013） |
| [r04-esp32-c3-wiring-001.md](./r04-esp32-c3-wiring-001.md) | 模块接线 | esp32-c3 | PWM/定时输出：PWM 刹车与急停保护（接线与保护） | ESP32-C3 模块接线速查表：PWM 刹车与急停保护（接线与保护）（ESP32-C3-WROOM-02 · R04-001） |
| [r04-esp32-c3-wiring-002.md](./r04-esp32-c3-wiring-002.md) | 模块接线 | esp32-c3 | PWM/定时输出：PWM 高频驱动与走线（接线与保护） | ESP32-C3 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ESP32-C3-DevKitM-1 · R04-002） |
| [r04-esp32-c3-wiring-003.md](./r04-esp32-c3-wiring-003.md) | 模块接线 | esp32-c3 | 电源/低功耗：主电源输入与稳压（接线与保护） | ESP32-C3 模块接线速查表：主电源输入与稳压（接线与保护）（ESP32-C3-SuperMini · R04-003） |
| [r04-esp32-c3-wiring-004.md](./r04-esp32-c3-wiring-004.md) | 模块接线 | esp32-c3 | 电源/低功耗：电源去耦与地回流（接线与保护） | ESP32-C3 模块接线速查表：电源去耦与地回流（接线与保护）（ESP32-C3-MINI-1 · R04-004） |
| [r04-esp32-c3-wiring-005.md](./r04-esp32-c3-wiring-005.md) | 模块接线 | esp32-c3 | 电源/低功耗：复位与上电时序（接线与保护） | ESP32-C3 模块接线速查表：复位与上电时序（接线与保护）（ESP32-C3-DevKitC-02 · R04-005） |
| [r04-esp32-c3-wiring-006.md](./r04-esp32-c3-wiring-006.md) | 模块接线 | esp32-c3 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | ESP32-C3 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32-C3-WROOM-02 · R04-006） |
| [r04-esp32-c3-wiring-007.md](./r04-esp32-c3-wiring-007.md) | 模块接线 | esp32-c3 | 电源/低功耗：低功耗模式与唤醒（接线与保护） | ESP32-C3 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32-C3-DevKitM-1 · R04-007） |
| [r04-esp32-c3-wiring-008.md](./r04-esp32-c3-wiring-008.md) | 模块接线 | esp32-c3 | 电源/低功耗：核心电压与电源域（接线与保护） | ESP32-C3 模块接线速查表：核心电压与电源域（接线与保护）（ESP32-C3-SuperMini · R04-008） |
| [r04-esp32-c3-toolchain-001.md](./r04-esp32-c3-toolchain-001.md) | 工具链命令 | esp32-c3 | 电池/充电管理：充电芯片使能与状态（命令与验证） | ESP32-C3 工具链命令速查表：充电芯片使能与状态（命令与验证）（ESP32-C3-WROOM-02 · R04-001） |
| [r04-esp32-c3-toolchain-002.md](./r04-esp32-c3-toolchain-002.md) | 工具链命令 | esp32-c3 | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | ESP32-C3 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-C3-DevKitM-1 · R04-002） |
| [r04-esp32-c3-toolchain-003.md](./r04-esp32-c3-toolchain-003.md) | 工具链命令 | esp32-c3 | 电池/充电管理：NTC 温度采样（命令与验证） | ESP32-C3 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-C3-SuperMini · R04-003） |
| [r04-esp32-c3-toolchain-004.md](./r04-esp32-c3-toolchain-004.md) | 工具链命令 | esp32-c3 | 电池/充电管理：欠压与过流保护（命令与验证） | ESP32-C3 工具链命令速查表：欠压与过流保护（命令与验证）（ESP32-C3-MINI-1 · R04-004） |
| [r04-esp32-c3-toolchain-005.md](./r04-esp32-c3-toolchain-005.md) | 工具链命令 | esp32-c3 | 电池/充电管理：电池保护板与均衡（命令与验证） | ESP32-C3 工具链命令速查表：电池保护板与均衡（命令与验证）（ESP32-C3-DevKitC-02 · R04-005） |
| [r04-esp32-c3-toolchain-006.md](./r04-esp32-c3-toolchain-006.md) | 工具链命令 | esp32-c3 | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | ESP32-C3 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（ESP32-C3-WROOM-02 · R04-006） |
| [r04-esp32-c3-toolchain-007.md](./r04-esp32-c3-toolchain-007.md) | 工具链命令 | esp32-c3 | 电池/充电管理：低功耗续航与休眠（命令与验证） | ESP32-C3 工具链命令速查表：低功耗续航与休眠（命令与验证）（ESP32-C3-DevKitM-1 · R04-007） |
| [r04-esp32-c3-toolchain-008.md](./r04-esp32-c3-toolchain-008.md) | 工具链命令 | esp32-c3 | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | ESP32-C3 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（ESP32-C3-SuperMini · R04-008） |
| [r04-esp32-c3-toolchain-009.md](./r04-esp32-c3-toolchain-009.md) | 工具链命令 | esp32-c3 | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | ESP32-C3 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（ESP32-C3-MINI-1 · R04-009） |
| [r04-esp32-c3-error-001.md](./r04-esp32-c3-error-001.md) | 错误码 | esp32-c3 | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | ESP32-C3 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（ESP32-C3-WROOM-02 · R04-001） |
| [r04-esp32-c3-error-002.md](./r04-esp32-c3-error-002.md) | 错误码 | esp32-c3 | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | ESP32-C3 错误码速查表：PWM 定时器与输出通道（定位与恢复）（ESP32-C3-DevKitM-1 · R04-002） |
| [r04-esp32-c3-error-003.md](./r04-esp32-c3-error-003.md) | 错误码 | esp32-c3 | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | ESP32-C3 错误码速查表：PWM 频率与占空比计算（定位与恢复）（ESP32-C3-SuperMini · R04-003） |
| [r04-esp32-c3-error-004.md](./r04-esp32-c3-error-004.md) | 错误码 | esp32-c3 | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | ESP32-C3 错误码速查表：PWM 互补输出与死区（定位与恢复）（ESP32-C3-MINI-1 · R04-004） |
| [r04-esp32-c3-error-005.md](./r04-esp32-c3-error-005.md) | 错误码 | esp32-c3 | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | ESP32-C3 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（ESP32-C3-DevKitC-02 · R04-005） |
| [r04-esp32-c3-error-006.md](./r04-esp32-c3-error-006.md) | 错误码 | esp32-c3 | PWM/定时输出：PWM 调光与限流（定位与恢复） | ESP32-C3 错误码速查表：PWM 调光与限流（定位与恢复）（ESP32-C3-WROOM-02 · R04-006） |
| [r04-esp32-c3-error-007.md](./r04-esp32-c3-error-007.md) | 错误码 | esp32-c3 | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | ESP32-C3 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（ESP32-C3-DevKitM-1 · R04-007） |
| [r04-esp32-c3-error-008.md](./r04-esp32-c3-error-008.md) | 错误码 | esp32-c3 | PWM/定时输出：PWM 刹车与急停保护（定位与恢复） | ESP32-C3 错误码速查表：PWM 刹车与急停保护（定位与恢复）（ESP32-C3-SuperMini · R04-008） |
| [r04-esp32-c3-api-001.md](./r04-esp32-c3-api-001.md) | API 对照 | esp32-c3 | PWM/定时输出：PWM 舵机 50Hz 控制（API 与寄存器） | ESP32-C3 API 对照速查表：PWM 舵机 50Hz 控制（API 与寄存器）（ESP32-C3-WROOM-02 · R04-001） |
| [r04-esp32-c3-api-002.md](./r04-esp32-c3-api-002.md) | API 对照 | esp32-c3 | PWM/定时输出：PWM 调光与限流（API 与寄存器） | ESP32-C3 API 对照速查表：PWM 调光与限流（API 与寄存器）（ESP32-C3-DevKitM-1 · R04-002） |
| [r04-esp32-c3-api-003.md](./r04-esp32-c3-api-003.md) | API 对照 | esp32-c3 | PWM/定时输出：PWM 输入捕获与编码器（API 与寄存器） | ESP32-C3 API 对照速查表：PWM 输入捕获与编码器（API 与寄存器）（ESP32-C3-SuperMini · R04-003） |
| [r04-esp32-c3-api-004.md](./r04-esp32-c3-api-004.md) | API 对照 | esp32-c3 | PWM/定时输出：PWM 刹车与急停保护（API 与寄存器） | ESP32-C3 API 对照速查表：PWM 刹车与急停保护（API 与寄存器）（ESP32-C3-MINI-1 · R04-004） |
| [r04-esp32-c3-api-005.md](./r04-esp32-c3-api-005.md) | API 对照 | esp32-c3 | PWM/定时输出：PWM 高频驱动与走线（API 与寄存器） | ESP32-C3 API 对照速查表：PWM 高频驱动与走线（API 与寄存器）（ESP32-C3-DevKitC-02 · R04-005） |
| [r04-esp32-c3-api-006.md](./r04-esp32-c3-api-006.md) | API 对照 | esp32-c3 | 电源/低功耗：主电源输入与稳压（API 与寄存器） | ESP32-C3 API 对照速查表：主电源输入与稳压（API 与寄存器）（ESP32-C3-WROOM-02 · R04-006） |
| [r04-esp32-c3-api-007.md](./r04-esp32-c3-api-007.md) | API 对照 | esp32-c3 | 电源/低功耗：电源去耦与地回流（API 与寄存器） | ESP32-C3 API 对照速查表：电源去耦与地回流（API 与寄存器）（ESP32-C3-DevKitM-1 · R04-007） |
| [r04-esp32-c3-api-008.md](./r04-esp32-c3-api-008.md) | API 对照 | esp32-c3 | 电源/低功耗：复位与上电时序（API 与寄存器） | ESP32-C3 API 对照速查表：复位与上电时序（API 与寄存器）（ESP32-C3-SuperMini · R04-008） |
| [r04-esp32-c3-porting-001.md](./r04-esp32-c3-porting-001.md) | 移植/验证 | esp32-c3 | ADC/模拟采样：ADC 采样时间与输入阻抗（迁移与回归） | ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——ADC 采样时间与输入阻抗（迁移与回归）（ESP32-C6 → ESP32-C3 · R04-001） |
| [r04-esp32-c3-porting-002.md](./r04-esp32-c3-porting-002.md) | 移植/验证 | esp32-c3 | ADC/模拟采样：ADC 分压采样与量程换算（迁移与回归） | ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——ADC 分压采样与量程换算（迁移与回归）（RP2040 → ESP32-C3 · R04-002） |
| [r04-esp32-c3-porting-003.md](./r04-esp32-c3-porting-003.md) | 移植/验证 | esp32-c3 | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——ADC 多通道扫描与 DMA（迁移与回归）（ESP32-S3 → ESP32-C3 · R04-003） |
| [r04-esp32-c3-porting-004.md](./r04-esp32-c3-porting-004.md) | 移植/验证 | esp32-c3 | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——ADC 校准与线性化（迁移与回归）（ESP32-C6 → ESP32-C3 · R04-004） |
| [r04-esp32-c3-porting-005.md](./r04-esp32-c3-porting-005.md) | 移植/验证 | esp32-c3 | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——ADC 噪声滤波与平均值（迁移与回归）（ESP32-C6 → ESP32-C3 · R04-005） |
| [r04-esp32-c3-porting-006.md](./r04-esp32-c3-porting-006.md) | 移植/验证 | esp32-c3 | ADC/模拟采样：ADC 过压保护与误差预算（迁移与回归） | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——ADC 过压保护与误差预算（迁移与回归）（ESP32-S3 → ESP32-C3 · R04-006） |
| [r04-esp32-c6-pinout-001.md](./r04-esp32-c6-pinout-001.md) | 引脚映射 | esp32-c6 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | ESP32-C6 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-C6-DevKitC-1 · R04-001） |
| [r04-esp32-c6-pinout-002.md](./r04-esp32-c6-pinout-002.md) | 引脚映射 | esp32-c6 | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | ESP32-C6 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ESP32-C6-WROOM-1 · R04-002） |
| [r04-esp32-c6-pinout-003.md](./r04-esp32-c6-pinout-003.md) | 引脚映射 | esp32-c6 | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | ESP32-C6 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-C6-DevKitM-1 · R04-003） |
| [r04-esp32-c6-pinout-004.md](./r04-esp32-c6-pinout-004.md) | 引脚映射 | esp32-c6 | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | ESP32-C6 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-C6-MINI-1 · R04-004） |
| [r04-esp32-c6-pinout-005.md](./r04-esp32-c6-pinout-005.md) | 引脚映射 | esp32-c6 | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | ESP32-C6 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-C6-WROOM-1-N8 · R04-005） |
| [r04-esp32-c6-pinout-006.md](./r04-esp32-c6-pinout-006.md) | 引脚映射 | esp32-c6 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | ESP32-C6 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-C6-DevKitC-1 · R04-006） |
| [r04-esp32-c6-pinout-007.md](./r04-esp32-c6-pinout-007.md) | 引脚映射 | esp32-c6 | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | ESP32-C6 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-C6-WROOM-1 · R04-007） |
| [r04-esp32-c6-pinout-008.md](./r04-esp32-c6-pinout-008.md) | 引脚映射 | esp32-c6 | PWM/定时输出：PWM 调光与限流（引脚与电气） | ESP32-C6 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-C6-DevKitM-1 · R04-008） |
| [r04-esp32-c6-pinout-009.md](./r04-esp32-c6-pinout-009.md) | 引脚映射 | esp32-c6 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | ESP32-C6 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ESP32-C6-MINI-1 · R04-009） |
| [r04-esp32-c6-pinout-010.md](./r04-esp32-c6-pinout-010.md) | 引脚映射 | esp32-c6 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | ESP32-C6 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-C6-WROOM-1-N8 · R04-010） |
| [r04-esp32-c6-pinout-011.md](./r04-esp32-c6-pinout-011.md) | 引脚映射 | esp32-c6 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | ESP32-C6 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ESP32-C6-DevKitC-1 · R04-011） |
| [r04-esp32-c6-pinout-012.md](./r04-esp32-c6-pinout-012.md) | 引脚映射 | esp32-c6 | 电源/低功耗：主电源输入与稳压（引脚与电气） | ESP32-C6 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-C6-WROOM-1 · R04-012） |
| [r04-esp32-c6-pinout-013.md](./r04-esp32-c6-pinout-013.md) | 引脚映射 | esp32-c6 | 电源/低功耗：电源去耦与地回流（引脚与电气） | ESP32-C6 引脚映射速查表：电源去耦与地回流（引脚与电气）（ESP32-C6-DevKitM-1 · R04-013） |
| [r04-esp32-c6-pinout-014.md](./r04-esp32-c6-pinout-014.md) | 引脚映射 | esp32-c6 | 电源/低功耗：复位与上电时序（引脚与电气） | ESP32-C6 引脚映射速查表：复位与上电时序（引脚与电气）（ESP32-C6-MINI-1 · R04-014） |
| [r04-esp32-c6-periph-001.md](./r04-esp32-c6-periph-001.md) | 外设/寄存器 | esp32-c6 | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | ESP32-C6 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（ESP32-C6-DevKitC-1 · R04-001） |
| [r04-esp32-c6-periph-002.md](./r04-esp32-c6-periph-002.md) | 外设/寄存器 | esp32-c6 | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | ESP32-C6 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（ESP32-C6-WROOM-1 · R04-002） |
| [r04-esp32-c6-periph-003.md](./r04-esp32-c6-periph-003.md) | 外设/寄存器 | esp32-c6 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | ESP32-C6 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ESP32-C6-DevKitM-1 · R04-003） |
| [r04-esp32-c6-periph-004.md](./r04-esp32-c6-periph-004.md) | 外设/寄存器 | esp32-c6 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | ESP32-C6 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（ESP32-C6-MINI-1 · R04-004） |
| [r04-esp32-c6-periph-005.md](./r04-esp32-c6-periph-005.md) | 外设/寄存器 | esp32-c6 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | ESP32-C6 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（ESP32-C6-WROOM-1-N8 · R04-005） |
| [r04-esp32-c6-periph-006.md](./r04-esp32-c6-periph-006.md) | 外设/寄存器 | esp32-c6 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | ESP32-C6 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（ESP32-C6-DevKitC-1 · R04-006） |
| [r04-esp32-c6-periph-007.md](./r04-esp32-c6-periph-007.md) | 外设/寄存器 | esp32-c6 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | ESP32-C6 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（ESP32-C6-WROOM-1 · R04-007） |
| [r04-esp32-c6-periph-008.md](./r04-esp32-c6-periph-008.md) | 外设/寄存器 | esp32-c6 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | ESP32-C6 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-C6-DevKitM-1 · R04-008） |
| [r04-esp32-c6-periph-009.md](./r04-esp32-c6-periph-009.md) | 外设/寄存器 | esp32-c6 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | ESP32-C6 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32-C6-MINI-1 · R04-009） |
| [r04-esp32-c6-periph-010.md](./r04-esp32-c6-periph-010.md) | 外设/寄存器 | esp32-c6 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | ESP32-C6 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（ESP32-C6-WROOM-1-N8 · R04-010） |
| [r04-esp32-c6-periph-011.md](./r04-esp32-c6-periph-011.md) | 外设/寄存器 | esp32-c6 | 电源/低功耗：复位与上电时序（寄存器与配置） | ESP32-C6 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-C6-DevKitC-1 · R04-011） |
| [r04-esp32-c6-periph-012.md](./r04-esp32-c6-periph-012.md) | 外设/寄存器 | esp32-c6 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | ESP32-C6 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-C6-WROOM-1 · R04-012） |
| [r04-esp32-c6-periph-013.md](./r04-esp32-c6-periph-013.md) | 外设/寄存器 | esp32-c6 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | ESP32-C6 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-C6-DevKitM-1 · R04-013） |
| [r04-esp32-c6-periph-014.md](./r04-esp32-c6-periph-014.md) | 外设/寄存器 | esp32-c6 | 电源/低功耗：核心电压与电源域（寄存器与配置） | ESP32-C6 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ESP32-C6-MINI-1 · R04-014） |
| [r04-esp32-c6-wiring-001.md](./r04-esp32-c6-wiring-001.md) | 模块接线 | esp32-c6 | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | ESP32-C6 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32-C6-DevKitC-1 · R04-001） |
| [r04-esp32-c6-wiring-002.md](./r04-esp32-c6-wiring-002.md) | 模块接线 | esp32-c6 | 电池/充电管理：电池电压采样与分压（接线与保护） | ESP32-C6 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32-C6-WROOM-1 · R04-002） |
| [r04-esp32-c6-wiring-003.md](./r04-esp32-c6-wiring-003.md) | 模块接线 | esp32-c6 | 电池/充电管理：充电芯片使能与状态（接线与保护） | ESP32-C6 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32-C6-DevKitM-1 · R04-003） |
| [r04-esp32-c6-wiring-004.md](./r04-esp32-c6-wiring-004.md) | 模块接线 | esp32-c6 | 电池/充电管理：电量计 I2C 与电压读取（接线与保护） | ESP32-C6 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32-C6-MINI-1 · R04-004） |
| [r04-esp32-c6-wiring-005.md](./r04-esp32-c6-wiring-005.md) | 模块接线 | esp32-c6 | 电池/充电管理：NTC 温度采样（接线与保护） | ESP32-C6 模块接线速查表：NTC 温度采样（接线与保护）（ESP32-C6-WROOM-1-N8 · R04-005） |
| [r04-esp32-c6-wiring-006.md](./r04-esp32-c6-wiring-006.md) | 模块接线 | esp32-c6 | 电池/充电管理：欠压与过流保护（接线与保护） | ESP32-C6 模块接线速查表：欠压与过流保护（接线与保护）（ESP32-C6-DevKitC-1 · R04-006） |
| [r04-esp32-c6-wiring-007.md](./r04-esp32-c6-wiring-007.md) | 模块接线 | esp32-c6 | 电池/充电管理：电池保护板与均衡（接线与保护） | ESP32-C6 模块接线速查表：电池保护板与均衡（接线与保护）（ESP32-C6-WROOM-1 · R04-007） |
| [r04-esp32-c6-wiring-008.md](./r04-esp32-c6-wiring-008.md) | 模块接线 | esp32-c6 | 电池/充电管理：电源路径与 USB 电池切换（接线与保护） | ESP32-C6 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（ESP32-C6-DevKitM-1 · R04-008） |
| [r04-esp32-c6-wiring-009.md](./r04-esp32-c6-wiring-009.md) | 模块接线 | esp32-c6 | 电池/充电管理：低功耗续航与休眠（接线与保护） | ESP32-C6 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32-C6-MINI-1 · R04-009） |
| [r04-esp32-c6-toolchain-001.md](./r04-esp32-c6-toolchain-001.md) | 工具链命令 | esp32-c6 | PWM/定时输出：PWM 调光与限流（命令与验证） | ESP32-C6 工具链命令速查表：PWM 调光与限流（命令与验证）（ESP32-C6-DevKitC-1 · R04-001） |
| [r04-esp32-c6-toolchain-002.md](./r04-esp32-c6-toolchain-002.md) | 工具链命令 | esp32-c6 | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | ESP32-C6 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（ESP32-C6-WROOM-1 · R04-002） |
| [r04-esp32-c6-toolchain-003.md](./r04-esp32-c6-toolchain-003.md) | 工具链命令 | esp32-c6 | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | ESP32-C6 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-C6-DevKitM-1 · R04-003） |
| [r04-esp32-c6-toolchain-004.md](./r04-esp32-c6-toolchain-004.md) | 工具链命令 | esp32-c6 | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | ESP32-C6 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（ESP32-C6-MINI-1 · R04-004） |
| [r04-esp32-c6-toolchain-005.md](./r04-esp32-c6-toolchain-005.md) | 工具链命令 | esp32-c6 | 电源/低功耗：主电源输入与稳压（命令与验证） | ESP32-C6 工具链命令速查表：主电源输入与稳压（命令与验证）（ESP32-C6-WROOM-1-N8 · R04-005） |
| [r04-esp32-c6-toolchain-006.md](./r04-esp32-c6-toolchain-006.md) | 工具链命令 | esp32-c6 | 电源/低功耗：电源去耦与地回流（命令与验证） | ESP32-C6 工具链命令速查表：电源去耦与地回流（命令与验证）（ESP32-C6-DevKitC-1 · R04-006） |
| [r04-esp32-c6-toolchain-007.md](./r04-esp32-c6-toolchain-007.md) | 工具链命令 | esp32-c6 | 电源/低功耗：复位与上电时序（命令与验证） | ESP32-C6 工具链命令速查表：复位与上电时序（命令与验证）（ESP32-C6-WROOM-1 · R04-007） |
| [r04-esp32-c6-toolchain-008.md](./r04-esp32-c6-toolchain-008.md) | 工具链命令 | esp32-c6 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | ESP32-C6 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（ESP32-C6-DevKitM-1 · R04-008） |
| [r04-esp32-c6-toolchain-009.md](./r04-esp32-c6-toolchain-009.md) | 工具链命令 | esp32-c6 | 电源/低功耗：低功耗模式与唤醒（命令与验证） | ESP32-C6 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ESP32-C6-MINI-1 · R04-009） |
| [r04-esp32-c6-toolchain-010.md](./r04-esp32-c6-toolchain-010.md) | 工具链命令 | esp32-c6 | 电源/低功耗：核心电压与电源域（命令与验证） | ESP32-C6 工具链命令速查表：核心电压与电源域（命令与验证）（ESP32-C6-WROOM-1-N8 · R04-010） |
| [r04-esp32-c6-error-001.md](./r04-esp32-c6-error-001.md) | 错误码 | esp32-c6 | 电机/执行器：编码器 A/B 相输入（定位与恢复） | ESP32-C6 错误码速查表：编码器 A/B 相输入（定位与恢复）（ESP32-C6-DevKitC-1 · R04-001） |
| [r04-esp32-c6-error-002.md](./r04-esp32-c6-error-002.md) | 错误码 | esp32-c6 | 电机/执行器：电机电流采样（定位与恢复） | ESP32-C6 错误码速查表：电机电流采样（定位与恢复）（ESP32-C6-WROOM-1 · R04-002） |
| [r04-esp32-c6-error-003.md](./r04-esp32-c6-error-003.md) | 错误码 | esp32-c6 | 电机/执行器：限位开关与急停输入（定位与恢复） | ESP32-C6 错误码速查表：限位开关与急停输入（定位与恢复）（ESP32-C6-DevKitM-1 · R04-003） |
| [r04-esp32-c6-error-004.md](./r04-esp32-c6-error-004.md) | 错误码 | esp32-c6 | 电机/执行器：舵机供电与 PWM（定位与恢复） | ESP32-C6 错误码速查表：舵机供电与 PWM（定位与恢复）（ESP32-C6-MINI-1 · R04-004） |
| [r04-esp32-c6-error-005.md](./r04-esp32-c6-error-005.md) | 错误码 | esp32-c6 | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | ESP32-C6 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（ESP32-C6-WROOM-1-N8 · R04-005） |
| [r04-esp32-c6-error-006.md](./r04-esp32-c6-error-006.md) | 错误码 | esp32-c6 | 电池/充电管理：电池电压采样与分压（定位与恢复） | ESP32-C6 错误码速查表：电池电压采样与分压（定位与恢复）（ESP32-C6-DevKitC-1 · R04-006） |
| [r04-esp32-c6-error-007.md](./r04-esp32-c6-error-007.md) | 错误码 | esp32-c6 | 电池/充电管理：充电芯片使能与状态（定位与恢复） | ESP32-C6 错误码速查表：充电芯片使能与状态（定位与恢复）（ESP32-C6-WROOM-1 · R04-007） |
| [r04-esp32-c6-error-008.md](./r04-esp32-c6-error-008.md) | 错误码 | esp32-c6 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | ESP32-C6 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-C6-DevKitM-1 · R04-008） |
| [r04-esp32-c6-api-001.md](./r04-esp32-c6-api-001.md) | API 对照 | esp32-c6 | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | ESP32-C6 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（ESP32-C6-DevKitC-1 · R04-001） |
| [r04-esp32-c6-api-002.md](./r04-esp32-c6-api-002.md) | API 对照 | esp32-c6 | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | ESP32-C6 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（ESP32-C6-WROOM-1 · R04-002） |
| [r04-esp32-c6-api-003.md](./r04-esp32-c6-api-003.md) | API 对照 | esp32-c6 | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | ESP32-C6 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（ESP32-C6-DevKitM-1 · R04-003） |
| [r04-esp32-c6-api-004.md](./r04-esp32-c6-api-004.md) | API 对照 | esp32-c6 | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | ESP32-C6 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（ESP32-C6-MINI-1 · R04-004） |
| [r04-esp32-c6-api-005.md](./r04-esp32-c6-api-005.md) | API 对照 | esp32-c6 | 电机/执行器：电机电流采样（API 与寄存器） | ESP32-C6 API 对照速查表：电机电流采样（API 与寄存器）（ESP32-C6-WROOM-1-N8 · R04-005） |
| [r04-esp32-c6-api-006.md](./r04-esp32-c6-api-006.md) | API 对照 | esp32-c6 | 电机/执行器：限位开关与急停输入（API 与寄存器） | ESP32-C6 API 对照速查表：限位开关与急停输入（API 与寄存器）（ESP32-C6-DevKitC-1 · R04-006） |
| [r04-esp32-c6-api-007.md](./r04-esp32-c6-api-007.md) | API 对照 | esp32-c6 | 电机/执行器：舵机供电与 PWM（API 与寄存器） | ESP32-C6 API 对照速查表：舵机供电与 PWM（API 与寄存器）（ESP32-C6-WROOM-1 · R04-007） |
| [r04-esp32-c6-api-008.md](./r04-esp32-c6-api-008.md) | API 对照 | esp32-c6 | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | ESP32-C6 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（ESP32-C6-DevKitM-1 · R04-008） |
| [r04-esp32-c6-api-009.md](./r04-esp32-c6-api-009.md) | API 对照 | esp32-c6 | 电池/充电管理：电池电压采样与分压（API 与寄存器） | ESP32-C6 API 对照速查表：电池电压采样与分压（API 与寄存器）（ESP32-C6-MINI-1 · R04-009） |
| [r04-esp32-c6-porting-001.md](./r04-esp32-c6-porting-001.md) | 移植/验证 | esp32-c6 | 电源/低功耗：主电源输入与稳压（迁移与回归） | ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——主电源输入与稳压（迁移与回归）（RP2040 → ESP32-C6 · R04-001） |
| [r04-esp32-c6-porting-002.md](./r04-esp32-c6-porting-002.md) | 移植/验证 | esp32-c6 | 电源/低功耗：电源去耦与地回流（迁移与回归） | ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——电源去耦与地回流（迁移与回归）（STM32F4 → ESP32-C6 · R04-002） |
| [r04-esp32-c6-porting-003.md](./r04-esp32-c6-porting-003.md) | 移植/验证 | esp32-c6 | 电源/低功耗：复位与上电时序（迁移与回归） | ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——复位与上电时序（迁移与回归）（RP2040 → ESP32-C6 · R04-003） |
| [r04-esp32-c6-porting-004.md](./r04-esp32-c6-porting-004.md) | 移植/验证 | esp32-c6 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——模拟电源 AVCC/VDDA 与参考（迁移与回归）（ESP32 classic → ESP32-C6 · R04-004） |
| [r04-esp32-c6-porting-005.md](./r04-esp32-c6-porting-005.md) | 移植/验证 | esp32-c6 | 电源/低功耗：低功耗模式与唤醒（迁移与回归） | ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——低功耗模式与唤醒（迁移与回归）（ESP32-S2 → ESP32-C6 · R04-005） |
| [r04-esp32-c6-porting-006.md](./r04-esp32-c6-porting-006.md) | 移植/验证 | esp32-c6 | 电源/低功耗：核心电压与电源域（迁移与回归） | ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——核心电压与电源域（迁移与回归）（ESP32-C3 → ESP32-C6 · R04-006） |
| [r04-esp32-classic-pinout-001.md](./r04-esp32-classic-pinout-001.md) | 引脚映射 | esp32-classic | 电源/低功耗：电源去耦与地回流（引脚与电气） | ESP32 classic 引脚映射速查表：电源去耦与地回流（引脚与电气）（ESP32-WROOM-32E · R04-001） |
| [r04-esp32-classic-pinout-002.md](./r04-esp32-classic-pinout-002.md) | 引脚映射 | esp32-classic | 电源/低功耗：复位与上电时序（引脚与电气） | ESP32 classic 引脚映射速查表：复位与上电时序（引脚与电气）（ESP32-WROVER-E · R04-002） |
| [r04-esp32-classic-pinout-003.md](./r04-esp32-classic-pinout-003.md) | 引脚映射 | esp32-classic | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | ESP32 classic 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-DevKitC V4 · R04-003） |
| [r04-esp32-classic-pinout-004.md](./r04-esp32-classic-pinout-004.md) | 引脚映射 | esp32-classic | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | ESP32 classic 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ESP32-PICO-D4 · R04-004） |
| [r04-esp32-classic-pinout-005.md](./r04-esp32-classic-pinout-005.md) | 引脚映射 | esp32-classic | 电源/低功耗：核心电压与电源域（引脚与电气） | ESP32 classic 引脚映射速查表：核心电压与电源域（引脚与电气）（ESP32-WROOM-32UE · R04-005） |
| [r04-esp32-classic-pinout-006.md](./r04-esp32-classic-pinout-006.md) | 引脚映射 | esp32-classic | 电源/低功耗：电流采样与功耗测量（引脚与电气） | ESP32 classic 引脚映射速查表：电流采样与功耗测量（引脚与电气）（ESP32-WROOM-32E · R04-006） |
| [r04-esp32-classic-pinout-007.md](./r04-esp32-classic-pinout-007.md) | 引脚映射 | esp32-classic | 电源/低功耗：保险丝与反接保护（引脚与电气） | ESP32 classic 引脚映射速查表：保险丝与反接保护（引脚与电气）（ESP32-WROVER-E · R04-007） |
| [r04-esp32-classic-pinout-008.md](./r04-esp32-classic-pinout-008.md) | 引脚映射 | esp32-classic | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | ESP32 classic 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-DevKitC V4 · R04-008） |
| [r04-esp32-classic-pinout-009.md](./r04-esp32-classic-pinout-009.md) | 引脚映射 | esp32-classic | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | ESP32 classic 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（ESP32-PICO-D4 · R04-009） |
| [r04-esp32-classic-pinout-010.md](./r04-esp32-classic-pinout-010.md) | 引脚映射 | esp32-classic | 电机/执行器：步进电机脉冲与方向（引脚与电气） | ESP32 classic 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（ESP32-WROOM-32UE · R04-010） |
| [r04-esp32-classic-pinout-011.md](./r04-esp32-classic-pinout-011.md) | 引脚映射 | esp32-classic | 电机/执行器：编码器 A/B 相输入（引脚与电气） | ESP32 classic 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（ESP32-WROOM-32E · R04-011） |
| [r04-esp32-classic-pinout-012.md](./r04-esp32-classic-pinout-012.md) | 引脚映射 | esp32-classic | 电机/执行器：电机电流采样（引脚与电气） | ESP32 classic 引脚映射速查表：电机电流采样（引脚与电气）（ESP32-WROVER-E · R04-012） |
| [r04-esp32-classic-periph-001.md](./r04-esp32-classic-periph-001.md) | 外设/寄存器 | esp32-classic | 电源/低功耗：保险丝与反接保护（寄存器与配置） | ESP32 classic 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32-WROOM-32E · R04-001） |
| [r04-esp32-classic-periph-002.md](./r04-esp32-classic-periph-002.md) | 外设/寄存器 | esp32-classic | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | ESP32 classic 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32-WROVER-E · R04-002） |
| [r04-esp32-classic-periph-003.md](./r04-esp32-classic-periph-003.md) | 外设/寄存器 | esp32-classic | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | ESP32 classic 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32-DevKitC V4 · R04-003） |
| [r04-esp32-classic-periph-004.md](./r04-esp32-classic-periph-004.md) | 外设/寄存器 | esp32-classic | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | ESP32 classic 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（ESP32-PICO-D4 · R04-004） |
| [r04-esp32-classic-periph-005.md](./r04-esp32-classic-periph-005.md) | 外设/寄存器 | esp32-classic | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | ESP32 classic 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（ESP32-WROOM-32UE · R04-005） |
| [r04-esp32-classic-periph-006.md](./r04-esp32-classic-periph-006.md) | 外设/寄存器 | esp32-classic | 电机/执行器：电机电流采样（寄存器与配置） | ESP32 classic 外设/寄存器速查表：电机电流采样（寄存器与配置）（ESP32-WROOM-32E · R04-006） |
| [r04-esp32-classic-periph-007.md](./r04-esp32-classic-periph-007.md) | 外设/寄存器 | esp32-classic | 电机/执行器：限位开关与急停输入（寄存器与配置） | ESP32 classic 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（ESP32-WROVER-E · R04-007） |
| [r04-esp32-classic-periph-008.md](./r04-esp32-classic-periph-008.md) | 外设/寄存器 | esp32-classic | 电机/执行器：舵机供电与 PWM（寄存器与配置） | ESP32 classic 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（ESP32-DevKitC V4 · R04-008） |
| [r04-esp32-classic-periph-009.md](./r04-esp32-classic-periph-009.md) | 外设/寄存器 | esp32-classic | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | ESP32 classic 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（ESP32-PICO-D4 · R04-009） |
| [r04-esp32-classic-periph-010.md](./r04-esp32-classic-periph-010.md) | 外设/寄存器 | esp32-classic | 电池/充电管理：电池电压采样与分压（寄存器与配置） | ESP32 classic 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（ESP32-WROOM-32UE · R04-010） |
| [r04-esp32-classic-periph-011.md](./r04-esp32-classic-periph-011.md) | 外设/寄存器 | esp32-classic | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | ESP32 classic 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-WROOM-32E · R04-011） |
| [r04-esp32-classic-periph-012.md](./r04-esp32-classic-periph-012.md) | 外设/寄存器 | esp32-classic | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | ESP32 classic 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32-WROVER-E · R04-012） |
| [r04-esp32-classic-wiring-001.md](./r04-esp32-classic-wiring-001.md) | 模块接线 | esp32-classic | PWM/定时输出：PWM 高频驱动与走线（接线与保护） | ESP32 classic 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ESP32-WROOM-32E · R04-001） |
| [r04-esp32-classic-wiring-002.md](./r04-esp32-classic-wiring-002.md) | 模块接线 | esp32-classic | 电源/低功耗：主电源输入与稳压（接线与保护） | ESP32 classic 模块接线速查表：主电源输入与稳压（接线与保护）（ESP32-WROVER-E · R04-002） |
| [r04-esp32-classic-wiring-003.md](./r04-esp32-classic-wiring-003.md) | 模块接线 | esp32-classic | 电源/低功耗：电源去耦与地回流（接线与保护） | ESP32 classic 模块接线速查表：电源去耦与地回流（接线与保护）（ESP32-DevKitC V4 · R04-003） |
| [r04-esp32-classic-wiring-004.md](./r04-esp32-classic-wiring-004.md) | 模块接线 | esp32-classic | 电源/低功耗：复位与上电时序（接线与保护） | ESP32 classic 模块接线速查表：复位与上电时序（接线与保护）（ESP32-PICO-D4 · R04-004） |
| [r04-esp32-classic-wiring-005.md](./r04-esp32-classic-wiring-005.md) | 模块接线 | esp32-classic | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | ESP32 classic 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（ESP32-WROOM-32UE · R04-005） |
| [r04-esp32-classic-wiring-006.md](./r04-esp32-classic-wiring-006.md) | 模块接线 | esp32-classic | 电源/低功耗：低功耗模式与唤醒（接线与保护） | ESP32 classic 模块接线速查表：低功耗模式与唤醒（接线与保护）（ESP32-WROOM-32E · R04-006） |
| [r04-esp32-classic-wiring-007.md](./r04-esp32-classic-wiring-007.md) | 模块接线 | esp32-classic | 电源/低功耗：核心电压与电源域（接线与保护） | ESP32 classic 模块接线速查表：核心电压与电源域（接线与保护）（ESP32-WROVER-E · R04-007） |
| [r04-esp32-classic-toolchain-001.md](./r04-esp32-classic-toolchain-001.md) | 工具链命令 | esp32-classic | ADC/模拟采样：ADC 噪声滤波与平均值（命令与验证） | ESP32 classic 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（ESP32-WROOM-32E · R04-001） |
| [r04-esp32-classic-toolchain-002.md](./r04-esp32-classic-toolchain-002.md) | 工具链命令 | esp32-classic | ADC/模拟采样：ADC 过压保护与误差预算（命令与验证） | ESP32 classic 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（ESP32-WROVER-E · R04-002） |
| [r04-esp32-classic-toolchain-003.md](./r04-esp32-classic-toolchain-003.md) | 工具链命令 | esp32-classic | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | ESP32 classic 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（ESP32-DevKitC V4 · R04-003） |
| [r04-esp32-classic-toolchain-004.md](./r04-esp32-classic-toolchain-004.md) | 工具链命令 | esp32-classic | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | ESP32 classic 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（ESP32-PICO-D4 · R04-004） |
| [r04-esp32-classic-toolchain-005.md](./r04-esp32-classic-toolchain-005.md) | 工具链命令 | esp32-classic | PWM/定时输出：PWM 互补输出与死区（命令与验证） | ESP32 classic 工具链命令速查表：PWM 互补输出与死区（命令与验证）（ESP32-WROOM-32UE · R04-005） |
| [r04-esp32-classic-toolchain-006.md](./r04-esp32-classic-toolchain-006.md) | 工具链命令 | esp32-classic | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | ESP32 classic 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（ESP32-WROOM-32E · R04-006） |
| [r04-esp32-classic-toolchain-007.md](./r04-esp32-classic-toolchain-007.md) | 工具链命令 | esp32-classic | PWM/定时输出：PWM 调光与限流（命令与验证） | ESP32 classic 工具链命令速查表：PWM 调光与限流（命令与验证）（ESP32-WROVER-E · R04-007） |
| [r04-esp32-classic-toolchain-008.md](./r04-esp32-classic-toolchain-008.md) | 工具链命令 | esp32-classic | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | ESP32 classic 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（ESP32-DevKitC V4 · R04-008） |
| [r04-esp32-classic-toolchain-009.md](./r04-esp32-classic-toolchain-009.md) | 工具链命令 | esp32-classic | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | ESP32 classic 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-PICO-D4 · R04-009） |
| [r04-esp32-classic-error-001.md](./r04-esp32-classic-error-001.md) | 错误码 | esp32-classic | PWM/定时输出：PWM 高频驱动与走线（定位与恢复） | ESP32 classic 错误码速查表：PWM 高频驱动与走线（定位与恢复）（ESP32-WROOM-32E · R04-001） |
| [r04-esp32-classic-error-002.md](./r04-esp32-classic-error-002.md) | 错误码 | esp32-classic | 电源/低功耗：主电源输入与稳压（定位与恢复） | ESP32 classic 错误码速查表：主电源输入与稳压（定位与恢复）（ESP32-WROVER-E · R04-002） |
| [r04-esp32-classic-error-003.md](./r04-esp32-classic-error-003.md) | 错误码 | esp32-classic | 电源/低功耗：电源去耦与地回流（定位与恢复） | ESP32 classic 错误码速查表：电源去耦与地回流（定位与恢复）（ESP32-DevKitC V4 · R04-003） |
| [r04-esp32-classic-error-004.md](./r04-esp32-classic-error-004.md) | 错误码 | esp32-classic | 电源/低功耗：复位与上电时序（定位与恢复） | ESP32 classic 错误码速查表：复位与上电时序（定位与恢复）（ESP32-PICO-D4 · R04-004） |
| [r04-esp32-classic-error-005.md](./r04-esp32-classic-error-005.md) | 错误码 | esp32-classic | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | ESP32 classic 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（ESP32-WROOM-32UE · R04-005） |
| [r04-esp32-classic-error-006.md](./r04-esp32-classic-error-006.md) | 错误码 | esp32-classic | 电源/低功耗：低功耗模式与唤醒（定位与恢复） | ESP32 classic 错误码速查表：低功耗模式与唤醒（定位与恢复）（ESP32-WROOM-32E · R04-006） |
| [r04-esp32-classic-error-007.md](./r04-esp32-classic-error-007.md) | 错误码 | esp32-classic | 电源/低功耗：核心电压与电源域（定位与恢复） | ESP32 classic 错误码速查表：核心电压与电源域（定位与恢复）（ESP32-WROVER-E · R04-007） |
| [r04-esp32-classic-api-001.md](./r04-esp32-classic-api-001.md) | API 对照 | esp32-classic | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | ESP32 classic API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（ESP32-WROOM-32E · R04-001） |
| [r04-esp32-classic-api-002.md](./r04-esp32-classic-api-002.md) | API 对照 | esp32-classic | 电池/充电管理：NTC 温度采样（API 与寄存器） | ESP32 classic API 对照速查表：NTC 温度采样（API 与寄存器）（ESP32-WROVER-E · R04-002） |
| [r04-esp32-classic-api-003.md](./r04-esp32-classic-api-003.md) | API 对照 | esp32-classic | 电池/充电管理：欠压与过流保护（API 与寄存器） | ESP32 classic API 对照速查表：欠压与过流保护（API 与寄存器）（ESP32-DevKitC V4 · R04-003） |
| [r04-esp32-classic-api-004.md](./r04-esp32-classic-api-004.md) | API 对照 | esp32-classic | 电池/充电管理：电池保护板与均衡（API 与寄存器） | ESP32 classic API 对照速查表：电池保护板与均衡（API 与寄存器）（ESP32-PICO-D4 · R04-004） |
| [r04-esp32-classic-api-005.md](./r04-esp32-classic-api-005.md) | API 对照 | esp32-classic | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | ESP32 classic API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（ESP32-WROOM-32UE · R04-005） |
| [r04-esp32-classic-api-006.md](./r04-esp32-classic-api-006.md) | API 对照 | esp32-classic | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | ESP32 classic API 对照速查表：低功耗续航与休眠（API 与寄存器）（ESP32-WROOM-32E · R04-006） |
| [r04-esp32-classic-api-007.md](./r04-esp32-classic-api-007.md) | API 对照 | esp32-classic | ADC/模拟采样：ADC 通道分配与输入引脚（API 与寄存器） | ESP32 classic API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（ESP32-WROVER-E · R04-007） |
| [r04-esp32-classic-porting-001.md](./r04-esp32-classic-porting-001.md) | 移植/验证 | esp32-classic | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——PWM 舵机 50Hz 控制（迁移与回归）（RP2040 → ESP32 classic · R04-001） |
| [r04-esp32-classic-porting-002.md](./r04-esp32-classic-porting-002.md) | 移植/验证 | esp32-classic | PWM/定时输出：PWM 调光与限流（迁移与回归） | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——PWM 调光与限流（迁移与回归）（RP2040 → ESP32 classic · R04-002） |
| [r04-esp32-classic-porting-003.md](./r04-esp32-classic-porting-003.md) | 移植/验证 | esp32-classic | PWM/定时输出：PWM 输入捕获与编码器（迁移与回归） | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——PWM 输入捕获与编码器（迁移与回归）（ESP32-S3 → ESP32 classic · R04-003） |
| [r04-esp32-classic-porting-004.md](./r04-esp32-classic-porting-004.md) | 移植/验证 | esp32-classic | PWM/定时输出：PWM 刹车与急停保护（迁移与回归） | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——PWM 刹车与急停保护（迁移与回归）（RP2040 → ESP32 classic · R04-004） |
| [r04-esp32-classic-porting-005.md](./r04-esp32-classic-porting-005.md) | 移植/验证 | esp32-classic | PWM/定时输出：PWM 高频驱动与走线（迁移与回归） | ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——PWM 高频驱动与走线（迁移与回归）（ESP32-S2 → ESP32 classic · R04-005） |
| [r04-esp32-classic-porting-006.md](./r04-esp32-classic-porting-006.md) | 移植/验证 | esp32-classic | 电源/低功耗：主电源输入与稳压（迁移与回归） | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——主电源输入与稳压（迁移与回归）（ESP32-S3 → ESP32 classic · R04-006） |
| [r04-esp32-cross-pinout-001.md](./r04-esp32-cross-pinout-001.md) | 引脚映射 | esp32-cross | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32 classic ↔ ESP32-S2 · R04-001） |
| [r04-esp32-cross-pinout-002.md](./r04-esp32-cross-pinout-002.md) | 引脚映射 | esp32-cross | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ESP32 classic ↔ ESP32-S3 · R04-002） |
| [r04-esp32-cross-pinout-003.md](./r04-esp32-cross-pinout-003.md) | 引脚映射 | esp32-cross | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32 classic ↔ ESP32-C3 · R04-003） |
| [r04-esp32-cross-pinout-004.md](./r04-esp32-cross-pinout-004.md) | 引脚映射 | esp32-cross | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32 classic ↔ ESP32-C6 · R04-004） |
| [r04-esp32-cross-pinout-005.md](./r04-esp32-cross-pinout-005.md) | 引脚映射 | esp32-cross | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-005） |
| [r04-esp32-cross-pinout-006.md](./r04-esp32-cross-pinout-006.md) | 引脚映射 | esp32-cross | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S2 ↔ ESP32-S3 · R04-006） |
| [r04-esp32-cross-periph-001.md](./r04-esp32-cross-periph-001.md) | 外设/寄存器 | esp32-cross | ADC/模拟采样：ADC 采样时间与输入阻抗（寄存器与配置） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：ADC 采样时间与输入阻抗（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-001） |
| [r04-esp32-cross-periph-002.md](./r04-esp32-cross-periph-002.md) | 外设/寄存器 | esp32-cross | ADC/模拟采样：ADC 分压采样与量程换算（寄存器与配置） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（ESP32 classic ↔ ESP32-C6 · R04-002） |
| [r04-esp32-cross-periph-003.md](./r04-esp32-cross-periph-003.md) | 外设/寄存器 | esp32-cross | ADC/模拟采样：ADC 多通道扫描与 DMA（寄存器与配置） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-003） |
| [r04-esp32-cross-periph-004.md](./r04-esp32-cross-periph-004.md) | 外设/寄存器 | esp32-cross | ADC/模拟采样：ADC 校准与线性化（寄存器与配置） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（ESP32-S2 ↔ ESP32-S3 · R04-004） |
| [r04-esp32-cross-periph-005.md](./r04-esp32-cross-periph-005.md) | 外设/寄存器 | esp32-cross | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（ESP32-S2 ↔ ESP32-C3 · R04-005） |
| [r04-esp32-cross-periph-006.md](./r04-esp32-cross-periph-006.md) | 外设/寄存器 | esp32-cross | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ESP32-S2 ↔ ESP32-C6 · R04-006） |
| [r04-esp32-cross-wiring-001.md](./r04-esp32-cross-wiring-001.md) | 模块接线 | esp32-cross | ADC/模拟采样：ADC 过压保护与误差预算（接线与保护） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 过压保护与误差预算（接线与保护）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-001） |
| [r04-esp32-cross-wiring-002.md](./r04-esp32-cross-wiring-002.md) | 模块接线 | esp32-cross | PWM/定时输出：PWM 定时器与输出通道（接线与保护） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：PWM 定时器与输出通道（接线与保护）（ESP32-S2 ↔ ESP32-S3 · R04-002） |
| [r04-esp32-cross-wiring-003.md](./r04-esp32-cross-wiring-003.md) | 模块接线 | esp32-cross | PWM/定时输出：PWM 频率与占空比计算（接线与保护） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：PWM 频率与占空比计算（接线与保护）（ESP32-S2 ↔ ESP32-C3 · R04-003） |
| [r04-esp32-cross-toolchain-001.md](./r04-esp32-cross-toolchain-001.md) | 工具链命令 | esp32-cross | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ESP32-S2 ↔ ESP32-C3 · R04-001） |
| [r04-esp32-cross-toolchain-002.md](./r04-esp32-cross-toolchain-002.md) | 工具链命令 | esp32-cross | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（ESP32-S2 ↔ ESP32-C6 · R04-002） |
| [r04-esp32-cross-toolchain-003.md](./r04-esp32-cross-toolchain-003.md) | 工具链命令 | esp32-cross | 电源/低功耗：主电源输入与稳压（命令与验证） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 工具链命令速查表：主电源输入与稳压（命令与验证）（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R04-003） |
| [r04-esp32-cross-toolchain-004.md](./r04-esp32-cross-toolchain-004.md) | 工具链命令 | esp32-cross | 电源/低功耗：电源去耦与地回流（命令与验证） | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：电源去耦与地回流（命令与验证）（ESP32-S3 ↔ ESP32-C3 · R04-004） |
| [r04-esp32-cross-error-001.md](./r04-esp32-cross-error-001.md) | 错误码 | esp32-cross | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R04-001） |
| [r04-esp32-cross-error-002.md](./r04-esp32-cross-error-002.md) | 错误码 | esp32-cross | 电池/充电管理：电池电压采样与分压（定位与恢复） | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 错误码速查表：电池电压采样与分压（定位与恢复）（ESP32-S3 ↔ ESP32-C3 · R04-002） |
| [r04-esp32-cross-error-003.md](./r04-esp32-cross-error-003.md) | 错误码 | esp32-cross | 电池/充电管理：充电芯片使能与状态（定位与恢复） | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：充电芯片使能与状态（定位与恢复）（ESP32-S3 ↔ ESP32-C6 · R04-003） |
| [r04-esp32-cross-error-004.md](./r04-esp32-cross-error-004.md) | 错误码 | esp32-cross | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R04-004） |
| [r04-esp32-cross-api-001.md](./r04-esp32-cross-api-001.md) | API 对照 | esp32-cross | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（ESP32-S3 ↔ ESP32-C6 · R04-001） |
| [r04-esp32-cross-api-002.md](./r04-esp32-cross-api-002.md) | API 对照 | esp32-cross | 电机/执行器：电机电流采样（API 与寄存器） | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：电机电流采样（API 与寄存器）（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R04-002） |
| [r04-esp32-cross-api-003.md](./r04-esp32-cross-api-003.md) | API 对照 | esp32-cross | 电机/执行器：限位开关与急停输入（API 与寄存器） | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：限位开关与急停输入（API 与寄存器）（ESP32-C3 ↔ ESP32-C6 · R04-003） |
| [r04-esp32-cross-api-004.md](./r04-esp32-cross-api-004.md) | API 对照 | esp32-cross | 电机/执行器：舵机供电与 PWM（API 与寄存器） | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：舵机供电与 PWM（API 与寄存器）（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R04-004） |
| [r04-esp32-cross-porting-001.md](./r04-esp32-cross-porting-001.md) | 移植/验证 | esp32-cross | 电机/执行器：舵机供电与 PWM（迁移与回归） | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——舵机供电与 PWM（迁移与回归）（ESP32-C3 ↔ ESP32-C6 · R04-001） |
| [r04-esp32-cross-porting-002.md](./r04-esp32-cross-porting-002.md) | 移植/验证 | esp32-cross | 电机/执行器：MOSFET 栅极驱动与续流（迁移与回归） | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——MOSFET 栅极驱动与续流（迁移与回归）（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R04-002） |
| [r04-esp32-cross-porting-003.md](./r04-esp32-cross-porting-003.md) | 移植/验证 | esp32-cross | 电池/充电管理：电池电压采样与分压（迁移与回归） | ESP32 家族跨型号｜ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C2/C5/C61/H2/P4——电池电压采样与分压（迁移与回归）（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 · R04-003） |
| [r04-esp32-others-pinout-001.md](./r04-esp32-others-pinout-001.md) | 引脚映射 | esp32-others | 电源/低功耗：主电源输入与稳压（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-C2-DevKitM-1 · R04-001） |
| [r04-esp32-others-pinout-002.md](./r04-esp32-others-pinout-002.md) | 引脚映射 | esp32-others | 电源/低功耗：电源去耦与地回流（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电源去耦与地回流（引脚与电气）（ESP32-C5-DevKitC-1 · R04-002） |
| [r04-esp32-others-pinout-003.md](./r04-esp32-others-pinout-003.md) | 引脚映射 | esp32-others | 电源/低功耗：复位与上电时序（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：复位与上电时序（引脚与电气）（ESP32-C61-DevKitC-1 · R04-003） |
| [r04-esp32-others-pinout-004.md](./r04-esp32-others-pinout-004.md) | 引脚映射 | esp32-others | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-H2-DevKitM-1 · R04-004） |
| [r04-esp32-others-pinout-005.md](./r04-esp32-others-pinout-005.md) | 引脚映射 | esp32-others | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ESP32-P4-Function-EV-Board · R04-005） |
| [r04-esp32-others-pinout-006.md](./r04-esp32-others-pinout-006.md) | 引脚映射 | esp32-others | 电源/低功耗：核心电压与电源域（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：核心电压与电源域（引脚与电气）（ESP32-C2-DevKitM-1 · R04-006） |
| [r04-esp32-others-pinout-007.md](./r04-esp32-others-pinout-007.md) | 引脚映射 | esp32-others | 电源/低功耗：电流采样与功耗测量（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电流采样与功耗测量（引脚与电气）（ESP32-C5-DevKitC-1 · R04-007） |
| [r04-esp32-others-pinout-008.md](./r04-esp32-others-pinout-008.md) | 引脚映射 | esp32-others | 电源/低功耗：保险丝与反接保护（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：保险丝与反接保护（引脚与电气）（ESP32-C61-DevKitC-1 · R04-008） |
| [r04-esp32-others-pinout-009.md](./r04-esp32-others-pinout-009.md) | 引脚映射 | esp32-others | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-H2-DevKitM-1 · R04-009） |
| [r04-esp32-others-pinout-010.md](./r04-esp32-others-pinout-010.md) | 引脚映射 | esp32-others | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（ESP32-P4-Function-EV-Board · R04-010） |
| [r04-esp32-others-pinout-011.md](./r04-esp32-others-pinout-011.md) | 引脚映射 | esp32-others | 电机/执行器：步进电机脉冲与方向（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（ESP32-C2-DevKitM-1 · R04-011） |
| [r04-esp32-others-pinout-012.md](./r04-esp32-others-pinout-012.md) | 引脚映射 | esp32-others | 电机/执行器：编码器 A/B 相输入（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（ESP32-C5-DevKitC-1 · R04-012） |
| [r04-esp32-others-pinout-013.md](./r04-esp32-others-pinout-013.md) | 引脚映射 | esp32-others | 电机/执行器：电机电流采样（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电机电流采样（引脚与电气）（ESP32-C61-DevKitC-1 · R04-013） |
| [r04-esp32-others-pinout-014.md](./r04-esp32-others-pinout-014.md) | 引脚映射 | esp32-others | 电机/执行器：限位开关与急停输入（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：限位开关与急停输入（引脚与电气）（ESP32-H2-DevKitM-1 · R04-014） |
| [r04-esp32-others-pinout-015.md](./r04-esp32-others-pinout-015.md) | 引脚映射 | esp32-others | 电机/执行器：舵机供电与 PWM（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：舵机供电与 PWM（引脚与电气）（ESP32-P4-Function-EV-Board · R04-015） |
| [r04-esp32-others-pinout-016.md](./r04-esp32-others-pinout-016.md) | 引脚映射 | esp32-others | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（ESP32-C2-DevKitM-1 · R04-016） |
| [r04-esp32-others-pinout-017.md](./r04-esp32-others-pinout-017.md) | 引脚映射 | esp32-others | 电池/充电管理：电池电压采样与分压（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电池电压采样与分压（引脚与电气）（ESP32-C5-DevKitC-1 · R04-017） |
| [r04-esp32-others-pinout-018.md](./r04-esp32-others-pinout-018.md) | 引脚映射 | esp32-others | 电池/充电管理：充电芯片使能与状态（引脚与电气） | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：充电芯片使能与状态（引脚与电气）（ESP32-C61-DevKitC-1 · R04-018） |
| [r04-esp32-others-periph-001.md](./r04-esp32-others-periph-001.md) | 外设/寄存器 | esp32-others | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（ESP32-C2-DevKitM-1 · R04-001） |
| [r04-esp32-others-periph-002.md](./r04-esp32-others-periph-002.md) | 外设/寄存器 | esp32-others | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-C5-DevKitC-1 · R04-002） |
| [r04-esp32-others-periph-003.md](./r04-esp32-others-periph-003.md) | 外设/寄存器 | esp32-others | 电源/低功耗：主电源输入与稳压（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32-C61-DevKitC-1 · R04-003） |
| [r04-esp32-others-periph-004.md](./r04-esp32-others-periph-004.md) | 外设/寄存器 | esp32-others | 电源/低功耗：电源去耦与地回流（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（ESP32-H2-DevKitM-1 · R04-004） |
| [r04-esp32-others-periph-005.md](./r04-esp32-others-periph-005.md) | 外设/寄存器 | esp32-others | 电源/低功耗：复位与上电时序（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-P4-Function-EV-Board · R04-005） |
| [r04-esp32-others-periph-006.md](./r04-esp32-others-periph-006.md) | 外设/寄存器 | esp32-others | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-C2-DevKitM-1 · R04-006） |
| [r04-esp32-others-periph-007.md](./r04-esp32-others-periph-007.md) | 外设/寄存器 | esp32-others | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-C5-DevKitC-1 · R04-007） |
| [r04-esp32-others-periph-008.md](./r04-esp32-others-periph-008.md) | 外设/寄存器 | esp32-others | 电源/低功耗：核心电压与电源域（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ESP32-C61-DevKitC-1 · R04-008） |
| [r04-esp32-others-periph-009.md](./r04-esp32-others-periph-009.md) | 外设/寄存器 | esp32-others | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-H2-DevKitM-1 · R04-009） |
| [r04-esp32-others-periph-010.md](./r04-esp32-others-periph-010.md) | 外设/寄存器 | esp32-others | 电源/低功耗：保险丝与反接保护（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32-P4-Function-EV-Board · R04-010） |
| [r04-esp32-others-periph-011.md](./r04-esp32-others-periph-011.md) | 外设/寄存器 | esp32-others | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32-C2-DevKitM-1 · R04-011） |
| [r04-esp32-others-periph-012.md](./r04-esp32-others-periph-012.md) | 外设/寄存器 | esp32-others | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32-C5-DevKitC-1 · R04-012） |
| [r04-esp32-others-periph-013.md](./r04-esp32-others-periph-013.md) | 外设/寄存器 | esp32-others | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（ESP32-C61-DevKitC-1 · R04-013） |
| [r04-esp32-others-periph-014.md](./r04-esp32-others-periph-014.md) | 外设/寄存器 | esp32-others | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（ESP32-H2-DevKitM-1 · R04-014） |
| [r04-esp32-others-periph-015.md](./r04-esp32-others-periph-015.md) | 外设/寄存器 | esp32-others | 电机/执行器：电机电流采样（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：电机电流采样（寄存器与配置）（ESP32-P4-Function-EV-Board · R04-015） |
| [r04-esp32-others-periph-016.md](./r04-esp32-others-periph-016.md) | 外设/寄存器 | esp32-others | 电机/执行器：限位开关与急停输入（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（ESP32-C2-DevKitM-1 · R04-016） |
| [r04-esp32-others-periph-017.md](./r04-esp32-others-periph-017.md) | 外设/寄存器 | esp32-others | 电机/执行器：舵机供电与 PWM（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（ESP32-C5-DevKitC-1 · R04-017） |
| [r04-esp32-others-periph-018.md](./r04-esp32-others-periph-018.md) | 外设/寄存器 | esp32-others | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（ESP32-C61-DevKitC-1 · R04-018） |
| [r04-esp32-others-wiring-001.md](./r04-esp32-others-wiring-001.md) | 模块接线 | esp32-others | 电池/充电管理：欠压与过流保护（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：欠压与过流保护（接线与保护）（ESP32-C2-DevKitM-1 · R04-001） |
| [r04-esp32-others-wiring-002.md](./r04-esp32-others-wiring-002.md) | 模块接线 | esp32-others | 电池/充电管理：电池保护板与均衡（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：电池保护板与均衡（接线与保护）（ESP32-C5-DevKitC-1 · R04-002） |
| [r04-esp32-others-wiring-003.md](./r04-esp32-others-wiring-003.md) | 模块接线 | esp32-others | 电池/充电管理：电源路径与 USB 电池切换（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（ESP32-C61-DevKitC-1 · R04-003） |
| [r04-esp32-others-wiring-004.md](./r04-esp32-others-wiring-004.md) | 模块接线 | esp32-others | 电池/充电管理：低功耗续航与休眠（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32-H2-DevKitM-1 · R04-004） |
| [r04-esp32-others-wiring-005.md](./r04-esp32-others-wiring-005.md) | 模块接线 | esp32-others | ADC/模拟采样：ADC 通道分配与输入引脚（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（ESP32-P4-Function-EV-Board · R04-005） |
| [r04-esp32-others-wiring-006.md](./r04-esp32-others-wiring-006.md) | 模块接线 | esp32-others | ADC/模拟采样：ADC 参考电压与去耦（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 参考电压与去耦（接线与保护）（ESP32-C2-DevKitM-1 · R04-006） |
| [r04-esp32-others-wiring-007.md](./r04-esp32-others-wiring-007.md) | 模块接线 | esp32-others | ADC/模拟采样：ADC 采样时间与输入阻抗（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（ESP32-C5-DevKitC-1 · R04-007） |
| [r04-esp32-others-wiring-008.md](./r04-esp32-others-wiring-008.md) | 模块接线 | esp32-others | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（ESP32-C61-DevKitC-1 · R04-008） |
| [r04-esp32-others-wiring-009.md](./r04-esp32-others-wiring-009.md) | 模块接线 | esp32-others | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（ESP32-H2-DevKitM-1 · R04-009） |
| [r04-esp32-others-wiring-010.md](./r04-esp32-others-wiring-010.md) | 模块接线 | esp32-others | ADC/模拟采样：ADC 校准与线性化（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 校准与线性化（接线与保护）（ESP32-P4-Function-EV-Board · R04-010） |
| [r04-esp32-others-wiring-011.md](./r04-esp32-others-wiring-011.md) | 模块接线 | esp32-others | ADC/模拟采样：ADC 噪声滤波与平均值（接线与保护） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（ESP32-C2-DevKitM-1 · R04-011） |
| [r04-esp32-others-toolchain-001.md](./r04-esp32-others-toolchain-001.md) | 工具链命令 | esp32-others | 电机/执行器：限位开关与急停输入（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：限位开关与急停输入（命令与验证）（ESP32-C2-DevKitM-1 · R04-001） |
| [r04-esp32-others-toolchain-002.md](./r04-esp32-others-toolchain-002.md) | 工具链命令 | esp32-others | 电机/执行器：舵机供电与 PWM（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：舵机供电与 PWM（命令与验证）（ESP32-C5-DevKitC-1 · R04-002） |
| [r04-esp32-others-toolchain-003.md](./r04-esp32-others-toolchain-003.md) | 工具链命令 | esp32-others | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（ESP32-C61-DevKitC-1 · R04-003） |
| [r04-esp32-others-toolchain-004.md](./r04-esp32-others-toolchain-004.md) | 工具链命令 | esp32-others | 电池/充电管理：电池电压采样与分压（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：电池电压采样与分压（命令与验证）（ESP32-H2-DevKitM-1 · R04-004） |
| [r04-esp32-others-toolchain-005.md](./r04-esp32-others-toolchain-005.md) | 工具链命令 | esp32-others | 电池/充电管理：充电芯片使能与状态（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：充电芯片使能与状态（命令与验证）（ESP32-P4-Function-EV-Board · R04-005） |
| [r04-esp32-others-toolchain-006.md](./r04-esp32-others-toolchain-006.md) | 工具链命令 | esp32-others | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-C2-DevKitM-1 · R04-006） |
| [r04-esp32-others-toolchain-007.md](./r04-esp32-others-toolchain-007.md) | 工具链命令 | esp32-others | 电池/充电管理：NTC 温度采样（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-C5-DevKitC-1 · R04-007） |
| [r04-esp32-others-toolchain-008.md](./r04-esp32-others-toolchain-008.md) | 工具链命令 | esp32-others | 电池/充电管理：欠压与过流保护（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：欠压与过流保护（命令与验证）（ESP32-C61-DevKitC-1 · R04-008） |
| [r04-esp32-others-toolchain-009.md](./r04-esp32-others-toolchain-009.md) | 工具链命令 | esp32-others | 电池/充电管理：电池保护板与均衡（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：电池保护板与均衡（命令与验证）（ESP32-H2-DevKitM-1 · R04-009） |
| [r04-esp32-others-toolchain-010.md](./r04-esp32-others-toolchain-010.md) | 工具链命令 | esp32-others | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（ESP32-P4-Function-EV-Board · R04-010） |
| [r04-esp32-others-toolchain-011.md](./r04-esp32-others-toolchain-011.md) | 工具链命令 | esp32-others | 电池/充电管理：低功耗续航与休眠（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：低功耗续航与休眠（命令与验证）（ESP32-C2-DevKitM-1 · R04-011） |
| [r04-esp32-others-toolchain-012.md](./r04-esp32-others-toolchain-012.md) | 工具链命令 | esp32-others | ADC/模拟采样：ADC 通道分配与输入引脚（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（ESP32-C5-DevKitC-1 · R04-012） |
| [r04-esp32-others-toolchain-013.md](./r04-esp32-others-toolchain-013.md) | 工具链命令 | esp32-others | ADC/模拟采样：ADC 参考电压与去耦（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（ESP32-C61-DevKitC-1 · R04-013） |
| [r04-esp32-others-toolchain-014.md](./r04-esp32-others-toolchain-014.md) | 工具链命令 | esp32-others | ADC/模拟采样：ADC 采样时间与输入阻抗（命令与验证） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（ESP32-H2-DevKitM-1 · R04-014） |
| [r04-esp32-others-error-001.md](./r04-esp32-others-error-001.md) | 错误码 | esp32-others | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（ESP32-C2-DevKitM-1 · R04-001） |
| [r04-esp32-others-error-002.md](./r04-esp32-others-error-002.md) | 错误码 | esp32-others | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（ESP32-C5-DevKitC-1 · R04-002） |
| [r04-esp32-others-error-003.md](./r04-esp32-others-error-003.md) | 错误码 | esp32-others | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 定时器与输出通道（定位与恢复）（ESP32-C61-DevKitC-1 · R04-003） |
| [r04-esp32-others-error-004.md](./r04-esp32-others-error-004.md) | 错误码 | esp32-others | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 频率与占空比计算（定位与恢复）（ESP32-H2-DevKitM-1 · R04-004） |
| [r04-esp32-others-error-005.md](./r04-esp32-others-error-005.md) | 错误码 | esp32-others | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 互补输出与死区（定位与恢复）（ESP32-P4-Function-EV-Board · R04-005） |
| [r04-esp32-others-error-006.md](./r04-esp32-others-error-006.md) | 错误码 | esp32-others | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（ESP32-C2-DevKitM-1 · R04-006） |
| [r04-esp32-others-error-007.md](./r04-esp32-others-error-007.md) | 错误码 | esp32-others | PWM/定时输出：PWM 调光与限流（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 调光与限流（定位与恢复）（ESP32-C5-DevKitC-1 · R04-007） |
| [r04-esp32-others-error-008.md](./r04-esp32-others-error-008.md) | 错误码 | esp32-others | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（ESP32-C61-DevKitC-1 · R04-008） |
| [r04-esp32-others-error-009.md](./r04-esp32-others-error-009.md) | 错误码 | esp32-others | PWM/定时输出：PWM 刹车与急停保护（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 刹车与急停保护（定位与恢复）（ESP32-H2-DevKitM-1 · R04-009） |
| [r04-esp32-others-error-010.md](./r04-esp32-others-error-010.md) | 错误码 | esp32-others | PWM/定时输出：PWM 高频驱动与走线（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 高频驱动与走线（定位与恢复）（ESP32-P4-Function-EV-Board · R04-010） |
| [r04-esp32-others-error-011.md](./r04-esp32-others-error-011.md) | 错误码 | esp32-others | 电源/低功耗：主电源输入与稳压（定位与恢复） | ESP32-C2/C5/C61/H2/P4 错误码速查表：主电源输入与稳压（定位与恢复）（ESP32-C2-DevKitM-1 · R04-011） |
| [r04-esp32-others-api-001.md](./r04-esp32-others-api-001.md) | API 对照 | esp32-others | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（ESP32-C2-DevKitM-1 · R04-001） |
| [r04-esp32-others-api-002.md](./r04-esp32-others-api-002.md) | API 对照 | esp32-others | 电源/低功耗：核心电压与电源域（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：核心电压与电源域（API 与寄存器）（ESP32-C5-DevKitC-1 · R04-002） |
| [r04-esp32-others-api-003.md](./r04-esp32-others-api-003.md) | API 对照 | esp32-others | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：电流采样与功耗测量（API 与寄存器）（ESP32-C61-DevKitC-1 · R04-003） |
| [r04-esp32-others-api-004.md](./r04-esp32-others-api-004.md) | API 对照 | esp32-others | 电源/低功耗：保险丝与反接保护（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：保险丝与反接保护（API 与寄存器）（ESP32-H2-DevKitM-1 · R04-004） |
| [r04-esp32-others-api-005.md](./r04-esp32-others-api-005.md) | API 对照 | esp32-others | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（ESP32-P4-Function-EV-Board · R04-005） |
| [r04-esp32-others-api-006.md](./r04-esp32-others-api-006.md) | API 对照 | esp32-others | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（ESP32-C2-DevKitM-1 · R04-006） |
| [r04-esp32-others-api-007.md](./r04-esp32-others-api-007.md) | API 对照 | esp32-others | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（ESP32-C5-DevKitC-1 · R04-007） |
| [r04-esp32-others-api-008.md](./r04-esp32-others-api-008.md) | API 对照 | esp32-others | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（ESP32-C61-DevKitC-1 · R04-008） |
| [r04-esp32-others-api-009.md](./r04-esp32-others-api-009.md) | API 对照 | esp32-others | 电机/执行器：电机电流采样（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：电机电流采样（API 与寄存器）（ESP32-H2-DevKitM-1 · R04-009） |
| [r04-esp32-others-api-010.md](./r04-esp32-others-api-010.md) | API 对照 | esp32-others | 电机/执行器：限位开关与急停输入（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：限位开关与急停输入（API 与寄存器）（ESP32-P4-Function-EV-Board · R04-010） |
| [r04-esp32-others-api-011.md](./r04-esp32-others-api-011.md) | API 对照 | esp32-others | 电机/执行器：舵机供电与 PWM（API 与寄存器） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：舵机供电与 PWM（API 与寄存器）（ESP32-C2-DevKitM-1 · R04-011） |
| [r04-esp32-others-porting-001.md](./r04-esp32-others-porting-001.md) | 移植/验证 | esp32-others | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——PWM 定时器与输出通道（迁移与回归）（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R04-001） |
| [r04-esp32-others-porting-002.md](./r04-esp32-others-porting-002.md) | 移植/验证 | esp32-others | PWM/定时输出：PWM 频率与占空比计算（迁移与回归） | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——PWM 频率与占空比计算（迁移与回归）（RP2040 → ESP32-C2/C5/C61/H2/P4 · R04-002） |
| [r04-esp32-others-porting-003.md](./r04-esp32-others-porting-003.md) | 移植/验证 | esp32-others | PWM/定时输出：PWM 互补输出与死区（迁移与回归） | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——PWM 互补输出与死区（迁移与回归）（ESP32-C3 → ESP32-C2/C5/C61/H2/P4 · R04-003） |
| [r04-esp32-others-porting-004.md](./r04-esp32-others-porting-004.md) | 移植/验证 | esp32-others | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——PWM 舵机 50Hz 控制（迁移与回归）（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R04-004） |
| [r04-esp32-others-porting-005.md](./r04-esp32-others-porting-005.md) | 移植/验证 | esp32-others | PWM/定时输出：PWM 调光与限流（迁移与回归） | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——PWM 调光与限流（迁移与回归）（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R04-005） |
| [r04-esp32-others-porting-006.md](./r04-esp32-others-porting-006.md) | 移植/验证 | esp32-others | PWM/定时输出：PWM 输入捕获与编码器（迁移与回归） | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C2/C5/C61/H2/P4——PWM 输入捕获与编码器（迁移与回归）（ESP32-S3 → ESP32-C2/C5/C61/H2/P4 · R04-006） |
| [r04-esp32-others-porting-007.md](./r04-esp32-others-porting-007.md) | 移植/验证 | esp32-others | PWM/定时输出：PWM 刹车与急停保护（迁移与回归） | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——PWM 刹车与急停保护（迁移与回归）（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R04-007） |
| [r04-esp32-s2-pinout-001.md](./r04-esp32-s2-pinout-001.md) | 引脚映射 | esp32-s2 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | ESP32-S2 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S2-WROVER · R04-001） |
| [r04-esp32-s2-pinout-002.md](./r04-esp32-s2-pinout-002.md) | 引脚映射 | esp32-s2 | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | ESP32-S2 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-S2-Saola-1 · R04-002） |
| [r04-esp32-s2-pinout-003.md](./r04-esp32-s2-pinout-003.md) | 引脚映射 | esp32-s2 | PWM/定时输出：PWM 调光与限流（引脚与电气） | ESP32-S2 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-S2-DevKitM-1 · R04-003） |
| [r04-esp32-s2-pinout-004.md](./r04-esp32-s2-pinout-004.md) | 引脚映射 | esp32-s2 | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | ESP32-S2 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ESP32-S2-MINI-1 · R04-004） |
| [r04-esp32-s2-pinout-005.md](./r04-esp32-s2-pinout-005.md) | 引脚映射 | esp32-s2 | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | ESP32-S2 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-S2-Kaluga-1 · R04-005） |
| [r04-esp32-s2-pinout-006.md](./r04-esp32-s2-pinout-006.md) | 引脚映射 | esp32-s2 | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | ESP32-S2 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ESP32-S2-WROVER · R04-006） |
| [r04-esp32-s2-pinout-007.md](./r04-esp32-s2-pinout-007.md) | 引脚映射 | esp32-s2 | 电源/低功耗：主电源输入与稳压（引脚与电气） | ESP32-S2 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-S2-Saola-1 · R04-007） |
| [r04-esp32-s2-pinout-008.md](./r04-esp32-s2-pinout-008.md) | 引脚映射 | esp32-s2 | 电源/低功耗：电源去耦与地回流（引脚与电气） | ESP32-S2 引脚映射速查表：电源去耦与地回流（引脚与电气）（ESP32-S2-DevKitM-1 · R04-008） |
| [r04-esp32-s2-pinout-009.md](./r04-esp32-s2-pinout-009.md) | 引脚映射 | esp32-s2 | 电源/低功耗：复位与上电时序（引脚与电气） | ESP32-S2 引脚映射速查表：复位与上电时序（引脚与电气）（ESP32-S2-MINI-1 · R04-009） |
| [r04-esp32-s2-periph-001.md](./r04-esp32-s2-periph-001.md) | 外设/寄存器 | esp32-s2 | 电池/充电管理：充电芯片使能与状态（寄存器与配置） | ESP32-S2 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-S2-WROVER · R04-001） |
| [r04-esp32-s2-periph-002.md](./r04-esp32-s2-periph-002.md) | 外设/寄存器 | esp32-s2 | 电池/充电管理：电量计 I2C 与电压读取（寄存器与配置） | ESP32-S2 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32-S2-Saola-1 · R04-002） |
| [r04-esp32-s2-periph-003.md](./r04-esp32-s2-periph-003.md) | 外设/寄存器 | esp32-s2 | 电池/充电管理：NTC 温度采样（寄存器与配置） | ESP32-S2 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（ESP32-S2-DevKitM-1 · R04-003） |
| [r04-esp32-s2-periph-004.md](./r04-esp32-s2-periph-004.md) | 外设/寄存器 | esp32-s2 | 电池/充电管理：欠压与过流保护（寄存器与配置） | ESP32-S2 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（ESP32-S2-MINI-1 · R04-004） |
| [r04-esp32-s2-periph-005.md](./r04-esp32-s2-periph-005.md) | 外设/寄存器 | esp32-s2 | 电池/充电管理：电池保护板与均衡（寄存器与配置） | ESP32-S2 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ESP32-S2-Kaluga-1 · R04-005） |
| [r04-esp32-s2-periph-006.md](./r04-esp32-s2-periph-006.md) | 外设/寄存器 | esp32-s2 | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | ESP32-S2 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（ESP32-S2-WROVER · R04-006） |
| [r04-esp32-s2-periph-007.md](./r04-esp32-s2-periph-007.md) | 外设/寄存器 | esp32-s2 | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | ESP32-S2 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（ESP32-S2-Saola-1 · R04-007） |
| [r04-esp32-s2-periph-008.md](./r04-esp32-s2-periph-008.md) | 外设/寄存器 | esp32-s2 | ADC/模拟采样：ADC 通道分配与输入引脚（寄存器与配置） | ESP32-S2 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（ESP32-S2-DevKitM-1 · R04-008） |
| [r04-esp32-s2-periph-009.md](./r04-esp32-s2-periph-009.md) | 外设/寄存器 | esp32-s2 | ADC/模拟采样：ADC 参考电压与去耦（寄存器与配置） | ESP32-S2 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（ESP32-S2-MINI-1 · R04-009） |
| [r04-esp32-s2-wiring-001.md](./r04-esp32-s2-wiring-001.md) | 模块接线 | esp32-s2 | ADC/模拟采样：ADC 采样时间与输入阻抗（接线与保护） | ESP32-S2 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（ESP32-S2-WROVER · R04-001） |
| [r04-esp32-s2-wiring-002.md](./r04-esp32-s2-wiring-002.md) | 模块接线 | esp32-s2 | ADC/模拟采样：ADC 分压采样与量程换算（接线与保护） | ESP32-S2 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（ESP32-S2-Saola-1 · R04-002） |
| [r04-esp32-s2-wiring-003.md](./r04-esp32-s2-wiring-003.md) | 模块接线 | esp32-s2 | ADC/模拟采样：ADC 多通道扫描与 DMA（接线与保护） | ESP32-S2 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（ESP32-S2-DevKitM-1 · R04-003） |
| [r04-esp32-s2-wiring-004.md](./r04-esp32-s2-wiring-004.md) | 模块接线 | esp32-s2 | ADC/模拟采样：ADC 校准与线性化（接线与保护） | ESP32-S2 模块接线速查表：ADC 校准与线性化（接线与保护）（ESP32-S2-MINI-1 · R04-004） |
| [r04-esp32-s2-wiring-005.md](./r04-esp32-s2-wiring-005.md) | 模块接线 | esp32-s2 | ADC/模拟采样：ADC 噪声滤波与平均值（接线与保护） | ESP32-S2 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（ESP32-S2-Kaluga-1 · R04-005） |
| [r04-esp32-s2-wiring-006.md](./r04-esp32-s2-wiring-006.md) | 模块接线 | esp32-s2 | ADC/模拟采样：ADC 过压保护与误差预算（接线与保护） | ESP32-S2 模块接线速查表：ADC 过压保护与误差预算（接线与保护）（ESP32-S2-WROVER · R04-006） |
| [r04-esp32-s2-toolchain-001.md](./r04-esp32-s2-toolchain-001.md) | 工具链命令 | esp32-s2 | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | ESP32-S2 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-S2-WROVER · R04-001） |
| [r04-esp32-s2-toolchain-002.md](./r04-esp32-s2-toolchain-002.md) | 工具链命令 | esp32-s2 | 电池/充电管理：NTC 温度采样（命令与验证） | ESP32-S2 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-S2-Saola-1 · R04-002） |
| [r04-esp32-s2-toolchain-003.md](./r04-esp32-s2-toolchain-003.md) | 工具链命令 | esp32-s2 | 电池/充电管理：欠压与过流保护（命令与验证） | ESP32-S2 工具链命令速查表：欠压与过流保护（命令与验证）（ESP32-S2-DevKitM-1 · R04-003） |
| [r04-esp32-s2-toolchain-004.md](./r04-esp32-s2-toolchain-004.md) | 工具链命令 | esp32-s2 | 电池/充电管理：电池保护板与均衡（命令与验证） | ESP32-S2 工具链命令速查表：电池保护板与均衡（命令与验证）（ESP32-S2-MINI-1 · R04-004） |
| [r04-esp32-s2-toolchain-005.md](./r04-esp32-s2-toolchain-005.md) | 工具链命令 | esp32-s2 | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | ESP32-S2 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（ESP32-S2-Kaluga-1 · R04-005） |
| [r04-esp32-s2-toolchain-006.md](./r04-esp32-s2-toolchain-006.md) | 工具链命令 | esp32-s2 | 电池/充电管理：低功耗续航与休眠（命令与验证） | ESP32-S2 工具链命令速查表：低功耗续航与休眠（命令与验证）（ESP32-S2-WROVER · R04-006） |
| [r04-esp32-s2-error-001.md](./r04-esp32-s2-error-001.md) | 错误码 | esp32-s2 | ADC/模拟采样：ADC 采样时间与输入阻抗（定位与恢复） | ESP32-S2 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（ESP32-S2-WROVER · R04-001） |
| [r04-esp32-s2-error-002.md](./r04-esp32-s2-error-002.md) | 错误码 | esp32-s2 | ADC/模拟采样：ADC 分压采样与量程换算（定位与恢复） | ESP32-S2 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（ESP32-S2-Saola-1 · R04-002） |
| [r04-esp32-s2-error-003.md](./r04-esp32-s2-error-003.md) | 错误码 | esp32-s2 | ADC/模拟采样：ADC 多通道扫描与 DMA（定位与恢复） | ESP32-S2 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（ESP32-S2-DevKitM-1 · R04-003） |
| [r04-esp32-s2-error-004.md](./r04-esp32-s2-error-004.md) | 错误码 | esp32-s2 | ADC/模拟采样：ADC 校准与线性化（定位与恢复） | ESP32-S2 错误码速查表：ADC 校准与线性化（定位与恢复）（ESP32-S2-MINI-1 · R04-004） |
| [r04-esp32-s2-error-005.md](./r04-esp32-s2-error-005.md) | 错误码 | esp32-s2 | ADC/模拟采样：ADC 噪声滤波与平均值（定位与恢复） | ESP32-S2 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（ESP32-S2-Kaluga-1 · R04-005） |
| [r04-esp32-s2-error-006.md](./r04-esp32-s2-error-006.md) | 错误码 | esp32-s2 | ADC/模拟采样：ADC 过压保护与误差预算（定位与恢复） | ESP32-S2 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（ESP32-S2-WROVER · R04-006） |
| [r04-esp32-s2-api-001.md](./r04-esp32-s2-api-001.md) | API 对照 | esp32-s2 | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | ESP32-S2 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（ESP32-S2-WROVER · R04-001） |
| [r04-esp32-s2-api-002.md](./r04-esp32-s2-api-002.md) | API 对照 | esp32-s2 | 电机/执行器：电机电流采样（API 与寄存器） | ESP32-S2 API 对照速查表：电机电流采样（API 与寄存器）（ESP32-S2-Saola-1 · R04-002） |
| [r04-esp32-s2-api-003.md](./r04-esp32-s2-api-003.md) | API 对照 | esp32-s2 | 电机/执行器：限位开关与急停输入（API 与寄存器） | ESP32-S2 API 对照速查表：限位开关与急停输入（API 与寄存器）（ESP32-S2-DevKitM-1 · R04-003） |
| [r04-esp32-s2-api-004.md](./r04-esp32-s2-api-004.md) | API 对照 | esp32-s2 | 电机/执行器：舵机供电与 PWM（API 与寄存器） | ESP32-S2 API 对照速查表：舵机供电与 PWM（API 与寄存器）（ESP32-S2-MINI-1 · R04-004） |
| [r04-esp32-s2-api-005.md](./r04-esp32-s2-api-005.md) | API 对照 | esp32-s2 | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | ESP32-S2 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（ESP32-S2-Kaluga-1 · R04-005） |
| [r04-esp32-s2-porting-001.md](./r04-esp32-s2-porting-001.md) | 移植/验证 | esp32-s2 | 电源/低功耗：电源去耦与地回流（迁移与回归） | ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——电源去耦与地回流（迁移与回归）（ESP32-C6 → ESP32-S2 · R04-001） |
| [r04-esp32-s2-porting-002.md](./r04-esp32-s2-porting-002.md) | 移植/验证 | esp32-s2 | 电源/低功耗：复位与上电时序（迁移与回归） | ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——复位与上电时序（迁移与回归）（ESP32 classic → ESP32-S2 · R04-002） |
| [r04-esp32-s2-porting-003.md](./r04-esp32-s2-porting-003.md) | 移植/验证 | esp32-s2 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——模拟电源 AVCC/VDDA 与参考（迁移与回归）（ESP32-C6 → ESP32-S2 · R04-003） |
| [r04-esp32-s2-porting-004.md](./r04-esp32-s2-porting-004.md) | 移植/验证 | esp32-s2 | 电源/低功耗：低功耗模式与唤醒（迁移与回归） | ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——低功耗模式与唤醒（迁移与回归）（ESP32-C6 → ESP32-S2 · R04-004） |
| [r04-esp32-s3-pinout-001.md](./r04-esp32-s3-pinout-001.md) | 引脚映射 | esp32-s3 | 电池/充电管理：充电芯片使能与状态（引脚与电气） | ESP32-S3 引脚映射速查表：充电芯片使能与状态（引脚与电气）（ESP32-S3-WROOM-1 N16R8 · R04-001） |
| [r04-esp32-s3-pinout-002.md](./r04-esp32-s3-pinout-002.md) | 引脚映射 | esp32-s3 | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | ESP32-S3 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（ESP32-S3-DevKitC-1 · R04-002） |
| [r04-esp32-s3-pinout-003.md](./r04-esp32-s3-pinout-003.md) | 引脚映射 | esp32-s3 | 电池/充电管理：NTC 温度采样（引脚与电气） | ESP32-S3 引脚映射速查表：NTC 温度采样（引脚与电气）（ESP32-S3-DevKitM-1 · R04-003） |
| [r04-esp32-s3-pinout-004.md](./r04-esp32-s3-pinout-004.md) | 引脚映射 | esp32-s3 | 电池/充电管理：欠压与过流保护（引脚与电气） | ESP32-S3 引脚映射速查表：欠压与过流保护（引脚与电气）（ESP32-S3-Zero · R04-004） |
| [r04-esp32-s3-pinout-005.md](./r04-esp32-s3-pinout-005.md) | 引脚映射 | esp32-s3 | 电池/充电管理：电池保护板与均衡（引脚与电气） | ESP32-S3 引脚映射速查表：电池保护板与均衡（引脚与电气）（ESP32-S3-WROOM-1U · R04-005） |
| [r04-esp32-s3-pinout-006.md](./r04-esp32-s3-pinout-006.md) | 引脚映射 | esp32-s3 | 电池/充电管理：电源路径与 USB 电池切换（引脚与电气） | ESP32-S3 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（ESP32-S3-WROOM-1 N16R8 · R04-006） |
| [r04-esp32-s3-pinout-007.md](./r04-esp32-s3-pinout-007.md) | 引脚映射 | esp32-s3 | 电池/充电管理：低功耗续航与休眠（引脚与电气） | ESP32-S3 引脚映射速查表：低功耗续航与休眠（引脚与电气）（ESP32-S3-DevKitC-1 · R04-007） |
| [r04-esp32-s3-pinout-008.md](./r04-esp32-s3-pinout-008.md) | 引脚映射 | esp32-s3 | ADC/模拟采样：ADC 通道分配与输入引脚（引脚与电气） | ESP32-S3 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（ESP32-S3-DevKitM-1 · R04-008） |
| [r04-esp32-s3-pinout-009.md](./r04-esp32-s3-pinout-009.md) | 引脚映射 | esp32-s3 | ADC/模拟采样：ADC 参考电压与去耦（引脚与电气） | ESP32-S3 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（ESP32-S3-Zero · R04-009） |
| [r04-esp32-s3-pinout-010.md](./r04-esp32-s3-pinout-010.md) | 引脚映射 | esp32-s3 | ADC/模拟采样：ADC 采样时间与输入阻抗（引脚与电气） | ESP32-S3 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（ESP32-S3-WROOM-1U · R04-010） |
| [r04-esp32-s3-pinout-011.md](./r04-esp32-s3-pinout-011.md) | 引脚映射 | esp32-s3 | ADC/模拟采样：ADC 分压采样与量程换算（引脚与电气） | ESP32-S3 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（ESP32-S3-WROOM-1 N16R8 · R04-011） |
| [r04-esp32-s3-pinout-012.md](./r04-esp32-s3-pinout-012.md) | 引脚映射 | esp32-s3 | ADC/模拟采样：ADC 多通道扫描与 DMA（引脚与电气） | ESP32-S3 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ESP32-S3-DevKitC-1 · R04-012） |
| [r04-esp32-s3-pinout-013.md](./r04-esp32-s3-pinout-013.md) | 引脚映射 | esp32-s3 | ADC/模拟采样：ADC 校准与线性化（引脚与电气） | ESP32-S3 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-S3-DevKitM-1 · R04-013） |
| [r04-esp32-s3-pinout-014.md](./r04-esp32-s3-pinout-014.md) | 引脚映射 | esp32-s3 | ADC/模拟采样：ADC 噪声滤波与平均值（引脚与电气） | ESP32-S3 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（ESP32-S3-Zero · R04-014） |
| [r04-esp32-s3-pinout-015.md](./r04-esp32-s3-pinout-015.md) | 引脚映射 | esp32-s3 | ADC/模拟采样：ADC 过压保护与误差预算（引脚与电气） | ESP32-S3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-S3-WROOM-1U · R04-015） |
| [r04-esp32-s3-pinout-016.md](./r04-esp32-s3-pinout-016.md) | 引脚映射 | esp32-s3 | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | ESP32-S3 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3-WROOM-1 N16R8 · R04-016） |
| [r04-esp32-s3-pinout-017.md](./r04-esp32-s3-pinout-017.md) | 引脚映射 | esp32-s3 | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | ESP32-S3 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-S3-DevKitC-1 · R04-017） |
| [r04-esp32-s3-pinout-018.md](./r04-esp32-s3-pinout-018.md) | 引脚映射 | esp32-s3 | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | ESP32-S3 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S3-DevKitM-1 · R04-018） |
| [r04-esp32-s3-periph-001.md](./r04-esp32-s3-periph-001.md) | 外设/寄存器 | esp32-s3 | ADC/模拟采样：ADC 噪声滤波与平均值（寄存器与配置） | ESP32-S3 外设/寄存器速查表：ADC 噪声滤波与平均值（寄存器与配置）（ESP32-S3-WROOM-1 N16R8 · R04-001） |
| [r04-esp32-s3-periph-002.md](./r04-esp32-s3-periph-002.md) | 外设/寄存器 | esp32-s3 | ADC/模拟采样：ADC 过压保护与误差预算（寄存器与配置） | ESP32-S3 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（ESP32-S3-DevKitC-1 · R04-002） |
| [r04-esp32-s3-periph-003.md](./r04-esp32-s3-periph-003.md) | 外设/寄存器 | esp32-s3 | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | ESP32-S3 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（ESP32-S3-DevKitM-1 · R04-003） |
| [r04-esp32-s3-periph-004.md](./r04-esp32-s3-periph-004.md) | 外设/寄存器 | esp32-s3 | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | ESP32-S3 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（ESP32-S3-Zero · R04-004） |
| [r04-esp32-s3-periph-005.md](./r04-esp32-s3-periph-005.md) | 外设/寄存器 | esp32-s3 | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | ESP32-S3 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ESP32-S3-WROOM-1U · R04-005） |
| [r04-esp32-s3-periph-006.md](./r04-esp32-s3-periph-006.md) | 外设/寄存器 | esp32-s3 | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | ESP32-S3 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（ESP32-S3-WROOM-1 N16R8 · R04-006） |
| [r04-esp32-s3-periph-007.md](./r04-esp32-s3-periph-007.md) | 外设/寄存器 | esp32-s3 | PWM/定时输出：PWM 调光与限流（寄存器与配置） | ESP32-S3 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（ESP32-S3-DevKitC-1 · R04-007） |
| [r04-esp32-s3-periph-008.md](./r04-esp32-s3-periph-008.md) | 外设/寄存器 | esp32-s3 | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | ESP32-S3 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（ESP32-S3-DevKitM-1 · R04-008） |
| [r04-esp32-s3-periph-009.md](./r04-esp32-s3-periph-009.md) | 外设/寄存器 | esp32-s3 | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | ESP32-S3 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（ESP32-S3-Zero · R04-009） |
| [r04-esp32-s3-periph-010.md](./r04-esp32-s3-periph-010.md) | 外设/寄存器 | esp32-s3 | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | ESP32-S3 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-S3-WROOM-1U · R04-010） |
| [r04-esp32-s3-periph-011.md](./r04-esp32-s3-periph-011.md) | 外设/寄存器 | esp32-s3 | 电源/低功耗：主电源输入与稳压（寄存器与配置） | ESP32-S3 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32-S3-WROOM-1 N16R8 · R04-011） |
| [r04-esp32-s3-periph-012.md](./r04-esp32-s3-periph-012.md) | 外设/寄存器 | esp32-s3 | 电源/低功耗：电源去耦与地回流（寄存器与配置） | ESP32-S3 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（ESP32-S3-DevKitC-1 · R04-012） |
| [r04-esp32-s3-periph-013.md](./r04-esp32-s3-periph-013.md) | 外设/寄存器 | esp32-s3 | 电源/低功耗：复位与上电时序（寄存器与配置） | ESP32-S3 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32-S3-DevKitM-1 · R04-013） |
| [r04-esp32-s3-periph-014.md](./r04-esp32-s3-periph-014.md) | 外设/寄存器 | esp32-s3 | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | ESP32-S3 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-S3-Zero · R04-014） |
| [r04-esp32-s3-periph-015.md](./r04-esp32-s3-periph-015.md) | 外设/寄存器 | esp32-s3 | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | ESP32-S3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-S3-WROOM-1U · R04-015） |
| [r04-esp32-s3-periph-016.md](./r04-esp32-s3-periph-016.md) | 外设/寄存器 | esp32-s3 | 电源/低功耗：核心电压与电源域（寄存器与配置） | ESP32-S3 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ESP32-S3-WROOM-1 N16R8 · R04-016） |
| [r04-esp32-s3-periph-017.md](./r04-esp32-s3-periph-017.md) | 外设/寄存器 | esp32-s3 | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | ESP32-S3 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-S3-DevKitC-1 · R04-017） |
| [r04-esp32-s3-periph-018.md](./r04-esp32-s3-periph-018.md) | 外设/寄存器 | esp32-s3 | 电源/低功耗：保险丝与反接保护（寄存器与配置） | ESP32-S3 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32-S3-DevKitM-1 · R04-018） |
| [r04-esp32-s3-wiring-001.md](./r04-esp32-s3-wiring-001.md) | 模块接线 | esp32-s3 | 电源/低功耗：保险丝与反接保护（接线与保护） | ESP32-S3 模块接线速查表：保险丝与反接保护（接线与保护）（ESP32-S3-WROOM-1 N16R8 · R04-001） |
| [r04-esp32-s3-wiring-002.md](./r04-esp32-s3-wiring-002.md) | 模块接线 | esp32-s3 | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | ESP32-S3 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32-S3-DevKitC-1 · R04-002） |
| [r04-esp32-s3-wiring-003.md](./r04-esp32-s3-wiring-003.md) | 模块接线 | esp32-s3 | 电机/执行器：H 桥互补 PWM 与死区（接线与保护） | ESP32-S3 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（ESP32-S3-DevKitM-1 · R04-003） |
| [r04-esp32-s3-wiring-004.md](./r04-esp32-s3-wiring-004.md) | 模块接线 | esp32-s3 | 电机/执行器：步进电机脉冲与方向（接线与保护） | ESP32-S3 模块接线速查表：步进电机脉冲与方向（接线与保护）（ESP32-S3-Zero · R04-004） |
| [r04-esp32-s3-wiring-005.md](./r04-esp32-s3-wiring-005.md) | 模块接线 | esp32-s3 | 电机/执行器：编码器 A/B 相输入（接线与保护） | ESP32-S3 模块接线速查表：编码器 A/B 相输入（接线与保护）（ESP32-S3-WROOM-1U · R04-005） |
| [r04-esp32-s3-wiring-006.md](./r04-esp32-s3-wiring-006.md) | 模块接线 | esp32-s3 | 电机/执行器：电机电流采样（接线与保护） | ESP32-S3 模块接线速查表：电机电流采样（接线与保护）（ESP32-S3-WROOM-1 N16R8 · R04-006） |
| [r04-esp32-s3-wiring-007.md](./r04-esp32-s3-wiring-007.md) | 模块接线 | esp32-s3 | 电机/执行器：限位开关与急停输入（接线与保护） | ESP32-S3 模块接线速查表：限位开关与急停输入（接线与保护）（ESP32-S3-DevKitC-1 · R04-007） |
| [r04-esp32-s3-wiring-008.md](./r04-esp32-s3-wiring-008.md) | 模块接线 | esp32-s3 | 电机/执行器：舵机供电与 PWM（接线与保护） | ESP32-S3 模块接线速查表：舵机供电与 PWM（接线与保护）（ESP32-S3-DevKitM-1 · R04-008） |
| [r04-esp32-s3-wiring-009.md](./r04-esp32-s3-wiring-009.md) | 模块接线 | esp32-s3 | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | ESP32-S3 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32-S3-Zero · R04-009） |
| [r04-esp32-s3-wiring-010.md](./r04-esp32-s3-wiring-010.md) | 模块接线 | esp32-s3 | 电池/充电管理：电池电压采样与分压（接线与保护） | ESP32-S3 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32-S3-WROOM-1U · R04-010） |
| [r04-esp32-s3-wiring-011.md](./r04-esp32-s3-wiring-011.md) | 模块接线 | esp32-s3 | 电池/充电管理：充电芯片使能与状态（接线与保护） | ESP32-S3 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32-S3-WROOM-1 N16R8 · R04-011） |
| [r04-esp32-s3-toolchain-001.md](./r04-esp32-s3-toolchain-001.md) | 工具链命令 | esp32-s3 | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | ESP32-S3 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（ESP32-S3-WROOM-1 N16R8 · R04-001） |
| [r04-esp32-s3-toolchain-002.md](./r04-esp32-s3-toolchain-002.md) | 工具链命令 | esp32-s3 | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | ESP32-S3 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（ESP32-S3-DevKitC-1 · R04-002） |
| [r04-esp32-s3-toolchain-003.md](./r04-esp32-s3-toolchain-003.md) | 工具链命令 | esp32-s3 | 电机/执行器：步进电机脉冲与方向（命令与验证） | ESP32-S3 工具链命令速查表：步进电机脉冲与方向（命令与验证）（ESP32-S3-DevKitM-1 · R04-003） |
| [r04-esp32-s3-toolchain-004.md](./r04-esp32-s3-toolchain-004.md) | 工具链命令 | esp32-s3 | 电机/执行器：编码器 A/B 相输入（命令与验证） | ESP32-S3 工具链命令速查表：编码器 A/B 相输入（命令与验证）（ESP32-S3-Zero · R04-004） |
| [r04-esp32-s3-toolchain-005.md](./r04-esp32-s3-toolchain-005.md) | 工具链命令 | esp32-s3 | 电机/执行器：电机电流采样（命令与验证） | ESP32-S3 工具链命令速查表：电机电流采样（命令与验证）（ESP32-S3-WROOM-1U · R04-005） |
| [r04-esp32-s3-toolchain-006.md](./r04-esp32-s3-toolchain-006.md) | 工具链命令 | esp32-s3 | 电机/执行器：限位开关与急停输入（命令与验证） | ESP32-S3 工具链命令速查表：限位开关与急停输入（命令与验证）（ESP32-S3-WROOM-1 N16R8 · R04-006） |
| [r04-esp32-s3-toolchain-007.md](./r04-esp32-s3-toolchain-007.md) | 工具链命令 | esp32-s3 | 电机/执行器：舵机供电与 PWM（命令与验证） | ESP32-S3 工具链命令速查表：舵机供电与 PWM（命令与验证）（ESP32-S3-DevKitC-1 · R04-007） |
| [r04-esp32-s3-toolchain-008.md](./r04-esp32-s3-toolchain-008.md) | 工具链命令 | esp32-s3 | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | ESP32-S3 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（ESP32-S3-DevKitM-1 · R04-008） |
| [r04-esp32-s3-toolchain-009.md](./r04-esp32-s3-toolchain-009.md) | 工具链命令 | esp32-s3 | 电池/充电管理：电池电压采样与分压（命令与验证） | ESP32-S3 工具链命令速查表：电池电压采样与分压（命令与验证）（ESP32-S3-Zero · R04-009） |
| [r04-esp32-s3-toolchain-010.md](./r04-esp32-s3-toolchain-010.md) | 工具链命令 | esp32-s3 | 电池/充电管理：充电芯片使能与状态（命令与验证） | ESP32-S3 工具链命令速查表：充电芯片使能与状态（命令与验证）（ESP32-S3-WROOM-1U · R04-010） |
| [r04-esp32-s3-toolchain-011.md](./r04-esp32-s3-toolchain-011.md) | 工具链命令 | esp32-s3 | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | ESP32-S3 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-S3-WROOM-1 N16R8 · R04-011） |
| [r04-esp32-s3-toolchain-012.md](./r04-esp32-s3-toolchain-012.md) | 工具链命令 | esp32-s3 | 电池/充电管理：NTC 温度采样（命令与验证） | ESP32-S3 工具链命令速查表：NTC 温度采样（命令与验证）（ESP32-S3-DevKitC-1 · R04-012） |
| [r04-esp32-s3-toolchain-013.md](./r04-esp32-s3-toolchain-013.md) | 工具链命令 | esp32-s3 | 电池/充电管理：欠压与过流保护（命令与验证） | ESP32-S3 工具链命令速查表：欠压与过流保护（命令与验证）（ESP32-S3-DevKitM-1 · R04-013） |
| [r04-esp32-s3-error-001.md](./r04-esp32-s3-error-001.md) | 错误码 | esp32-s3 | 电机/执行器：电机电流采样（定位与恢复） | ESP32-S3 错误码速查表：电机电流采样（定位与恢复）（ESP32-S3-WROOM-1 N16R8 · R04-001） |
| [r04-esp32-s3-error-002.md](./r04-esp32-s3-error-002.md) | 错误码 | esp32-s3 | 电机/执行器：限位开关与急停输入（定位与恢复） | ESP32-S3 错误码速查表：限位开关与急停输入（定位与恢复）（ESP32-S3-DevKitC-1 · R04-002） |
| [r04-esp32-s3-error-003.md](./r04-esp32-s3-error-003.md) | 错误码 | esp32-s3 | 电机/执行器：舵机供电与 PWM（定位与恢复） | ESP32-S3 错误码速查表：舵机供电与 PWM（定位与恢复）（ESP32-S3-DevKitM-1 · R04-003） |
| [r04-esp32-s3-error-004.md](./r04-esp32-s3-error-004.md) | 错误码 | esp32-s3 | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | ESP32-S3 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（ESP32-S3-Zero · R04-004） |
| [r04-esp32-s3-error-005.md](./r04-esp32-s3-error-005.md) | 错误码 | esp32-s3 | 电池/充电管理：电池电压采样与分压（定位与恢复） | ESP32-S3 错误码速查表：电池电压采样与分压（定位与恢复）（ESP32-S3-WROOM-1U · R04-005） |
| [r04-esp32-s3-error-006.md](./r04-esp32-s3-error-006.md) | 错误码 | esp32-s3 | 电池/充电管理：充电芯片使能与状态（定位与恢复） | ESP32-S3 错误码速查表：充电芯片使能与状态（定位与恢复）（ESP32-S3-WROOM-1 N16R8 · R04-006） |
| [r04-esp32-s3-error-007.md](./r04-esp32-s3-error-007.md) | 错误码 | esp32-s3 | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | ESP32-S3 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-S3-DevKitC-1 · R04-007） |
| [r04-esp32-s3-error-008.md](./r04-esp32-s3-error-008.md) | 错误码 | esp32-s3 | 电池/充电管理：NTC 温度采样（定位与恢复） | ESP32-S3 错误码速查表：NTC 温度采样（定位与恢复）（ESP32-S3-DevKitM-1 · R04-008） |
| [r04-esp32-s3-error-009.md](./r04-esp32-s3-error-009.md) | 错误码 | esp32-s3 | 电池/充电管理：欠压与过流保护（定位与恢复） | ESP32-S3 错误码速查表：欠压与过流保护（定位与恢复）（ESP32-S3-Zero · R04-009） |
| [r04-esp32-s3-error-010.md](./r04-esp32-s3-error-010.md) | 错误码 | esp32-s3 | 电池/充电管理：电池保护板与均衡（定位与恢复） | ESP32-S3 错误码速查表：电池保护板与均衡（定位与恢复）（ESP32-S3-WROOM-1U · R04-010） |
| [r04-esp32-s3-error-011.md](./r04-esp32-s3-error-011.md) | 错误码 | esp32-s3 | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | ESP32-S3 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（ESP32-S3-WROOM-1 N16R8 · R04-011） |
| [r04-esp32-s3-api-001.md](./r04-esp32-s3-api-001.md) | API 对照 | esp32-s3 | 电池/充电管理：NTC 温度采样（API 与寄存器） | ESP32-S3 API 对照速查表：NTC 温度采样（API 与寄存器）（ESP32-S3-WROOM-1 N16R8 · R04-001） |
| [r04-esp32-s3-api-002.md](./r04-esp32-s3-api-002.md) | API 对照 | esp32-s3 | 电池/充电管理：欠压与过流保护（API 与寄存器） | ESP32-S3 API 对照速查表：欠压与过流保护（API 与寄存器）（ESP32-S3-DevKitC-1 · R04-002） |
| [r04-esp32-s3-api-003.md](./r04-esp32-s3-api-003.md) | API 对照 | esp32-s3 | 电池/充电管理：电池保护板与均衡（API 与寄存器） | ESP32-S3 API 对照速查表：电池保护板与均衡（API 与寄存器）（ESP32-S3-DevKitM-1 · R04-003） |
| [r04-esp32-s3-api-004.md](./r04-esp32-s3-api-004.md) | API 对照 | esp32-s3 | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | ESP32-S3 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（ESP32-S3-Zero · R04-004） |
| [r04-esp32-s3-api-005.md](./r04-esp32-s3-api-005.md) | API 对照 | esp32-s3 | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | ESP32-S3 API 对照速查表：低功耗续航与休眠（API 与寄存器）（ESP32-S3-WROOM-1U · R04-005） |
| [r04-esp32-s3-api-006.md](./r04-esp32-s3-api-006.md) | API 对照 | esp32-s3 | ADC/模拟采样：ADC 通道分配与输入引脚（API 与寄存器） | ESP32-S3 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（ESP32-S3-WROOM-1 N16R8 · R04-006） |
| [r04-esp32-s3-api-007.md](./r04-esp32-s3-api-007.md) | API 对照 | esp32-s3 | ADC/模拟采样：ADC 参考电压与去耦（API 与寄存器） | ESP32-S3 API 对照速查表：ADC 参考电压与去耦（API 与寄存器）（ESP32-S3-DevKitC-1 · R04-007） |
| [r04-esp32-s3-api-008.md](./r04-esp32-s3-api-008.md) | API 对照 | esp32-s3 | ADC/模拟采样：ADC 采样时间与输入阻抗（API 与寄存器） | ESP32-S3 API 对照速查表：ADC 采样时间与输入阻抗（API 与寄存器）（ESP32-S3-DevKitM-1 · R04-008） |
| [r04-esp32-s3-api-009.md](./r04-esp32-s3-api-009.md) | API 对照 | esp32-s3 | ADC/模拟采样：ADC 分压采样与量程换算（API 与寄存器） | ESP32-S3 API 对照速查表：ADC 分压采样与量程换算（API 与寄存器）（ESP32-S3-Zero · R04-009） |
| [r04-esp32-s3-api-010.md](./r04-esp32-s3-api-010.md) | API 对照 | esp32-s3 | ADC/模拟采样：ADC 多通道扫描与 DMA（API 与寄存器） | ESP32-S3 API 对照速查表：ADC 多通道扫描与 DMA（API 与寄存器）（ESP32-S3-WROOM-1U · R04-010） |
| [r04-esp32-s3-api-011.md](./r04-esp32-s3-api-011.md) | API 对照 | esp32-s3 | ADC/模拟采样：ADC 校准与线性化（API 与寄存器） | ESP32-S3 API 对照速查表：ADC 校准与线性化（API 与寄存器）（ESP32-S3-WROOM-1 N16R8 · R04-011） |
| [r04-esp32-s3-porting-001.md](./r04-esp32-s3-porting-001.md) | 移植/验证 | esp32-s3 | ADC/模拟采样：ADC 多通道扫描与 DMA（迁移与回归） | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——ADC 多通道扫描与 DMA（迁移与回归）（ESP32 classic → ESP32-S3 · R04-001） |
| [r04-esp32-s3-porting-002.md](./r04-esp32-s3-porting-002.md) | 移植/验证 | esp32-s3 | ADC/模拟采样：ADC 校准与线性化（迁移与回归） | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——ADC 校准与线性化（迁移与回归）（ESP32 classic → ESP32-S3 · R04-002） |
| [r04-esp32-s3-porting-003.md](./r04-esp32-s3-porting-003.md) | 移植/验证 | esp32-s3 | ADC/模拟采样：ADC 噪声滤波与平均值（迁移与回归） | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——ADC 噪声滤波与平均值（迁移与回归）（ESP32 classic → ESP32-S3 · R04-003） |
| [r04-esp32-s3-porting-004.md](./r04-esp32-s3-porting-004.md) | 移植/验证 | esp32-s3 | ADC/模拟采样：ADC 过压保护与误差预算（迁移与回归） | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——ADC 过压保护与误差预算（迁移与回归）（ESP32-C3 → ESP32-S3 · R04-004） |
| [r04-esp32-s3-porting-005.md](./r04-esp32-s3-porting-005.md) | 移植/验证 | esp32-s3 | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——PWM 定时器与输出通道（迁移与回归）（ESP32-C3 → ESP32-S3 · R04-005） |
| [r04-esp32-s3-porting-006.md](./r04-esp32-s3-porting-006.md) | 移植/验证 | esp32-s3 | PWM/定时输出：PWM 频率与占空比计算（迁移与回归） | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——PWM 频率与占空比计算（迁移与回归）（ESP32-S2 → ESP32-S3 · R04-006） |
| [r04-esp32-s3-porting-007.md](./r04-esp32-s3-porting-007.md) | 移植/验证 | esp32-s3 | PWM/定时输出：PWM 互补输出与死区（迁移与回归） | ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——PWM 互补输出与死区（迁移与回归）（RP2040 → ESP32-S3 · R04-007） |
| [r04-esp32-s3-porting-008.md](./r04-esp32-s3-porting-008.md) | 移植/验证 | esp32-s3 | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——PWM 舵机 50Hz 控制（迁移与回归）（ESP32 classic → ESP32-S3 · R04-008） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 450 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 7 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 62 |
| BLE/蓝牙低功耗（`ble`） | 62 |
| 以太网/LwIP（`ethernet`） | 60 |
| Thread/Zigbee/802.15.4（`thread`） | 64 |
| LoRaWAN/Sub-GHz（`lorawan`） | 54 |
| MQTT/HTTP/应用协议（`mqtt`） | 51 |
| TLS/DTLS/安全连接（`tls`） | 47 |
| TCP/UDP/IP/网络调试（`network`） | 50 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| esp32-classic | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 7、移植/验证 6 |
| esp32-s2 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 6、工具链命令 6、错误码 6、API 对照 5、移植/验证 4 |
| esp32-s3 | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 13、错误码 11、API 对照 11、移植/验证 8 |
| esp32-c3 | 65 | 引脚映射 13、外设/寄存器 13、模块接线 8、工具链命令 9、错误码 8、API 对照 8、移植/验证 6 |
| esp32-c6 | 70 | 引脚映射 14、外设/寄存器 14、模块接线 9、工具链命令 10、错误码 8、API 对照 9、移植/验证 6 |
| esp32-others | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 14、错误码 11、API 对照 11、移植/验证 7 |
| esp32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-esp32-c3-pinout-001.md](./r05-esp32-c3-pinout-001.md) | 引脚映射 | esp32-c3 | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | ESP32-C3 引脚映射速查表：防火墙 nftables/iptables（ESP32-C3-WROOM-02 · R05-001） |
| [r05-esp32-c3-pinout-002.md](./r05-esp32-c3-pinout-002.md) | 引脚映射 | esp32-c3 | Wi-Fi/802.11：Wi-Fi 断线重连与状态机 | ESP32-C3 引脚映射速查表：Wi-Fi 断线重连与状态机（ESP32-C3-DevKitM-1 · R05-002） |
| [r05-esp32-c3-pinout-003.md](./r05-esp32-c3-pinout-003.md) | 引脚映射 | esp32-c3 | BLE/蓝牙低功耗：BLE 多连接与连接调度 | ESP32-C3 引脚映射速查表：BLE 多连接与连接调度（ESP32-C3-SuperMini · R05-003） |
| [r05-esp32-c3-pinout-004.md](./r05-esp32-c3-pinout-004.md) | 引脚映射 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | ESP32-C3 引脚映射速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（ESP32-C3-MINI-1 · R05-004） |
| [r05-esp32-c3-pinout-005.md](./r05-esp32-c3-pinout-005.md) | 引脚映射 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | ESP32-C3 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（ESP32-C3-DevKitC-02 · R05-005） |
| [r05-esp32-c3-pinout-006.md](./r05-esp32-c3-pinout-006.md) | 引脚映射 | esp32-c3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | ESP32-C3 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（ESP32-C3-WROOM-02 · R05-006） |
| [r05-esp32-c3-pinout-007.md](./r05-esp32-c3-pinout-007.md) | 引脚映射 | esp32-c3 | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | ESP32-C3 引脚映射速查表：MQTT PUBLISH QoS0/1/2（ESP32-C3-DevKitM-1 · R05-007） |
| [r05-esp32-c3-pinout-008.md](./r05-esp32-c3-pinout-008.md) | 引脚映射 | esp32-c3 | TLS/DTLS/安全连接：CA 证书与时间校验 | ESP32-C3 引脚映射速查表：CA 证书与时间校验（ESP32-C3-SuperMini · R05-008） |
| [r05-esp32-c3-pinout-009.md](./r05-esp32-c3-pinout-009.md) | 引脚映射 | esp32-c3 | TCP/UDP/IP/网络调试：DNS 解析与缓存 | ESP32-C3 引脚映射速查表：DNS 解析与缓存（ESP32-C3-MINI-1 · R05-009） |
| [r05-esp32-c3-pinout-010.md](./r05-esp32-c3-pinout-010.md) | 引脚映射 | esp32-c3 | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | ESP32-C3 引脚映射速查表：Wi-Fi 配网（SoftAP/BLE/按键）（ESP32-C3-DevKitC-02 · R05-010） |
| [r05-esp32-c3-pinout-011.md](./r05-esp32-c3-pinout-011.md) | 引脚映射 | esp32-c3 | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | ESP32-C3 引脚映射速查表：BLE 安全连接 LE Secure Connections（ESP32-C3-WROOM-02 · R05-011） |
| [r05-esp32-c3-pinout-012.md](./r05-esp32-c3-pinout-012.md) | 引脚映射 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | ESP32-C3 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（ESP32-C3-DevKitM-1 · R05-012） |
| [r05-esp32-c3-pinout-013.md](./r05-esp32-c3-pinout-013.md) | 引脚映射 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | ESP32-C3 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（ESP32-C3-SuperMini · R05-013） |
| [r05-esp32-c3-periph-001.md](./r05-esp32-c3-periph-001.md) | 外设/寄存器 | esp32-c3 | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | ESP32-C3 外设/寄存器速查表：Wi-Fi 发射功率与射频校准（ESP32-C3-DevKitM-1 · R05-001） |
| [r05-esp32-c3-periph-002.md](./r05-esp32-c3-periph-002.md) | 外设/寄存器 | esp32-c3 | BLE/蓝牙低功耗：BLE 配对与绑定 | ESP32-C3 外设/寄存器速查表：BLE 配对与绑定（ESP32-C3-SuperMini · R05-002） |
| [r05-esp32-c3-periph-003.md](./r05-esp32-c3-periph-003.md) | 外设/寄存器 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | ESP32-C3 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（ESP32-C3-MINI-1 · R05-003） |
| [r05-esp32-c3-periph-004.md](./r05-esp32-c3-periph-004.md) | 外设/寄存器 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | ESP32-C3 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（ESP32-C3-DevKitC-02 · R05-004） |
| [r05-esp32-c3-periph-005.md](./r05-esp32-c3-periph-005.md) | 外设/寄存器 | esp32-c3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | ESP32-C3 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（ESP32-C3-WROOM-02 · R05-005） |
| [r05-esp32-c3-periph-006.md](./r05-esp32-c3-periph-006.md) | 外设/寄存器 | esp32-c3 | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | ESP32-C3 外设/寄存器速查表：HTTP/HTTPS 请求与 JSON（ESP32-C3-DevKitM-1 · R05-006） |
| [r05-esp32-c3-periph-007.md](./r05-esp32-c3-periph-007.md) | 外设/寄存器 | esp32-c3 | TLS/DTLS/安全连接：X.509 证书解析与过期 | ESP32-C3 外设/寄存器速查表：X.509 证书解析与过期（ESP32-C3-SuperMini · R05-007） |
| [r05-esp32-c3-periph-008.md](./r05-esp32-c3-periph-008.md) | 外设/寄存器 | esp32-c3 | TCP/UDP/IP/网络调试：NAT 与端口转发 | ESP32-C3 外设/寄存器速查表：NAT 与端口转发（ESP32-C3-MINI-1 · R05-008） |
| [r05-esp32-c3-periph-009.md](./r05-esp32-c3-periph-009.md) | 外设/寄存器 | esp32-c3 | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | ESP32-C3 外设/寄存器速查表：Wi-Fi 吞吐测试与 iperf（ESP32-C3-DevKitC-02 · R05-009） |
| [r05-esp32-c3-periph-010.md](./r05-esp32-c3-periph-010.md) | 外设/寄存器 | esp32-c3 | BLE/蓝牙低功耗：BLE 天线匹配与净空 | ESP32-C3 外设/寄存器速查表：BLE 天线匹配与净空（ESP32-C3-WROOM-02 · R05-010） |
| [r05-esp32-c3-periph-011.md](./r05-esp32-c3-periph-011.md) | 外设/寄存器 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | ESP32-C3 外设/寄存器速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（ESP32-C3-DevKitM-1 · R05-011） |
| [r05-esp32-c3-periph-012.md](./r05-esp32-c3-periph-012.md) | 外设/寄存器 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | ESP32-C3 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（ESP32-C3-SuperMini · R05-012） |
| [r05-esp32-c3-periph-013.md](./r05-esp32-c3-periph-013.md) | 外设/寄存器 | esp32-c3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | ESP32-C3 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（ESP32-C3-MINI-1 · R05-013） |
| [r05-esp32-c3-wiring-001.md](./r05-esp32-c3-wiring-001.md) | 模块接线 | esp32-c3 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | ESP32-C3 模块接线速查表：LwIP 内存与 pbuf 调优（ESP32-C3-SuperMini · R05-001） |
| [r05-esp32-c3-wiring-002.md](./r05-esp32-c3-wiring-002.md) | 模块接线 | esp32-c3 | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | ESP32-C3 模块接线速查表：Wi-Fi 天线匹配与净空（ESP32-C3-MINI-1 · R05-002） |
| [r05-esp32-c3-wiring-003.md](./r05-esp32-c3-wiring-003.md) | 模块接线 | esp32-c3 | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | ESP32-C3 模块接线速查表：BLE 网关桥接 MQTT（ESP32-C3-DevKitC-02 · R05-003） |
| [r05-esp32-c3-wiring-004.md](./r05-esp32-c3-wiring-004.md) | 模块接线 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | ESP32-C3 模块接线速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（ESP32-C3-WROOM-02 · R05-004） |
| [r05-esp32-c3-wiring-005.md](./r05-esp32-c3-wiring-005.md) | 模块接线 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | ESP32-C3 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（ESP32-C3-DevKitM-1 · R05-005） |
| [r05-esp32-c3-wiring-006.md](./r05-esp32-c3-wiring-006.md) | 模块接线 | esp32-c3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | ESP32-C3 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（ESP32-C3-SuperMini · R05-006） |
| [r05-esp32-c3-wiring-007.md](./r05-esp32-c3-wiring-007.md) | 模块接线 | esp32-c3 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | ESP32-C3 模块接线速查表：MQTT 主题设计与 QoS 选择（ESP32-C3-MINI-1 · R05-007） |
| [r05-esp32-c3-wiring-008.md](./r05-esp32-c3-wiring-008.md) | 模块接线 | esp32-c3 | TLS/DTLS/安全连接：随机数熵源与 RNG | ESP32-C3 模块接线速查表：随机数熵源与 RNG（ESP32-C3-DevKitC-02 · R05-008） |
| [r05-esp32-c3-toolchain-001.md](./r05-esp32-c3-toolchain-001.md) | 工具链命令 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | ESP32-C3 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（ESP32-C3-MINI-1 · R05-001） |
| [r05-esp32-c3-toolchain-002.md](./r05-esp32-c3-toolchain-002.md) | 工具链命令 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | ESP32-C3 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（ESP32-C3-DevKitC-02 · R05-002） |
| [r05-esp32-c3-toolchain-003.md](./r05-esp32-c3-toolchain-003.md) | 工具链命令 | esp32-c3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | ESP32-C3 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（ESP32-C3-WROOM-02 · R05-003） |
| [r05-esp32-c3-toolchain-004.md](./r05-esp32-c3-toolchain-004.md) | 工具链命令 | esp32-c3 | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | ESP32-C3 工具链命令速查表：MQTT 客户端 ID 冲突（ESP32-C3-DevKitM-1 · R05-004） |
| [r05-esp32-c3-toolchain-005.md](./r05-esp32-c3-toolchain-005.md) | 工具链命令 | esp32-c3 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | ESP32-C3 工具链命令速查表：AT 模组 SSL 配置（AT+CIPSSL）（ESP32-C3-SuperMini · R05-005） |
| [r05-esp32-c3-toolchain-006.md](./r05-esp32-c3-toolchain-006.md) | 工具链命令 | esp32-c3 | TCP/UDP/IP/网络调试：路由与默认网关 | ESP32-C3 工具链命令速查表：路由与默认网关（ESP32-C3-MINI-1 · R05-006） |
| [r05-esp32-c3-toolchain-007.md](./r05-esp32-c3-toolchain-007.md) | 工具链命令 | esp32-c3 | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | ESP32-C3 工具链命令速查表：Wi-Fi WPA2/WPA3 认证（ESP32-C3-DevKitC-02 · R05-007） |
| [r05-esp32-c3-toolchain-008.md](./r05-esp32-c3-toolchain-008.md) | 工具链命令 | esp32-c3 | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | ESP32-C3 工具链命令速查表：BLE 低功耗连接间隔（ESP32-C3-WROOM-02 · R05-008） |
| [r05-esp32-c3-toolchain-009.md](./r05-esp32-c3-toolchain-009.md) | 工具链命令 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | ESP32-C3 工具链命令速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（ESP32-C3-DevKitM-1 · R05-009） |
| [r05-esp32-c3-error-001.md](./r05-esp32-c3-error-001.md) | 错误码 | esp32-c3 | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | ESP32-C3 错误码速查表：防火墙 nftables/iptables（ESP32-C3-DevKitC-02 · R05-001） |
| [r05-esp32-c3-error-002.md](./r05-esp32-c3-error-002.md) | 错误码 | esp32-c3 | Wi-Fi/802.11：Wi-Fi 断线重连与状态机 | ESP32-C3 错误码速查表：Wi-Fi 断线重连与状态机（ESP32-C3-WROOM-02 · R05-002） |
| [r05-esp32-c3-error-003.md](./r05-esp32-c3-error-003.md) | 错误码 | esp32-c3 | BLE/蓝牙低功耗：BLE 多连接与连接调度 | ESP32-C3 错误码速查表：BLE 多连接与连接调度（ESP32-C3-DevKitM-1 · R05-003） |
| [r05-esp32-c3-error-004.md](./r05-esp32-c3-error-004.md) | 错误码 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | ESP32-C3 错误码速查表：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（ESP32-C3-SuperMini · R05-004） |
| [r05-esp32-c3-error-005.md](./r05-esp32-c3-error-005.md) | 错误码 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | ESP32-C3 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（ESP32-C3-MINI-1 · R05-005） |
| [r05-esp32-c3-error-006.md](./r05-esp32-c3-error-006.md) | 错误码 | esp32-c3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP | ESP32-C3 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 入网 OTAA/ABP（ESP32-C3-DevKitC-02 · R05-006） |
| [r05-esp32-c3-error-007.md](./r05-esp32-c3-error-007.md) | 错误码 | esp32-c3 | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | ESP32-C3 错误码速查表：MQTT PUBLISH QoS0/1/2（ESP32-C3-WROOM-02 · R05-007） |
| [r05-esp32-c3-error-008.md](./r05-esp32-c3-error-008.md) | 错误码 | esp32-c3 | TLS/DTLS/安全连接：CA 证书与时间校验 | ESP32-C3 错误码速查表：CA 证书与时间校验（ESP32-C3-DevKitM-1 · R05-008） |
| [r05-esp32-c3-api-001.md](./r05-esp32-c3-api-001.md) | API 对照 | esp32-c3 | BLE/蓝牙低功耗：BLE OTA/DFU | ESP32-C3 API 对照速查表：BLE OTA/DFU（ESP32-C3-WROOM-02 · R05-001） |
| [r05-esp32-c3-api-002.md](./r05-esp32-c3-api-002.md) | API 对照 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | ESP32-C3 API 对照速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（ESP32-C3-DevKitM-1 · R05-002） |
| [r05-esp32-c3-api-003.md](./r05-esp32-c3-api-003.md) | API 对照 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | ESP32-C3 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（ESP32-C3-SuperMini · R05-003） |
| [r05-esp32-c3-api-004.md](./r05-esp32-c3-api-004.md) | API 对照 | esp32-c3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | ESP32-C3 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（ESP32-C3-MINI-1 · R05-004） |
| [r05-esp32-c3-api-005.md](./r05-esp32-c3-api-005.md) | API 对照 | esp32-c3 | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | ESP32-C3 API 对照速查表：MQTT 抓包（Wireshark/tshark）（ESP32-C3-DevKitC-02 · R05-005） |
| [r05-esp32-c3-api-006.md](./r05-esp32-c3-api-006.md) | API 对照 | esp32-c3 | TLS/DTLS/安全连接：安全启动与密钥存储 | ESP32-C3 API 对照速查表：安全启动与密钥存储（ESP32-C3-WROOM-02 · R05-006） |
| [r05-esp32-c3-api-007.md](./r05-esp32-c3-api-007.md) | API 对照 | esp32-c3 | TCP/UDP/IP/网络调试：TCP 服务器与客户端 | ESP32-C3 API 对照速查表：TCP 服务器与客户端（ESP32-C3-DevKitM-1 · R05-007） |
| [r05-esp32-c3-api-008.md](./r05-esp32-c3-api-008.md) | API 对照 | esp32-c3 | Wi-Fi/802.11：Wi-Fi AP 热点与 NAT | ESP32-C3 API 对照速查表：Wi-Fi AP 热点与 NAT（ESP32-C3-SuperMini · R05-008） |
| [r05-esp32-c3-porting-001.md](./r05-esp32-c3-porting-001.md) | 移植/验证 | esp32-c3 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——弱网/丢包/延迟模拟 tc netem（STM32F4 → ESP32-C3 · R05-001） |
| [r05-esp32-c3-porting-002.md](./r05-esp32-c3-porting-002.md) | 移植/验证 | esp32-c3 | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——Wi-Fi STA 关联与 DHCP（STM32F4 → ESP32-C3 · R05-002） |
| [r05-esp32-c3-porting-003.md](./r05-esp32-c3-porting-003.md) | 移植/验证 | esp32-c3 | BLE/蓝牙低功耗：BLE 连接参数与 MTU | ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——BLE 连接参数与 MTU（ESP32 classic → ESP32-C3 · R05-003） |
| [r05-esp32-c3-porting-004.md](./r05-esp32-c3-porting-004.md) | 移植/验证 | esp32-c3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ESP32-C6 → ESP32-C3 · R05-004） |
| [r05-esp32-c3-porting-005.md](./r05-esp32-c3-porting-005.md) | 移植/验证 | esp32-c3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（ESP32-S3 → ESP32-C3 · R05-005） |
| [r05-esp32-c3-porting-006.md](./r05-esp32-c3-porting-006.md) | 移植/验证 | esp32-c3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（RP2040 → ESP32-C3 · R05-006） |
| [r05-esp32-c6-pinout-001.md](./r05-esp32-c6-pinout-001.md) | 引脚映射 | esp32-c6 | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | ESP32-C6 引脚映射速查表：Wi-Fi 2.4 GHz 频段选择（ESP32-C6-DevKitC-1 · R05-001） |
| [r05-esp32-c6-pinout-002.md](./r05-esp32-c6-pinout-002.md) | 引脚映射 | esp32-c6 | BLE/蓝牙低功耗：BLE OTA/DFU | ESP32-C6 引脚映射速查表：BLE OTA/DFU（ESP32-C6-WROOM-1 · R05-002） |
| [r05-esp32-c6-pinout-003.md](./r05-esp32-c6-pinout-003.md) | 引脚映射 | esp32-c6 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | ESP32-C6 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（ESP32-C6-DevKitM-1 · R05-003） |
| [r05-esp32-c6-pinout-004.md](./r05-esp32-c6-pinout-004.md) | 引脚映射 | esp32-c6 | Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存 | ESP32-C6 引脚映射速查表：Thread 与 Wi-Fi 共存（ESP32-C6-MINI-1 · R05-004） |
| [r05-esp32-c6-pinout-005.md](./r05-esp32-c6-pinout-005.md) | 引脚映射 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | ESP32-C6 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（ESP32-C6-WROOM-1-N8 · R05-005） |
| [r05-esp32-c6-pinout-006.md](./r05-esp32-c6-pinout-006.md) | 引脚映射 | esp32-c6 | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | ESP32-C6 引脚映射速查表：MQTT 抓包（Wireshark/tshark）（ESP32-C6-DevKitC-1 · R05-006） |
| [r05-esp32-c6-pinout-007.md](./r05-esp32-c6-pinout-007.md) | 引脚映射 | esp32-c6 | TLS/DTLS/安全连接：安全启动与密钥存储 | ESP32-C6 引脚映射速查表：安全启动与密钥存储（ESP32-C6-WROOM-1 · R05-007） |
| [r05-esp32-c6-pinout-008.md](./r05-esp32-c6-pinout-008.md) | 引脚映射 | esp32-c6 | TCP/UDP/IP/网络调试：TCP 服务器与客户端 | ESP32-C6 引脚映射速查表：TCP 服务器与客户端（ESP32-C6-DevKitM-1 · R05-008） |
| [r05-esp32-c6-pinout-009.md](./r05-esp32-c6-pinout-009.md) | 引脚映射 | esp32-c6 | Wi-Fi/802.11：Wi-Fi AP 热点与 NAT | ESP32-C6 引脚映射速查表：Wi-Fi AP 热点与 NAT（ESP32-C6-MINI-1 · R05-009） |
| [r05-esp32-c6-pinout-010.md](./r05-esp32-c6-pinout-010.md) | 引脚映射 | esp32-c6 | BLE/蓝牙低功耗：BLE GATT 服务与特征值 | ESP32-C6 引脚映射速查表：BLE GATT 服务与特征值（ESP32-C6-WROOM-1-N8 · R05-010） |
| [r05-esp32-c6-pinout-011.md](./r05-esp32-c6-pinout-011.md) | 引脚映射 | esp32-c6 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | ESP32-C6 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（ESP32-C6-DevKitC-1 · R05-011） |
| [r05-esp32-c6-pinout-012.md](./r05-esp32-c6-pinout-012.md) | 引脚映射 | esp32-c6 | Thread/Zigbee/802.15.4：Thread UDP/CoAP 通信 | ESP32-C6 引脚映射速查表：Thread UDP/CoAP 通信（ESP32-C6-WROOM-1 · R05-012） |
| [r05-esp32-c6-pinout-013.md](./r05-esp32-c6-pinout-013.md) | 引脚映射 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | ESP32-C6 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（ESP32-C6-DevKitM-1 · R05-013） |
| [r05-esp32-c6-pinout-014.md](./r05-esp32-c6-pinout-014.md) | 引脚映射 | esp32-c6 | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | ESP32-C6 引脚映射速查表：MQTT over TLS 与 8883（ESP32-C6-MINI-1 · R05-014） |
| [r05-esp32-c6-periph-001.md](./r05-esp32-c6-periph-001.md) | 外设/寄存器 | esp32-c6 | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | ESP32-C6 外设/寄存器速查表：HTTP/HTTPS 请求与 JSON（ESP32-C6-WROOM-1 · R05-001） |
| [r05-esp32-c6-periph-002.md](./r05-esp32-c6-periph-002.md) | 外设/寄存器 | esp32-c6 | TLS/DTLS/安全连接：X.509 证书解析与过期 | ESP32-C6 外设/寄存器速查表：X.509 证书解析与过期（ESP32-C6-DevKitM-1 · R05-002） |
| [r05-esp32-c6-periph-003.md](./r05-esp32-c6-periph-003.md) | 外设/寄存器 | esp32-c6 | TCP/UDP/IP/网络调试：NAT 与端口转发 | ESP32-C6 外设/寄存器速查表：NAT 与端口转发（ESP32-C6-MINI-1 · R05-003） |
| [r05-esp32-c6-periph-004.md](./r05-esp32-c6-periph-004.md) | 外设/寄存器 | esp32-c6 | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | ESP32-C6 外设/寄存器速查表：Wi-Fi 吞吐测试与 iperf（ESP32-C6-WROOM-1-N8 · R05-004） |
| [r05-esp32-c6-periph-005.md](./r05-esp32-c6-periph-005.md) | 外设/寄存器 | esp32-c6 | BLE/蓝牙低功耗：BLE 天线匹配与净空 | ESP32-C6 外设/寄存器速查表：BLE 天线匹配与净空（ESP32-C6-DevKitC-1 · R05-005） |
| [r05-esp32-c6-periph-006.md](./r05-esp32-c6-periph-006.md) | 外设/寄存器 | esp32-c6 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | ESP32-C6 外设/寄存器速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（ESP32-C6-WROOM-1 · R05-006） |
| [r05-esp32-c6-periph-007.md](./r05-esp32-c6-periph-007.md) | 外设/寄存器 | esp32-c6 | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | ESP32-C6 外设/寄存器速查表：Thread 安全与密钥轮换（ESP32-C6-DevKitM-1 · R05-007） |
| [r05-esp32-c6-periph-008.md](./r05-esp32-c6-periph-008.md) | 外设/寄存器 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | ESP32-C6 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（ESP32-C6-MINI-1 · R05-008） |
| [r05-esp32-c6-periph-009.md](./r05-esp32-c6-periph-009.md) | 外设/寄存器 | esp32-c6 | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | ESP32-C6 外设/寄存器速查表：MQTT CONNECT 与 Clean Session（ESP32-C6-WROOM-1-N8 · R05-009） |
| [r05-esp32-c6-periph-010.md](./r05-esp32-c6-periph-010.md) | 外设/寄存器 | esp32-c6 | TLS/DTLS/安全连接：mbedTLS 客户端配置 | ESP32-C6 外设/寄存器速查表：mbedTLS 客户端配置（ESP32-C6-DevKitC-1 · R05-010） |
| [r05-esp32-c6-periph-011.md](./r05-esp32-c6-periph-011.md) | 外设/寄存器 | esp32-c6 | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | ESP32-C6 外设/寄存器速查表：DHCP 客户端与租约（ESP32-C6-WROOM-1 · R05-011） |
| [r05-esp32-c6-periph-012.md](./r05-esp32-c6-periph-012.md) | 外设/寄存器 | esp32-c6 | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | ESP32-C6 外设/寄存器速查表：Wi-Fi 发射功率与射频校准（ESP32-C6-DevKitM-1 · R05-012） |
| [r05-esp32-c6-periph-013.md](./r05-esp32-c6-periph-013.md) | 外设/寄存器 | esp32-c6 | BLE/蓝牙低功耗：BLE 配对与绑定 | ESP32-C6 外设/寄存器速查表：BLE 配对与绑定（ESP32-C6-MINI-1 · R05-013） |
| [r05-esp32-c6-periph-014.md](./r05-esp32-c6-periph-014.md) | 外设/寄存器 | esp32-c6 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | ESP32-C6 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（ESP32-C6-WROOM-1-N8 · R05-014） |
| [r05-esp32-c6-wiring-001.md](./r05-esp32-c6-wiring-001.md) | 模块接线 | esp32-c6 | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | ESP32-C6 模块接线速查表：Wi-Fi 漫游与 RSSI 门限（ESP32-C6-DevKitM-1 · R05-001） |
| [r05-esp32-c6-wiring-002.md](./r05-esp32-c6-wiring-002.md) | 模块接线 | esp32-c6 | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | ESP32-C6 模块接线速查表：BLE 广播数据格式（AD Structure）（ESP32-C6-MINI-1 · R05-002） |
| [r05-esp32-c6-wiring-003.md](./r05-esp32-c6-wiring-003.md) | 模块接线 | esp32-c6 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | ESP32-C6 模块接线速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ESP32-C6-WROOM-1-N8 · R05-003） |
| [r05-esp32-c6-wiring-004.md](./r05-esp32-c6-wiring-004.md) | 模块接线 | esp32-c6 | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | ESP32-C6 模块接线速查表：802.15.4 信道与发射功率（ESP32-C6-DevKitC-1 · R05-004） |
| [r05-esp32-c6-wiring-005.md](./r05-esp32-c6-wiring-005.md) | 模块接线 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | ESP32-C6 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ESP32-C6-WROOM-1 · R05-005） |
| [r05-esp32-c6-wiring-006.md](./r05-esp32-c6-wiring-006.md) | 模块接线 | esp32-c6 | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | ESP32-C6 模块接线速查表：AT 模组 MQTT 指令（ESP32-C6-DevKitM-1 · R05-006） |
| [r05-esp32-c6-wiring-007.md](./r05-esp32-c6-wiring-007.md) | 模块接线 | esp32-c6 | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | ESP32-C6 模块接线速查表：TLS 抓包与密钥日志（ESP32-C6-MINI-1 · R05-007） |
| [r05-esp32-c6-wiring-008.md](./r05-esp32-c6-wiring-008.md) | 模块接线 | esp32-c6 | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | ESP32-C6 模块接线速查表：网络命名空间/容器网络（ESP32-C6-WROOM-1-N8 · R05-008） |
| [r05-esp32-c6-wiring-009.md](./r05-esp32-c6-wiring-009.md) | 模块接线 | esp32-c6 | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | ESP32-C6 模块接线速查表：Wi-Fi OTA 下载与校验（ESP32-C6-DevKitC-1 · R05-009） |
| [r05-esp32-c6-toolchain-001.md](./r05-esp32-c6-toolchain-001.md) | 工具链命令 | esp32-c6 | Thread/Zigbee/802.15.4：Thread 低功耗睡眠终端（SED） | ESP32-C6 工具链命令速查表：Thread 低功耗睡眠终端（SED）（ESP32-C6-MINI-1 · R05-001） |
| [r05-esp32-c6-toolchain-002.md](./r05-esp32-c6-toolchain-002.md) | 工具链命令 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | ESP32-C6 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（ESP32-C6-WROOM-1-N8 · R05-002） |
| [r05-esp32-c6-toolchain-003.md](./r05-esp32-c6-toolchain-003.md) | 工具链命令 | esp32-c6 | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | ESP32-C6 工具链命令速查表：HTTP/HTTPS 请求与 JSON（ESP32-C6-DevKitC-1 · R05-003） |
| [r05-esp32-c6-toolchain-004.md](./r05-esp32-c6-toolchain-004.md) | 工具链命令 | esp32-c6 | TLS/DTLS/安全连接：X.509 证书解析与过期 | ESP32-C6 工具链命令速查表：X.509 证书解析与过期（ESP32-C6-WROOM-1 · R05-004） |
| [r05-esp32-c6-toolchain-005.md](./r05-esp32-c6-toolchain-005.md) | 工具链命令 | esp32-c6 | TCP/UDP/IP/网络调试：NAT 与端口转发 | ESP32-C6 工具链命令速查表：NAT 与端口转发（ESP32-C6-DevKitM-1 · R05-005） |
| [r05-esp32-c6-toolchain-006.md](./r05-esp32-c6-toolchain-006.md) | 工具链命令 | esp32-c6 | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | ESP32-C6 工具链命令速查表：Wi-Fi 吞吐测试与 iperf（ESP32-C6-MINI-1 · R05-006） |
| [r05-esp32-c6-toolchain-007.md](./r05-esp32-c6-toolchain-007.md) | 工具链命令 | esp32-c6 | BLE/蓝牙低功耗：BLE 天线匹配与净空 | ESP32-C6 工具链命令速查表：BLE 天线匹配与净空（ESP32-C6-WROOM-1-N8 · R05-007） |
| [r05-esp32-c6-toolchain-008.md](./r05-esp32-c6-toolchain-008.md) | 工具链命令 | esp32-c6 | 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | ESP32-C6 工具链命令速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（ESP32-C6-DevKitC-1 · R05-008） |
| [r05-esp32-c6-toolchain-009.md](./r05-esp32-c6-toolchain-009.md) | 工具链命令 | esp32-c6 | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | ESP32-C6 工具链命令速查表：Thread 安全与密钥轮换（ESP32-C6-WROOM-1 · R05-009） |
| [r05-esp32-c6-toolchain-010.md](./r05-esp32-c6-toolchain-010.md) | 工具链命令 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | ESP32-C6 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（ESP32-C6-DevKitM-1 · R05-010） |
| [r05-esp32-c6-error-001.md](./r05-esp32-c6-error-001.md) | 错误码 | esp32-c6 | TLS/DTLS/安全连接：随机数熵源与 RNG | ESP32-C6 错误码速查表：随机数熵源与 RNG（ESP32-C6-WROOM-1-N8 · R05-001） |
| [r05-esp32-c6-error-002.md](./r05-esp32-c6-error-002.md) | 错误码 | esp32-c6 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | ESP32-C6 错误码速查表：弱网/丢包/延迟模拟 tc netem（ESP32-C6-DevKitC-1 · R05-002） |
| [r05-esp32-c6-error-003.md](./r05-esp32-c6-error-003.md) | 错误码 | esp32-c6 | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | ESP32-C6 错误码速查表：Wi-Fi STA 关联与 DHCP（ESP32-C6-WROOM-1 · R05-003） |
| [r05-esp32-c6-error-004.md](./r05-esp32-c6-error-004.md) | 错误码 | esp32-c6 | BLE/蓝牙低功耗：BLE 连接参数与 MTU | ESP32-C6 错误码速查表：BLE 连接参数与 MTU（ESP32-C6-DevKitM-1 · R05-004） |
| [r05-esp32-c6-error-005.md](./r05-esp32-c6-error-005.md) | 错误码 | esp32-c6 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | ESP32-C6 错误码速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ESP32-C6-MINI-1 · R05-005） |
| [r05-esp32-c6-error-006.md](./r05-esp32-c6-error-006.md) | 错误码 | esp32-c6 | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | ESP32-C6 错误码速查表：Thread 入网与 Commissioner（ESP32-C6-WROOM-1-N8 · R05-006） |
| [r05-esp32-c6-error-007.md](./r05-esp32-c6-error-007.md) | 错误码 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | ESP32-C6 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ESP32-C6-DevKitC-1 · R05-007） |
| [r05-esp32-c6-error-008.md](./r05-esp32-c6-error-008.md) | 错误码 | esp32-c6 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | ESP32-C6 错误码速查表：MQTT 断线重连与退避（ESP32-C6-WROOM-1 · R05-008） |
| [r05-esp32-c6-api-001.md](./r05-esp32-c6-api-001.md) | API 对照 | esp32-c6 | TLS/DTLS/安全连接：CA 证书与时间校验 | ESP32-C6 API 对照速查表：CA 证书与时间校验（ESP32-C6-DevKitC-1 · R05-001） |
| [r05-esp32-c6-api-002.md](./r05-esp32-c6-api-002.md) | API 对照 | esp32-c6 | TCP/UDP/IP/网络调试：DNS 解析与缓存 | ESP32-C6 API 对照速查表：DNS 解析与缓存（ESP32-C6-WROOM-1 · R05-002） |
| [r05-esp32-c6-api-003.md](./r05-esp32-c6-api-003.md) | API 对照 | esp32-c6 | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | ESP32-C6 API 对照速查表：Wi-Fi 配网（SoftAP/BLE/按键）（ESP32-C6-DevKitM-1 · R05-003） |
| [r05-esp32-c6-api-004.md](./r05-esp32-c6-api-004.md) | API 对照 | esp32-c6 | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | ESP32-C6 API 对照速查表：BLE 安全连接 LE Secure Connections（ESP32-C6-MINI-1 · R05-004） |
| [r05-esp32-c6-api-005.md](./r05-esp32-c6-api-005.md) | API 对照 | esp32-c6 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | ESP32-C6 API 对照速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（ESP32-C6-WROOM-1-N8 · R05-005） |
| [r05-esp32-c6-api-006.md](./r05-esp32-c6-api-006.md) | API 对照 | esp32-c6 | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | ESP32-C6 API 对照速查表：Zigbee 协调器与路由（ESP32-C6-DevKitC-1 · R05-006） |
| [r05-esp32-c6-api-007.md](./r05-esp32-c6-api-007.md) | API 对照 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | ESP32-C6 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（ESP32-C6-WROOM-1 · R05-007） |
| [r05-esp32-c6-api-008.md](./r05-esp32-c6-api-008.md) | API 对照 | esp32-c6 | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | ESP32-C6 API 对照速查表：CoAP 请求/响应与 Observe（ESP32-C6-DevKitM-1 · R05-008） |
| [r05-esp32-c6-api-009.md](./r05-esp32-c6-api-009.md) | API 对照 | esp32-c6 | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | ESP32-C6 API 对照速查表：MQTT over TLS 端口 8883（ESP32-C6-MINI-1 · R05-009） |
| [r05-esp32-c6-porting-001.md](./r05-esp32-c6-porting-001.md) | 移植/验证 | esp32-c6 | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——Thread 入网与 Commissioner（ESP32-S3 → ESP32-C6 · R05-001） |
| [r05-esp32-c6-porting-002.md](./r05-esp32-c6-porting-002.md) | 移植/验证 | esp32-c6 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ESP32-C3 → ESP32-C6 · R05-002） |
| [r05-esp32-c6-porting-003.md](./r05-esp32-c6-porting-003.md) | 移植/验证 | esp32-c6 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——MQTT 断线重连与退避（ESP32-C3 → ESP32-C6 · R05-003） |
| [r05-esp32-c6-porting-004.md](./r05-esp32-c6-porting-004.md) | 移植/验证 | esp32-c6 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——DTLS 与 UDP 安全（ESP32-S2 → ESP32-C6 · R05-004） |
| [r05-esp32-c6-porting-005.md](./r05-esp32-c6-porting-005.md) | 移植/验证 | esp32-c6 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——LwIP 内存与 pbuf 调优（ESP32 classic → ESP32-C6 · R05-005） |
| [r05-esp32-c6-porting-006.md](./r05-esp32-c6-porting-006.md) | 移植/验证 | esp32-c6 | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——Wi-Fi 天线匹配与净空（STM32F4 → ESP32-C6 · R05-006） |
| [r05-esp32-classic-pinout-001.md](./r05-esp32-classic-pinout-001.md) | 引脚映射 | esp32-classic | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | ESP32 classic 引脚映射速查表：Wi-Fi 漫游与 RSSI 门限（ESP32-WROOM-32E · R05-001） |
| [r05-esp32-classic-pinout-002.md](./r05-esp32-classic-pinout-002.md) | 引脚映射 | esp32-classic | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | ESP32 classic 引脚映射速查表：BLE 广播数据格式（AD Structure）（ESP32-WROVER-E · R05-002） |
| [r05-esp32-classic-pinout-003.md](./r05-esp32-classic-pinout-003.md) | 引脚映射 | esp32-classic | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | ESP32 classic 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ESP32-DevKitC V4 · R05-003） |
| [r05-esp32-classic-pinout-004.md](./r05-esp32-classic-pinout-004.md) | 引脚映射 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | ESP32 classic 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（ESP32-PICO-D4 · R05-004） |
| [r05-esp32-classic-pinout-005.md](./r05-esp32-classic-pinout-005.md) | 引脚映射 | esp32-classic | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | ESP32 classic 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ESP32-WROOM-32UE · R05-005） |
| [r05-esp32-classic-pinout-006.md](./r05-esp32-classic-pinout-006.md) | 引脚映射 | esp32-classic | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | ESP32 classic 引脚映射速查表：AT 模组 MQTT 指令（ESP32-WROOM-32E · R05-006） |
| [r05-esp32-classic-pinout-007.md](./r05-esp32-classic-pinout-007.md) | 引脚映射 | esp32-classic | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | ESP32 classic 引脚映射速查表：TLS 抓包与密钥日志（ESP32-WROVER-E · R05-007） |
| [r05-esp32-classic-pinout-008.md](./r05-esp32-classic-pinout-008.md) | 引脚映射 | esp32-classic | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | ESP32 classic 引脚映射速查表：网络命名空间/容器网络（ESP32-DevKitC V4 · R05-008） |
| [r05-esp32-classic-pinout-009.md](./r05-esp32-classic-pinout-009.md) | 引脚映射 | esp32-classic | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | ESP32 classic 引脚映射速查表：Wi-Fi OTA 下载与校验（ESP32-PICO-D4 · R05-009） |
| [r05-esp32-classic-pinout-010.md](./r05-esp32-classic-pinout-010.md) | 引脚映射 | esp32-classic | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | ESP32 classic 引脚映射速查表：BLE 抓包（Sniffer/btmon）（ESP32-WROOM-32UE · R05-010） |
| [r05-esp32-classic-pinout-011.md](./r05-esp32-classic-pinout-011.md) | 引脚映射 | esp32-classic | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | ESP32 classic 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（ESP32-WROOM-32E · R05-011） |
| [r05-esp32-classic-pinout-012.md](./r05-esp32-classic-pinout-012.md) | 引脚映射 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | ESP32 classic 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（ESP32-WROVER-E · R05-012） |
| [r05-esp32-classic-periph-001.md](./r05-esp32-classic-periph-001.md) | 外设/寄存器 | esp32-classic | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | ESP32 classic 外设/寄存器速查表：Wi-Fi STA 关联与 DHCP（ESP32-WROVER-E · R05-001） |
| [r05-esp32-classic-periph-002.md](./r05-esp32-classic-periph-002.md) | 外设/寄存器 | esp32-classic | BLE/蓝牙低功耗：BLE 连接参数与 MTU | ESP32 classic 外设/寄存器速查表：BLE 连接参数与 MTU（ESP32-DevKitC V4 · R05-002） |
| [r05-esp32-classic-periph-003.md](./r05-esp32-classic-periph-003.md) | 外设/寄存器 | esp32-classic | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | ESP32 classic 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ESP32-PICO-D4 · R05-003） |
| [r05-esp32-classic-periph-004.md](./r05-esp32-classic-periph-004.md) | 外设/寄存器 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | ESP32 classic 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（ESP32-WROOM-32UE · R05-004） |
| [r05-esp32-classic-periph-005.md](./r05-esp32-classic-periph-005.md) | 外设/寄存器 | esp32-classic | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | ESP32 classic 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ESP32-WROOM-32E · R05-005） |
| [r05-esp32-classic-periph-006.md](./r05-esp32-classic-periph-006.md) | 外设/寄存器 | esp32-classic | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | ESP32 classic 外设/寄存器速查表：MQTT 断线重连与退避（ESP32-WROVER-E · R05-006） |
| [r05-esp32-classic-periph-007.md](./r05-esp32-classic-periph-007.md) | 外设/寄存器 | esp32-classic | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | ESP32 classic 外设/寄存器速查表：DTLS 与 UDP 安全（ESP32-DevKitC V4 · R05-007） |
| [r05-esp32-classic-periph-008.md](./r05-esp32-classic-periph-008.md) | 外设/寄存器 | esp32-classic | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | ESP32 classic 外设/寄存器速查表：LwIP 内存与 pbuf 调优（ESP32-PICO-D4 · R05-008） |
| [r05-esp32-classic-periph-009.md](./r05-esp32-classic-periph-009.md) | 外设/寄存器 | esp32-classic | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | ESP32 classic 外设/寄存器速查表：Wi-Fi 天线匹配与净空（ESP32-WROOM-32UE · R05-009） |
| [r05-esp32-classic-periph-010.md](./r05-esp32-classic-periph-010.md) | 外设/寄存器 | esp32-classic | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | ESP32 classic 外设/寄存器速查表：BLE 网关桥接 MQTT（ESP32-WROOM-32E · R05-010） |
| [r05-esp32-classic-periph-011.md](./r05-esp32-classic-periph-011.md) | 外设/寄存器 | esp32-classic | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | ESP32 classic 外设/寄存器速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（ESP32-WROVER-E · R05-011） |
| [r05-esp32-classic-periph-012.md](./r05-esp32-classic-periph-012.md) | 外设/寄存器 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | ESP32 classic 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（ESP32-DevKitC V4 · R05-012） |
| [r05-esp32-classic-wiring-001.md](./r05-esp32-classic-wiring-001.md) | 模块接线 | esp32-classic | TCP/UDP/IP/网络调试：DNS 解析与缓存 | ESP32 classic 模块接线速查表：DNS 解析与缓存（ESP32-DevKitC V4 · R05-001） |
| [r05-esp32-classic-wiring-002.md](./r05-esp32-classic-wiring-002.md) | 模块接线 | esp32-classic | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | ESP32 classic 模块接线速查表：Wi-Fi 配网（SoftAP/BLE/按键）（ESP32-PICO-D4 · R05-002） |
| [r05-esp32-classic-wiring-003.md](./r05-esp32-classic-wiring-003.md) | 模块接线 | esp32-classic | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | ESP32 classic 模块接线速查表：BLE 安全连接 LE Secure Connections（ESP32-WROOM-32UE · R05-003） |
| [r05-esp32-classic-wiring-004.md](./r05-esp32-classic-wiring-004.md) | 模块接线 | esp32-classic | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | ESP32 classic 模块接线速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（ESP32-WROOM-32E · R05-004） |
| [r05-esp32-classic-wiring-005.md](./r05-esp32-classic-wiring-005.md) | 模块接线 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | ESP32 classic 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（ESP32-WROVER-E · R05-005） |
| [r05-esp32-classic-wiring-006.md](./r05-esp32-classic-wiring-006.md) | 模块接线 | esp32-classic | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | ESP32 classic 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（ESP32-DevKitC V4 · R05-006） |
| [r05-esp32-classic-wiring-007.md](./r05-esp32-classic-wiring-007.md) | 模块接线 | esp32-classic | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | ESP32 classic 模块接线速查表：CoAP 请求/响应与 Observe（ESP32-PICO-D4 · R05-007） |
| [r05-esp32-classic-toolchain-001.md](./r05-esp32-classic-toolchain-001.md) | 工具链命令 | esp32-classic | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | ESP32 classic 工具链命令速查表：BLE 抓包（Sniffer/btmon）（ESP32-PICO-D4 · R05-001） |
| [r05-esp32-classic-toolchain-002.md](./r05-esp32-classic-toolchain-002.md) | 工具链命令 | esp32-classic | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | ESP32 classic 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（ESP32-WROOM-32UE · R05-002） |
| [r05-esp32-classic-toolchain-003.md](./r05-esp32-classic-toolchain-003.md) | 工具链命令 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | ESP32 classic 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（ESP32-WROOM-32E · R05-003） |
| [r05-esp32-classic-toolchain-004.md](./r05-esp32-classic-toolchain-004.md) | 工具链命令 | esp32-classic | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | ESP32 classic 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（ESP32-WROVER-E · R05-004） |
| [r05-esp32-classic-toolchain-005.md](./r05-esp32-classic-toolchain-005.md) | 工具链命令 | esp32-classic | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | ESP32 classic 工具链命令速查表：MQTT 遗嘱消息与 Retain（ESP32-DevKitC V4 · R05-005） |
| [r05-esp32-classic-toolchain-006.md](./r05-esp32-classic-toolchain-006.md) | 工具链命令 | esp32-classic | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | ESP32 classic 工具链命令速查表：双向认证 mTLS 客户端证书（ESP32-PICO-D4 · R05-006） |
| [r05-esp32-classic-toolchain-007.md](./r05-esp32-classic-toolchain-007.md) | 工具链命令 | esp32-classic | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | ESP32 classic 工具链命令速查表：Socket 非阻塞与超时（ESP32-WROOM-32UE · R05-007） |
| [r05-esp32-classic-toolchain-008.md](./r05-esp32-classic-toolchain-008.md) | 工具链命令 | esp32-classic | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | ESP32 classic 工具链命令速查表：Wi-Fi 漫游与 RSSI 门限（ESP32-WROOM-32E · R05-008） |
| [r05-esp32-classic-toolchain-009.md](./r05-esp32-classic-toolchain-009.md) | 工具链命令 | esp32-classic | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | ESP32 classic 工具链命令速查表：BLE 广播数据格式（AD Structure）（ESP32-WROVER-E · R05-009） |
| [r05-esp32-classic-error-001.md](./r05-esp32-classic-error-001.md) | 错误码 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | ESP32 classic 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（ESP32-WROOM-32UE · R05-001） |
| [r05-esp32-classic-error-002.md](./r05-esp32-classic-error-002.md) | 错误码 | esp32-classic | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | ESP32 classic 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（ESP32-WROOM-32E · R05-002） |
| [r05-esp32-classic-error-003.md](./r05-esp32-classic-error-003.md) | 错误码 | esp32-classic | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | ESP32 classic 错误码速查表：MQTT CONNECT 与 Clean Session（ESP32-WROVER-E · R05-003） |
| [r05-esp32-classic-error-004.md](./r05-esp32-classic-error-004.md) | 错误码 | esp32-classic | TLS/DTLS/安全连接：mbedTLS 客户端配置 | ESP32 classic 错误码速查表：mbedTLS 客户端配置（ESP32-DevKitC V4 · R05-004） |
| [r05-esp32-classic-error-005.md](./r05-esp32-classic-error-005.md) | 错误码 | esp32-classic | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | ESP32 classic 错误码速查表：DHCP 客户端与租约（ESP32-PICO-D4 · R05-005） |
| [r05-esp32-classic-error-006.md](./r05-esp32-classic-error-006.md) | 错误码 | esp32-classic | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | ESP32 classic 错误码速查表：Wi-Fi 发射功率与射频校准（ESP32-WROOM-32UE · R05-006） |
| [r05-esp32-classic-error-007.md](./r05-esp32-classic-error-007.md) | 错误码 | esp32-classic | BLE/蓝牙低功耗：BLE 配对与绑定 | ESP32 classic 错误码速查表：BLE 配对与绑定（ESP32-WROOM-32E · R05-007） |
| [r05-esp32-classic-api-001.md](./r05-esp32-classic-api-001.md) | API 对照 | esp32-classic | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | ESP32 classic API 对照速查表：MQTT CONNECT 与 Clean Session（ESP32-WROOM-32E · R05-001） |
| [r05-esp32-classic-api-002.md](./r05-esp32-classic-api-002.md) | API 对照 | esp32-classic | TLS/DTLS/安全连接：mbedTLS 客户端配置 | ESP32 classic API 对照速查表：mbedTLS 客户端配置（ESP32-WROVER-E · R05-002） |
| [r05-esp32-classic-api-003.md](./r05-esp32-classic-api-003.md) | API 对照 | esp32-classic | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | ESP32 classic API 对照速查表：DHCP 客户端与租约（ESP32-DevKitC V4 · R05-003） |
| [r05-esp32-classic-api-004.md](./r05-esp32-classic-api-004.md) | API 对照 | esp32-classic | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | ESP32 classic API 对照速查表：Wi-Fi 发射功率与射频校准（ESP32-PICO-D4 · R05-004） |
| [r05-esp32-classic-api-005.md](./r05-esp32-classic-api-005.md) | API 对照 | esp32-classic | BLE/蓝牙低功耗：BLE 配对与绑定 | ESP32 classic API 对照速查表：BLE 配对与绑定（ESP32-WROOM-32UE · R05-005） |
| [r05-esp32-classic-api-006.md](./r05-esp32-classic-api-006.md) | API 对照 | esp32-classic | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | ESP32 classic API 对照速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（ESP32-WROOM-32E · R05-006） |
| [r05-esp32-classic-api-007.md](./r05-esp32-classic-api-007.md) | API 对照 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | ESP32 classic API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（ESP32-WROVER-E · R05-007） |
| [r05-esp32-classic-porting-001.md](./r05-esp32-classic-porting-001.md) | 移植/验证 | esp32-classic | Wi-Fi/802.11：Wi-Fi 与 BLE 共存 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——Wi-Fi 与 BLE 共存（ESP32-S3 → ESP32 classic · R05-001） |
| [r05-esp32-classic-porting-002.md](./r05-esp32-classic-porting-002.md) | 移植/验证 | esp32-classic | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——BLE Mesh/Thread 共存（STM32F4 → ESP32 classic · R05-002） |
| [r05-esp32-classic-porting-003.md](./r05-esp32-classic-porting-003.md) | 移植/验证 | esp32-classic | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（ESP32-C3 → ESP32 classic · R05-003） |
| [r05-esp32-classic-porting-004.md](./r05-esp32-classic-porting-004.md) | 移植/验证 | esp32-classic | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | ESP32 classic 移植/验证速查表：从 ESP32-C6 迁到 ESP32 classic——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（ESP32-C6 → ESP32 classic · R05-004） |
| [r05-esp32-classic-porting-005.md](./r05-esp32-classic-porting-005.md) | 移植/验证 | esp32-classic | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STM32F4 → ESP32 classic · R05-005） |
| [r05-esp32-classic-porting-006.md](./r05-esp32-classic-porting-006.md) | 移植/验证 | esp32-classic | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——MQTT SUBSCRIBE 与主题通配符（STM32F4 → ESP32 classic · R05-006） |
| [r05-esp32-cross-pinout-001.md](./r05-esp32-cross-pinout-001.md) | 引脚映射 | esp32-cross | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：TCP Keepalive 与重连（ESP32 classic ↔ ESP32-S2 · R05-001） |
| [r05-esp32-cross-pinout-002.md](./r05-esp32-cross-pinout-002.md) | 引脚映射 | esp32-cross | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：Wi-Fi 低功耗 Modem-sleep/TWT（ESP32 classic ↔ ESP32-S3 · R05-002） |
| [r05-esp32-cross-pinout-003.md](./r05-esp32-cross-pinout-003.md) | 引脚映射 | esp32-cross | BLE/蓝牙低功耗：BLE Beacon/iBeacon | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：BLE Beacon/iBeacon（ESP32 classic ↔ ESP32-C3 · R05-003） |
| [r05-esp32-cross-pinout-004.md](./r05-esp32-cross-pinout-004.md) | 引脚映射 | esp32-cross | 以太网/LwIP：W5500 Socket 寄存器与中断 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：W5500 Socket 寄存器与中断（ESP32 classic ↔ ESP32-C6 · R05-004） |
| [r05-esp32-cross-pinout-005.md](./r05-esp32-cross-pinout-005.md) | 引脚映射 | esp32-cross | Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：802.15.4 帧格式与 ACK（ESP32-S2 ↔ ESP32-S3 · R05-005） |
| [r05-esp32-cross-pinout-006.md](./r05-esp32-cross-pinout-006.md) | 引脚映射 | esp32-cross | LoRaWAN/Sub-GHz：LoRaWAN Class A/B/C 选型 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 引脚映射速查表：LoRaWAN Class A/B/C 选型（ESP32-S2 ↔ ESP32-C3 · R05-006） |
| [r05-esp32-cross-periph-001.md](./r05-esp32-cross-periph-001.md) | 外设/寄存器 | esp32-cross | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：防火墙 nftables/iptables（ESP32 classic ↔ ESP32-C3 · R05-001） |
| [r05-esp32-cross-periph-002.md](./r05-esp32-cross-periph-002.md) | 外设/寄存器 | esp32-cross | Wi-Fi/802.11：Wi-Fi 断线重连与状态机 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：Wi-Fi 断线重连与状态机（ESP32 classic ↔ ESP32-C6 · R05-002） |
| [r05-esp32-cross-periph-003.md](./r05-esp32-cross-periph-003.md) | 外设/寄存器 | esp32-cross | BLE/蓝牙低功耗：BLE 多连接与连接调度 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：BLE 多连接与连接调度（ESP32-S2 ↔ ESP32-S3 · R05-003） |
| [r05-esp32-cross-periph-004.md](./r05-esp32-cross-periph-004.md) | 外设/寄存器 | esp32-cross | 以太网/LwIP：MAC 地址与协议栈配置 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：MAC 地址与协议栈配置（ESP32-S2 ↔ ESP32-C3 · R05-004） |
| [r05-esp32-cross-periph-005.md](./r05-esp32-cross-periph-005.md) | 外设/寄存器 | esp32-cross | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：Thread 边界路由器防火墙/前缀（ESP32-S2 ↔ ESP32-C6 · R05-005） |
| [r05-esp32-cross-periph-006.md](./r05-esp32-cross-periph-006.md) | 外设/寄存器 | esp32-cross | LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 外设/寄存器速查表：LoRaWAN 入网 OTAA/ABP（ESP32-S3 ↔ ESP32-C3 · R05-006） |
| [r05-esp32-cross-wiring-001.md](./r05-esp32-cross-wiring-001.md) | 模块接线 | esp32-cross | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：BLE 抓包（Sniffer/btmon）（ESP32-S2 ↔ ESP32-S3 · R05-001） |
| [r05-esp32-cross-wiring-002.md](./r05-esp32-cross-wiring-002.md) | 模块接线 | esp32-cross | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：以太网 RMII/MII 引脚与时钟（ESP32-S2 ↔ ESP32-C3 · R05-002） |
| [r05-esp32-cross-wiring-003.md](./r05-esp32-cross-wiring-003.md) | 模块接线 | esp32-cross | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：Thread 节点角色（Leader/Router/Child）（ESP32-S2 ↔ ESP32-C6 · R05-003） |
| [r05-esp32-cross-toolchain-001.md](./r05-esp32-cross-toolchain-001.md) | 工具链命令 | esp32-cross | Wi-Fi/802.11：Wi-Fi 共存（BLE/802.15.4） | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 工具链命令速查表：Wi-Fi 共存（BLE/802.15.4）（ESP32-S2 ↔ ESP32-C6 · R05-001） |
| [r05-esp32-cross-toolchain-002.md](./r05-esp32-cross-toolchain-002.md) | 工具链命令 | esp32-cross | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：BLE Mesh/Thread 共存（ESP32-S3 ↔ ESP32-C3 · R05-002） |
| [r05-esp32-cross-toolchain-003.md](./r05-esp32-cross-toolchain-003.md) | 工具链命令 | esp32-cross | 以太网/LwIP：以太网抓包与 ARP 排错 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 工具链命令速查表：以太网抓包与 ARP 排错（ESP32-S3 ↔ ESP32-C6 · R05-003） |
| [r05-esp32-cross-toolchain-004.md](./r05-esp32-cross-toolchain-004.md) | 工具链命令 | esp32-cross | Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR） | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：Thread 边界路由器（OTBR）（ESP32-C3 ↔ ESP32-C6 · R05-004） |
| [r05-esp32-cross-error-001.md](./r05-esp32-cross-error-001.md) | 错误码 | esp32-cross | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：Wi-Fi WPA2/WPA3 认证（ESP32-S3 ↔ ESP32-C6 · R05-001） |
| [r05-esp32-cross-error-002.md](./r05-esp32-cross-error-002.md) | 错误码 | esp32-cross | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 错误码速查表：BLE 低功耗连接间隔（ESP32-C3 ↔ ESP32-C6 · R05-002） |
| [r05-esp32-cross-error-003.md](./r05-esp32-cross-error-003.md) | 错误码 | esp32-cross | 以太网/LwIP：以太网吞吐与丢包测试 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 错误码速查表：以太网吞吐与丢包测试（ESP32 classic ↔ ESP32-S2 · R05-003） |
| [r05-esp32-cross-error-004.md](./r05-esp32-cross-error-004.md) | 错误码 | esp32-cross | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 错误码速查表：Thread 抓包（802.15.4 Sniffer）（ESP32 classic ↔ ESP32-S3 · R05-004） |
| [r05-esp32-cross-api-001.md](./r05-esp32-cross-api-001.md) | API 对照 | esp32-cross | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 API 对照速查表：Wi-Fi 吞吐测试与 iperf（ESP32 classic ↔ ESP32-S2 · R05-001） |
| [r05-esp32-cross-api-002.md](./r05-esp32-cross-api-002.md) | API 对照 | esp32-cross | BLE/蓝牙低功耗：BLE 天线匹配与净空 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 API 对照速查表：BLE 天线匹配与净空（ESP32 classic ↔ ESP32-S3 · R05-002） |
| [r05-esp32-cross-api-003.md](./r05-esp32-cross-api-003.md) | API 对照 | esp32-cross | 以太网/LwIP：以太网低功耗/唤醒（按型号） | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 API 对照速查表：以太网低功耗/唤醒（按型号）（ESP32 classic ↔ ESP32-C3 · R05-003） |
| [r05-esp32-cross-api-004.md](./r05-esp32-cross-api-004.md) | API 对照 | esp32-cross | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 API 对照速查表：Thread 安全与密钥轮换（ESP32 classic ↔ ESP32-C6 · R05-004） |
| [r05-esp32-cross-porting-001.md](./r05-esp32-cross-porting-001.md) | 移植/验证 | esp32-cross | TCP/UDP/IP/网络调试：NAT 与端口转发 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——NAT 与端口转发（R05-001） |
| [r05-esp32-cross-porting-002.md](./r05-esp32-cross-porting-002.md) | 移植/验证 | esp32-cross | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——Wi-Fi 吞吐测试与 iperf（R05-002） |
| [r05-esp32-cross-porting-003.md](./r05-esp32-cross-porting-003.md) | 移植/验证 | esp32-cross | BLE/蓝牙低功耗：BLE 天线匹配与净空 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——BLE 天线匹配与净空（R05-003） |
| [r05-esp32-others-pinout-001.md](./r05-esp32-others-pinout-001.md) | 引脚映射 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（ESP32-C2-DevKitM-1 · R05-001） |
| [r05-esp32-others-pinout-002.md](./r05-esp32-others-pinout-002.md) | 引脚映射 | esp32-others | Thread/Zigbee/802.15.4：Zigbee 应用层 ZCL 簇 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：Zigbee 应用层 ZCL 簇（ESP32-C5-DevKitC-1 · R05-002） |
| [r05-esp32-others-pinout-003.md](./r05-esp32-others-pinout-003.md) | 引脚映射 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（ESP32-C61-DevKitC-1 · R05-003） |
| [r05-esp32-others-pinout-004.md](./r05-esp32-others-pinout-004.md) | 引脚映射 | esp32-others | MQTT/HTTP/应用协议：WebSocket 与即时消息 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：WebSocket 与即时消息（ESP32-H2-DevKitM-1 · R05-004） |
| [r05-esp32-others-pinout-005.md](./r05-esp32-others-pinout-005.md) | 引脚映射 | esp32-others | TLS/DTLS/安全连接：外接 AT 网关：HTTPS OTA 签名与防回滚 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接 AT 网关：HTTPS OTA 签名与防回滚（ESP32-P4-Function-EV-Board · R05-005） |
| [r05-esp32-others-pinout-006.md](./r05-esp32-others-pinout-006.md) | 引脚映射 | esp32-others | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：iperf3 吞吐与丢包（ESP32-C2-DevKitM-1 · R05-006） |
| [r05-esp32-others-pinout-007.md](./r05-esp32-others-pinout-007.md) | 引脚映射 | esp32-others | Wi-Fi/802.11：Wi-Fi 与 BLE/802.15.4 共存 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：Wi-Fi 与 BLE/802.15.4 共存（ESP32-C5-DevKitC-1 · R05-007） |
| [r05-esp32-others-pinout-008.md](./r05-esp32-others-pinout-008.md) | 引脚映射 | esp32-others | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：BLE Mesh/Thread 共存（ESP32-C61-DevKitC-1 · R05-008） |
| [r05-esp32-others-pinout-009.md](./r05-esp32-others-pinout-009.md) | 引脚映射 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（ESP32-H2-DevKitM-1 · R05-009） |
| [r05-esp32-others-pinout-010.md](./r05-esp32-others-pinout-010.md) | 引脚映射 | esp32-others | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（ESP32-P4-Function-EV-Board · R05-010） |
| [r05-esp32-others-pinout-011.md](./r05-esp32-others-pinout-011.md) | 引脚映射 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（ESP32-C2-DevKitM-1 · R05-011） |
| [r05-esp32-others-pinout-012.md](./r05-esp32-others-pinout-012.md) | 引脚映射 | esp32-others | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：MQTT SUBSCRIBE 与主题通配符（ESP32-C5-DevKitC-1 · R05-012） |
| [r05-esp32-others-pinout-013.md](./r05-esp32-others-pinout-013.md) | 引脚映射 | esp32-others | TLS/DTLS/安全连接：SNI 与主机名校验 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SNI 与主机名校验（ESP32-C61-DevKitC-1 · R05-013） |
| [r05-esp32-others-pinout-014.md](./r05-esp32-others-pinout-014.md) | 引脚映射 | esp32-others | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ICMP ping 与连通性（ESP32-H2-DevKitM-1 · R05-014） |
| [r05-esp32-others-pinout-015.md](./r05-esp32-others-pinout-015.md) | 引脚映射 | esp32-others | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：AT 透传/模组点对点（ESP32-P4-Function-EV-Board · R05-015） |
| [r05-esp32-others-pinout-016.md](./r05-esp32-others-pinout-016.md) | 引脚映射 | esp32-others | BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：BLE 2M PHY 与 Coded PHY（ESP32-C2-DevKitM-1 · R05-016） |
| [r05-esp32-others-pinout-017.md](./r05-esp32-others-pinout-017.md) | 引脚映射 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（ESP32-C5-DevKitC-1 · R05-017） |
| [r05-esp32-others-pinout-018.md](./r05-esp32-others-pinout-018.md) | 引脚映射 | esp32-others | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（ESP32-C61-DevKitC-1 · R05-018） |
| [r05-esp32-others-periph-001.md](./r05-esp32-others-periph-001.md) | 外设/寄存器 | esp32-others | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：BLE 抓包（Sniffer/btmon）（ESP32-C5-DevKitC-1 · R05-001） |
| [r05-esp32-others-periph-002.md](./r05-esp32-others-periph-002.md) | 外设/寄存器 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（ESP32-C61-DevKitC-1 · R05-002） |
| [r05-esp32-others-periph-003.md](./r05-esp32-others-periph-003.md) | 外设/寄存器 | esp32-others | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Thread 节点角色（Leader/Router/Child）（ESP32-H2-DevKitM-1 · R05-003） |
| [r05-esp32-others-periph-004.md](./r05-esp32-others-periph-004.md) | 外设/寄存器 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（ESP32-P4-Function-EV-Board · R05-004） |
| [r05-esp32-others-periph-005.md](./r05-esp32-others-periph-005.md) | 外设/寄存器 | esp32-others | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：MQTT 遗嘱消息与 Retain（ESP32-C2-DevKitM-1 · R05-005） |
| [r05-esp32-others-periph-006.md](./r05-esp32-others-periph-006.md) | 外设/寄存器 | esp32-others | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：双向认证 mTLS 客户端证书（ESP32-C5-DevKitC-1 · R05-006） |
| [r05-esp32-others-periph-007.md](./r05-esp32-others-periph-007.md) | 外设/寄存器 | esp32-others | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Socket 非阻塞与超时（ESP32-C61-DevKitC-1 · R05-007） |
| [r05-esp32-others-periph-008.md](./r05-esp32-others-periph-008.md) | 外设/寄存器 | esp32-others | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（ESP32-H2-DevKitM-1 · R05-008） |
| [r05-esp32-others-periph-009.md](./r05-esp32-others-periph-009.md) | 外设/寄存器 | esp32-others | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ESP32-P4-Function-EV-Board · R05-009） |
| [r05-esp32-others-periph-010.md](./r05-esp32-others-periph-010.md) | 外设/寄存器 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ESP32-C2-DevKitM-1 · R05-010） |
| [r05-esp32-others-periph-011.md](./r05-esp32-others-periph-011.md) | 外设/寄存器 | esp32-others | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：802.15.4 信道与发射功率（ESP32-C5-DevKitC-1 · R05-011） |
| [r05-esp32-others-periph-012.md](./r05-esp32-others-periph-012.md) | 外设/寄存器 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ESP32-C61-DevKitC-1 · R05-012） |
| [r05-esp32-others-periph-013.md](./r05-esp32-others-periph-013.md) | 外设/寄存器 | esp32-others | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：AT 模组 MQTT 指令（ESP32-H2-DevKitM-1 · R05-013） |
| [r05-esp32-others-periph-014.md](./r05-esp32-others-periph-014.md) | 外设/寄存器 | esp32-others | TLS/DTLS/安全连接：外接 AT 网关 TLS 抓包与日志 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接 AT 网关 TLS 抓包与日志（ESP32-P4-Function-EV-Board · R05-014） |
| [r05-esp32-others-periph-015.md](./r05-esp32-others-periph-015.md) | 外设/寄存器 | esp32-others | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：网络命名空间/容器网络（ESP32-C2-DevKitM-1 · R05-015） |
| [r05-esp32-others-periph-016.md](./r05-esp32-others-periph-016.md) | 外设/寄存器 | esp32-others | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Wi-Fi OTA 下载与校验（ESP32-C5-DevKitC-1 · R05-016） |
| [r05-esp32-others-periph-017.md](./r05-esp32-others-periph-017.md) | 外设/寄存器 | esp32-others | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：BLE 抓包（Sniffer/btmon）（ESP32-C61-DevKitC-1 · R05-017） |
| [r05-esp32-others-periph-018.md](./r05-esp32-others-periph-018.md) | 外设/寄存器 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（ESP32-H2-DevKitM-1 · R05-018） |
| [r05-esp32-others-wiring-001.md](./r05-esp32-others-wiring-001.md) | 模块接线 | esp32-others | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：TCP Keepalive 与重连（ESP32-C61-DevKitC-1 · R05-001） |
| [r05-esp32-others-wiring-002.md](./r05-esp32-others-wiring-002.md) | 模块接线 | esp32-others | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（ESP32-H2-DevKitM-1 · R05-002） |
| [r05-esp32-others-wiring-003.md](./r05-esp32-others-wiring-003.md) | 模块接线 | esp32-others | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | ESP32-C2/C5/C61/H2/P4 模块接线速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（ESP32-P4-Function-EV-Board · R05-003） |
| [r05-esp32-others-wiring-004.md](./r05-esp32-others-wiring-004.md) | 模块接线 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（ESP32-C2-DevKitM-1 · R05-004） |
| [r05-esp32-others-wiring-005.md](./r05-esp32-others-wiring-005.md) | 模块接线 | esp32-others | Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK | ESP32-C2/C5/C61/H2/P4 模块接线速查表：802.15.4 帧格式与 ACK（ESP32-C5-DevKitC-1 · R05-005） |
| [r05-esp32-others-wiring-006.md](./r05-esp32-others-wiring-006.md) | 模块接线 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（ESP32-C61-DevKitC-1 · R05-006） |
| [r05-esp32-others-wiring-007.md](./r05-esp32-others-wiring-007.md) | 模块接线 | esp32-others | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | ESP32-C2/C5/C61/H2/P4 模块接线速查表：MQTT 网关桥接 BLE/Modbus（ESP32-H2-DevKitM-1 · R05-007） |
| [r05-esp32-others-wiring-008.md](./r05-esp32-others-wiring-008.md) | 模块接线 | esp32-others | TLS/DTLS/安全连接：外接模组 TLS 内存与证书槽位优化 | ESP32-C2/C5/C61/H2/P4 模块接线速查表：外接模组 TLS 内存与证书槽位优化（ESP32-P4-Function-EV-Board · R05-008） |
| [r05-esp32-others-wiring-009.md](./r05-esp32-others-wiring-009.md) | 模块接线 | esp32-others | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | ESP32-C2/C5/C61/H2/P4 模块接线速查表：代理 HTTP_PROXY 与 TLS（ESP32-C2-DevKitM-1 · R05-009） |
| [r05-esp32-others-wiring-010.md](./r05-esp32-others-wiring-010.md) | 模块接线 | esp32-others | Wi-Fi/802.11：Wi-Fi 企业级 802.1X（按支持） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：Wi-Fi 企业级 802.1X（按支持）（ESP32-C5-DevKitC-1 · R05-010） |
| [r05-esp32-others-wiring-011.md](./r05-esp32-others-wiring-011.md) | 模块接线 | esp32-others | BLE/蓝牙低功耗：BLE 广播与扫描（GAP） | ESP32-C2/C5/C61/H2/P4 模块接线速查表：BLE 广播与扫描（GAP）（ESP32-C61-DevKitC-1 · R05-011） |
| [r05-esp32-others-toolchain-001.md](./r05-esp32-others-toolchain-001.md) | 工具链命令 | esp32-others | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：BLE 广播数据格式（AD Structure）（ESP32-H2-DevKitM-1 · R05-001） |
| [r05-esp32-others-toolchain-002.md](./r05-esp32-others-toolchain-002.md) | 工具链命令 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ESP32-P4-Function-EV-Board · R05-002） |
| [r05-esp32-others-toolchain-003.md](./r05-esp32-others-toolchain-003.md) | 工具链命令 | esp32-others | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（ESP32-C2-DevKitM-1 · R05-003） |
| [r05-esp32-others-toolchain-004.md](./r05-esp32-others-toolchain-004.md) | 工具链命令 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ESP32-C5-DevKitC-1 · R05-004） |
| [r05-esp32-others-toolchain-005.md](./r05-esp32-others-toolchain-005.md) | 工具链命令 | esp32-others | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：AT 模组 MQTT 指令（ESP32-C61-DevKitC-1 · R05-005） |
| [r05-esp32-others-toolchain-006.md](./r05-esp32-others-toolchain-006.md) | 工具链命令 | esp32-others | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：TLS 抓包与密钥日志（ESP32-H2-DevKitM-1 · R05-006） |
| [r05-esp32-others-toolchain-007.md](./r05-esp32-others-toolchain-007.md) | 工具链命令 | esp32-others | TCP/UDP/IP/网络调试：外接 AT 网关：网络命名空间/容器网络 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接 AT 网关：网络命名空间/容器网络（ESP32-P4-Function-EV-Board · R05-007） |
| [r05-esp32-others-toolchain-008.md](./r05-esp32-others-toolchain-008.md) | 工具链命令 | esp32-others | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：Wi-Fi OTA 下载与校验（ESP32-C2-DevKitM-1 · R05-008） |
| [r05-esp32-others-toolchain-009.md](./r05-esp32-others-toolchain-009.md) | 工具链命令 | esp32-others | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：BLE 抓包（Sniffer/btmon）（ESP32-C5-DevKitC-1 · R05-009） |
| [r05-esp32-others-toolchain-010.md](./r05-esp32-others-toolchain-010.md) | 工具链命令 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（ESP32-C61-DevKitC-1 · R05-010） |
| [r05-esp32-others-toolchain-011.md](./r05-esp32-others-toolchain-011.md) | 工具链命令 | esp32-others | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：Thread 节点角色（Leader/Router/Child）（ESP32-H2-DevKitM-1 · R05-011） |
| [r05-esp32-others-toolchain-012.md](./r05-esp32-others-toolchain-012.md) | 工具链命令 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（ESP32-P4-Function-EV-Board · R05-012） |
| [r05-esp32-others-toolchain-013.md](./r05-esp32-others-toolchain-013.md) | 工具链命令 | esp32-others | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：MQTT 遗嘱消息与 Retain（ESP32-C2-DevKitM-1 · R05-013） |
| [r05-esp32-others-toolchain-014.md](./r05-esp32-others-toolchain-014.md) | 工具链命令 | esp32-others | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | ESP32-C2/C5/C61/H2/P4 工具链命令速查表：双向认证 mTLS 客户端证书（ESP32-C5-DevKitC-1 · R05-014） |
| [r05-esp32-others-error-001.md](./r05-esp32-others-error-001.md) | 错误码 | esp32-others | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（ESP32-P4-Function-EV-Board · R05-001） |
| [r05-esp32-others-error-002.md](./r05-esp32-others-error-002.md) | 错误码 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（ESP32-C2-DevKitM-1 · R05-002） |
| [r05-esp32-others-error-003.md](./r05-esp32-others-error-003.md) | 错误码 | esp32-others | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | ESP32-C2/C5/C61/H2/P4 错误码速查表：MQTT 客户端 ID 冲突（ESP32-C5-DevKitC-1 · R05-003） |
| [r05-esp32-others-error-004.md](./r05-esp32-others-error-004.md) | 错误码 | esp32-others | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | ESP32-C2/C5/C61/H2/P4 错误码速查表：AT 模组 SSL 配置（AT+CIPSSL）（ESP32-C61-DevKitC-1 · R05-004） |
| [r05-esp32-others-error-005.md](./r05-esp32-others-error-005.md) | 错误码 | esp32-others | TCP/UDP/IP/网络调试：路由与默认网关 | ESP32-C2/C5/C61/H2/P4 错误码速查表：路由与默认网关（ESP32-H2-DevKitM-1 · R05-005） |
| [r05-esp32-others-error-006.md](./r05-esp32-others-error-006.md) | 错误码 | esp32-others | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（ESP32-P4-Function-EV-Board · R05-006） |
| [r05-esp32-others-error-007.md](./r05-esp32-others-error-007.md) | 错误码 | esp32-others | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | ESP32-C2/C5/C61/H2/P4 错误码速查表：BLE 低功耗连接间隔（ESP32-C2-DevKitM-1 · R05-007） |
| [r05-esp32-others-error-008.md](./r05-esp32-others-error-008.md) | 错误码 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | ESP32-C2/C5/C61/H2/P4 错误码速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（ESP32-C5-DevKitC-1 · R05-008） |
| [r05-esp32-others-error-009.md](./r05-esp32-others-error-009.md) | 错误码 | esp32-others | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（ESP32-C61-DevKitC-1 · R05-009） |
| [r05-esp32-others-error-010.md](./r05-esp32-others-error-010.md) | 错误码 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（ESP32-H2-DevKitM-1 · R05-010） |
| [r05-esp32-others-error-011.md](./r05-esp32-others-error-011.md) | 错误码 | esp32-others | MQTT/HTTP/应用协议：外接 AT 网关：MQTT 吞吐与内存预算 | ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 AT 网关：MQTT 吞吐与内存预算（ESP32-P4-Function-EV-Board · R05-011） |
| [r05-esp32-others-api-001.md](./r05-esp32-others-api-001.md) | API 对照 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：外接以太网控制器（SPI W5500）：LwIP DHCP 客户端（ESP32-C2-DevKitM-1 · R05-001） |
| [r05-esp32-others-api-002.md](./r05-esp32-others-api-002.md) | API 对照 | esp32-others | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | ESP32-C2/C5/C61/H2/P4 API 对照速查表：Thread IPv6 地址与 SRP（ESP32-C5-DevKitC-1 · R05-002） |
| [r05-esp32-others-api-003.md](./r05-esp32-others-api-003.md) | API 对照 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（ESP32-C61-DevKitC-1 · R05-003） |
| [r05-esp32-others-api-004.md](./r05-esp32-others-api-004.md) | API 对照 | esp32-others | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：MQTT 客户端 ID 冲突（ESP32-H2-DevKitM-1 · R05-004） |
| [r05-esp32-others-api-005.md](./r05-esp32-others-api-005.md) | API 对照 | esp32-others | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | ESP32-C2/C5/C61/H2/P4 API 对照速查表：AT 模组 SSL 配置（AT+CIPSSL）（ESP32-P4-Function-EV-Board · R05-005） |
| [r05-esp32-others-api-006.md](./r05-esp32-others-api-006.md) | API 对照 | esp32-others | TCP/UDP/IP/网络调试：路由与默认网关 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：路由与默认网关（ESP32-C2-DevKitM-1 · R05-006） |
| [r05-esp32-others-api-007.md](./r05-esp32-others-api-007.md) | API 对照 | esp32-others | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：Wi-Fi WPA2/WPA3 认证（ESP32-C5-DevKitC-1 · R05-007） |
| [r05-esp32-others-api-008.md](./r05-esp32-others-api-008.md) | API 对照 | esp32-others | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：BLE 低功耗连接间隔（ESP32-C61-DevKitC-1 · R05-008） |
| [r05-esp32-others-api-009.md](./r05-esp32-others-api-009.md) | API 对照 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（ESP32-H2-DevKitM-1 · R05-009） |
| [r05-esp32-others-api-010.md](./r05-esp32-others-api-010.md) | API 对照 | esp32-others | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（ESP32-P4-Function-EV-Board · R05-010） |
| [r05-esp32-others-api-011.md](./r05-esp32-others-api-011.md) | API 对照 | esp32-others | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | ESP32-C2/C5/C61/H2/P4 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（ESP32-C2-DevKitM-1 · R05-011） |
| [r05-esp32-others-porting-001.md](./r05-esp32-others-porting-001.md) | 移植/验证 | esp32-others | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C2/C5/C61/H2/P4——CoAP 请求/响应与 Observe（ESP32-S3 → ESP32-C2/C5/C61/H2/P4 · R05-001） |
| [r05-esp32-others-porting-002.md](./r05-esp32-others-porting-002.md) | 移植/验证 | esp32-others | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C2/C5/C61/H2/P4——MQTT over TLS 端口 8883（ESP32-S3 → ESP32-C2/C5/C61/H2/P4 · R05-002） |
| [r05-esp32-others-porting-003.md](./r05-esp32-others-porting-003.md) | 移植/验证 | esp32-others | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——防火墙 nftables/iptables（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R05-003） |
| [r05-esp32-others-porting-004.md](./r05-esp32-others-porting-004.md) | 移植/验证 | esp32-others | Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（RP2040 → ESP32-C2/C5/C61/H2/P4 · R05-004） |
| [r05-esp32-others-porting-005.md](./r05-esp32-others-porting-005.md) | 移植/验证 | esp32-others | BLE/蓝牙低功耗：BLE 多连接与连接调度 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——BLE 多连接与连接调度（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R05-005） |
| [r05-esp32-others-porting-006.md](./r05-esp32-others-porting-006.md) | 移植/验证 | esp32-others | 以太网/LwIP：外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C2/C5/C61/H2/P4——外接以太网控制器（SPI W5500）：MAC 地址与 W5500 配置（ESP32-C6 → ESP32-C2/C5/C61/H2/P4 · R05-006） |
| [r05-esp32-others-porting-007.md](./r05-esp32-others-porting-007.md) | 移植/验证 | esp32-others | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（RP2040 → ESP32-C2/C5/C61/H2/P4 · R05-007） |
| [r05-esp32-s2-pinout-001.md](./r05-esp32-s2-pinout-001.md) | 引脚映射 | esp32-s2 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | ESP32-S2 引脚映射速查表：AT 模组 SSL 配置（AT+CIPSSL）（ESP32-S2-WROVER · R05-001） |
| [r05-esp32-s2-pinout-002.md](./r05-esp32-s2-pinout-002.md) | 引脚映射 | esp32-s2 | TCP/UDP/IP/网络调试：路由与默认网关 | ESP32-S2 引脚映射速查表：路由与默认网关（ESP32-S2-Saola-1 · R05-002） |
| [r05-esp32-s2-pinout-003.md](./r05-esp32-s2-pinout-003.md) | 引脚映射 | esp32-s2 | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | ESP32-S2 引脚映射速查表：Wi-Fi WPA2/WPA3 认证（ESP32-S2-DevKitM-1 · R05-003） |
| [r05-esp32-s2-pinout-004.md](./r05-esp32-s2-pinout-004.md) | 引脚映射 | esp32-s2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | ESP32-S2 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（ESP32-S2-MINI-1 · R05-004） |
| [r05-esp32-s2-pinout-005.md](./r05-esp32-s2-pinout-005.md) | 引脚映射 | esp32-s2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | ESP32-S2 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（ESP32-S2-Kaluga-1 · R05-005） |
| [r05-esp32-s2-pinout-006.md](./r05-esp32-s2-pinout-006.md) | 引脚映射 | esp32-s2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | ESP32-S2 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（ESP32-S2-WROVER · R05-006） |
| [r05-esp32-s2-pinout-007.md](./r05-esp32-s2-pinout-007.md) | 引脚映射 | esp32-s2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | ESP32-S2 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（ESP32-S2-Saola-1 · R05-007） |
| [r05-esp32-s2-pinout-008.md](./r05-esp32-s2-pinout-008.md) | 引脚映射 | esp32-s2 | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | ESP32-S2 引脚映射速查表：MQTT 吞吐与内存预算（ESP32-S2-DevKitM-1 · R05-008） |
| [r05-esp32-s2-pinout-009.md](./r05-esp32-s2-pinout-009.md) | 引脚映射 | esp32-s2 | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | ESP32-S2 引脚映射速查表：TLS 1.2/1.3 握手与证书链（ESP32-S2-MINI-1 · R05-009） |
| [r05-esp32-s2-periph-001.md](./r05-esp32-s2-periph-001.md) | 外设/寄存器 | esp32-s2 | Wi-Fi/802.11：Wi-Fi 射频共存与 2.4 GHz 干扰 | ESP32-S2 外设/寄存器速查表：Wi-Fi 射频共存与 2.4 GHz 干扰（ESP32-S2-Saola-1 · R05-001） |
| [r05-esp32-s2-periph-002.md](./r05-esp32-s2-periph-002.md) | 外设/寄存器 | esp32-s2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | ESP32-S2 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（ESP32-S2-DevKitM-1 · R05-002） |
| [r05-esp32-s2-periph-003.md](./r05-esp32-s2-periph-003.md) | 外设/寄存器 | esp32-s2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | ESP32-S2 外设/寄存器速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（ESP32-S2-MINI-1 · R05-003） |
| [r05-esp32-s2-periph-004.md](./r05-esp32-s2-periph-004.md) | 外设/寄存器 | esp32-s2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | ESP32-S2 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（ESP32-S2-Kaluga-1 · R05-004） |
| [r05-esp32-s2-periph-005.md](./r05-esp32-s2-periph-005.md) | 外设/寄存器 | esp32-s2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | ESP32-S2 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（ESP32-S2-WROVER · R05-005） |
| [r05-esp32-s2-periph-006.md](./r05-esp32-s2-periph-006.md) | 外设/寄存器 | esp32-s2 | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | ESP32-S2 外设/寄存器速查表：MQTT SUBSCRIBE 与主题通配符（ESP32-S2-Saola-1 · R05-006） |
| [r05-esp32-s2-periph-007.md](./r05-esp32-s2-periph-007.md) | 外设/寄存器 | esp32-s2 | TLS/DTLS/安全连接：SNI 与主机名校验 | ESP32-S2 外设/寄存器速查表：SNI 与主机名校验（ESP32-S2-DevKitM-1 · R05-007） |
| [r05-esp32-s2-periph-008.md](./r05-esp32-s2-periph-008.md) | 外设/寄存器 | esp32-s2 | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | ESP32-S2 外设/寄存器速查表：ICMP ping 与连通性（ESP32-S2-MINI-1 · R05-008） |
| [r05-esp32-s2-periph-009.md](./r05-esp32-s2-periph-009.md) | 外设/寄存器 | esp32-s2 | Wi-Fi/802.11：ESP-NOW 点对点 | ESP32-S2 外设/寄存器速查表：ESP-NOW 点对点（ESP32-S2-Kaluga-1 · R05-009） |
| [r05-esp32-s2-wiring-001.md](./r05-esp32-s2-wiring-001.md) | 模块接线 | esp32-s2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | ESP32-S2 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（ESP32-S2-DevKitM-1 · R05-001） |
| [r05-esp32-s2-wiring-002.md](./r05-esp32-s2-wiring-002.md) | 模块接线 | esp32-s2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | ESP32-S2 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（ESP32-S2-MINI-1 · R05-002） |
| [r05-esp32-s2-wiring-003.md](./r05-esp32-s2-wiring-003.md) | 模块接线 | esp32-s2 | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | ESP32-S2 模块接线速查表：MQTT 主题设计与 QoS 选择（ESP32-S2-Kaluga-1 · R05-003） |
| [r05-esp32-s2-wiring-004.md](./r05-esp32-s2-wiring-004.md) | 模块接线 | esp32-s2 | TLS/DTLS/安全连接：随机数熵源与 RNG | ESP32-S2 模块接线速查表：随机数熵源与 RNG（ESP32-S2-WROVER · R05-004） |
| [r05-esp32-s2-wiring-005.md](./r05-esp32-s2-wiring-005.md) | 模块接线 | esp32-s2 | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | ESP32-S2 模块接线速查表：弱网/丢包/延迟模拟 tc netem（ESP32-S2-Saola-1 · R05-005） |
| [r05-esp32-s2-wiring-006.md](./r05-esp32-s2-wiring-006.md) | 模块接线 | esp32-s2 | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | ESP32-S2 模块接线速查表：Wi-Fi STA 关联与 DHCP（ESP32-S2-DevKitM-1 · R05-006） |
| [r05-esp32-s2-toolchain-001.md](./r05-esp32-s2-toolchain-001.md) | 工具链命令 | esp32-s2 | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | ESP32-S2 工具链命令速查表：Wi-Fi 漫游与 RSSI 门限（ESP32-S2-MINI-1 · R05-001） |
| [r05-esp32-s2-toolchain-002.md](./r05-esp32-s2-toolchain-002.md) | 工具链命令 | esp32-s2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | ESP32-S2 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ESP32-S2-Kaluga-1 · R05-002） |
| [r05-esp32-s2-toolchain-003.md](./r05-esp32-s2-toolchain-003.md) | 工具链命令 | esp32-s2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | ESP32-S2 工具链命令速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ESP32-S2-WROVER · R05-003） |
| [r05-esp32-s2-toolchain-004.md](./r05-esp32-s2-toolchain-004.md) | 工具链命令 | esp32-s2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | ESP32-S2 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（ESP32-S2-Saola-1 · R05-004） |
| [r05-esp32-s2-toolchain-005.md](./r05-esp32-s2-toolchain-005.md) | 工具链命令 | esp32-s2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | ESP32-S2 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ESP32-S2-DevKitM-1 · R05-005） |
| [r05-esp32-s2-toolchain-006.md](./r05-esp32-s2-toolchain-006.md) | 工具链命令 | esp32-s2 | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | ESP32-S2 工具链命令速查表：AT 模组 MQTT 指令（ESP32-S2-MINI-1 · R05-006） |
| [r05-esp32-s2-error-001.md](./r05-esp32-s2-error-001.md) | 错误码 | esp32-s2 | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | ESP32-S2 错误码速查表：MQTT Keep Alive 与 PINGREQ（ESP32-S2-Kaluga-1 · R05-001） |
| [r05-esp32-s2-error-002.md](./r05-esp32-s2-error-002.md) | 错误码 | esp32-s2 | TLS/DTLS/安全连接：TLS 会话恢复与内存 | ESP32-S2 错误码速查表：TLS 会话恢复与内存（ESP32-S2-WROVER · R05-002） |
| [r05-esp32-s2-error-003.md](./r05-esp32-s2-error-003.md) | 错误码 | esp32-s2 | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | ESP32-S2 错误码速查表：TCP Keepalive 与重连（ESP32-S2-Saola-1 · R05-003） |
| [r05-esp32-s2-error-004.md](./r05-esp32-s2-error-004.md) | 错误码 | esp32-s2 | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | ESP32-S2 错误码速查表：Wi-Fi 低功耗 Modem-sleep/TWT（ESP32-S2-DevKitM-1 · R05-004） |
| [r05-esp32-s2-error-005.md](./r05-esp32-s2-error-005.md) | 错误码 | esp32-s2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | ESP32-S2 错误码速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（ESP32-S2-MINI-1 · R05-005） |
| [r05-esp32-s2-error-006.md](./r05-esp32-s2-error-006.md) | 错误码 | esp32-s2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | ESP32-S2 错误码速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（ESP32-S2-Kaluga-1 · R05-006） |
| [r05-esp32-s2-api-001.md](./r05-esp32-s2-api-001.md) | API 对照 | esp32-s2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | ESP32-S2 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（ESP32-S2-WROVER · R05-001） |
| [r05-esp32-s2-api-002.md](./r05-esp32-s2-api-002.md) | API 对照 | esp32-s2 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | ESP32-S2 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（ESP32-S2-Saola-1 · R05-002） |
| [r05-esp32-s2-api-003.md](./r05-esp32-s2-api-003.md) | API 对照 | esp32-s2 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | ESP32-S2 API 对照速查表：WebSocket 与即时消息（ESP32-S2-DevKitM-1 · R05-003） |
| [r05-esp32-s2-api-004.md](./r05-esp32-s2-api-004.md) | API 对照 | esp32-s2 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | ESP32-S2 API 对照速查表：HTTPS OTA 签名与防回滚（ESP32-S2-MINI-1 · R05-004） |
| [r05-esp32-s2-api-005.md](./r05-esp32-s2-api-005.md) | API 对照 | esp32-s2 | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | ESP32-S2 API 对照速查表：iperf3 吞吐与丢包（ESP32-S2-Kaluga-1 · R05-005） |
| [r05-esp32-s2-porting-001.md](./r05-esp32-s2-porting-001.md) | 移植/验证 | esp32-s2 | Wi-Fi/802.11：Wi-Fi 射频共存与 2.4 GHz 干扰 | ESP32-S2 移植/验证速查表：从 RP2040 迁到 ESP32-S2——Wi-Fi 射频共存与 2.4 GHz 干扰（RP2040 → ESP32-S2 · R05-001） |
| [r05-esp32-s2-porting-002.md](./r05-esp32-s2-porting-002.md) | 移植/验证 | esp32-s2 | BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——外接 BLE 模组（UART AT）：BLE 模组与主控协议栈分工（ESP32-S3 → ESP32-S2 · R05-002） |
| [r05-esp32-s2-porting-003.md](./r05-esp32-s2-porting-003.md) | 移植/验证 | esp32-s2 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（ESP32-S3 → ESP32-S2 · R05-003） |
| [r05-esp32-s2-porting-004.md](./r05-esp32-s2-porting-004.md) | 移植/验证 | esp32-s2 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（ESP32 classic → ESP32-S2 · R05-004） |
| [r05-esp32-s3-pinout-001.md](./r05-esp32-s3-pinout-001.md) | 引脚映射 | esp32-s3 | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | ESP32-S3 引脚映射速查表：Wi-Fi 2.4 GHz 频段选择（ESP32-S3-WROOM-1 N16R8 · R05-001） |
| [r05-esp32-s3-pinout-002.md](./r05-esp32-s3-pinout-002.md) | 引脚映射 | esp32-s3 | BLE/蓝牙低功耗：BLE OTA/DFU | ESP32-S3 引脚映射速查表：BLE OTA/DFU（ESP32-S3-DevKitC-1 · R05-002） |
| [r05-esp32-s3-pinout-003.md](./r05-esp32-s3-pinout-003.md) | 引脚映射 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | ESP32-S3 引脚映射速查表：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（ESP32-S3-DevKitM-1 · R05-003） |
| [r05-esp32-s3-pinout-004.md](./r05-esp32-s3-pinout-004.md) | 引脚映射 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | ESP32-S3 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（ESP32-S3-Zero · R05-004） |
| [r05-esp32-s3-pinout-005.md](./r05-esp32-s3-pinout-005.md) | 引脚映射 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | ESP32-S3 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（ESP32-S3-WROOM-1U · R05-005） |
| [r05-esp32-s3-pinout-006.md](./r05-esp32-s3-pinout-006.md) | 引脚映射 | esp32-s3 | MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark） | ESP32-S3 引脚映射速查表：MQTT 抓包（Wireshark/tshark）（ESP32-S3-WROOM-1 N16R8 · R05-006） |
| [r05-esp32-s3-pinout-007.md](./r05-esp32-s3-pinout-007.md) | 引脚映射 | esp32-s3 | TLS/DTLS/安全连接：安全启动与密钥存储 | ESP32-S3 引脚映射速查表：安全启动与密钥存储（ESP32-S3-DevKitC-1 · R05-007） |
| [r05-esp32-s3-pinout-008.md](./r05-esp32-s3-pinout-008.md) | 引脚映射 | esp32-s3 | TCP/UDP/IP/网络调试：TCP 服务器与客户端 | ESP32-S3 引脚映射速查表：TCP 服务器与客户端（ESP32-S3-DevKitM-1 · R05-008） |
| [r05-esp32-s3-pinout-009.md](./r05-esp32-s3-pinout-009.md) | 引脚映射 | esp32-s3 | Wi-Fi/802.11：Wi-Fi AP 热点与 NAT | ESP32-S3 引脚映射速查表：Wi-Fi AP 热点与 NAT（ESP32-S3-Zero · R05-009） |
| [r05-esp32-s3-pinout-010.md](./r05-esp32-s3-pinout-010.md) | 引脚映射 | esp32-s3 | BLE/蓝牙低功耗：BLE GATT 服务与特征值 | ESP32-S3 引脚映射速查表：BLE GATT 服务与特征值（ESP32-S3-WROOM-1U · R05-010） |
| [r05-esp32-s3-pinout-011.md](./r05-esp32-s3-pinout-011.md) | 引脚映射 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | ESP32-S3 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（ESP32-S3-WROOM-1 N16R8 · R05-011） |
| [r05-esp32-s3-pinout-012.md](./r05-esp32-s3-pinout-012.md) | 引脚映射 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | ESP32-S3 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（ESP32-S3-DevKitC-1 · R05-012） |
| [r05-esp32-s3-pinout-013.md](./r05-esp32-s3-pinout-013.md) | 引脚映射 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | ESP32-S3 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（ESP32-S3-DevKitM-1 · R05-013） |
| [r05-esp32-s3-pinout-014.md](./r05-esp32-s3-pinout-014.md) | 引脚映射 | esp32-s3 | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | ESP32-S3 引脚映射速查表：MQTT over TLS 与 8883（ESP32-S3-Zero · R05-014） |
| [r05-esp32-s3-pinout-015.md](./r05-esp32-s3-pinout-015.md) | 引脚映射 | esp32-s3 | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | ESP32-S3 引脚映射速查表：PSA Crypto/硬件加密加速（按型号）（ESP32-S3-WROOM-1U · R05-015） |
| [r05-esp32-s3-pinout-016.md](./r05-esp32-s3-pinout-016.md) | 引脚映射 | esp32-s3 | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | ESP32-S3 引脚映射速查表：网络抓包 tcpdump/Wireshark（ESP32-S3-WROOM-1 N16R8 · R05-016） |
| [r05-esp32-s3-pinout-017.md](./r05-esp32-s3-pinout-017.md) | 引脚映射 | esp32-s3 | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | ESP32-S3 引脚映射速查表：Wi-Fi 2.4 GHz 频段选择（ESP32-S3-DevKitC-1 · R05-017） |
| [r05-esp32-s3-pinout-018.md](./r05-esp32-s3-pinout-018.md) | 引脚映射 | esp32-s3 | BLE/蓝牙低功耗：BLE OTA/DFU | ESP32-S3 引脚映射速查表：BLE OTA/DFU（ESP32-S3-DevKitM-1 · R05-018） |
| [r05-esp32-s3-periph-001.md](./r05-esp32-s3-periph-001.md) | 外设/寄存器 | esp32-s3 | TLS/DTLS/安全连接：TLS 会话恢复与内存 | ESP32-S3 外设/寄存器速查表：TLS 会话恢复与内存（ESP32-S3-DevKitC-1 · R05-001） |
| [r05-esp32-s3-periph-002.md](./r05-esp32-s3-periph-002.md) | 外设/寄存器 | esp32-s3 | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | ESP32-S3 外设/寄存器速查表：TCP Keepalive 与重连（ESP32-S3-DevKitM-1 · R05-002） |
| [r05-esp32-s3-periph-003.md](./r05-esp32-s3-periph-003.md) | 外设/寄存器 | esp32-s3 | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | ESP32-S3 外设/寄存器速查表：Wi-Fi 低功耗 Modem-sleep/TWT（ESP32-S3-Zero · R05-003） |
| [r05-esp32-s3-periph-004.md](./r05-esp32-s3-periph-004.md) | 外设/寄存器 | esp32-s3 | BLE/蓝牙低功耗：BLE Beacon/iBeacon | ESP32-S3 外设/寄存器速查表：BLE Beacon/iBeacon（ESP32-S3-WROOM-1U · R05-004） |
| [r05-esp32-s3-periph-005.md](./r05-esp32-s3-periph-005.md) | 外设/寄存器 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断 | ESP32-S3 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 Socket 寄存器与中断（ESP32-S3-WROOM-1 N16R8 · R05-005） |
| [r05-esp32-s3-periph-006.md](./r05-esp32-s3-periph-006.md) | 外设/寄存器 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | ESP32-S3 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（ESP32-S3-DevKitC-1 · R05-006） |
| [r05-esp32-s3-periph-007.md](./r05-esp32-s3-periph-007.md) | 外设/寄存器 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | ESP32-S3 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（ESP32-S3-DevKitM-1 · R05-007） |
| [r05-esp32-s3-periph-008.md](./r05-esp32-s3-periph-008.md) | 外设/寄存器 | esp32-s3 | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | ESP32-S3 外设/寄存器速查表：MQTT 网关桥接 BLE/Modbus（ESP32-S3-Zero · R05-008） |
| [r05-esp32-s3-periph-009.md](./r05-esp32-s3-periph-009.md) | 外设/寄存器 | esp32-s3 | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | ESP32-S3 外设/寄存器速查表：TLS 内存/栈占用优化（ESP32-S3-WROOM-1U · R05-009） |
| [r05-esp32-s3-periph-010.md](./r05-esp32-s3-periph-010.md) | 外设/寄存器 | esp32-s3 | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | ESP32-S3 外设/寄存器速查表：代理 HTTP_PROXY 与 TLS（ESP32-S3-WROOM-1 N16R8 · R05-010） |
| [r05-esp32-s3-periph-011.md](./r05-esp32-s3-periph-011.md) | 外设/寄存器 | esp32-s3 | Wi-Fi/802.11：Wi-Fi 企业级 802.1X（按支持） | ESP32-S3 外设/寄存器速查表：Wi-Fi 企业级 802.1X（按支持）（ESP32-S3-DevKitC-1 · R05-011） |
| [r05-esp32-s3-periph-012.md](./r05-esp32-s3-periph-012.md) | 外设/寄存器 | esp32-s3 | BLE/蓝牙低功耗：BLE 广播与扫描（GAP） | ESP32-S3 外设/寄存器速查表：BLE 广播与扫描（GAP）（ESP32-S3-DevKitM-1 · R05-012） |
| [r05-esp32-s3-periph-013.md](./r05-esp32-s3-periph-013.md) | 外设/寄存器 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | ESP32-S3 外设/寄存器速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（ESP32-S3-Zero · R05-013） |
| [r05-esp32-s3-periph-014.md](./r05-esp32-s3-periph-014.md) | 外设/寄存器 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | ESP32-S3 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（ESP32-S3-WROOM-1U · R05-014） |
| [r05-esp32-s3-periph-015.md](./r05-esp32-s3-periph-015.md) | 外设/寄存器 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | ESP32-S3 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（ESP32-S3-WROOM-1 N16R8 · R05-015） |
| [r05-esp32-s3-periph-016.md](./r05-esp32-s3-periph-016.md) | 外设/寄存器 | esp32-s3 | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | ESP32-S3 外设/寄存器速查表：MQTT Keep Alive 与 PINGREQ（ESP32-S3-DevKitC-1 · R05-016） |
| [r05-esp32-s3-periph-017.md](./r05-esp32-s3-periph-017.md) | 外设/寄存器 | esp32-s3 | TLS/DTLS/安全连接：TLS 会话恢复与内存 | ESP32-S3 外设/寄存器速查表：TLS 会话恢复与内存（ESP32-S3-DevKitM-1 · R05-017） |
| [r05-esp32-s3-periph-018.md](./r05-esp32-s3-periph-018.md) | 外设/寄存器 | esp32-s3 | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | ESP32-S3 外设/寄存器速查表：TCP Keepalive 与重连（ESP32-S3-Zero · R05-018） |
| [r05-esp32-s3-wiring-001.md](./r05-esp32-s3-wiring-001.md) | 模块接线 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | ESP32-S3 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（ESP32-S3-DevKitM-1 · R05-001） |
| [r05-esp32-s3-wiring-002.md](./r05-esp32-s3-wiring-002.md) | 模块接线 | esp32-s3 | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | ESP32-S3 模块接线速查表：MQTT 客户端 ID 冲突（ESP32-S3-Zero · R05-002） |
| [r05-esp32-s3-wiring-003.md](./r05-esp32-s3-wiring-003.md) | 模块接线 | esp32-s3 | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | ESP32-S3 模块接线速查表：AT 模组 SSL 配置（AT+CIPSSL）（ESP32-S3-WROOM-1U · R05-003） |
| [r05-esp32-s3-wiring-004.md](./r05-esp32-s3-wiring-004.md) | 模块接线 | esp32-s3 | TCP/UDP/IP/网络调试：路由与默认网关 | ESP32-S3 模块接线速查表：路由与默认网关（ESP32-S3-WROOM-1 N16R8 · R05-004） |
| [r05-esp32-s3-wiring-005.md](./r05-esp32-s3-wiring-005.md) | 模块接线 | esp32-s3 | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | ESP32-S3 模块接线速查表：Wi-Fi WPA2/WPA3 认证（ESP32-S3-DevKitC-1 · R05-005） |
| [r05-esp32-s3-wiring-006.md](./r05-esp32-s3-wiring-006.md) | 模块接线 | esp32-s3 | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | ESP32-S3 模块接线速查表：BLE 低功耗连接间隔（ESP32-S3-DevKitM-1 · R05-006） |
| [r05-esp32-s3-wiring-007.md](./r05-esp32-s3-wiring-007.md) | 模块接线 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试 | ESP32-S3 模块接线速查表：外接以太网控制器（SPI W5500）：以太网吞吐与丢包测试（ESP32-S3-Zero · R05-007） |
| [r05-esp32-s3-wiring-008.md](./r05-esp32-s3-wiring-008.md) | 模块接线 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | ESP32-S3 模块接线速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（ESP32-S3-WROOM-1U · R05-008） |
| [r05-esp32-s3-wiring-009.md](./r05-esp32-s3-wiring-009.md) | 模块接线 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描 | ESP32-S3 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 干扰与信道扫描（ESP32-S3-WROOM-1 N16R8 · R05-009） |
| [r05-esp32-s3-wiring-010.md](./r05-esp32-s3-wiring-010.md) | 模块接线 | esp32-s3 | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | ESP32-S3 模块接线速查表：MQTT 吞吐与内存预算（ESP32-S3-DevKitC-1 · R05-010） |
| [r05-esp32-s3-wiring-011.md](./r05-esp32-s3-wiring-011.md) | 模块接线 | esp32-s3 | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | ESP32-S3 模块接线速查表：TLS 1.2/1.3 握手与证书链（ESP32-S3-DevKitM-1 · R05-011） |
| [r05-esp32-s3-toolchain-001.md](./r05-esp32-s3-toolchain-001.md) | 工具链命令 | esp32-s3 | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | ESP32-S3 工具链命令速查表：Wi-Fi STA 关联与 DHCP（ESP32-S3-Zero · R05-001） |
| [r05-esp32-s3-toolchain-002.md](./r05-esp32-s3-toolchain-002.md) | 工具链命令 | esp32-s3 | BLE/蓝牙低功耗：BLE 连接参数与 MTU | ESP32-S3 工具链命令速查表：BLE 连接参数与 MTU（ESP32-S3-WROOM-1U · R05-002） |
| [r05-esp32-s3-toolchain-003.md](./r05-esp32-s3-toolchain-003.md) | 工具链命令 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | ESP32-S3 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ESP32-S3-WROOM-1 N16R8 · R05-003） |
| [r05-esp32-s3-toolchain-004.md](./r05-esp32-s3-toolchain-004.md) | 工具链命令 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | ESP32-S3 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（ESP32-S3-DevKitC-1 · R05-004） |
| [r05-esp32-s3-toolchain-005.md](./r05-esp32-s3-toolchain-005.md) | 工具链命令 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | ESP32-S3 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ESP32-S3-DevKitM-1 · R05-005） |
| [r05-esp32-s3-toolchain-006.md](./r05-esp32-s3-toolchain-006.md) | 工具链命令 | esp32-s3 | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | ESP32-S3 工具链命令速查表：MQTT 断线重连与退避（ESP32-S3-Zero · R05-006） |
| [r05-esp32-s3-toolchain-007.md](./r05-esp32-s3-toolchain-007.md) | 工具链命令 | esp32-s3 | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | ESP32-S3 工具链命令速查表：DTLS 与 UDP 安全（ESP32-S3-WROOM-1U · R05-007） |
| [r05-esp32-s3-toolchain-008.md](./r05-esp32-s3-toolchain-008.md) | 工具链命令 | esp32-s3 | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | ESP32-S3 工具链命令速查表：LwIP 内存与 pbuf 调优（ESP32-S3-WROOM-1 N16R8 · R05-008） |
| [r05-esp32-s3-toolchain-009.md](./r05-esp32-s3-toolchain-009.md) | 工具链命令 | esp32-s3 | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | ESP32-S3 工具链命令速查表：Wi-Fi 天线匹配与净空（ESP32-S3-DevKitC-1 · R05-009） |
| [r05-esp32-s3-toolchain-010.md](./r05-esp32-s3-toolchain-010.md) | 工具链命令 | esp32-s3 | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | ESP32-S3 工具链命令速查表：BLE 网关桥接 MQTT（ESP32-S3-DevKitM-1 · R05-010） |
| [r05-esp32-s3-toolchain-011.md](./r05-esp32-s3-toolchain-011.md) | 工具链命令 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离 | ESP32-S3 工具链命令速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（ESP32-S3-Zero · R05-011） |
| [r05-esp32-s3-toolchain-012.md](./r05-esp32-s3-toolchain-012.md) | 工具链命令 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网 | ESP32-S3 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Matter over Thread 配网（ESP32-S3-WROOM-1U · R05-012） |
| [r05-esp32-s3-toolchain-013.md](./r05-esp32-s3-toolchain-013.md) | 工具链命令 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | ESP32-S3 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（ESP32-S3-WROOM-1 N16R8 · R05-013） |
| [r05-esp32-s3-error-001.md](./r05-esp32-s3-error-001.md) | 错误码 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇 | ESP32-S3 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 应用层 ZCL 簇（ESP32-S3-WROOM-1U · R05-001） |
| [r05-esp32-s3-error-002.md](./r05-esp32-s3-error-002.md) | 错误码 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | ESP32-S3 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（ESP32-S3-WROOM-1 N16R8 · R05-002） |
| [r05-esp32-s3-error-003.md](./r05-esp32-s3-error-003.md) | 错误码 | esp32-s3 | MQTT/HTTP/应用协议：WebSocket 与即时消息 | ESP32-S3 错误码速查表：WebSocket 与即时消息（ESP32-S3-DevKitC-1 · R05-003） |
| [r05-esp32-s3-error-004.md](./r05-esp32-s3-error-004.md) | 错误码 | esp32-s3 | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | ESP32-S3 错误码速查表：HTTPS OTA 签名与防回滚（ESP32-S3-DevKitM-1 · R05-004） |
| [r05-esp32-s3-error-005.md](./r05-esp32-s3-error-005.md) | 错误码 | esp32-s3 | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | ESP32-S3 错误码速查表：iperf3 吞吐与丢包（ESP32-S3-Zero · R05-005） |
| [r05-esp32-s3-error-006.md](./r05-esp32-s3-error-006.md) | 错误码 | esp32-s3 | Wi-Fi/802.11：Wi-Fi 与 BLE 共存 | ESP32-S3 错误码速查表：Wi-Fi 与 BLE 共存（ESP32-S3-WROOM-1U · R05-006） |
| [r05-esp32-s3-error-007.md](./r05-esp32-s3-error-007.md) | 错误码 | esp32-s3 | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | ESP32-S3 错误码速查表：BLE Mesh/Thread 共存（ESP32-S3-WROOM-1 N16R8 · R05-007） |
| [r05-esp32-s3-error-008.md](./r05-esp32-s3-error-008.md) | 错误码 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错 | ESP32-S3 错误码速查表：外接以太网控制器（SPI W5500）：以太网抓包与 ARP 排错（ESP32-S3-DevKitC-1 · R05-008） |
| [r05-esp32-s3-error-009.md](./r05-esp32-s3-error-009.md) | 错误码 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | ESP32-S3 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（ESP32-S3-DevKitM-1 · R05-009） |
| [r05-esp32-s3-error-010.md](./r05-esp32-s3-error-010.md) | 错误码 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | ESP32-S3 错误码速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（ESP32-S3-Zero · R05-010） |
| [r05-esp32-s3-error-011.md](./r05-esp32-s3-error-011.md) | 错误码 | esp32-s3 | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | ESP32-S3 错误码速查表：MQTT SUBSCRIBE 与主题通配符（ESP32-S3-WROOM-1U · R05-011） |
| [r05-esp32-s3-api-001.md](./r05-esp32-s3-api-001.md) | API 对照 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | ESP32-S3 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（ESP32-S3-WROOM-1 N16R8 · R05-001） |
| [r05-esp32-s3-api-002.md](./r05-esp32-s3-api-002.md) | API 对照 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | ESP32-S3 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（ESP32-S3-DevKitC-1 · R05-002） |
| [r05-esp32-s3-api-003.md](./r05-esp32-s3-api-003.md) | API 对照 | esp32-s3 | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | ESP32-S3 API 对照速查表：AT 模组 MQTT 指令（ESP32-S3-DevKitM-1 · R05-003） |
| [r05-esp32-s3-api-004.md](./r05-esp32-s3-api-004.md) | API 对照 | esp32-s3 | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | ESP32-S3 API 对照速查表：TLS 抓包与密钥日志（ESP32-S3-Zero · R05-004） |
| [r05-esp32-s3-api-005.md](./r05-esp32-s3-api-005.md) | API 对照 | esp32-s3 | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | ESP32-S3 API 对照速查表：网络命名空间/容器网络（ESP32-S3-WROOM-1U · R05-005） |
| [r05-esp32-s3-api-006.md](./r05-esp32-s3-api-006.md) | API 对照 | esp32-s3 | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | ESP32-S3 API 对照速查表：Wi-Fi OTA 下载与校验（ESP32-S3-WROOM-1 N16R8 · R05-006） |
| [r05-esp32-s3-api-007.md](./r05-esp32-s3-api-007.md) | API 对照 | esp32-s3 | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | ESP32-S3 API 对照速查表：BLE 抓包（Sniffer/btmon）（ESP32-S3-DevKitC-1 · R05-007） |
| [r05-esp32-s3-api-008.md](./r05-esp32-s3-api-008.md) | API 对照 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | ESP32-S3 API 对照速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（ESP32-S3-DevKitM-1 · R05-008） |
| [r05-esp32-s3-api-009.md](./r05-esp32-s3-api-009.md) | API 对照 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | ESP32-S3 API 对照速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（ESP32-S3-Zero · R05-009） |
| [r05-esp32-s3-api-010.md](./r05-esp32-s3-api-010.md) | API 对照 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | ESP32-S3 API 对照速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（ESP32-S3-WROOM-1U · R05-010） |
| [r05-esp32-s3-api-011.md](./r05-esp32-s3-api-011.md) | API 对照 | esp32-s3 | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | ESP32-S3 API 对照速查表：MQTT 遗嘱消息与 Retain（ESP32-S3-WROOM-1 N16R8 · R05-011） |
| [r05-esp32-s3-porting-001.md](./r05-esp32-s3-porting-001.md) | 移植/验证 | esp32-s3 | LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（ESP32-C3 → ESP32-S3 · R05-001） |
| [r05-esp32-s3-porting-002.md](./r05-esp32-s3-porting-002.md) | 移植/验证 | esp32-s3 | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——MQTT over TLS 与 8883（ESP32 classic → ESP32-S3 · R05-002） |
| [r05-esp32-s3-porting-003.md](./r05-esp32-s3-porting-003.md) | 移植/验证 | esp32-s3 | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——PSA Crypto/硬件加密加速（按型号）（STM32F4 → ESP32-S3 · R05-003） |
| [r05-esp32-s3-porting-004.md](./r05-esp32-s3-porting-004.md) | 移植/验证 | esp32-s3 | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | ESP32-S3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S3——网络抓包 tcpdump/Wireshark（ESP32-C6 → ESP32-S3 · R05-004） |
| [r05-esp32-s3-porting-005.md](./r05-esp32-s3-porting-005.md) | 移植/验证 | esp32-s3 | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——Wi-Fi 2.4 GHz 频段选择（ESP32-S2 → ESP32-S3 · R05-005） |
| [r05-esp32-s3-porting-006.md](./r05-esp32-s3-porting-006.md) | 移植/验证 | esp32-s3 | BLE/蓝牙低功耗：BLE OTA/DFU | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——BLE OTA/DFU（ESP32-C3 → ESP32-S3 · R05-006） |
| [r05-esp32-s3-porting-007.md](./r05-esp32-s3-porting-007.md) | 移植/验证 | esp32-s3 | 以太网/LwIP：外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线 | ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——外接以太网控制器（SPI W5500）：以太网变压器与 RJ45 接线（RP2040 → ESP32-S3 · R05-007） |
| [r05-esp32-s3-porting-008.md](./r05-esp32-s3-porting-008.md) | 移植/验证 | esp32-s3 | Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦 | ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——外接 802.15.4/Thread 模组（UART/SPI）：模组共存与供电去耦（STM32F4 → ESP32-S3 · R05-008） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 450 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 7 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 81 |
| 中断优先级与响应（`interrupt`） | 88 |
| 时钟树与定时源（`clock`） | 99 |
| 看门狗与复位安全（`watchdog`） | 92 |
| 调度与实时性（`scheduling`） | 90 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| esp32-classic | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 7、移植/验证 6 |
| esp32-s2 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 6、工具链命令 6、错误码 6、API 对照 5、移植/验证 4 |
| esp32-s3 | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 13、错误码 11、API 对照 11、移植/验证 8 |
| esp32-c3 | 65 | 引脚映射 13、外设/寄存器 13、模块接线 8、工具链命令 9、错误码 8、API 对照 8、移植/验证 6 |
| esp32-c6 | 70 | 引脚映射 14、外设/寄存器 14、模块接线 9、工具链命令 10、错误码 8、API 对照 9、移植/验证 6 |
| esp32-others | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 14、错误码 11、API 对照 11、移植/验证 7 |
| esp32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-esp32-c3-pinout-001.md](./r06-esp32-c3-pinout-001.md) | 引脚映射 | esp32-c3 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ESP32-C3 引脚映射速查表：外部晶振与内部 RC 时钟切换（ESP32-C3-WROOM-02 · R06-001） |
| [r06-esp32-c3-pinout-002.md](./r06-esp32-c3-pinout-002.md) | 引脚映射 | esp32-c3 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ESP32-C3 引脚映射速查表：窗口看门狗 WWDG 窗口（ESP32-C3-DevKitM-1 · R06-002） |
| [r06-esp32-c3-pinout-003.md](./r06-esp32-c3-pinout-003.md) | 引脚映射 | esp32-c3 | 调度与实时性：速率单调调度 RMS | ESP32-C3 引脚映射速查表：速率单调调度 RMS（ESP32-C3-SuperMini · R06-003） |
| [r06-esp32-c3-pinout-004.md](./r06-esp32-c3-pinout-004.md) | 引脚映射 | esp32-c3 | RTOS 内核与并发：队列长度与阻塞超时 | ESP32-C3 引脚映射速查表：队列长度与阻塞超时（ESP32-C3-MINI-1 · R06-004） |
| [r06-esp32-c3-pinout-005.md](./r06-esp32-c3-pinout-005.md) | 引脚映射 | esp32-c3 | 中断优先级与响应：临界区与中断屏蔽（portENTER_CRITICAL） | ESP32-C3 引脚映射速查表：临界区与中断屏蔽（portENTER_CRITICAL）（ESP32-C3-DevKitC-02 · R06-005） |
| [r06-esp32-c3-pinout-006.md](./r06-esp32-c3-pinout-006.md) | 引脚映射 | esp32-c3 | 时钟树与定时源：CPU 主频档位与时钟源切换 | ESP32-C3 引脚映射速查表：CPU 主频档位与时钟源切换（ESP32-C3-WROOM-02 · R06-006） |
| [r06-esp32-c3-pinout-007.md](./r06-esp32-c3-pinout-007.md) | 引脚映射 | esp32-c3 | 看门狗与复位安全：早期唤醒中断 EWI | ESP32-C3 引脚映射速查表：早期唤醒中断 EWI（ESP32-C3-DevKitM-1 · R06-007） |
| [r06-esp32-c3-pinout-008.md](./r06-esp32-c3-pinout-008.md) | 引脚映射 | esp32-c3 | 调度与实时性：任务周期与截止时间 | ESP32-C3 引脚映射速查表：任务周期与截止时间（ESP32-C3-SuperMini · R06-008） |
| [r06-esp32-c3-pinout-009.md](./r06-esp32-c3-pinout-009.md) | 引脚映射 | esp32-c3 | RTOS 内核与并发：任务通知替代队列 | ESP32-C3 引脚映射速查表：任务通知替代队列（ESP32-C3-MINI-1 · R06-009） |
| [r06-esp32-c3-pinout-010.md](./r06-esp32-c3-pinout-010.md) | 引脚映射 | esp32-c3 | 中断优先级与响应：中断标志清除与重复进入 | ESP32-C3 引脚映射速查表：中断标志清除与重复进入（ESP32-C3-DevKitC-02 · R06-010） |
| [r06-esp32-c3-pinout-011.md](./r06-esp32-c3-pinout-011.md) | 引脚映射 | esp32-c3 | 时钟树与定时源：定时器预分频与计数周期 | ESP32-C3 引脚映射速查表：定时器预分频与计数周期（ESP32-C3-WROOM-02 · R06-011） |
| [r06-esp32-c3-pinout-012.md](./r06-esp32-c3-pinout-012.md) | 引脚映射 | esp32-c3 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | ESP32-C3 引脚映射速查表：看门狗在 Tickless 下的处理（ESP32-C3-DevKitM-1 · R06-012） |
| [r06-esp32-c3-pinout-013.md](./r06-esp32-c3-pinout-013.md) | 引脚映射 | esp32-c3 | 调度与实时性：SMP 负载均衡与绑核 | ESP32-C3 引脚映射速查表：SMP 负载均衡与绑核（ESP32-C3-SuperMini · R06-013） |
| [r06-esp32-c3-periph-001.md](./r06-esp32-c3-periph-001.md) | 外设/寄存器 | esp32-c3 | 时钟树与定时源：定时器预分频与计数周期 | ESP32-C3 外设/寄存器速查表：定时器预分频与计数周期（ESP32-C3-DevKitM-1 · R06-001） |
| [r06-esp32-c3-periph-002.md](./r06-esp32-c3-periph-002.md) | 外设/寄存器 | esp32-c3 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | ESP32-C3 外设/寄存器速查表：看门狗在 Tickless 下的处理（ESP32-C3-SuperMini · R06-002） |
| [r06-esp32-c3-periph-003.md](./r06-esp32-c3-periph-003.md) | 外设/寄存器 | esp32-c3 | 调度与实时性：SMP 负载均衡与绑核 | ESP32-C3 外设/寄存器速查表：SMP 负载均衡与绑核（ESP32-C3-MINI-1 · R06-003） |
| [r06-esp32-c3-periph-004.md](./r06-esp32-c3-periph-004.md) | 外设/寄存器 | esp32-c3 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | ESP32-C3 外设/寄存器速查表：RTOS 堆方案 heap_1 至 heap_5（ESP32-C3-DevKitC-02 · R06-004） |
| [r06-esp32-c3-periph-005.md](./r06-esp32-c3-periph-005.md) | 外设/寄存器 | esp32-c3 | 中断优先级与响应：CLIC/PLIC 中断控制器与中断矩阵 | ESP32-C3 外设/寄存器速查表：CLIC/PLIC 中断控制器与中断矩阵（ESP32-C3-WROOM-02 · R06-005） |
| [r06-esp32-c3-periph-006.md](./r06-esp32-c3-periph-006.md) | 外设/寄存器 | esp32-c3 | 时钟树与定时源：esp_timer/RTC 时基与 GPTimer 对照 | ESP32-C3 外设/寄存器速查表：esp_timer/RTC 时基与 GPTimer 对照（ESP32-C3-DevKitM-1 · R06-006） |
| [r06-esp32-c3-periph-007.md](./r06-esp32-c3-periph-007.md) | 外设/寄存器 | esp32-c3 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | ESP32-C3 外设/寄存器速查表：MSP430 WDT_A 间隔模式（ESP32-C3-SuperMini · R06-007） |
| [r06-esp32-c3-periph-008.md](./r06-esp32-c3-periph-008.md) | 外设/寄存器 | esp32-c3 | 调度与实时性：任务周期抖动测量方法 | ESP32-C3 外设/寄存器速查表：任务周期抖动测量方法（ESP32-C3-MINI-1 · R06-008） |
| [r06-esp32-c3-periph-009.md](./r06-esp32-c3-periph-009.md) | 外设/寄存器 | esp32-c3 | RTOS 内核与并发：RT-Thread 线程与 IPC | ESP32-C3 外设/寄存器速查表：RT-Thread 线程与 IPC（ESP32-C3-DevKitC-02 · R06-009） |
| [r06-esp32-c3-periph-010.md](./r06-esp32-c3-periph-010.md) | 外设/寄存器 | esp32-c3 | 中断优先级与响应：Guru Meditation/异常与故障现场定位 | ESP32-C3 外设/寄存器速查表：Guru Meditation/异常与故障现场定位（ESP32-C3-WROOM-02 · R06-010） |
| [r06-esp32-c3-periph-011.md](./r06-esp32-c3-periph-011.md) | 外设/寄存器 | esp32-c3 | 时钟树与定时源：外部 32.768 kHz 晶振 | ESP32-C3 外设/寄存器速查表：外部 32.768 kHz 晶振（ESP32-C3-DevKitM-1 · R06-011） |
| [r06-esp32-c3-periph-012.md](./r06-esp32-c3-periph-012.md) | 外设/寄存器 | esp32-c3 | 看门狗与复位安全：看门狗与 Bootloader 交接 | ESP32-C3 外设/寄存器速查表：看门狗与 Bootloader 交接（ESP32-C3-SuperMini · R06-012） |
| [r06-esp32-c3-periph-013.md](./r06-esp32-c3-periph-013.md) | 外设/寄存器 | esp32-c3 | 调度与实时性：优先级天花板协议 | ESP32-C3 外设/寄存器速查表：优先级天花板协议（ESP32-C3-MINI-1 · R06-013） |
| [r06-esp32-c3-wiring-001.md](./r06-esp32-c3-wiring-001.md) | 模块接线 | esp32-c3 | 中断优先级与响应：多核中断分发与亲和 | ESP32-C3 模块接线速查表：多核中断分发与亲和（ESP32-C3-SuperMini · R06-001） |
| [r06-esp32-c3-wiring-002.md](./r06-esp32-c3-wiring-002.md) | 模块接线 | esp32-c3 | 时钟树与定时源：CPU 动态调频与电源管理（esp_pm） | ESP32-C3 模块接线速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-C3-MINI-1 · R06-002） |
| [r06-esp32-c3-wiring-003.md](./r06-esp32-c3-wiring-003.md) | 模块接线 | esp32-c3 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | ESP32-C3 模块接线速查表：8051 WDT_CONTR 喂狗（ESP32-C3-DevKitC-02 · R06-003） |
| [r06-esp32-c3-wiring-004.md](./r06-esp32-c3-wiring-004.md) | 模块接线 | esp32-c3 | 调度与实时性：中断分配与多核负载隔离 | ESP32-C3 模块接线速查表：中断分配与多核负载隔离（ESP32-C3-WROOM-02 · R06-004） |
| [r06-esp32-c3-wiring-005.md](./r06-esp32-c3-wiring-005.md) | 模块接线 | esp32-c3 | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | ESP32-C3 模块接线速查表：RTOS 启动顺序与调度器启动（ESP32-C3-DevKitM-1 · R06-005） |
| [r06-esp32-c3-wiring-006.md](./r06-esp32-c3-wiring-006.md) | 模块接线 | esp32-c3 | 中断优先级与响应：串口接收中断与环形缓冲 | ESP32-C3 模块接线速查表：串口接收中断与环形缓冲（ESP32-C3-SuperMini · R06-006） |
| [r06-esp32-c3-wiring-007.md](./r06-esp32-c3-wiring-007.md) | 模块接线 | esp32-c3 | 时钟树与定时源：内部 RC 时钟校准 | ESP32-C3 模块接线速查表：内部 RC 时钟校准（ESP32-C3-MINI-1 · R06-007） |
| [r06-esp32-c3-wiring-008.md](./r06-esp32-c3-wiring-008.md) | 模块接线 | esp32-c3 | 看门狗与复位安全：看门狗复位后的状态恢复 | ESP32-C3 模块接线速查表：看门狗复位后的状态恢复（ESP32-C3-DevKitC-02 · R06-008） |
| [r06-esp32-c3-toolchain-001.md](./r06-esp32-c3-toolchain-001.md) | 工具链命令 | esp32-c3 | 时钟树与定时源：外部 32.768 kHz 晶振 | ESP32-C3 工具链命令速查表：外部 32.768 kHz 晶振（ESP32-C3-MINI-1 · R06-001） |
| [r06-esp32-c3-toolchain-002.md](./r06-esp32-c3-toolchain-002.md) | 工具链命令 | esp32-c3 | 看门狗与复位安全：看门狗与 Bootloader 交接 | ESP32-C3 工具链命令速查表：看门狗与 Bootloader 交接（ESP32-C3-DevKitC-02 · R06-002） |
| [r06-esp32-c3-toolchain-003.md](./r06-esp32-c3-toolchain-003.md) | 工具链命令 | esp32-c3 | 调度与实时性：优先级天花板协议 | ESP32-C3 工具链命令速查表：优先级天花板协议（ESP32-C3-WROOM-02 · R06-003） |
| [r06-esp32-c3-toolchain-004.md](./r06-esp32-c3-toolchain-004.md) | 工具链命令 | esp32-c3 | RTOS 内核与并发：RTOS 中断安全 API 规则 | ESP32-C3 工具链命令速查表：RTOS 中断安全 API 规则（ESP32-C3-DevKitM-1 · R06-004） |
| [r06-esp32-c3-toolchain-005.md](./r06-esp32-c3-toolchain-005.md) | 工具链命令 | esp32-c3 | 中断优先级与响应：中断控制器优先级与抢占 | ESP32-C3 工具链命令速查表：中断控制器优先级与抢占（ESP32-C3-SuperMini · R06-005） |
| [r06-esp32-c3-toolchain-006.md](./r06-esp32-c3-toolchain-006.md) | 工具链命令 | esp32-c3 | 时钟树与定时源：PLL 倍频与分频配置 | ESP32-C3 工具链命令速查表：PLL 倍频与分频配置（ESP32-C3-MINI-1 · R06-006） |
| [r06-esp32-c3-toolchain-007.md](./r06-esp32-c3-toolchain-007.md) | 工具链命令 | esp32-c3 | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | ESP32-C3 工具链命令速查表：任务看门狗 TWDT 与喂狗（ESP32-C3-DevKitC-02 · R06-007） |
| [r06-esp32-c3-toolchain-008.md](./r06-esp32-c3-toolchain-008.md) | 工具链命令 | esp32-c3 | 调度与实时性：最早截止优先 EDF | ESP32-C3 工具链命令速查表：最早截止优先 EDF（ESP32-C3-WROOM-02 · R06-008） |
| [r06-esp32-c3-toolchain-009.md](./r06-esp32-c3-toolchain-009.md) | 工具链命令 | esp32-c3 | RTOS 内核与并发：二值信号量与计数信号量 | ESP32-C3 工具链命令速查表：二值信号量与计数信号量（ESP32-C3-DevKitM-1 · R06-009） |
| [r06-esp32-c3-error-001.md](./r06-esp32-c3-error-001.md) | 错误码 | esp32-c3 | RTOS 内核与并发：流缓冲区与消息缓冲区 | ESP32-C3 错误码速查表：流缓冲区与消息缓冲区（ESP32-C3-DevKitC-02 · R06-001） |
| [r06-esp32-c3-error-002.md](./r06-esp32-c3-error-002.md) | 错误码 | esp32-c3 | 中断优先级与响应：ISR 最小化与延迟处理 | ESP32-C3 错误码速查表：ISR 最小化与延迟处理（ESP32-C3-WROOM-02 · R06-002） |
| [r06-esp32-c3-error-003.md](./r06-esp32-c3-error-003.md) | 错误码 | esp32-c3 | 时钟树与定时源：晶振频偏与负载电容 | ESP32-C3 错误码速查表：晶振频偏与负载电容（ESP32-C3-DevKitM-1 · R06-003） |
| [r06-esp32-c3-error-004.md](./r06-esp32-c3-error-004.md) | 错误码 | esp32-c3 | 看门狗与复位安全：看门狗设备与喂狗任务 | ESP32-C3 错误码速查表：看门狗设备与喂狗任务（ESP32-C3-SuperMini · R06-004） |
| [r06-esp32-c3-error-005.md](./r06-esp32-c3-error-005.md) | 错误码 | esp32-c3 | 调度与实时性：固定优先级抢占与时间片 | ESP32-C3 错误码速查表：固定优先级抢占与时间片（ESP32-C3-MINI-1 · R06-005） |
| [r06-esp32-c3-error-006.md](./r06-esp32-c3-error-006.md) | 错误码 | esp32-c3 | RTOS 内核与并发：单核任务优先级与抢占配置 | ESP32-C3 错误码速查表：单核任务优先级与抢占配置（ESP32-C3-DevKitC-02 · R06-006） |
| [r06-esp32-c3-error-007.md](./r06-esp32-c3-error-007.md) | 错误码 | esp32-c3 | 中断优先级与响应：多核中断分发与亲和 | ESP32-C3 错误码速查表：多核中断分发与亲和（ESP32-C3-WROOM-02 · R06-007） |
| [r06-esp32-c3-error-008.md](./r06-esp32-c3-error-008.md) | 错误码 | esp32-c3 | 时钟树与定时源：CPU 动态调频与电源管理（esp_pm） | ESP32-C3 错误码速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-C3-DevKitM-1 · R06-008） |
| [r06-esp32-c3-api-001.md](./r06-esp32-c3-api-001.md) | API 对照 | esp32-c3 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ESP32-C3 API 对照速查表：外部晶振与内部 RC 时钟切换（ESP32-C3-WROOM-02 · R06-001） |
| [r06-esp32-c3-api-002.md](./r06-esp32-c3-api-002.md) | API 对照 | esp32-c3 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ESP32-C3 API 对照速查表：窗口看门狗 WWDG 窗口（ESP32-C3-DevKitM-1 · R06-002） |
| [r06-esp32-c3-api-003.md](./r06-esp32-c3-api-003.md) | API 对照 | esp32-c3 | 调度与实时性：速率单调调度 RMS | ESP32-C3 API 对照速查表：速率单调调度 RMS（ESP32-C3-SuperMini · R06-003） |
| [r06-esp32-c3-api-004.md](./r06-esp32-c3-api-004.md) | API 对照 | esp32-c3 | RTOS 内核与并发：队列长度与阻塞超时 | ESP32-C3 API 对照速查表：队列长度与阻塞超时（ESP32-C3-MINI-1 · R06-004） |
| [r06-esp32-c3-api-005.md](./r06-esp32-c3-api-005.md) | API 对照 | esp32-c3 | 中断优先级与响应：临界区与中断屏蔽（portENTER_CRITICAL） | ESP32-C3 API 对照速查表：临界区与中断屏蔽（portENTER_CRITICAL）（ESP32-C3-DevKitC-02 · R06-005） |
| [r06-esp32-c3-api-006.md](./r06-esp32-c3-api-006.md) | API 对照 | esp32-c3 | 时钟树与定时源：CPU 主频档位与时钟源切换 | ESP32-C3 API 对照速查表：CPU 主频档位与时钟源切换（ESP32-C3-WROOM-02 · R06-006） |
| [r06-esp32-c3-api-007.md](./r06-esp32-c3-api-007.md) | API 对照 | esp32-c3 | 看门狗与复位安全：早期唤醒中断 EWI | ESP32-C3 API 对照速查表：早期唤醒中断 EWI（ESP32-C3-DevKitM-1 · R06-007） |
| [r06-esp32-c3-api-008.md](./r06-esp32-c3-api-008.md) | API 对照 | esp32-c3 | 调度与实时性：任务周期与截止时间 | ESP32-C3 API 对照速查表：任务周期与截止时间（ESP32-C3-SuperMini · R06-008） |
| [r06-esp32-c3-porting-001.md](./r06-esp32-c3-porting-001.md) | 移植/验证 | esp32-c3 | 时钟树与定时源：CPU 主频档位与时钟源切换 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——CPU 主频档位与时钟源切换（ESP32-S3 → ESP32-C3 · R06-001） |
| [r06-esp32-c3-porting-002.md](./r06-esp32-c3-porting-002.md) | 移植/验证 | esp32-c3 | 看门狗与复位安全：早期唤醒中断 EWI | ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——早期唤醒中断 EWI（ESP32-S2 → ESP32-C3 · R06-002） |
| [r06-esp32-c3-porting-003.md](./r06-esp32-c3-porting-003.md) | 移植/验证 | esp32-c3 | 调度与实时性：任务周期与截止时间 | ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——任务周期与截止时间（ESP32 classic → ESP32-C3 · R06-003） |
| [r06-esp32-c3-porting-004.md](./r06-esp32-c3-porting-004.md) | 移植/验证 | esp32-c3 | RTOS 内核与并发：任务通知替代队列 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——任务通知替代队列（ESP32-S3 → ESP32-C3 · R06-004） |
| [r06-esp32-c3-porting-005.md](./r06-esp32-c3-porting-005.md) | 移植/验证 | esp32-c3 | 中断优先级与响应：中断标志清除与重复进入 | ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——中断标志清除与重复进入（RP2040 → ESP32-C3 · R06-005） |
| [r06-esp32-c3-porting-006.md](./r06-esp32-c3-porting-006.md) | 移植/验证 | esp32-c3 | 时钟树与定时源：定时器预分频与计数周期 | ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——定时器预分频与计数周期（RP2040 → ESP32-C3 · R06-006） |
| [r06-esp32-c6-pinout-001.md](./r06-esp32-c6-pinout-001.md) | 引脚映射 | esp32-c6 | 调度与实时性：最早截止优先 EDF | ESP32-C6 引脚映射速查表：最早截止优先 EDF（ESP32-C6-DevKitC-1 · R06-001） |
| [r06-esp32-c6-pinout-002.md](./r06-esp32-c6-pinout-002.md) | 引脚映射 | esp32-c6 | RTOS 内核与并发：二值信号量与计数信号量 | ESP32-C6 引脚映射速查表：二值信号量与计数信号量（ESP32-C6-WROOM-1 · R06-002） |
| [r06-esp32-c6-pinout-003.md](./r06-esp32-c6-pinout-003.md) | 引脚映射 | esp32-c6 | 中断优先级与响应：向量表/中断矩阵与 Bootloader 跳转 | ESP32-C6 引脚映射速查表：向量表/中断矩阵与 Bootloader 跳转（ESP32-C6-DevKitM-1 · R06-003） |
| [r06-esp32-c6-pinout-004.md](./r06-esp32-c6-pinout-004.md) | 引脚映射 | esp32-c6 | 时钟树与定时源：时钟失效检测与安全切换 | ESP32-C6 引脚映射速查表：时钟失效检测与安全切换（ESP32-C6-MINI-1 · R06-004） |
| [r06-esp32-c6-pinout-005.md](./r06-esp32-c6-pinout-005.md) | 引脚映射 | esp32-c6 | 看门狗与复位安全：调试暂停与看门狗时间缩放（按配置） | ESP32-C6 引脚映射速查表：调试暂停与看门狗时间缩放（按配置）（ESP32-C6-WROOM-1-N8 · R06-005） |
| [r06-esp32-c6-pinout-006.md](./r06-esp32-c6-pinout-006.md) | 引脚映射 | esp32-c6 | 调度与实时性：抖动测量与周期抖动 | ESP32-C6 引脚映射速查表：抖动测量与周期抖动（ESP32-C6-DevKitC-1 · R06-006） |
| [r06-esp32-c6-pinout-007.md](./r06-esp32-c6-pinout-007.md) | 引脚映射 | esp32-c6 | RTOS 内核与并发：流缓冲区与消息缓冲区 | ESP32-C6 引脚映射速查表：流缓冲区与消息缓冲区（ESP32-C6-WROOM-1 · R06-007） |
| [r06-esp32-c6-pinout-008.md](./r06-esp32-c6-pinout-008.md) | 引脚映射 | esp32-c6 | 中断优先级与响应：ISR 最小化与延迟处理 | ESP32-C6 引脚映射速查表：ISR 最小化与延迟处理（ESP32-C6-DevKitM-1 · R06-008） |
| [r06-esp32-c6-pinout-009.md](./r06-esp32-c6-pinout-009.md) | 引脚映射 | esp32-c6 | 时钟树与定时源：晶振频偏与负载电容 | ESP32-C6 引脚映射速查表：晶振频偏与负载电容（ESP32-C6-MINI-1 · R06-009） |
| [r06-esp32-c6-pinout-010.md](./r06-esp32-c6-pinout-010.md) | 引脚映射 | esp32-c6 | 看门狗与复位安全：看门狗设备与喂狗任务 | ESP32-C6 引脚映射速查表：看门狗设备与喂狗任务（ESP32-C6-WROOM-1-N8 · R06-010） |
| [r06-esp32-c6-pinout-011.md](./r06-esp32-c6-pinout-011.md) | 引脚映射 | esp32-c6 | 调度与实时性：固定优先级抢占与时间片 | ESP32-C6 引脚映射速查表：固定优先级抢占与时间片（ESP32-C6-DevKitC-1 · R06-011） |
| [r06-esp32-c6-pinout-012.md](./r06-esp32-c6-pinout-012.md) | 引脚映射 | esp32-c6 | RTOS 内核与并发：单核任务优先级与抢占配置 | ESP32-C6 引脚映射速查表：单核任务优先级与抢占配置（ESP32-C6-WROOM-1 · R06-012） |
| [r06-esp32-c6-pinout-013.md](./r06-esp32-c6-pinout-013.md) | 引脚映射 | esp32-c6 | 中断优先级与响应：多核中断分发与亲和 | ESP32-C6 引脚映射速查表：多核中断分发与亲和（ESP32-C6-DevKitM-1 · R06-013） |
| [r06-esp32-c6-pinout-014.md](./r06-esp32-c6-pinout-014.md) | 引脚映射 | esp32-c6 | 时钟树与定时源：CPU 动态调频与电源管理（esp_pm） | ESP32-C6 引脚映射速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-C6-MINI-1 · R06-014） |
| [r06-esp32-c6-periph-001.md](./r06-esp32-c6-periph-001.md) | 外设/寄存器 | esp32-c6 | 看门狗与复位安全：看门狗复位标志与原因 | ESP32-C6 外设/寄存器速查表：看门狗复位标志与原因（ESP32-C6-WROOM-1 · R06-001） |
| [r06-esp32-c6-periph-002.md](./r06-esp32-c6-periph-002.md) | 外设/寄存器 | esp32-c6 | 调度与实时性：CPU 负载与空闲任务统计 | ESP32-C6 外设/寄存器速查表：CPU 负载与空闲任务统计（ESP32-C6-DevKitM-1 · R06-002） |
| [r06-esp32-c6-periph-003.md](./r06-esp32-c6-periph-003.md) | 外设/寄存器 | esp32-c6 | RTOS 内核与并发：事件组与多任务同步 | ESP32-C6 外设/寄存器速查表：事件组与多任务同步（ESP32-C6-MINI-1 · R06-003） |
| [r06-esp32-c6-periph-004.md](./r06-esp32-c6-periph-004.md) | 外设/寄存器 | esp32-c6 | 中断优先级与响应：定时器更新与比较中断 | ESP32-C6 外设/寄存器速查表：定时器更新与比较中断（ESP32-C6-WROOM-1-N8 · R06-004） |
| [r06-esp32-c6-periph-005.md](./r06-esp32-c6-periph-005.md) | 外设/寄存器 | esp32-c6 | 时钟树与定时源：看门狗时钟 LSI 偏差 | ESP32-C6 外设/寄存器速查表：看门狗时钟 LSI 偏差（ESP32-C6-DevKitC-1 · R06-005） |
| [r06-esp32-c6-periph-006.md](./r06-esp32-c6-periph-006.md) | 外设/寄存器 | esp32-c6 | 看门狗与复位安全：看门狗超时与 LSI 公差 | ESP32-C6 外设/寄存器速查表：看门狗超时与 LSI 公差（ESP32-C6-WROOM-1 · R06-006） |
| [r06-esp32-c6-periph-007.md](./r06-esp32-c6-periph-007.md) | 外设/寄存器 | esp32-c6 | 调度与实时性：看门狗与调度健康监控 | ESP32-C6 外设/寄存器速查表：看门狗与调度健康监控（ESP32-C6-DevKitM-1 · R06-007） |
| [r06-esp32-c6-periph-008.md](./r06-esp32-c6-periph-008.md) | 外设/寄存器 | esp32-c6 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | ESP32-C6 外设/寄存器速查表：Tickless Idle 低功耗节拍（ESP32-C6-MINI-1 · R06-008） |
| [r06-esp32-c6-periph-009.md](./r06-esp32-c6-periph-009.md) | 外设/寄存器 | esp32-c6 | 中断优先级与响应：中断亲和性与多核分发 | ESP32-C6 外设/寄存器速查表：中断亲和性与多核分发（ESP32-C6-WROOM-1-N8 · R06-009） |
| [r06-esp32-c6-periph-010.md](./r06-esp32-c6-periph-010.md) | 外设/寄存器 | esp32-c6 | 时钟树与定时源：时钟门控与外设使能 | ESP32-C6 外设/寄存器速查表：时钟门控与外设使能（ESP32-C6-DevKitC-1 · R06-010） |
| [r06-esp32-c6-periph-011.md](./r06-esp32-c6-periph-011.md) | 外设/寄存器 | esp32-c6 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | ESP32-C6 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（ESP32-C6-WROOM-1 · R06-011） |
| [r06-esp32-c6-periph-012.md](./r06-esp32-c6-periph-012.md) | 外设/寄存器 | esp32-c6 | 调度与实时性：优先级与绑核实验方法 | ESP32-C6 外设/寄存器速查表：优先级与绑核实验方法（ESP32-C6-DevKitM-1 · R06-012） |
| [r06-esp32-c6-periph-013.md](./r06-esp32-c6-periph-013.md) | 外设/寄存器 | esp32-c6 | RTOS 内核与并发：RTIC 与 Embassy 静态并发模型 | ESP32-C6 外设/寄存器速查表：RTIC 与 Embassy 静态并发模型（ESP32-C6-MINI-1 · R06-013） |
| [r06-esp32-c6-periph-014.md](./r06-esp32-c6-periph-014.md) | 外设/寄存器 | esp32-c6 | 中断优先级与响应：共享中断与中断风暴 | ESP32-C6 外设/寄存器速查表：共享中断与中断风暴（ESP32-C6-WROOM-1-N8 · R06-014） |
| [r06-esp32-c6-wiring-001.md](./r06-esp32-c6-wiring-001.md) | 模块接线 | esp32-c6 | 中断优先级与响应：CLIC/PLIC 中断控制器与中断矩阵 | ESP32-C6 模块接线速查表：CLIC/PLIC 中断控制器与中断矩阵（ESP32-C6-DevKitM-1 · R06-001） |
| [r06-esp32-c6-wiring-002.md](./r06-esp32-c6-wiring-002.md) | 模块接线 | esp32-c6 | 时钟树与定时源：esp_timer/RTC 时基与 GPTimer 对照 | ESP32-C6 模块接线速查表：esp_timer/RTC 时基与 GPTimer 对照（ESP32-C6-MINI-1 · R06-002） |
| [r06-esp32-c6-wiring-003.md](./r06-esp32-c6-wiring-003.md) | 模块接线 | esp32-c6 | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | ESP32-C6 模块接线速查表：MSP430 WDT_A 间隔模式（ESP32-C6-WROOM-1-N8 · R06-003） |
| [r06-esp32-c6-wiring-004.md](./r06-esp32-c6-wiring-004.md) | 模块接线 | esp32-c6 | 调度与实时性：任务周期抖动测量方法 | ESP32-C6 模块接线速查表：任务周期抖动测量方法（ESP32-C6-DevKitC-1 · R06-004） |
| [r06-esp32-c6-wiring-005.md](./r06-esp32-c6-wiring-005.md) | 模块接线 | esp32-c6 | RTOS 内核与并发：RT-Thread 线程与 IPC | ESP32-C6 模块接线速查表：RT-Thread 线程与 IPC（ESP32-C6-WROOM-1 · R06-005） |
| [r06-esp32-c6-wiring-006.md](./r06-esp32-c6-wiring-006.md) | 模块接线 | esp32-c6 | 中断优先级与响应：Guru Meditation/异常与故障现场定位 | ESP32-C6 模块接线速查表：Guru Meditation/异常与故障现场定位（ESP32-C6-DevKitM-1 · R06-006） |
| [r06-esp32-c6-wiring-007.md](./r06-esp32-c6-wiring-007.md) | 模块接线 | esp32-c6 | 时钟树与定时源：外部 32.768 kHz 晶振 | ESP32-C6 模块接线速查表：外部 32.768 kHz 晶振（ESP32-C6-MINI-1 · R06-007） |
| [r06-esp32-c6-wiring-008.md](./r06-esp32-c6-wiring-008.md) | 模块接线 | esp32-c6 | 看门狗与复位安全：看门狗与 Bootloader 交接 | ESP32-C6 模块接线速查表：看门狗与 Bootloader 交接（ESP32-C6-WROOM-1-N8 · R06-008） |
| [r06-esp32-c6-wiring-009.md](./r06-esp32-c6-wiring-009.md) | 模块接线 | esp32-c6 | 调度与实时性：优先级天花板协议 | ESP32-C6 模块接线速查表：优先级天花板协议（ESP32-C6-DevKitC-1 · R06-009） |
| [r06-esp32-c6-toolchain-001.md](./r06-esp32-c6-toolchain-001.md) | 工具链命令 | esp32-c6 | 中断优先级与响应：向量表/中断矩阵与 Bootloader 跳转 | ESP32-C6 工具链命令速查表：向量表/中断矩阵与 Bootloader 跳转（ESP32-C6-MINI-1 · R06-001） |
| [r06-esp32-c6-toolchain-002.md](./r06-esp32-c6-toolchain-002.md) | 工具链命令 | esp32-c6 | 时钟树与定时源：时钟失效检测与安全切换 | ESP32-C6 工具链命令速查表：时钟失效检测与安全切换（ESP32-C6-WROOM-1-N8 · R06-002） |
| [r06-esp32-c6-toolchain-003.md](./r06-esp32-c6-toolchain-003.md) | 工具链命令 | esp32-c6 | 看门狗与复位安全：调试暂停与看门狗时间缩放（按配置） | ESP32-C6 工具链命令速查表：调试暂停与看门狗时间缩放（按配置）（ESP32-C6-DevKitC-1 · R06-003） |
| [r06-esp32-c6-toolchain-004.md](./r06-esp32-c6-toolchain-004.md) | 工具链命令 | esp32-c6 | 调度与实时性：抖动测量与周期抖动 | ESP32-C6 工具链命令速查表：抖动测量与周期抖动（ESP32-C6-WROOM-1 · R06-004） |
| [r06-esp32-c6-toolchain-005.md](./r06-esp32-c6-toolchain-005.md) | 工具链命令 | esp32-c6 | RTOS 内核与并发：流缓冲区与消息缓冲区 | ESP32-C6 工具链命令速查表：流缓冲区与消息缓冲区（ESP32-C6-DevKitM-1 · R06-005） |
| [r06-esp32-c6-toolchain-006.md](./r06-esp32-c6-toolchain-006.md) | 工具链命令 | esp32-c6 | 中断优先级与响应：ISR 最小化与延迟处理 | ESP32-C6 工具链命令速查表：ISR 最小化与延迟处理（ESP32-C6-MINI-1 · R06-006） |
| [r06-esp32-c6-toolchain-007.md](./r06-esp32-c6-toolchain-007.md) | 工具链命令 | esp32-c6 | 时钟树与定时源：晶振频偏与负载电容 | ESP32-C6 工具链命令速查表：晶振频偏与负载电容（ESP32-C6-WROOM-1-N8 · R06-007） |
| [r06-esp32-c6-toolchain-008.md](./r06-esp32-c6-toolchain-008.md) | 工具链命令 | esp32-c6 | 看门狗与复位安全：看门狗设备与喂狗任务 | ESP32-C6 工具链命令速查表：看门狗设备与喂狗任务（ESP32-C6-DevKitC-1 · R06-008） |
| [r06-esp32-c6-toolchain-009.md](./r06-esp32-c6-toolchain-009.md) | 工具链命令 | esp32-c6 | 调度与实时性：固定优先级抢占与时间片 | ESP32-C6 工具链命令速查表：固定优先级抢占与时间片（ESP32-C6-WROOM-1 · R06-009） |
| [r06-esp32-c6-toolchain-010.md](./r06-esp32-c6-toolchain-010.md) | 工具链命令 | esp32-c6 | RTOS 内核与并发：单核任务优先级与抢占配置 | ESP32-C6 工具链命令速查表：单核任务优先级与抢占配置（ESP32-C6-DevKitM-1 · R06-010） |
| [r06-esp32-c6-error-001.md](./r06-esp32-c6-error-001.md) | 错误码 | esp32-c6 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | ESP32-C6 错误码速查表：RTC 时钟源 LSE 与 LSI 校准（ESP32-C6-WROOM-1-N8 · R06-001） |
| [r06-esp32-c6-error-002.md](./r06-esp32-c6-error-002.md) | 错误码 | esp32-c6 | 看门狗与复位安全：看门狗复位标志与原因 | ESP32-C6 错误码速查表：看门狗复位标志与原因（ESP32-C6-DevKitC-1 · R06-002） |
| [r06-esp32-c6-error-003.md](./r06-esp32-c6-error-003.md) | 错误码 | esp32-c6 | 调度与实时性：CPU 负载与空闲任务统计 | ESP32-C6 错误码速查表：CPU 负载与空闲任务统计（ESP32-C6-WROOM-1 · R06-003） |
| [r06-esp32-c6-error-004.md](./r06-esp32-c6-error-004.md) | 错误码 | esp32-c6 | RTOS 内核与并发：事件组与多任务同步 | ESP32-C6 错误码速查表：事件组与多任务同步（ESP32-C6-DevKitM-1 · R06-004） |
| [r06-esp32-c6-error-005.md](./r06-esp32-c6-error-005.md) | 错误码 | esp32-c6 | 中断优先级与响应：定时器更新与比较中断 | ESP32-C6 错误码速查表：定时器更新与比较中断（ESP32-C6-MINI-1 · R06-005） |
| [r06-esp32-c6-error-006.md](./r06-esp32-c6-error-006.md) | 错误码 | esp32-c6 | 时钟树与定时源：看门狗时钟 LSI 偏差 | ESP32-C6 错误码速查表：看门狗时钟 LSI 偏差（ESP32-C6-WROOM-1-N8 · R06-006） |
| [r06-esp32-c6-error-007.md](./r06-esp32-c6-error-007.md) | 错误码 | esp32-c6 | 看门狗与复位安全：看门狗超时与 LSI 公差 | ESP32-C6 错误码速查表：看门狗超时与 LSI 公差（ESP32-C6-DevKitC-1 · R06-007） |
| [r06-esp32-c6-error-008.md](./r06-esp32-c6-error-008.md) | 错误码 | esp32-c6 | 调度与实时性：看门狗与调度健康监控 | ESP32-C6 错误码速查表：看门狗与调度健康监控（ESP32-C6-WROOM-1 · R06-008） |
| [r06-esp32-c6-api-001.md](./r06-esp32-c6-api-001.md) | API 对照 | esp32-c6 | 调度与实时性：任务周期抖动测量方法 | ESP32-C6 API 对照速查表：任务周期抖动测量方法（ESP32-C6-DevKitC-1 · R06-001） |
| [r06-esp32-c6-api-002.md](./r06-esp32-c6-api-002.md) | API 对照 | esp32-c6 | RTOS 内核与并发：RT-Thread 线程与 IPC | ESP32-C6 API 对照速查表：RT-Thread 线程与 IPC（ESP32-C6-WROOM-1 · R06-002） |
| [r06-esp32-c6-api-003.md](./r06-esp32-c6-api-003.md) | API 对照 | esp32-c6 | 中断优先级与响应：Guru Meditation/异常与故障现场定位 | ESP32-C6 API 对照速查表：Guru Meditation/异常与故障现场定位（ESP32-C6-DevKitM-1 · R06-003） |
| [r06-esp32-c6-api-004.md](./r06-esp32-c6-api-004.md) | API 对照 | esp32-c6 | 时钟树与定时源：外部 32.768 kHz 晶振 | ESP32-C6 API 对照速查表：外部 32.768 kHz 晶振（ESP32-C6-MINI-1 · R06-004） |
| [r06-esp32-c6-api-005.md](./r06-esp32-c6-api-005.md) | API 对照 | esp32-c6 | 看门狗与复位安全：看门狗与 Bootloader 交接 | ESP32-C6 API 对照速查表：看门狗与 Bootloader 交接（ESP32-C6-WROOM-1-N8 · R06-005） |
| [r06-esp32-c6-api-006.md](./r06-esp32-c6-api-006.md) | API 对照 | esp32-c6 | 调度与实时性：优先级天花板协议 | ESP32-C6 API 对照速查表：优先级天花板协议（ESP32-C6-DevKitC-1 · R06-006） |
| [r06-esp32-c6-api-007.md](./r06-esp32-c6-api-007.md) | API 对照 | esp32-c6 | RTOS 内核与并发：RTOS 中断安全 API 规则 | ESP32-C6 API 对照速查表：RTOS 中断安全 API 规则（ESP32-C6-WROOM-1 · R06-007） |
| [r06-esp32-c6-api-008.md](./r06-esp32-c6-api-008.md) | API 对照 | esp32-c6 | 中断优先级与响应：中断控制器优先级与抢占 | ESP32-C6 API 对照速查表：中断控制器优先级与抢占（ESP32-C6-DevKitM-1 · R06-008） |
| [r06-esp32-c6-api-009.md](./r06-esp32-c6-api-009.md) | API 对照 | esp32-c6 | 时钟树与定时源：PLL 倍频与分频配置 | ESP32-C6 API 对照速查表：PLL 倍频与分频配置（ESP32-C6-MINI-1 · R06-009） |
| [r06-esp32-c6-porting-001.md](./r06-esp32-c6-porting-001.md) | 移植/验证 | esp32-c6 | 调度与实时性：固定优先级抢占与时间片 | ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——固定优先级抢占与时间片（ESP32 classic → ESP32-C6 · R06-001） |
| [r06-esp32-c6-porting-002.md](./r06-esp32-c6-porting-002.md) | 移植/验证 | esp32-c6 | RTOS 内核与并发：单核任务优先级与抢占配置 | ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——单核任务优先级与抢占配置（ESP32-C3 → ESP32-C6 · R06-002） |
| [r06-esp32-c6-porting-003.md](./r06-esp32-c6-porting-003.md) | 移植/验证 | esp32-c6 | 中断优先级与响应：多核中断分发与亲和 | ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——多核中断分发与亲和（ESP32 classic → ESP32-C6 · R06-003） |
| [r06-esp32-c6-porting-004.md](./r06-esp32-c6-porting-004.md) | 移植/验证 | esp32-c6 | 时钟树与定时源：CPU 动态调频与电源管理（esp_pm） | ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——CPU 动态调频与电源管理（esp_pm）（ESP32-S2 → ESP32-C6 · R06-004） |
| [r06-esp32-c6-porting-005.md](./r06-esp32-c6-porting-005.md) | 移植/验证 | esp32-c6 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——8051 WDT_CONTR 喂狗（ESP32-C3 → ESP32-C6 · R06-005） |
| [r06-esp32-c6-porting-006.md](./r06-esp32-c6-porting-006.md) | 移植/验证 | esp32-c6 | 调度与实时性：中断分配与多核负载隔离 | ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——中断分配与多核负载隔离（ESP32 classic → ESP32-C6 · R06-006） |
| [r06-esp32-classic-pinout-001.md](./r06-esp32-classic-pinout-001.md) | 引脚映射 | esp32-classic | 时钟树与定时源：定时器时钟与 PWM 频率 | ESP32 classic 引脚映射速查表：定时器时钟与 PWM 频率（ESP32-WROOM-32E · R06-001） |
| [r06-esp32-classic-pinout-002.md](./r06-esp32-classic-pinout-002.md) | 引脚映射 | esp32-classic | 看门狗与复位安全：看门狗熔丝与选项字节 | ESP32 classic 引脚映射速查表：看门狗熔丝与选项字节（ESP32-WROVER-E · R06-002） |
| [r06-esp32-classic-pinout-003.md](./r06-esp32-classic-pinout-003.md) | 引脚映射 | esp32-classic | 调度与实时性：抢占式调度与时间片 | ESP32 classic 引脚映射速查表：抢占式调度与时间片（ESP32-DevKitC V4 · R06-003） |
| [r06-esp32-classic-pinout-004.md](./r06-esp32-classic-pinout-004.md) | 引脚映射 | esp32-classic | RTOS 内核与并发：静态创建任务与内存预算 | ESP32 classic 引脚映射速查表：静态创建任务与内存预算（ESP32-PICO-D4 · R06-004） |
| [r06-esp32-classic-pinout-005.md](./r06-esp32-classic-pinout-005.md) | 引脚映射 | esp32-classic | 中断优先级与响应：中断延迟测量与抖动 | ESP32 classic 引脚映射速查表：中断延迟测量与抖动（ESP32-WROOM-32UE · R06-005） |
| [r06-esp32-classic-pinout-006.md](./r06-esp32-classic-pinout-006.md) | 引脚映射 | esp32-classic | 时钟树与定时源：系统节拍定时器时钟与重载值 | ESP32 classic 引脚映射速查表：系统节拍定时器时钟与重载值（ESP32-WROOM-32E · R06-006） |
| [r06-esp32-classic-pinout-007.md](./r06-esp32-classic-pinout-007.md) | 引脚映射 | esp32-classic | 看门狗与复位安全：RTC 看门狗与深睡 | ESP32 classic 引脚映射速查表：RTC 看门狗与深睡（ESP32-WROVER-E · R06-007） |
| [r06-esp32-classic-pinout-008.md](./r06-esp32-classic-pinout-008.md) | 引脚映射 | esp32-classic | 调度与实时性：上下文切换时间测量 | ESP32 classic 引脚映射速查表：上下文切换时间测量（ESP32-DevKitC V4 · R06-008） |
| [r06-esp32-classic-pinout-009.md](./r06-esp32-classic-pinout-009.md) | 引脚映射 | esp32-classic | RTOS 内核与并发：递归互斥量与临界区 | ESP32 classic 引脚映射速查表：递归互斥量与临界区（ESP32-PICO-D4 · R06-009） |
| [r06-esp32-classic-pinout-010.md](./r06-esp32-classic-pinout-010.md) | 引脚映射 | esp32-classic | 中断优先级与响应：GPIO 中断去抖与清除 | ESP32 classic 引脚映射速查表：GPIO 中断去抖与清除（ESP32-WROOM-32UE · R06-010） |
| [r06-esp32-classic-pinout-011.md](./r06-esp32-classic-pinout-011.md) | 引脚映射 | esp32-classic | 时钟树与定时源：RTC/LP 定时器时钟源 | ESP32 classic 引脚映射速查表：RTC/LP 定时器时钟源（ESP32-WROOM-32E · R06-011） |
| [r06-esp32-classic-pinout-012.md](./r06-esp32-classic-pinout-012.md) | 引脚映射 | esp32-classic | 看门狗与复位安全：外部看门狗监控芯片 | ESP32 classic 引脚映射速查表：外部看门狗监控芯片（ESP32-WROVER-E · R06-012） |
| [r06-esp32-classic-periph-001.md](./r06-esp32-classic-periph-001.md) | 外设/寄存器 | esp32-classic | 看门狗与复位安全：看门狗复位标志与原因 | ESP32 classic 外设/寄存器速查表：看门狗复位标志与原因（ESP32-WROVER-E · R06-001） |
| [r06-esp32-classic-periph-002.md](./r06-esp32-classic-periph-002.md) | 外设/寄存器 | esp32-classic | 调度与实时性：CPU 负载与空闲任务统计 | ESP32 classic 外设/寄存器速查表：CPU 负载与空闲任务统计（ESP32-DevKitC V4 · R06-002） |
| [r06-esp32-classic-periph-003.md](./r06-esp32-classic-periph-003.md) | 外设/寄存器 | esp32-classic | RTOS 内核与并发：事件组与多任务同步 | ESP32 classic 外设/寄存器速查表：事件组与多任务同步（ESP32-PICO-D4 · R06-003） |
| [r06-esp32-classic-periph-004.md](./r06-esp32-classic-periph-004.md) | 外设/寄存器 | esp32-classic | 中断优先级与响应：定时器更新与比较中断 | ESP32 classic 外设/寄存器速查表：定时器更新与比较中断（ESP32-WROOM-32UE · R06-004） |
| [r06-esp32-classic-periph-005.md](./r06-esp32-classic-periph-005.md) | 外设/寄存器 | esp32-classic | 时钟树与定时源：看门狗时钟 LSI 偏差 | ESP32 classic 外设/寄存器速查表：看门狗时钟 LSI 偏差（ESP32-WROOM-32E · R06-005） |
| [r06-esp32-classic-periph-006.md](./r06-esp32-classic-periph-006.md) | 外设/寄存器 | esp32-classic | 看门狗与复位安全：看门狗超时与 LSI 公差 | ESP32 classic 外设/寄存器速查表：看门狗超时与 LSI 公差（ESP32-WROVER-E · R06-006） |
| [r06-esp32-classic-periph-007.md](./r06-esp32-classic-periph-007.md) | 外设/寄存器 | esp32-classic | 调度与实时性：看门狗与调度健康监控 | ESP32 classic 外设/寄存器速查表：看门狗与调度健康监控（ESP32-DevKitC V4 · R06-007） |
| [r06-esp32-classic-periph-008.md](./r06-esp32-classic-periph-008.md) | 外设/寄存器 | esp32-classic | RTOS 内核与并发：Tickless Idle 低功耗节拍 | ESP32 classic 外设/寄存器速查表：Tickless Idle 低功耗节拍（ESP32-PICO-D4 · R06-008） |
| [r06-esp32-classic-periph-009.md](./r06-esp32-classic-periph-009.md) | 外设/寄存器 | esp32-classic | 中断优先级与响应：中断亲和性与多核分发 | ESP32 classic 外设/寄存器速查表：中断亲和性与多核分发（ESP32-WROOM-32UE · R06-009） |
| [r06-esp32-classic-periph-010.md](./r06-esp32-classic-periph-010.md) | 外设/寄存器 | esp32-classic | 时钟树与定时源：时钟门控与外设使能 | ESP32 classic 外设/寄存器速查表：时钟门控与外设使能（ESP32-WROOM-32E · R06-010） |
| [r06-esp32-classic-periph-011.md](./r06-esp32-classic-periph-011.md) | 外设/寄存器 | esp32-classic | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | ESP32 classic 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（ESP32-WROVER-E · R06-011） |
| [r06-esp32-classic-periph-012.md](./r06-esp32-classic-periph-012.md) | 外设/寄存器 | esp32-classic | 调度与实时性：优先级与绑核实验方法 | ESP32 classic 外设/寄存器速查表：优先级与绑核实验方法（ESP32-DevKitC V4 · R06-012） |
| [r06-esp32-classic-wiring-001.md](./r06-esp32-classic-wiring-001.md) | 模块接线 | esp32-classic | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | ESP32 classic 模块接线速查表：独立看门狗 IWDG 超时计算（ESP32-DevKitC V4 · R06-001） |
| [r06-esp32-classic-wiring-002.md](./r06-esp32-classic-wiring-002.md) | 模块接线 | esp32-classic | 调度与实时性：优先级调度与就绪队列 | ESP32 classic 模块接线速查表：优先级调度与就绪队列（ESP32-PICO-D4 · R06-002） |
| [r06-esp32-classic-wiring-003.md](./r06-esp32-classic-wiring-003.md) | 模块接线 | esp32-classic | RTOS 内核与并发：任务栈大小与高水位线 | ESP32 classic 模块接线速查表：任务栈大小与高水位线（ESP32-WROOM-32UE · R06-003） |
| [r06-esp32-classic-wiring-004.md](./r06-esp32-classic-wiring-004.md) | 模块接线 | esp32-classic | 中断优先级与响应：中断嵌套与中断级别屏蔽 | ESP32 classic 模块接线速查表：中断嵌套与中断级别屏蔽（ESP32-WROOM-32E · R06-004） |
| [r06-esp32-classic-wiring-005.md](./r06-esp32-classic-wiring-005.md) | 模块接线 | esp32-classic | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | ESP32 classic 模块接线速查表：RTC 时钟源 LSE 与 LSI 校准（ESP32-WROVER-E · R06-005） |
| [r06-esp32-classic-wiring-006.md](./r06-esp32-classic-wiring-006.md) | 模块接线 | esp32-classic | 看门狗与复位安全：看门狗复位标志与原因 | ESP32 classic 模块接线速查表：看门狗复位标志与原因（ESP32-DevKitC V4 · R06-006） |
| [r06-esp32-classic-wiring-007.md](./r06-esp32-classic-wiring-007.md) | 模块接线 | esp32-classic | 调度与实时性：CPU 负载与空闲任务统计 | ESP32 classic 模块接线速查表：CPU 负载与空闲任务统计（ESP32-PICO-D4 · R06-007） |
| [r06-esp32-classic-toolchain-001.md](./r06-esp32-classic-toolchain-001.md) | 工具链命令 | esp32-classic | RTOS 内核与并发：空闲任务与空闲钩子 | ESP32 classic 工具链命令速查表：空闲任务与空闲钩子（ESP32-PICO-D4 · R06-001） |
| [r06-esp32-classic-toolchain-002.md](./r06-esp32-classic-toolchain-002.md) | 工具链命令 | esp32-classic | 中断优先级与响应：软件中断/异常与任务切换机制 | ESP32 classic 工具链命令速查表：软件中断/异常与任务切换机制（ESP32-WROOM-32UE · R06-002） |
| [r06-esp32-classic-toolchain-003.md](./r06-esp32-classic-toolchain-003.md) | 工具链命令 | esp32-classic | 时钟树与定时源：双核时钟域与门控 | ESP32 classic 工具链命令速查表：双核时钟域与门控（ESP32-WROOM-32E · R06-003） |
| [r06-esp32-classic-toolchain-004.md](./r06-esp32-classic-toolchain-004.md) | 工具链命令 | esp32-classic | 看门狗与复位安全：看门狗状态查询与复位原因 | ESP32 classic 工具链命令速查表：看门狗状态查询与复位原因（ESP32-WROVER-E · R06-004） |
| [r06-esp32-classic-toolchain-005.md](./r06-esp32-classic-toolchain-005.md) | 工具链命令 | esp32-classic | 调度与实时性：任务绑核与中断亲和 | ESP32 classic 工具链命令速查表：任务绑核与中断亲和（ESP32-DevKitC V4 · R06-005） |
| [r06-esp32-classic-toolchain-006.md](./r06-esp32-classic-toolchain-006.md) | 工具链命令 | esp32-classic | RTOS 内核与并发：Zephyr 线程与 k_sem | ESP32 classic 工具链命令速查表：Zephyr 线程与 k_sem（ESP32-PICO-D4 · R06-006） |
| [r06-esp32-classic-toolchain-007.md](./r06-esp32-classic-toolchain-007.md) | 工具链命令 | esp32-classic | 中断优先级与响应：中断优先级反转与屏蔽 | ESP32 classic 工具链命令速查表：中断优先级反转与屏蔽（ESP32-WROOM-32UE · R06-007） |
| [r06-esp32-classic-toolchain-008.md](./r06-esp32-classic-toolchain-008.md) | 工具链命令 | esp32-classic | 时钟树与定时源：RTC 日历与闹钟唤醒 | ESP32 classic 工具链命令速查表：RTC 日历与闹钟唤醒（ESP32-WROOM-32E · R06-008） |
| [r06-esp32-classic-toolchain-009.md](./r06-esp32-classic-toolchain-009.md) | 工具链命令 | esp32-classic | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | ESP32 classic 工具链命令速查表：RP2040 WATCHDOG 寄存器（ESP32-WROVER-E · R06-009） |
| [r06-esp32-classic-error-001.md](./r06-esp32-classic-error-001.md) | 错误码 | esp32-classic | 中断优先级与响应：CLIC/PLIC 中断控制器与中断矩阵 | ESP32 classic 错误码速查表：CLIC/PLIC 中断控制器与中断矩阵（ESP32-WROOM-32UE · R06-001） |
| [r06-esp32-classic-error-002.md](./r06-esp32-classic-error-002.md) | 错误码 | esp32-classic | 时钟树与定时源：esp_timer/RTC 时基与 GPTimer 对照 | ESP32 classic 错误码速查表：esp_timer/RTC 时基与 GPTimer 对照（ESP32-WROOM-32E · R06-002） |
| [r06-esp32-classic-error-003.md](./r06-esp32-classic-error-003.md) | 错误码 | esp32-classic | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | ESP32 classic 错误码速查表：MSP430 WDT_A 间隔模式（ESP32-WROVER-E · R06-003） |
| [r06-esp32-classic-error-004.md](./r06-esp32-classic-error-004.md) | 错误码 | esp32-classic | 调度与实时性：任务周期抖动测量方法 | ESP32 classic 错误码速查表：任务周期抖动测量方法（ESP32-DevKitC V4 · R06-004） |
| [r06-esp32-classic-error-005.md](./r06-esp32-classic-error-005.md) | 错误码 | esp32-classic | RTOS 内核与并发：RT-Thread 线程与 IPC | ESP32 classic 错误码速查表：RT-Thread 线程与 IPC（ESP32-PICO-D4 · R06-005） |
| [r06-esp32-classic-error-006.md](./r06-esp32-classic-error-006.md) | 错误码 | esp32-classic | 中断优先级与响应：Guru Meditation/异常与故障现场定位 | ESP32 classic 错误码速查表：Guru Meditation/异常与故障现场定位（ESP32-WROOM-32UE · R06-006） |
| [r06-esp32-classic-error-007.md](./r06-esp32-classic-error-007.md) | 错误码 | esp32-classic | 时钟树与定时源：外部 32.768 kHz 晶振 | ESP32 classic 错误码速查表：外部 32.768 kHz 晶振（ESP32-WROOM-32E · R06-007） |
| [r06-esp32-classic-api-001.md](./r06-esp32-classic-api-001.md) | API 对照 | esp32-classic | 调度与实时性：调度追踪与运行统计 | ESP32 classic API 对照速查表：调度追踪与运行统计（ESP32-WROOM-32E · R06-001） |
| [r06-esp32-classic-api-002.md](./r06-esp32-classic-api-002.md) | API 对照 | esp32-classic | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | ESP32 classic API 对照速查表：FreeRTOS 任务创建与优先级（ESP32-WROVER-E · R06-002） |
| [r06-esp32-classic-api-003.md](./r06-esp32-classic-api-003.md) | API 对照 | esp32-classic | 中断优先级与响应：中断级别与优先级配置 | ESP32 classic API 对照速查表：中断级别与优先级配置（ESP32-DevKitC V4 · R06-003） |
| [r06-esp32-classic-api-004.md](./r06-esp32-classic-api-004.md) | API 对照 | esp32-classic | 时钟树与定时源：CPU/APB 时钟与定时器时钟换算 | ESP32 classic API 对照速查表：CPU/APB 时钟与定时器时钟换算（ESP32-PICO-D4 · R06-004） |
| [r06-esp32-classic-api-005.md](./r06-esp32-classic-api-005.md) | API 对照 | esp32-classic | 看门狗与复位安全：中断看门狗 IWDT | ESP32 classic API 对照速查表：中断看门狗 IWDT（ESP32-WROOM-32UE · R06-005） |
| [r06-esp32-classic-api-006.md](./r06-esp32-classic-api-006.md) | API 对照 | esp32-classic | 调度与实时性：优先级反转与继承 | ESP32 classic API 对照速查表：优先级反转与继承（ESP32-WROOM-32E · R06-006） |
| [r06-esp32-classic-api-007.md](./r06-esp32-classic-api-007.md) | API 对照 | esp32-classic | RTOS 内核与并发：互斥量与优先级继承 | ESP32 classic API 对照速查表：互斥量与优先级继承（ESP32-WROVER-E · R06-007） |
| [r06-esp32-classic-porting-001.md](./r06-esp32-classic-porting-001.md) | 移植/验证 | esp32-classic | 时钟树与定时源：PLL 倍频与分频配置 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——PLL 倍频与分频配置（ESP32-S3 → ESP32 classic · R06-001） |
| [r06-esp32-classic-porting-002.md](./r06-esp32-classic-porting-002.md) | 移植/验证 | esp32-classic | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——任务看门狗 TWDT 与喂狗（RP2040 → ESP32 classic · R06-002） |
| [r06-esp32-classic-porting-003.md](./r06-esp32-classic-porting-003.md) | 移植/验证 | esp32-classic | 调度与实时性：最早截止优先 EDF | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——最早截止优先 EDF（STM32F4 → ESP32 classic · R06-003） |
| [r06-esp32-classic-porting-004.md](./r06-esp32-classic-porting-004.md) | 移植/验证 | esp32-classic | RTOS 内核与并发：二值信号量与计数信号量 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——二值信号量与计数信号量（ESP32-S3 → ESP32 classic · R06-004） |
| [r06-esp32-classic-porting-005.md](./r06-esp32-classic-porting-005.md) | 移植/验证 | esp32-classic | 中断优先级与响应：向量表/中断矩阵与 Bootloader 跳转 | ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——向量表/中断矩阵与 Bootloader 跳转（ESP32-S2 → ESP32 classic · R06-005） |
| [r06-esp32-classic-porting-006.md](./r06-esp32-classic-porting-006.md) | 移植/验证 | esp32-classic | 时钟树与定时源：时钟失效检测与安全切换 | ESP32 classic 移植/验证速查表：从 ESP32-C6 迁到 ESP32 classic——时钟失效检测与安全切换（ESP32-C6 → ESP32 classic · R06-006） |
| [r06-esp32-cross-pinout-001.md](./r06-esp32-cross-pinout-001.md) | 引脚映射 | esp32-cross | RTOS 内核与并发：静态并发模型与状态机对照 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：静态并发模型与状态机对照（ESP32 classic ↔ ESP32-S2 · R06-001） |
| [r06-esp32-cross-pinout-002.md](./r06-esp32-cross-pinout-002.md) | 引脚映射 | esp32-cross | 中断优先级与响应：共享中断与中断风暴 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：共享中断与中断风暴（ESP32 classic ↔ ESP32-S3 · R06-002） |
| [r06-esp32-cross-pinout-003.md](./r06-esp32-cross-pinout-003.md) | 引脚映射 | esp32-cross | 时钟树与定时源：时钟树初始化顺序与回读 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：时钟树初始化顺序与回读（ESP32 classic ↔ ESP32-C3 · R06-003） |
| [r06-esp32-cross-pinout-004.md](./r06-esp32-cross-pinout-004.md) | 引脚映射 | esp32-cross | 看门狗与复位安全：看门狗启动与关闭顺序 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：看门狗启动与关闭顺序（ESP32 classic ↔ ESP32-C6 · R06-004） |
| [r06-esp32-cross-pinout-005.md](./r06-esp32-cross-pinout-005.md) | 引脚映射 | esp32-cross | 调度与实时性：死锁与锁顺序 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：死锁与锁顺序（ESP32-S2 ↔ ESP32-S3 · R06-005） |
| [r06-esp32-cross-pinout-006.md](./r06-esp32-cross-pinout-006.md) | 引脚映射 | esp32-cross | RTOS 内核与并发：RTOS 运行统计与追踪 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 引脚映射速查表：RTOS 运行统计与追踪（ESP32-S2 ↔ ESP32-C3 · R06-006） |
| [r06-esp32-cross-periph-001.md](./r06-esp32-cross-periph-001.md) | 外设/寄存器 | esp32-cross | 调度与实时性：优先级调度与就绪队列 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：优先级调度与就绪队列（ESP32 classic ↔ ESP32-C3 · R06-001） |
| [r06-esp32-cross-periph-002.md](./r06-esp32-cross-periph-002.md) | 外设/寄存器 | esp32-cross | RTOS 内核与并发：任务栈大小与高水位线 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：任务栈大小与高水位线（ESP32 classic ↔ ESP32-C6 · R06-002） |
| [r06-esp32-cross-periph-003.md](./r06-esp32-cross-periph-003.md) | 外设/寄存器 | esp32-cross | 中断优先级与响应：中断嵌套与优先级屏蔽 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：中断嵌套与优先级屏蔽（ESP32-S2 ↔ ESP32-S3 · R06-003） |
| [r06-esp32-cross-periph-004.md](./r06-esp32-cross-periph-004.md) | 外设/寄存器 | esp32-cross | 时钟树与定时源：RTC 时钟源与低频时钟校准 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：RTC 时钟源与低频时钟校准（ESP32-S2 ↔ ESP32-C3 · R06-004） |
| [r06-esp32-cross-periph-005.md](./r06-esp32-cross-periph-005.md) | 外设/寄存器 | esp32-cross | 看门狗与复位安全：看门狗复位标志与原因 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：看门狗复位标志与原因（ESP32-S2 ↔ ESP32-C6 · R06-005） |
| [r06-esp32-cross-periph-006.md](./r06-esp32-cross-periph-006.md) | 外设/寄存器 | esp32-cross | 调度与实时性：CPU 负载与空闲任务统计 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 外设/寄存器速查表：CPU 负载与空闲任务统计（ESP32-S3 ↔ ESP32-C3 · R06-006） |
| [r06-esp32-cross-wiring-001.md](./r06-esp32-cross-wiring-001.md) | 模块接线 | esp32-cross | 中断优先级与响应：多核中断分发与亲和 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：多核中断分发与亲和（ESP32-S2 ↔ ESP32-S3 · R06-001） |
| [r06-esp32-cross-wiring-002.md](./r06-esp32-cross-wiring-002.md) | 模块接线 | esp32-cross | 时钟树与定时源：动态频率与睡眠模式功耗权衡 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：动态频率与睡眠模式功耗权衡（ESP32-S2 ↔ ESP32-C3 · R06-002） |
| [r06-esp32-cross-wiring-003.md](./r06-esp32-cross-wiring-003.md) | 模块接线 | esp32-cross | 看门狗与复位安全：看门狗控制寄存器喂狗 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：看门狗控制寄存器喂狗（ESP32-S2 ↔ ESP32-C6 · R06-003） |
| [r06-esp32-cross-toolchain-001.md](./r06-esp32-cross-toolchain-001.md) | 工具链命令 | esp32-cross | 中断优先级与响应：抢占与子优先级配置 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 工具链命令速查表：抢占与子优先级配置（ESP32-S2 ↔ ESP32-C6 · R06-001） |
| [r06-esp32-cross-toolchain-002.md](./r06-esp32-cross-toolchain-002.md) | 工具链命令 | esp32-cross | 时钟树与定时源：总线分频与定时器时钟换算 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：总线分频与定时器时钟换算（ESP32-S3 ↔ ESP32-C3 · R06-002） |
| [r06-esp32-cross-toolchain-003.md](./r06-esp32-cross-toolchain-003.md) | 工具链命令 | esp32-cross | 看门狗与复位安全：中断看门狗与关中断检测 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 工具链命令速查表：中断看门狗与关中断检测（ESP32-S3 ↔ ESP32-C6 · R06-003） |
| [r06-esp32-cross-toolchain-004.md](./r06-esp32-cross-toolchain-004.md) | 工具链命令 | esp32-cross | 调度与实时性：优先级反转与继承 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：优先级反转与继承（ESP32-C3 ↔ ESP32-C6 · R06-004） |
| [r06-esp32-cross-error-001.md](./r06-esp32-cross-error-001.md) | 错误码 | esp32-cross | 调度与实时性：死锁与锁顺序 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：死锁与锁顺序（ESP32-S3 ↔ ESP32-C6 · R06-001） |
| [r06-esp32-cross-error-002.md](./r06-esp32-cross-error-002.md) | 错误码 | esp32-cross | RTOS 内核与并发：RTOS 运行统计与追踪 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 错误码速查表：RTOS 运行统计与追踪（ESP32-C3 ↔ ESP32-C6 · R06-002） |
| [r06-esp32-cross-error-003.md](./r06-esp32-cross-error-003.md) | 错误码 | esp32-cross | 中断优先级与响应：中断向量命名与启动文件 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 错误码速查表：中断向量命名与启动文件（ESP32 classic ↔ ESP32-S2 · R06-003） |
| [r06-esp32-cross-error-004.md](./r06-esp32-cross-error-004.md) | 错误码 | esp32-cross | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 错误码速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ ESP32-S3 · R06-004） |
| [r06-esp32-cross-api-001.md](./r06-esp32-cross-api-001.md) | API 对照 | esp32-cross | 时钟树与定时源：时钟失效检测与安全切换 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 API 对照速查表：时钟失效检测与安全切换（ESP32 classic ↔ ESP32-S2 · R06-001） |
| [r06-esp32-cross-api-002.md](./r06-esp32-cross-api-002.md) | API 对照 | esp32-cross | 看门狗与复位安全：看门狗与调试冻结 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 API 对照速查表：看门狗与调试冻结（ESP32 classic ↔ ESP32-S3 · R06-002） |
| [r06-esp32-cross-api-003.md](./r06-esp32-cross-api-003.md) | API 对照 | esp32-cross | 调度与实时性：抖动测量与周期抖动 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 API 对照速查表：抖动测量与周期抖动（ESP32 classic ↔ ESP32-C3 · R06-003） |
| [r06-esp32-cross-api-004.md](./r06-esp32-cross-api-004.md) | API 对照 | esp32-cross | RTOS 内核与并发：流缓冲区与消息缓冲区 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 API 对照速查表：流缓冲区与消息缓冲区（ESP32 classic ↔ ESP32-C6 · R06-004） |
| [r06-esp32-cross-porting-001.md](./r06-esp32-cross-porting-001.md) | 移植/验证 | esp32-cross | 中断优先级与响应：定时器更新与比较中断 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——定时器更新与比较中断（R06-001） |
| [r06-esp32-cross-porting-002.md](./r06-esp32-cross-porting-002.md) | 移植/验证 | esp32-cross | 时钟树与定时源：看门狗独立时钟偏差 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——看门狗独立时钟偏差（R06-002） |
| [r06-esp32-cross-porting-003.md](./r06-esp32-cross-porting-003.md) | 移植/验证 | esp32-cross | 看门狗与复位安全：看门狗超时与低频时钟公差 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——看门狗超时与低频时钟公差（R06-003） |
| [r06-esp32-others-pinout-001.md](./r06-esp32-others-pinout-001.md) | 引脚映射 | esp32-others | RTOS 内核与并发：递归互斥量与临界区 | ESP32-C2 引脚映射速查表：递归互斥量与临界区（ESP32-C2-DevKitM-1 · R06-001） |
| [r06-esp32-others-pinout-002.md](./r06-esp32-others-pinout-002.md) | 引脚映射 | esp32-others | 中断优先级与响应：GPIO 中断去抖与清除 | ESP32-C5 引脚映射速查表：GPIO 中断去抖与清除（ESP32-C5-DevKitC-1 · R06-002） |
| [r06-esp32-others-pinout-003.md](./r06-esp32-others-pinout-003.md) | 引脚映射 | esp32-others | 时钟树与定时源：RTC/LP 定时器时钟源 | ESP32-C61 引脚映射速查表：RTC/LP 定时器时钟源（ESP32-C61-DevKitC-1 · R06-003） |
| [r06-esp32-others-pinout-004.md](./r06-esp32-others-pinout-004.md) | 引脚映射 | esp32-others | 看门狗与复位安全：外部看门狗监控芯片 | ESP32-H2 引脚映射速查表：外部看门狗监控芯片（ESP32-H2-DevKitM-1 · R06-004） |
| [r06-esp32-others-pinout-005.md](./r06-esp32-others-pinout-005.md) | 引脚映射 | esp32-others | 调度与实时性：事件驱动任务拆分 | ESP32-P4 引脚映射速查表：事件驱动任务拆分（ESP32-P4-Function-EV-Board · R06-005） |
| [r06-esp32-others-pinout-006.md](./r06-esp32-others-pinout-006.md) | 引脚映射 | esp32-others | RTOS 内核与并发：空闲任务与空闲钩子 | ESP32-C2 引脚映射速查表：空闲任务与空闲钩子（ESP32-C2-DevKitM-1 · R06-006） |
| [r06-esp32-others-pinout-007.md](./r06-esp32-others-pinout-007.md) | 引脚映射 | esp32-others | 中断优先级与响应：软件中断/异常与任务切换机制 | ESP32-C5 引脚映射速查表：软件中断/异常与任务切换机制（ESP32-C5-DevKitC-1 · R06-007） |
| [r06-esp32-others-pinout-008.md](./r06-esp32-others-pinout-008.md) | 引脚映射 | esp32-others | 时钟树与定时源：多时钟域与外设门控（按型号） | ESP32-C61 引脚映射速查表：多时钟域与外设门控（按型号）（ESP32-C61-DevKitC-1 · R06-008） |
| [r06-esp32-others-pinout-009.md](./r06-esp32-others-pinout-009.md) | 引脚映射 | esp32-others | 看门狗与复位安全：看门狗状态查询与复位原因 | ESP32-H2 引脚映射速查表：看门狗状态查询与复位原因（ESP32-H2-DevKitM-1 · R06-009） |
| [r06-esp32-others-pinout-010.md](./r06-esp32-others-pinout-010.md) | 引脚映射 | esp32-others | 调度与实时性：任务绑核与中断亲和 | ESP32-P4 引脚映射速查表：任务绑核与中断亲和（ESP32-P4-Function-EV-Board · R06-010） |
| [r06-esp32-others-pinout-011.md](./r06-esp32-others-pinout-011.md) | 引脚映射 | esp32-others | RTOS 内核与并发：Zephyr 线程与 k_sem | ESP32-C2 引脚映射速查表：Zephyr 线程与 k_sem（ESP32-C2-DevKitM-1 · R06-011） |
| [r06-esp32-others-pinout-012.md](./r06-esp32-others-pinout-012.md) | 引脚映射 | esp32-others | 中断优先级与响应：中断优先级反转与屏蔽 | ESP32-C5 引脚映射速查表：中断优先级反转与屏蔽（ESP32-C5-DevKitC-1 · R06-012） |
| [r06-esp32-others-pinout-013.md](./r06-esp32-others-pinout-013.md) | 引脚映射 | esp32-others | 时钟树与定时源：RTC 日历与闹钟唤醒 | ESP32-C61 引脚映射速查表：RTC 日历与闹钟唤醒（ESP32-C61-DevKitC-1 · R06-013） |
| [r06-esp32-others-pinout-014.md](./r06-esp32-others-pinout-014.md) | 引脚映射 | esp32-others | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | ESP32-H2 引脚映射速查表：RP2040 WATCHDOG 寄存器（ESP32-H2-DevKitM-1 · R06-014） |
| [r06-esp32-others-pinout-015.md](./r06-esp32-others-pinout-015.md) | 引脚映射 | esp32-others | 调度与实时性：栈水位与任务栈规划 | ESP32-P4 引脚映射速查表：栈水位与任务栈规划（ESP32-P4-Function-EV-Board · R06-015） |
| [r06-esp32-others-pinout-016.md](./r06-esp32-others-pinout-016.md) | 引脚映射 | esp32-others | RTOS 内核与并发：RTOS 任务看门狗集成 | ESP32-C2 引脚映射速查表：RTOS 任务看门狗集成（ESP32-C2-DevKitM-1 · R06-016） |
| [r06-esp32-others-pinout-017.md](./r06-esp32-others-pinout-017.md) | 引脚映射 | esp32-others | 中断优先级与响应：按键中断与任务通知 | ESP32-C5 引脚映射速查表：按键中断与任务通知（ESP32-C5-DevKitC-1 · R06-017） |
| [r06-esp32-others-pinout-018.md](./r06-esp32-others-pinout-018.md) | 引脚映射 | esp32-others | 时钟树与定时源：时钟故障与复位标志 | ESP32-C61 引脚映射速查表：时钟故障与复位标志（ESP32-C61-DevKitC-1 · R06-018） |
| [r06-esp32-others-periph-001.md](./r06-esp32-others-periph-001.md) | 外设/寄存器 | esp32-others | 中断优先级与响应：定时器更新与比较中断 | ESP32-C5 外设/寄存器速查表：定时器更新与比较中断（ESP32-C5-DevKitC-1 · R06-001） |
| [r06-esp32-others-periph-002.md](./r06-esp32-others-periph-002.md) | 外设/寄存器 | esp32-others | 时钟树与定时源：看门狗时钟 LSI 偏差 | ESP32-C61 外设/寄存器速查表：看门狗时钟 LSI 偏差（ESP32-C61-DevKitC-1 · R06-002） |
| [r06-esp32-others-periph-003.md](./r06-esp32-others-periph-003.md) | 外设/寄存器 | esp32-others | 看门狗与复位安全：看门狗超时与 LSI 公差 | ESP32-H2 外设/寄存器速查表：看门狗超时与 LSI 公差（ESP32-H2-DevKitM-1 · R06-003） |
| [r06-esp32-others-periph-004.md](./r06-esp32-others-periph-004.md) | 外设/寄存器 | esp32-others | 调度与实时性：看门狗与调度健康监控 | ESP32-P4 外设/寄存器速查表：看门狗与调度健康监控（ESP32-P4-Function-EV-Board · R06-004） |
| [r06-esp32-others-periph-005.md](./r06-esp32-others-periph-005.md) | 外设/寄存器 | esp32-others | RTOS 内核与并发：Tickless Idle 低功耗节拍 | ESP32-C2 外设/寄存器速查表：Tickless Idle 低功耗节拍（ESP32-C2-DevKitM-1 · R06-005） |
| [r06-esp32-others-periph-006.md](./r06-esp32-others-periph-006.md) | 外设/寄存器 | esp32-others | 中断优先级与响应：中断亲和性与多核分发 | ESP32-C5 外设/寄存器速查表：中断亲和性与多核分发（ESP32-C5-DevKitC-1 · R06-006） |
| [r06-esp32-others-periph-007.md](./r06-esp32-others-periph-007.md) | 外设/寄存器 | esp32-others | 时钟树与定时源：时钟门控与外设使能 | ESP32-C61 外设/寄存器速查表：时钟门控与外设使能（ESP32-C61-DevKitC-1 · R06-007） |
| [r06-esp32-others-periph-008.md](./r06-esp32-others-periph-008.md) | 外设/寄存器 | esp32-others | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | ESP32-H2 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（ESP32-H2-DevKitM-1 · R06-008） |
| [r06-esp32-others-periph-009.md](./r06-esp32-others-periph-009.md) | 外设/寄存器 | esp32-others | 调度与实时性：优先级与绑核实验方法 | ESP32-P4 外设/寄存器速查表：优先级与绑核实验方法（ESP32-P4-Function-EV-Board · R06-009） |
| [r06-esp32-others-periph-010.md](./r06-esp32-others-periph-010.md) | 外设/寄存器 | esp32-others | RTOS 内核与并发：RTIC 与 Embassy 静态并发模型 | ESP32-C2 外设/寄存器速查表：RTIC 与 Embassy 静态并发模型（ESP32-C2-DevKitM-1 · R06-010） |
| [r06-esp32-others-periph-011.md](./r06-esp32-others-periph-011.md) | 外设/寄存器 | esp32-others | 中断优先级与响应：共享中断与中断风暴 | ESP32-C5 外设/寄存器速查表：共享中断与中断风暴（ESP32-C5-DevKitC-1 · R06-011） |
| [r06-esp32-others-periph-012.md](./r06-esp32-others-periph-012.md) | 外设/寄存器 | esp32-others | 时钟树与定时源：时钟树初始化顺序与回读 | ESP32-C61 外设/寄存器速查表：时钟树初始化顺序与回读（ESP32-C61-DevKitC-1 · R06-012） |
| [r06-esp32-others-periph-013.md](./r06-esp32-others-periph-013.md) | 外设/寄存器 | esp32-others | 看门狗与复位安全：看门狗启动与关闭顺序 | ESP32-H2 外设/寄存器速查表：看门狗启动与关闭顺序（ESP32-H2-DevKitM-1 · R06-013） |
| [r06-esp32-others-periph-014.md](./r06-esp32-others-periph-014.md) | 外设/寄存器 | esp32-others | 调度与实时性：死锁与锁顺序 | ESP32-P4 外设/寄存器速查表：死锁与锁顺序（ESP32-P4-Function-EV-Board · R06-014） |
| [r06-esp32-others-periph-015.md](./r06-esp32-others-periph-015.md) | 外设/寄存器 | esp32-others | RTOS 内核与并发：RTOS 运行统计与追踪 | ESP32-C2 外设/寄存器速查表：RTOS 运行统计与追踪（ESP32-C2-DevKitM-1 · R06-015） |
| [r06-esp32-others-periph-016.md](./r06-esp32-others-periph-016.md) | 外设/寄存器 | esp32-others | 中断优先级与响应：中断向量命名与启动文件 | ESP32-C5 外设/寄存器速查表：中断向量命名与启动文件（ESP32-C5-DevKitC-1 · R06-016） |
| [r06-esp32-others-periph-017.md](./r06-esp32-others-periph-017.md) | 外设/寄存器 | esp32-others | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ESP32-C61 外设/寄存器速查表：外部晶振与内部 RC 时钟切换（ESP32-C61-DevKitC-1 · R06-017） |
| [r06-esp32-others-periph-018.md](./r06-esp32-others-periph-018.md) | 外设/寄存器 | esp32-others | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ESP32-H2 外设/寄存器速查表：窗口看门狗 WWDG 窗口（ESP32-H2-DevKitM-1 · R06-018） |
| [r06-esp32-others-wiring-001.md](./r06-esp32-others-wiring-001.md) | 模块接线 | esp32-others | 时钟树与定时源：CPU 主频档位与时钟源切换 | ESP32-C61 模块接线速查表：CPU 主频档位与时钟源切换（ESP32-C61-DevKitC-1 · R06-001） |
| [r06-esp32-others-wiring-002.md](./r06-esp32-others-wiring-002.md) | 模块接线 | esp32-others | 看门狗与复位安全：早期唤醒中断 EWI | ESP32-H2 模块接线速查表：早期唤醒中断 EWI（ESP32-H2-DevKitM-1 · R06-002） |
| [r06-esp32-others-wiring-003.md](./r06-esp32-others-wiring-003.md) | 模块接线 | esp32-others | 调度与实时性：任务周期与截止时间 | ESP32-P4 模块接线速查表：任务周期与截止时间（ESP32-P4-Function-EV-Board · R06-003） |
| [r06-esp32-others-wiring-004.md](./r06-esp32-others-wiring-004.md) | 模块接线 | esp32-others | RTOS 内核与并发：任务通知替代队列 | ESP32-C2 模块接线速查表：任务通知替代队列（ESP32-C2-DevKitM-1 · R06-004） |
| [r06-esp32-others-wiring-005.md](./r06-esp32-others-wiring-005.md) | 模块接线 | esp32-others | 中断优先级与响应：中断标志清除与重复进入 | ESP32-C5 模块接线速查表：中断标志清除与重复进入（ESP32-C5-DevKitC-1 · R06-005） |
| [r06-esp32-others-wiring-006.md](./r06-esp32-others-wiring-006.md) | 模块接线 | esp32-others | 时钟树与定时源：定时器预分频与计数周期 | ESP32-C61 模块接线速查表：定时器预分频与计数周期（ESP32-C61-DevKitC-1 · R06-006） |
| [r06-esp32-others-wiring-007.md](./r06-esp32-others-wiring-007.md) | 模块接线 | esp32-others | 看门狗与复位安全：看门狗在 Tickless 下的处理 | ESP32-H2 模块接线速查表：看门狗在 Tickless 下的处理（ESP32-H2-DevKitM-1 · R06-007） |
| [r06-esp32-others-wiring-008.md](./r06-esp32-others-wiring-008.md) | 模块接线 | esp32-others | 调度与实时性：SMP 负载均衡与绑核 | ESP32-P4 模块接线速查表：SMP 负载均衡与绑核（ESP32-P4-Function-EV-Board · R06-008） |
| [r06-esp32-others-wiring-009.md](./r06-esp32-others-wiring-009.md) | 模块接线 | esp32-others | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | ESP32-C2 模块接线速查表：RTOS 堆方案 heap_1 至 heap_5（ESP32-C2-DevKitM-1 · R06-009） |
| [r06-esp32-others-wiring-010.md](./r06-esp32-others-wiring-010.md) | 模块接线 | esp32-others | 中断优先级与响应：CLIC/PLIC 中断控制器与中断矩阵 | ESP32-C5 模块接线速查表：CLIC/PLIC 中断控制器与中断矩阵（ESP32-C5-DevKitC-1 · R06-010） |
| [r06-esp32-others-wiring-011.md](./r06-esp32-others-wiring-011.md) | 模块接线 | esp32-others | 时钟树与定时源：esp_timer/RTC 时基与 GPTimer 对照 | ESP32-C61 模块接线速查表：esp_timer/RTC 时基与 GPTimer 对照（ESP32-C61-DevKitC-1 · R06-011） |
| [r06-esp32-others-toolchain-001.md](./r06-esp32-others-toolchain-001.md) | 工具链命令 | esp32-others | 看门狗与复位安全：调试暂停与看门狗时间缩放（按配置） | ESP32-H2 工具链命令速查表：调试暂停与看门狗时间缩放（按配置）（ESP32-H2-DevKitM-1 · R06-001） |
| [r06-esp32-others-toolchain-002.md](./r06-esp32-others-toolchain-002.md) | 工具链命令 | esp32-others | 调度与实时性：抖动测量与周期抖动 | ESP32-P4 工具链命令速查表：抖动测量与周期抖动（ESP32-P4-Function-EV-Board · R06-002） |
| [r06-esp32-others-toolchain-003.md](./r06-esp32-others-toolchain-003.md) | 工具链命令 | esp32-others | RTOS 内核与并发：流缓冲区与消息缓冲区 | ESP32-C2 工具链命令速查表：流缓冲区与消息缓冲区（ESP32-C2-DevKitM-1 · R06-003） |
| [r06-esp32-others-toolchain-004.md](./r06-esp32-others-toolchain-004.md) | 工具链命令 | esp32-others | 中断优先级与响应：ISR 最小化与延迟处理 | ESP32-C5 工具链命令速查表：ISR 最小化与延迟处理（ESP32-C5-DevKitC-1 · R06-004） |
| [r06-esp32-others-toolchain-005.md](./r06-esp32-others-toolchain-005.md) | 工具链命令 | esp32-others | 时钟树与定时源：晶振频偏与负载电容 | ESP32-C61 工具链命令速查表：晶振频偏与负载电容（ESP32-C61-DevKitC-1 · R06-005） |
| [r06-esp32-others-toolchain-006.md](./r06-esp32-others-toolchain-006.md) | 工具链命令 | esp32-others | 看门狗与复位安全：看门狗设备与喂狗任务 | ESP32-H2 工具链命令速查表：看门狗设备与喂狗任务（ESP32-H2-DevKitM-1 · R06-006） |
| [r06-esp32-others-toolchain-007.md](./r06-esp32-others-toolchain-007.md) | 工具链命令 | esp32-others | 调度与实时性：固定优先级抢占与时间片 | ESP32-P4 工具链命令速查表：固定优先级抢占与时间片（ESP32-P4-Function-EV-Board · R06-007） |
| [r06-esp32-others-toolchain-008.md](./r06-esp32-others-toolchain-008.md) | 工具链命令 | esp32-others | RTOS 内核与并发：单核任务优先级与抢占配置 | ESP32-C2 工具链命令速查表：单核任务优先级与抢占配置（ESP32-C2-DevKitM-1 · R06-008） |
| [r06-esp32-others-toolchain-009.md](./r06-esp32-others-toolchain-009.md) | 工具链命令 | esp32-others | 中断优先级与响应：多核中断分发与亲和 | ESP32-C5 工具链命令速查表：多核中断分发与亲和（ESP32-C5-DevKitC-1 · R06-009） |
| [r06-esp32-others-toolchain-010.md](./r06-esp32-others-toolchain-010.md) | 工具链命令 | esp32-others | 时钟树与定时源：CPU 动态调频与电源管理（esp_pm） | ESP32-C61 工具链命令速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-C61-DevKitC-1 · R06-010） |
| [r06-esp32-others-toolchain-011.md](./r06-esp32-others-toolchain-011.md) | 工具链命令 | esp32-others | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | ESP32-H2 工具链命令速查表：8051 WDT_CONTR 喂狗（ESP32-H2-DevKitM-1 · R06-011） |
| [r06-esp32-others-toolchain-012.md](./r06-esp32-others-toolchain-012.md) | 工具链命令 | esp32-others | 调度与实时性：中断分配与多核负载隔离 | ESP32-P4 工具链命令速查表：中断分配与多核负载隔离（ESP32-P4-Function-EV-Board · R06-012） |
| [r06-esp32-others-toolchain-013.md](./r06-esp32-others-toolchain-013.md) | 工具链命令 | esp32-others | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | ESP32-C2 工具链命令速查表：RTOS 启动顺序与调度器启动（ESP32-C2-DevKitM-1 · R06-013） |
| [r06-esp32-others-toolchain-014.md](./r06-esp32-others-toolchain-014.md) | 工具链命令 | esp32-others | 中断优先级与响应：串口接收中断与环形缓冲 | ESP32-C5 工具链命令速查表：串口接收中断与环形缓冲（ESP32-C5-DevKitC-1 · R06-014） |
| [r06-esp32-others-error-001.md](./r06-esp32-others-error-001.md) | 错误码 | esp32-others | 看门狗与复位安全：看门狗设备与喂狗任务 | ESP32-P4 错误码速查表：看门狗设备与喂狗任务（ESP32-P4-Function-EV-Board · R06-001） |
| [r06-esp32-others-error-002.md](./r06-esp32-others-error-002.md) | 错误码 | esp32-others | 调度与实时性：固定优先级抢占与时间片 | ESP32-C2 错误码速查表：固定优先级抢占与时间片（ESP32-C2-DevKitM-1 · R06-002） |
| [r06-esp32-others-error-003.md](./r06-esp32-others-error-003.md) | 错误码 | esp32-others | RTOS 内核与并发：单核任务优先级与抢占配置 | ESP32-C5 错误码速查表：单核任务优先级与抢占配置（ESP32-C5-DevKitC-1 · R06-003） |
| [r06-esp32-others-error-004.md](./r06-esp32-others-error-004.md) | 错误码 | esp32-others | 中断优先级与响应：多核中断分发与亲和 | ESP32-C61 错误码速查表：多核中断分发与亲和（ESP32-C61-DevKitC-1 · R06-004） |
| [r06-esp32-others-error-005.md](./r06-esp32-others-error-005.md) | 错误码 | esp32-others | 时钟树与定时源：CPU 动态调频与电源管理（esp_pm） | ESP32-H2 错误码速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-H2-DevKitM-1 · R06-005） |
| [r06-esp32-others-error-006.md](./r06-esp32-others-error-006.md) | 错误码 | esp32-others | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | ESP32-P4 错误码速查表：8051 WDT_CONTR 喂狗（ESP32-P4-Function-EV-Board · R06-006） |
| [r06-esp32-others-error-007.md](./r06-esp32-others-error-007.md) | 错误码 | esp32-others | 调度与实时性：中断分配与多核负载隔离 | ESP32-C2 错误码速查表：中断分配与多核负载隔离（ESP32-C2-DevKitM-1 · R06-007） |
| [r06-esp32-others-error-008.md](./r06-esp32-others-error-008.md) | 错误码 | esp32-others | RTOS 内核与并发：RTOS 启动顺序与调度器启动 | ESP32-C5 错误码速查表：RTOS 启动顺序与调度器启动（ESP32-C5-DevKitC-1 · R06-008） |
| [r06-esp32-others-error-009.md](./r06-esp32-others-error-009.md) | 错误码 | esp32-others | 中断优先级与响应：串口接收中断与环形缓冲 | ESP32-C61 错误码速查表：串口接收中断与环形缓冲（ESP32-C61-DevKitC-1 · R06-009） |
| [r06-esp32-others-error-010.md](./r06-esp32-others-error-010.md) | 错误码 | esp32-others | 时钟树与定时源：内部 RC 时钟校准 | ESP32-H2 错误码速查表：内部 RC 时钟校准（ESP32-H2-DevKitM-1 · R06-010） |
| [r06-esp32-others-error-011.md](./r06-esp32-others-error-011.md) | 错误码 | esp32-others | 看门狗与复位安全：看门狗复位后的状态恢复 | ESP32-P4 错误码速查表：看门狗复位后的状态恢复（ESP32-P4-Function-EV-Board · R06-011） |
| [r06-esp32-others-api-001.md](./r06-esp32-others-api-001.md) | API 对照 | esp32-others | 中断优先级与响应：中断向量命名与启动文件 | ESP32-C2 API 对照速查表：中断向量命名与启动文件（ESP32-C2-DevKitM-1 · R06-001） |
| [r06-esp32-others-api-002.md](./r06-esp32-others-api-002.md) | API 对照 | esp32-others | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ESP32-C5 API 对照速查表：外部晶振与内部 RC 时钟切换（ESP32-C5-DevKitC-1 · R06-002） |
| [r06-esp32-others-api-003.md](./r06-esp32-others-api-003.md) | API 对照 | esp32-others | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ESP32-C61 API 对照速查表：窗口看门狗 WWDG 窗口（ESP32-C61-DevKitC-1 · R06-003） |
| [r06-esp32-others-api-004.md](./r06-esp32-others-api-004.md) | API 对照 | esp32-others | 调度与实时性：速率单调调度 RMS | ESP32-H2 API 对照速查表：速率单调调度 RMS（ESP32-H2-DevKitM-1 · R06-004） |
| [r06-esp32-others-api-005.md](./r06-esp32-others-api-005.md) | API 对照 | esp32-others | RTOS 内核与并发：队列长度与阻塞超时 | ESP32-P4 API 对照速查表：队列长度与阻塞超时（ESP32-P4-Function-EV-Board · R06-005） |
| [r06-esp32-others-api-006.md](./r06-esp32-others-api-006.md) | API 对照 | esp32-others | 中断优先级与响应：临界区与中断屏蔽（portENTER_CRITICAL） | ESP32-C2 API 对照速查表：临界区与中断屏蔽（portENTER_CRITICAL）（ESP32-C2-DevKitM-1 · R06-006） |
| [r06-esp32-others-api-007.md](./r06-esp32-others-api-007.md) | API 对照 | esp32-others | 时钟树与定时源：CPU 主频档位与时钟源切换 | ESP32-C5 API 对照速查表：CPU 主频档位与时钟源切换（ESP32-C5-DevKitC-1 · R06-007） |
| [r06-esp32-others-api-008.md](./r06-esp32-others-api-008.md) | API 对照 | esp32-others | 看门狗与复位安全：早期唤醒中断 EWI | ESP32-C61 API 对照速查表：早期唤醒中断 EWI（ESP32-C61-DevKitC-1 · R06-008） |
| [r06-esp32-others-api-009.md](./r06-esp32-others-api-009.md) | API 对照 | esp32-others | 调度与实时性：任务周期与截止时间 | ESP32-H2 API 对照速查表：任务周期与截止时间（ESP32-H2-DevKitM-1 · R06-009） |
| [r06-esp32-others-api-010.md](./r06-esp32-others-api-010.md) | API 对照 | esp32-others | RTOS 内核与并发：任务通知替代队列 | ESP32-P4 API 对照速查表：任务通知替代队列（ESP32-P4-Function-EV-Board · R06-010） |
| [r06-esp32-others-api-011.md](./r06-esp32-others-api-011.md) | API 对照 | esp32-others | 中断优先级与响应：中断标志清除与重复进入 | ESP32-C2 API 对照速查表：中断标志清除与重复进入（ESP32-C2-DevKitM-1 · R06-011） |
| [r06-esp32-others-porting-001.md](./r06-esp32-others-porting-001.md) | 移植/验证 | esp32-others | 中断优先级与响应：看门狗与唤醒中断 | ESP32-C5 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C5——看门狗与唤醒中断（ESP32-S3 → ESP32-C5 · R06-001） |
| [r06-esp32-others-porting-002.md](./r06-esp32-others-porting-002.md) | 移植/验证 | esp32-others | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | ESP32-C61 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C61——时钟精度与 RTOS tick 漂移（ESP32-C3 → ESP32-C61 · R06-002） |
| [r06-esp32-others-porting-003.md](./r06-esp32-others-porting-003.md) | 移植/验证 | esp32-others | 看门狗与复位安全：nRF WDT 重载与配置 | ESP32-H2 移植/验证速查表：从 ESP32-S2 迁到 ESP32-H2——nRF WDT 重载与配置（ESP32-S2 → ESP32-H2 · R06-003） |
| [r06-esp32-others-porting-004.md](./r06-esp32-others-porting-004.md) | 移植/验证 | esp32-others | 调度与实时性：FreeRTOS 抢占与 SMP 配置 | ESP32-P4 移植/验证速查表：从 RP2040 迁到 ESP32-P4——FreeRTOS 抢占与 SMP 配置（RP2040 → ESP32-P4 · R06-004） |
| [r06-esp32-others-porting-005.md](./r06-esp32-others-porting-005.md) | 移植/验证 | esp32-others | RTOS 内核与并发：RTOS 钩子与断言配置 | ESP32-C2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2——RTOS 钩子与断言配置（ESP32 classic → ESP32-C2 · R06-005） |
| [r06-esp32-others-porting-006.md](./r06-esp32-others-porting-006.md) | 移植/验证 | esp32-others | 中断优先级与响应：DMA 完成中断与半传输 | ESP32-C5 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C5——DMA 完成中断与半传输（ESP32-S2 → ESP32-C5 · R06-006） |
| [r06-esp32-others-porting-007.md](./r06-esp32-others-porting-007.md) | 移植/验证 | esp32-others | 时钟树与定时源：定时器时钟与 PWM 频率 | ESP32-C61 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C61——定时器时钟与 PWM 频率（ESP32-C6 → ESP32-C61 · R06-007） |
| [r06-esp32-s2-pinout-001.md](./r06-esp32-s2-pinout-001.md) | 引脚映射 | esp32-s2 | 调度与实时性：上下文切换时间测量 | ESP32-S2 引脚映射速查表：上下文切换时间测量（ESP32-S2-WROVER · R06-001） |
| [r06-esp32-s2-pinout-002.md](./r06-esp32-s2-pinout-002.md) | 引脚映射 | esp32-s2 | RTOS 内核与并发：递归互斥量与临界区 | ESP32-S2 引脚映射速查表：递归互斥量与临界区（ESP32-S2-Saola-1 · R06-002） |
| [r06-esp32-s2-pinout-003.md](./r06-esp32-s2-pinout-003.md) | 引脚映射 | esp32-s2 | 中断优先级与响应：GPIO 中断去抖与清除 | ESP32-S2 引脚映射速查表：GPIO 中断去抖与清除（ESP32-S2-DevKitM-1 · R06-003） |
| [r06-esp32-s2-pinout-004.md](./r06-esp32-s2-pinout-004.md) | 引脚映射 | esp32-s2 | 时钟树与定时源：RTC/LP 定时器时钟源 | ESP32-S2 引脚映射速查表：RTC/LP 定时器时钟源（ESP32-S2-MINI-1 · R06-004） |
| [r06-esp32-s2-pinout-005.md](./r06-esp32-s2-pinout-005.md) | 引脚映射 | esp32-s2 | 看门狗与复位安全：外部看门狗监控芯片 | ESP32-S2 引脚映射速查表：外部看门狗监控芯片（ESP32-S2-Kaluga-1 · R06-005） |
| [r06-esp32-s2-pinout-006.md](./r06-esp32-s2-pinout-006.md) | 引脚映射 | esp32-s2 | 调度与实时性：事件驱动任务拆分 | ESP32-S2 引脚映射速查表：事件驱动任务拆分（ESP32-S2-WROVER · R06-006） |
| [r06-esp32-s2-pinout-007.md](./r06-esp32-s2-pinout-007.md) | 引脚映射 | esp32-s2 | RTOS 内核与并发：空闲任务与空闲钩子 | ESP32-S2 引脚映射速查表：空闲任务与空闲钩子（ESP32-S2-Saola-1 · R06-007） |
| [r06-esp32-s2-pinout-008.md](./r06-esp32-s2-pinout-008.md) | 引脚映射 | esp32-s2 | 中断优先级与响应：软件中断/异常与任务切换机制 | ESP32-S2 引脚映射速查表：软件中断/异常与任务切换机制（ESP32-S2-DevKitM-1 · R06-008） |
| [r06-esp32-s2-pinout-009.md](./r06-esp32-s2-pinout-009.md) | 引脚映射 | esp32-s2 | 时钟树与定时源：多时钟域与外设门控（按型号） | ESP32-S2 引脚映射速查表：多时钟域与外设门控（按型号）（ESP32-S2-MINI-1 · R06-009） |
| [r06-esp32-s2-periph-001.md](./r06-esp32-s2-periph-001.md) | 外设/寄存器 | esp32-s2 | RTOS 内核与并发：RTIC 与 Embassy 静态并发模型 | ESP32-S2 外设/寄存器速查表：RTIC 与 Embassy 静态并发模型（ESP32-S2-Saola-1 · R06-001） |
| [r06-esp32-s2-periph-002.md](./r06-esp32-s2-periph-002.md) | 外设/寄存器 | esp32-s2 | 中断优先级与响应：共享中断与中断风暴 | ESP32-S2 外设/寄存器速查表：共享中断与中断风暴（ESP32-S2-DevKitM-1 · R06-002） |
| [r06-esp32-s2-periph-003.md](./r06-esp32-s2-periph-003.md) | 外设/寄存器 | esp32-s2 | 时钟树与定时源：时钟树初始化顺序与回读 | ESP32-S2 外设/寄存器速查表：时钟树初始化顺序与回读（ESP32-S2-MINI-1 · R06-003） |
| [r06-esp32-s2-periph-004.md](./r06-esp32-s2-periph-004.md) | 外设/寄存器 | esp32-s2 | 看门狗与复位安全：看门狗启动与关闭顺序 | ESP32-S2 外设/寄存器速查表：看门狗启动与关闭顺序（ESP32-S2-Kaluga-1 · R06-004） |
| [r06-esp32-s2-periph-005.md](./r06-esp32-s2-periph-005.md) | 外设/寄存器 | esp32-s2 | 调度与实时性：死锁与锁顺序 | ESP32-S2 外设/寄存器速查表：死锁与锁顺序（ESP32-S2-WROVER · R06-005） |
| [r06-esp32-s2-periph-006.md](./r06-esp32-s2-periph-006.md) | 外设/寄存器 | esp32-s2 | RTOS 内核与并发：RTOS 运行统计与追踪 | ESP32-S2 外设/寄存器速查表：RTOS 运行统计与追踪（ESP32-S2-Saola-1 · R06-006） |
| [r06-esp32-s2-periph-007.md](./r06-esp32-s2-periph-007.md) | 外设/寄存器 | esp32-s2 | 中断优先级与响应：中断向量命名与启动文件 | ESP32-S2 外设/寄存器速查表：中断向量命名与启动文件（ESP32-S2-DevKitM-1 · R06-007） |
| [r06-esp32-s2-periph-008.md](./r06-esp32-s2-periph-008.md) | 外设/寄存器 | esp32-s2 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ESP32-S2 外设/寄存器速查表：外部晶振与内部 RC 时钟切换（ESP32-S2-MINI-1 · R06-008） |
| [r06-esp32-s2-periph-009.md](./r06-esp32-s2-periph-009.md) | 外设/寄存器 | esp32-s2 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ESP32-S2 外设/寄存器速查表：窗口看门狗 WWDG 窗口（ESP32-S2-Kaluga-1 · R06-009） |
| [r06-esp32-s2-wiring-001.md](./r06-esp32-s2-wiring-001.md) | 模块接线 | esp32-s2 | 看门狗与复位安全：看门狗设备与喂狗任务 | ESP32-S2 模块接线速查表：看门狗设备与喂狗任务（ESP32-S2-DevKitM-1 · R06-001） |
| [r06-esp32-s2-wiring-002.md](./r06-esp32-s2-wiring-002.md) | 模块接线 | esp32-s2 | 调度与实时性：固定优先级抢占与时间片 | ESP32-S2 模块接线速查表：固定优先级抢占与时间片（ESP32-S2-MINI-1 · R06-002） |
| [r06-esp32-s2-wiring-003.md](./r06-esp32-s2-wiring-003.md) | 模块接线 | esp32-s2 | RTOS 内核与并发：单核任务优先级与抢占配置 | ESP32-S2 模块接线速查表：单核任务优先级与抢占配置（ESP32-S2-Kaluga-1 · R06-003） |
| [r06-esp32-s2-wiring-004.md](./r06-esp32-s2-wiring-004.md) | 模块接线 | esp32-s2 | 中断优先级与响应：多核中断分发与亲和 | ESP32-S2 模块接线速查表：多核中断分发与亲和（ESP32-S2-WROVER · R06-004） |
| [r06-esp32-s2-wiring-005.md](./r06-esp32-s2-wiring-005.md) | 模块接线 | esp32-s2 | 时钟树与定时源：CPU 动态调频与电源管理（esp_pm） | ESP32-S2 模块接线速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-S2-Saola-1 · R06-005） |
| [r06-esp32-s2-wiring-006.md](./r06-esp32-s2-wiring-006.md) | 模块接线 | esp32-s2 | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | ESP32-S2 模块接线速查表：8051 WDT_CONTR 喂狗（ESP32-S2-DevKitM-1 · R06-006） |
| [r06-esp32-s2-toolchain-001.md](./r06-esp32-s2-toolchain-001.md) | 工具链命令 | esp32-s2 | 看门狗与复位安全：看门狗复位后的状态恢复 | ESP32-S2 工具链命令速查表：看门狗复位后的状态恢复（ESP32-S2-MINI-1 · R06-001） |
| [r06-esp32-s2-toolchain-002.md](./r06-esp32-s2-toolchain-002.md) | 工具链命令 | esp32-s2 | 调度与实时性：调度追踪与运行统计 | ESP32-S2 工具链命令速查表：调度追踪与运行统计（ESP32-S2-Kaluga-1 · R06-002） |
| [r06-esp32-s2-toolchain-003.md](./r06-esp32-s2-toolchain-003.md) | 工具链命令 | esp32-s2 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | ESP32-S2 工具链命令速查表：FreeRTOS 任务创建与优先级（ESP32-S2-WROVER · R06-003） |
| [r06-esp32-s2-toolchain-004.md](./r06-esp32-s2-toolchain-004.md) | 工具链命令 | esp32-s2 | 中断优先级与响应：中断级别与优先级配置 | ESP32-S2 工具链命令速查表：中断级别与优先级配置（ESP32-S2-Saola-1 · R06-004） |
| [r06-esp32-s2-toolchain-005.md](./r06-esp32-s2-toolchain-005.md) | 工具链命令 | esp32-s2 | 时钟树与定时源：CPU/APB 时钟与定时器时钟换算 | ESP32-S2 工具链命令速查表：CPU/APB 时钟与定时器时钟换算（ESP32-S2-DevKitM-1 · R06-005） |
| [r06-esp32-s2-toolchain-006.md](./r06-esp32-s2-toolchain-006.md) | 工具链命令 | esp32-s2 | 看门狗与复位安全：中断看门狗 IWDT | ESP32-S2 工具链命令速查表：中断看门狗 IWDT（ESP32-S2-MINI-1 · R06-006） |
| [r06-esp32-s2-error-001.md](./r06-esp32-s2-error-001.md) | 错误码 | esp32-s2 | 调度与实时性：速率单调调度 RMS | ESP32-S2 错误码速查表：速率单调调度 RMS（ESP32-S2-Kaluga-1 · R06-001） |
| [r06-esp32-s2-error-002.md](./r06-esp32-s2-error-002.md) | 错误码 | esp32-s2 | RTOS 内核与并发：队列长度与阻塞超时 | ESP32-S2 错误码速查表：队列长度与阻塞超时（ESP32-S2-WROVER · R06-002） |
| [r06-esp32-s2-error-003.md](./r06-esp32-s2-error-003.md) | 错误码 | esp32-s2 | 中断优先级与响应：临界区与中断屏蔽（portENTER_CRITICAL） | ESP32-S2 错误码速查表：临界区与中断屏蔽（portENTER_CRITICAL）（ESP32-S2-Saola-1 · R06-003） |
| [r06-esp32-s2-error-004.md](./r06-esp32-s2-error-004.md) | 错误码 | esp32-s2 | 时钟树与定时源：CPU 主频档位与时钟源切换 | ESP32-S2 错误码速查表：CPU 主频档位与时钟源切换（ESP32-S2-DevKitM-1 · R06-004） |
| [r06-esp32-s2-error-005.md](./r06-esp32-s2-error-005.md) | 错误码 | esp32-s2 | 看门狗与复位安全：早期唤醒中断 EWI | ESP32-S2 错误码速查表：早期唤醒中断 EWI（ESP32-S2-MINI-1 · R06-005） |
| [r06-esp32-s2-error-006.md](./r06-esp32-s2-error-006.md) | 错误码 | esp32-s2 | 调度与实时性：任务周期与截止时间 | ESP32-S2 错误码速查表：任务周期与截止时间（ESP32-S2-Kaluga-1 · R06-006） |
| [r06-esp32-s2-api-001.md](./r06-esp32-s2-api-001.md) | API 对照 | esp32-s2 | 中断优先级与响应：中断向量命名与启动文件 | ESP32-S2 API 对照速查表：中断向量命名与启动文件（ESP32-S2-WROVER · R06-001） |
| [r06-esp32-s2-api-002.md](./r06-esp32-s2-api-002.md) | API 对照 | esp32-s2 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ESP32-S2 API 对照速查表：外部晶振与内部 RC 时钟切换（ESP32-S2-Saola-1 · R06-002） |
| [r06-esp32-s2-api-003.md](./r06-esp32-s2-api-003.md) | API 对照 | esp32-s2 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ESP32-S2 API 对照速查表：窗口看门狗 WWDG 窗口（ESP32-S2-DevKitM-1 · R06-003） |
| [r06-esp32-s2-api-004.md](./r06-esp32-s2-api-004.md) | API 对照 | esp32-s2 | 调度与实时性：速率单调调度 RMS | ESP32-S2 API 对照速查表：速率单调调度 RMS（ESP32-S2-MINI-1 · R06-004） |
| [r06-esp32-s2-api-005.md](./r06-esp32-s2-api-005.md) | API 对照 | esp32-s2 | RTOS 内核与并发：队列长度与阻塞超时 | ESP32-S2 API 对照速查表：队列长度与阻塞超时（ESP32-S2-Kaluga-1 · R06-005） |
| [r06-esp32-s2-porting-001.md](./r06-esp32-s2-porting-001.md) | 移植/验证 | esp32-s2 | 调度与实时性：SMP 负载均衡与绑核 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——SMP 负载均衡与绑核（ESP32-S3 → ESP32-S2 · R06-001） |
| [r06-esp32-s2-porting-002.md](./r06-esp32-s2-porting-002.md) | 移植/验证 | esp32-s2 | RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——RTOS 堆方案 heap_1 至 heap_5（ESP32-S3 → ESP32-S2 · R06-002） |
| [r06-esp32-s2-porting-003.md](./r06-esp32-s2-porting-003.md) | 移植/验证 | esp32-s2 | 中断优先级与响应：CLIC/PLIC 中断控制器与中断矩阵 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——CLIC/PLIC 中断控制器与中断矩阵（ESP32-S3 → ESP32-S2 · R06-003） |
| [r06-esp32-s2-porting-004.md](./r06-esp32-s2-porting-004.md) | 移植/验证 | esp32-s2 | 时钟树与定时源：esp_timer/RTC 时基与 GPTimer 对照 | ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——esp_timer/RTC 时基与 GPTimer 对照（ESP32-C6 → ESP32-S2 · R06-004） |
| [r06-esp32-s3-pinout-001.md](./r06-esp32-s3-pinout-001.md) | 引脚映射 | esp32-s3 | 时钟树与定时源：时钟树初始化顺序与回读 | ESP32-S3 引脚映射速查表：时钟树初始化顺序与回读（ESP32-S3-WROOM-1 N16R8 · R06-001） |
| [r06-esp32-s3-pinout-002.md](./r06-esp32-s3-pinout-002.md) | 引脚映射 | esp32-s3 | 看门狗与复位安全：看门狗启动与关闭顺序 | ESP32-S3 引脚映射速查表：看门狗启动与关闭顺序（ESP32-S3-DevKitC-1 · R06-002） |
| [r06-esp32-s3-pinout-003.md](./r06-esp32-s3-pinout-003.md) | 引脚映射 | esp32-s3 | 调度与实时性：死锁与锁顺序 | ESP32-S3 引脚映射速查表：死锁与锁顺序（ESP32-S3-DevKitM-1 · R06-003） |
| [r06-esp32-s3-pinout-004.md](./r06-esp32-s3-pinout-004.md) | 引脚映射 | esp32-s3 | RTOS 内核与并发：RTOS 运行统计与追踪 | ESP32-S3 引脚映射速查表：RTOS 运行统计与追踪（ESP32-S3-Zero · R06-004） |
| [r06-esp32-s3-pinout-005.md](./r06-esp32-s3-pinout-005.md) | 引脚映射 | esp32-s3 | 中断优先级与响应：中断向量命名与启动文件 | ESP32-S3 引脚映射速查表：中断向量命名与启动文件（ESP32-S3-WROOM-1U · R06-005） |
| [r06-esp32-s3-pinout-006.md](./r06-esp32-s3-pinout-006.md) | 引脚映射 | esp32-s3 | 时钟树与定时源：外部晶振与内部 RC 时钟切换 | ESP32-S3 引脚映射速查表：外部晶振与内部 RC 时钟切换（ESP32-S3-WROOM-1 N16R8 · R06-006） |
| [r06-esp32-s3-pinout-007.md](./r06-esp32-s3-pinout-007.md) | 引脚映射 | esp32-s3 | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | ESP32-S3 引脚映射速查表：窗口看门狗 WWDG 窗口（ESP32-S3-DevKitC-1 · R06-007） |
| [r06-esp32-s3-pinout-008.md](./r06-esp32-s3-pinout-008.md) | 引脚映射 | esp32-s3 | 调度与实时性：速率单调调度 RMS | ESP32-S3 引脚映射速查表：速率单调调度 RMS（ESP32-S3-DevKitM-1 · R06-008） |
| [r06-esp32-s3-pinout-009.md](./r06-esp32-s3-pinout-009.md) | 引脚映射 | esp32-s3 | RTOS 内核与并发：队列长度与阻塞超时 | ESP32-S3 引脚映射速查表：队列长度与阻塞超时（ESP32-S3-Zero · R06-009） |
| [r06-esp32-s3-pinout-010.md](./r06-esp32-s3-pinout-010.md) | 引脚映射 | esp32-s3 | 中断优先级与响应：临界区与中断屏蔽（portENTER_CRITICAL） | ESP32-S3 引脚映射速查表：临界区与中断屏蔽（portENTER_CRITICAL）（ESP32-S3-WROOM-1U · R06-010） |
| [r06-esp32-s3-pinout-011.md](./r06-esp32-s3-pinout-011.md) | 引脚映射 | esp32-s3 | 时钟树与定时源：CPU 主频档位与时钟源切换 | ESP32-S3 引脚映射速查表：CPU 主频档位与时钟源切换（ESP32-S3-WROOM-1 N16R8 · R06-011） |
| [r06-esp32-s3-pinout-012.md](./r06-esp32-s3-pinout-012.md) | 引脚映射 | esp32-s3 | 看门狗与复位安全：早期唤醒中断 EWI | ESP32-S3 引脚映射速查表：早期唤醒中断 EWI（ESP32-S3-DevKitC-1 · R06-012） |
| [r06-esp32-s3-pinout-013.md](./r06-esp32-s3-pinout-013.md) | 引脚映射 | esp32-s3 | 调度与实时性：任务周期与截止时间 | ESP32-S3 引脚映射速查表：任务周期与截止时间（ESP32-S3-DevKitM-1 · R06-013） |
| [r06-esp32-s3-pinout-014.md](./r06-esp32-s3-pinout-014.md) | 引脚映射 | esp32-s3 | RTOS 内核与并发：任务通知替代队列 | ESP32-S3 引脚映射速查表：任务通知替代队列（ESP32-S3-Zero · R06-014） |
| [r06-esp32-s3-pinout-015.md](./r06-esp32-s3-pinout-015.md) | 引脚映射 | esp32-s3 | 中断优先级与响应：中断标志清除与重复进入 | ESP32-S3 引脚映射速查表：中断标志清除与重复进入（ESP32-S3-WROOM-1U · R06-015） |
| [r06-esp32-s3-pinout-016.md](./r06-esp32-s3-pinout-016.md) | 引脚映射 | esp32-s3 | 时钟树与定时源：定时器预分频与计数周期 | ESP32-S3 引脚映射速查表：定时器预分频与计数周期（ESP32-S3-WROOM-1 N16R8 · R06-016） |
| [r06-esp32-s3-pinout-017.md](./r06-esp32-s3-pinout-017.md) | 引脚映射 | esp32-s3 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | ESP32-S3 引脚映射速查表：看门狗在 Tickless 下的处理（ESP32-S3-DevKitC-1 · R06-017） |
| [r06-esp32-s3-pinout-018.md](./r06-esp32-s3-pinout-018.md) | 引脚映射 | esp32-s3 | 调度与实时性：SMP 负载均衡与绑核 | ESP32-S3 引脚映射速查表：SMP 负载均衡与绑核（ESP32-S3-DevKitM-1 · R06-018） |
| [r06-esp32-s3-periph-001.md](./r06-esp32-s3-periph-001.md) | 外设/寄存器 | esp32-s3 | 中断优先级与响应：中断优先级反转与屏蔽 | ESP32-S3 外设/寄存器速查表：中断优先级反转与屏蔽（ESP32-S3-DevKitC-1 · R06-001） |
| [r06-esp32-s3-periph-002.md](./r06-esp32-s3-periph-002.md) | 外设/寄存器 | esp32-s3 | 时钟树与定时源：RTC 日历与闹钟唤醒 | ESP32-S3 外设/寄存器速查表：RTC 日历与闹钟唤醒（ESP32-S3-DevKitM-1 · R06-002） |
| [r06-esp32-s3-periph-003.md](./r06-esp32-s3-periph-003.md) | 外设/寄存器 | esp32-s3 | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | ESP32-S3 外设/寄存器速查表：RP2040 WATCHDOG 寄存器（ESP32-S3-Zero · R06-003） |
| [r06-esp32-s3-periph-004.md](./r06-esp32-s3-periph-004.md) | 外设/寄存器 | esp32-s3 | 调度与实时性：栈水位与任务栈规划 | ESP32-S3 外设/寄存器速查表：栈水位与任务栈规划（ESP32-S3-WROOM-1U · R06-004） |
| [r06-esp32-s3-periph-005.md](./r06-esp32-s3-periph-005.md) | 外设/寄存器 | esp32-s3 | RTOS 内核与并发：RTOS 任务看门狗集成 | ESP32-S3 外设/寄存器速查表：RTOS 任务看门狗集成（ESP32-S3-WROOM-1 N16R8 · R06-005） |
| [r06-esp32-s3-periph-006.md](./r06-esp32-s3-periph-006.md) | 外设/寄存器 | esp32-s3 | 中断优先级与响应：按键中断与任务通知 | ESP32-S3 外设/寄存器速查表：按键中断与任务通知（ESP32-S3-DevKitC-1 · R06-006） |
| [r06-esp32-s3-periph-007.md](./r06-esp32-s3-periph-007.md) | 外设/寄存器 | esp32-s3 | 时钟树与定时源：时钟故障与复位标志 | ESP32-S3 外设/寄存器速查表：时钟故障与复位标志（ESP32-S3-DevKitM-1 · R06-007） |
| [r06-esp32-s3-periph-008.md](./r06-esp32-s3-periph-008.md) | 外设/寄存器 | esp32-s3 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | ESP32-S3 外设/寄存器速查表：独立看门狗 IWDG 超时计算（ESP32-S3-Zero · R06-008） |
| [r06-esp32-s3-periph-009.md](./r06-esp32-s3-periph-009.md) | 外设/寄存器 | esp32-s3 | 调度与实时性：优先级调度与就绪队列 | ESP32-S3 外设/寄存器速查表：优先级调度与就绪队列（ESP32-S3-WROOM-1U · R06-009） |
| [r06-esp32-s3-periph-010.md](./r06-esp32-s3-periph-010.md) | 外设/寄存器 | esp32-s3 | RTOS 内核与并发：任务栈大小与高水位线 | ESP32-S3 外设/寄存器速查表：任务栈大小与高水位线（ESP32-S3-WROOM-1 N16R8 · R06-010） |
| [r06-esp32-s3-periph-011.md](./r06-esp32-s3-periph-011.md) | 外设/寄存器 | esp32-s3 | 中断优先级与响应：中断嵌套与中断级别屏蔽 | ESP32-S3 外设/寄存器速查表：中断嵌套与中断级别屏蔽（ESP32-S3-DevKitC-1 · R06-011） |
| [r06-esp32-s3-periph-012.md](./r06-esp32-s3-periph-012.md) | 外设/寄存器 | esp32-s3 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | ESP32-S3 外设/寄存器速查表：RTC 时钟源 LSE 与 LSI 校准（ESP32-S3-DevKitM-1 · R06-012） |
| [r06-esp32-s3-periph-013.md](./r06-esp32-s3-periph-013.md) | 外设/寄存器 | esp32-s3 | 看门狗与复位安全：看门狗复位标志与原因 | ESP32-S3 外设/寄存器速查表：看门狗复位标志与原因（ESP32-S3-Zero · R06-013） |
| [r06-esp32-s3-periph-014.md](./r06-esp32-s3-periph-014.md) | 外设/寄存器 | esp32-s3 | 调度与实时性：CPU 负载与空闲任务统计 | ESP32-S3 外设/寄存器速查表：CPU 负载与空闲任务统计（ESP32-S3-WROOM-1U · R06-014） |
| [r06-esp32-s3-periph-015.md](./r06-esp32-s3-periph-015.md) | 外设/寄存器 | esp32-s3 | RTOS 内核与并发：事件组与多任务同步 | ESP32-S3 外设/寄存器速查表：事件组与多任务同步（ESP32-S3-WROOM-1 N16R8 · R06-015） |
| [r06-esp32-s3-periph-016.md](./r06-esp32-s3-periph-016.md) | 外设/寄存器 | esp32-s3 | 中断优先级与响应：定时器更新与比较中断 | ESP32-S3 外设/寄存器速查表：定时器更新与比较中断（ESP32-S3-DevKitC-1 · R06-016） |
| [r06-esp32-s3-periph-017.md](./r06-esp32-s3-periph-017.md) | 外设/寄存器 | esp32-s3 | 时钟树与定时源：看门狗时钟 LSI 偏差 | ESP32-S3 外设/寄存器速查表：看门狗时钟 LSI 偏差（ESP32-S3-DevKitM-1 · R06-017） |
| [r06-esp32-s3-periph-018.md](./r06-esp32-s3-periph-018.md) | 外设/寄存器 | esp32-s3 | 看门狗与复位安全：看门狗超时与 LSI 公差 | ESP32-S3 外设/寄存器速查表：看门狗超时与 LSI 公差（ESP32-S3-Zero · R06-018） |
| [r06-esp32-s3-wiring-001.md](./r06-esp32-s3-wiring-001.md) | 模块接线 | esp32-s3 | 时钟树与定时源：时钟失效检测与安全切换 | ESP32-S3 模块接线速查表：时钟失效检测与安全切换（ESP32-S3-DevKitM-1 · R06-001） |
| [r06-esp32-s3-wiring-002.md](./r06-esp32-s3-wiring-002.md) | 模块接线 | esp32-s3 | 看门狗与复位安全：调试暂停与看门狗时间缩放（按配置） | ESP32-S3 模块接线速查表：调试暂停与看门狗时间缩放（按配置）（ESP32-S3-Zero · R06-002） |
| [r06-esp32-s3-wiring-003.md](./r06-esp32-s3-wiring-003.md) | 模块接线 | esp32-s3 | 调度与实时性：抖动测量与周期抖动 | ESP32-S3 模块接线速查表：抖动测量与周期抖动（ESP32-S3-WROOM-1U · R06-003） |
| [r06-esp32-s3-wiring-004.md](./r06-esp32-s3-wiring-004.md) | 模块接线 | esp32-s3 | RTOS 内核与并发：流缓冲区与消息缓冲区 | ESP32-S3 模块接线速查表：流缓冲区与消息缓冲区（ESP32-S3-WROOM-1 N16R8 · R06-004） |
| [r06-esp32-s3-wiring-005.md](./r06-esp32-s3-wiring-005.md) | 模块接线 | esp32-s3 | 中断优先级与响应：ISR 最小化与延迟处理 | ESP32-S3 模块接线速查表：ISR 最小化与延迟处理（ESP32-S3-DevKitC-1 · R06-005） |
| [r06-esp32-s3-wiring-006.md](./r06-esp32-s3-wiring-006.md) | 模块接线 | esp32-s3 | 时钟树与定时源：晶振频偏与负载电容 | ESP32-S3 模块接线速查表：晶振频偏与负载电容（ESP32-S3-DevKitM-1 · R06-006） |
| [r06-esp32-s3-wiring-007.md](./r06-esp32-s3-wiring-007.md) | 模块接线 | esp32-s3 | 看门狗与复位安全：看门狗设备与喂狗任务 | ESP32-S3 模块接线速查表：看门狗设备与喂狗任务（ESP32-S3-Zero · R06-007） |
| [r06-esp32-s3-wiring-008.md](./r06-esp32-s3-wiring-008.md) | 模块接线 | esp32-s3 | 调度与实时性：固定优先级抢占与时间片 | ESP32-S3 模块接线速查表：固定优先级抢占与时间片（ESP32-S3-WROOM-1U · R06-008） |
| [r06-esp32-s3-wiring-009.md](./r06-esp32-s3-wiring-009.md) | 模块接线 | esp32-s3 | RTOS 内核与并发：SMP 双核任务绑核与核间分配 | ESP32-S3 模块接线速查表：SMP 双核任务绑核与核间分配（ESP32-S3-WROOM-1 N16R8 · R06-009） |
| [r06-esp32-s3-wiring-010.md](./r06-esp32-s3-wiring-010.md) | 模块接线 | esp32-s3 | 中断优先级与响应：多核中断分发与亲和 | ESP32-S3 模块接线速查表：多核中断分发与亲和（ESP32-S3-DevKitC-1 · R06-010） |
| [r06-esp32-s3-wiring-011.md](./r06-esp32-s3-wiring-011.md) | 模块接线 | esp32-s3 | 时钟树与定时源：CPU 动态调频与电源管理（esp_pm） | ESP32-S3 模块接线速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-S3-DevKitM-1 · R06-011） |
| [r06-esp32-s3-toolchain-001.md](./r06-esp32-s3-toolchain-001.md) | 工具链命令 | esp32-s3 | 中断优先级与响应：按键中断与任务通知 | ESP32-S3 工具链命令速查表：按键中断与任务通知（ESP32-S3-Zero · R06-001） |
| [r06-esp32-s3-toolchain-002.md](./r06-esp32-s3-toolchain-002.md) | 工具链命令 | esp32-s3 | 时钟树与定时源：时钟故障与复位标志 | ESP32-S3 工具链命令速查表：时钟故障与复位标志（ESP32-S3-WROOM-1U · R06-002） |
| [r06-esp32-s3-toolchain-003.md](./r06-esp32-s3-toolchain-003.md) | 工具链命令 | esp32-s3 | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | ESP32-S3 工具链命令速查表：独立看门狗 IWDG 超时计算（ESP32-S3-WROOM-1 N16R8 · R06-003） |
| [r06-esp32-s3-toolchain-004.md](./r06-esp32-s3-toolchain-004.md) | 工具链命令 | esp32-s3 | 调度与实时性：优先级调度与就绪队列 | ESP32-S3 工具链命令速查表：优先级调度与就绪队列（ESP32-S3-DevKitC-1 · R06-004） |
| [r06-esp32-s3-toolchain-005.md](./r06-esp32-s3-toolchain-005.md) | 工具链命令 | esp32-s3 | RTOS 内核与并发：任务栈大小与高水位线 | ESP32-S3 工具链命令速查表：任务栈大小与高水位线（ESP32-S3-DevKitM-1 · R06-005） |
| [r06-esp32-s3-toolchain-006.md](./r06-esp32-s3-toolchain-006.md) | 工具链命令 | esp32-s3 | 中断优先级与响应：中断嵌套与中断级别屏蔽 | ESP32-S3 工具链命令速查表：中断嵌套与中断级别屏蔽（ESP32-S3-Zero · R06-006） |
| [r06-esp32-s3-toolchain-007.md](./r06-esp32-s3-toolchain-007.md) | 工具链命令 | esp32-s3 | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | ESP32-S3 工具链命令速查表：RTC 时钟源 LSE 与 LSI 校准（ESP32-S3-WROOM-1U · R06-007） |
| [r06-esp32-s3-toolchain-008.md](./r06-esp32-s3-toolchain-008.md) | 工具链命令 | esp32-s3 | 看门狗与复位安全：看门狗复位标志与原因 | ESP32-S3 工具链命令速查表：看门狗复位标志与原因（ESP32-S3-WROOM-1 N16R8 · R06-008） |
| [r06-esp32-s3-toolchain-009.md](./r06-esp32-s3-toolchain-009.md) | 工具链命令 | esp32-s3 | 调度与实时性：CPU 负载与空闲任务统计 | ESP32-S3 工具链命令速查表：CPU 负载与空闲任务统计（ESP32-S3-DevKitC-1 · R06-009） |
| [r06-esp32-s3-toolchain-010.md](./r06-esp32-s3-toolchain-010.md) | 工具链命令 | esp32-s3 | RTOS 内核与并发：事件组与多任务同步 | ESP32-S3 工具链命令速查表：事件组与多任务同步（ESP32-S3-DevKitM-1 · R06-010） |
| [r06-esp32-s3-toolchain-011.md](./r06-esp32-s3-toolchain-011.md) | 工具链命令 | esp32-s3 | 中断优先级与响应：定时器更新与比较中断 | ESP32-S3 工具链命令速查表：定时器更新与比较中断（ESP32-S3-Zero · R06-011） |
| [r06-esp32-s3-toolchain-012.md](./r06-esp32-s3-toolchain-012.md) | 工具链命令 | esp32-s3 | 时钟树与定时源：看门狗时钟 LSI 偏差 | ESP32-S3 工具链命令速查表：看门狗时钟 LSI 偏差（ESP32-S3-WROOM-1U · R06-012） |
| [r06-esp32-s3-toolchain-013.md](./r06-esp32-s3-toolchain-013.md) | 工具链命令 | esp32-s3 | 看门狗与复位安全：看门狗超时与 LSI 公差 | ESP32-S3 工具链命令速查表：看门狗超时与 LSI 公差（ESP32-S3-WROOM-1 N16R8 · R06-013） |
| [r06-esp32-s3-error-001.md](./r06-esp32-s3-error-001.md) | 错误码 | esp32-s3 | 时钟树与定时源：内部 RC 时钟校准 | ESP32-S3 错误码速查表：内部 RC 时钟校准（ESP32-S3-WROOM-1U · R06-001） |
| [r06-esp32-s3-error-002.md](./r06-esp32-s3-error-002.md) | 错误码 | esp32-s3 | 看门狗与复位安全：看门狗复位后的状态恢复 | ESP32-S3 错误码速查表：看门狗复位后的状态恢复（ESP32-S3-WROOM-1 N16R8 · R06-002） |
| [r06-esp32-s3-error-003.md](./r06-esp32-s3-error-003.md) | 错误码 | esp32-s3 | 调度与实时性：调度追踪与运行统计 | ESP32-S3 错误码速查表：调度追踪与运行统计（ESP32-S3-DevKitC-1 · R06-003） |
| [r06-esp32-s3-error-004.md](./r06-esp32-s3-error-004.md) | 错误码 | esp32-s3 | RTOS 内核与并发：FreeRTOS 任务创建与优先级 | ESP32-S3 错误码速查表：FreeRTOS 任务创建与优先级（ESP32-S3-DevKitM-1 · R06-004） |
| [r06-esp32-s3-error-005.md](./r06-esp32-s3-error-005.md) | 错误码 | esp32-s3 | 中断优先级与响应：中断级别与优先级配置 | ESP32-S3 错误码速查表：中断级别与优先级配置（ESP32-S3-Zero · R06-005） |
| [r06-esp32-s3-error-006.md](./r06-esp32-s3-error-006.md) | 错误码 | esp32-s3 | 时钟树与定时源：CPU/APB 时钟与定时器时钟换算 | ESP32-S3 错误码速查表：CPU/APB 时钟与定时器时钟换算（ESP32-S3-WROOM-1U · R06-006） |
| [r06-esp32-s3-error-007.md](./r06-esp32-s3-error-007.md) | 错误码 | esp32-s3 | 看门狗与复位安全：中断看门狗 IWDT | ESP32-S3 错误码速查表：中断看门狗 IWDT（ESP32-S3-WROOM-1 N16R8 · R06-007） |
| [r06-esp32-s3-error-008.md](./r06-esp32-s3-error-008.md) | 错误码 | esp32-s3 | 调度与实时性：优先级反转与继承 | ESP32-S3 错误码速查表：优先级反转与继承（ESP32-S3-DevKitC-1 · R06-008） |
| [r06-esp32-s3-error-009.md](./r06-esp32-s3-error-009.md) | 错误码 | esp32-s3 | RTOS 内核与并发：互斥量与优先级继承 | ESP32-S3 错误码速查表：互斥量与优先级继承（ESP32-S3-DevKitM-1 · R06-009） |
| [r06-esp32-s3-error-010.md](./r06-esp32-s3-error-010.md) | 错误码 | esp32-s3 | 中断优先级与响应：GPIO 中断映射与触发沿 | ESP32-S3 错误码速查表：GPIO 中断映射与触发沿（ESP32-S3-Zero · R06-010） |
| [r06-esp32-s3-error-011.md](./r06-esp32-s3-error-011.md) | 错误码 | esp32-s3 | 时钟树与定时源：GPIO 时钟输出与频率测量 | ESP32-S3 错误码速查表：GPIO 时钟输出与频率测量（ESP32-S3-WROOM-1U · R06-011） |
| [r06-esp32-s3-api-001.md](./r06-esp32-s3-api-001.md) | API 对照 | esp32-s3 | 调度与实时性：CPU 负载与空闲任务统计 | ESP32-S3 API 对照速查表：CPU 负载与空闲任务统计（ESP32-S3-WROOM-1 N16R8 · R06-001） |
| [r06-esp32-s3-api-002.md](./r06-esp32-s3-api-002.md) | API 对照 | esp32-s3 | RTOS 内核与并发：事件组与多任务同步 | ESP32-S3 API 对照速查表：事件组与多任务同步（ESP32-S3-DevKitC-1 · R06-002） |
| [r06-esp32-s3-api-003.md](./r06-esp32-s3-api-003.md) | API 对照 | esp32-s3 | 中断优先级与响应：定时器更新与比较中断 | ESP32-S3 API 对照速查表：定时器更新与比较中断（ESP32-S3-DevKitM-1 · R06-003） |
| [r06-esp32-s3-api-004.md](./r06-esp32-s3-api-004.md) | API 对照 | esp32-s3 | 时钟树与定时源：看门狗时钟 LSI 偏差 | ESP32-S3 API 对照速查表：看门狗时钟 LSI 偏差（ESP32-S3-Zero · R06-004） |
| [r06-esp32-s3-api-005.md](./r06-esp32-s3-api-005.md) | API 对照 | esp32-s3 | 看门狗与复位安全：看门狗超时与 LSI 公差 | ESP32-S3 API 对照速查表：看门狗超时与 LSI 公差（ESP32-S3-WROOM-1U · R06-005） |
| [r06-esp32-s3-api-006.md](./r06-esp32-s3-api-006.md) | API 对照 | esp32-s3 | 调度与实时性：看门狗与调度健康监控 | ESP32-S3 API 对照速查表：看门狗与调度健康监控（ESP32-S3-WROOM-1 N16R8 · R06-006） |
| [r06-esp32-s3-api-007.md](./r06-esp32-s3-api-007.md) | API 对照 | esp32-s3 | RTOS 内核与并发：Tickless Idle 低功耗节拍 | ESP32-S3 API 对照速查表：Tickless Idle 低功耗节拍（ESP32-S3-DevKitC-1 · R06-007） |
| [r06-esp32-s3-api-008.md](./r06-esp32-s3-api-008.md) | API 对照 | esp32-s3 | 中断优先级与响应：中断亲和性与多核分发 | ESP32-S3 API 对照速查表：中断亲和性与多核分发（ESP32-S3-DevKitM-1 · R06-008） |
| [r06-esp32-s3-api-009.md](./r06-esp32-s3-api-009.md) | API 对照 | esp32-s3 | 时钟树与定时源：时钟门控与外设使能 | ESP32-S3 API 对照速查表：时钟门控与外设使能（ESP32-S3-Zero · R06-009） |
| [r06-esp32-s3-api-010.md](./r06-esp32-s3-api-010.md) | API 对照 | esp32-s3 | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | ESP32-S3 API 对照速查表：AVR WDT 超时与睡眠唤醒（ESP32-S3-WROOM-1U · R06-010） |
| [r06-esp32-s3-api-011.md](./r06-esp32-s3-api-011.md) | API 对照 | esp32-s3 | 调度与实时性：优先级与绑核实验方法 | ESP32-S3 API 对照速查表：优先级与绑核实验方法（ESP32-S3-WROOM-1 N16R8 · R06-011） |
| [r06-esp32-s3-porting-001.md](./r06-esp32-s3-porting-001.md) | 移植/验证 | esp32-s3 | 时钟树与定时源：CPU 主频档位与时钟源切换 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——CPU 主频档位与时钟源切换（ESP32-S2 → ESP32-S3 · R06-001） |
| [r06-esp32-s3-porting-002.md](./r06-esp32-s3-porting-002.md) | 移植/验证 | esp32-s3 | 看门狗与复位安全：早期唤醒中断 EWI | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——早期唤醒中断 EWI（ESP32-C3 → ESP32-S3 · R06-002） |
| [r06-esp32-s3-porting-003.md](./r06-esp32-s3-porting-003.md) | 移植/验证 | esp32-s3 | 调度与实时性：任务周期与截止时间 | ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——任务周期与截止时间（STM32F4 → ESP32-S3 · R06-003） |
| [r06-esp32-s3-porting-004.md](./r06-esp32-s3-porting-004.md) | 移植/验证 | esp32-s3 | RTOS 内核与并发：任务通知替代队列 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——任务通知替代队列（ESP32-S2 → ESP32-S3 · R06-004） |
| [r06-esp32-s3-porting-005.md](./r06-esp32-s3-porting-005.md) | 移植/验证 | esp32-s3 | 中断优先级与响应：中断标志清除与重复进入 | ESP32-S3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S3——中断标志清除与重复进入（ESP32-C6 → ESP32-S3 · R06-005） |
| [r06-esp32-s3-porting-006.md](./r06-esp32-s3-porting-006.md) | 移植/验证 | esp32-s3 | 时钟树与定时源：定时器预分频与计数周期 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——定时器预分频与计数周期（ESP32-S2 → ESP32-S3 · R06-006） |
| [r06-esp32-s3-porting-007.md](./r06-esp32-s3-porting-007.md) | 移植/验证 | esp32-s3 | 看门狗与复位安全：看门狗在 Tickless 下的处理 | ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——看门狗在 Tickless 下的处理（STM32F4 → ESP32-S3 · R06-007） |
| [r06-esp32-s3-porting-008.md](./r06-esp32-s3-porting-008.md) | 移植/验证 | esp32-s3 | 调度与实时性：SMP 负载均衡与绑核 | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——SMP 负载均衡与绑核（ESP32-C3 → ESP32-S3 · R06-008） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 450 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 7 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 89 |
| EEPROM/NVS 配置存储（`eeprom`） | 86 |
| OTA/DFU/IAP 固件升级（`ota`） | 94 |
| 分区表与启动布局（`partition`） | 92 |
| 文件系统与掉电一致性（`filesystem`） | 89 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| esp32-classic | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 7、移植/验证 6 |
| esp32-s2 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 6、工具链命令 6、错误码 6、API 对照 5、移植/验证 4 |
| esp32-s3 | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 13、错误码 11、API 对照 11、移植/验证 8 |
| esp32-c3 | 65 | 引脚映射 13、外设/寄存器 13、模块接线 8、工具链命令 9、错误码 8、API 对照 8、移植/验证 6 |
| esp32-c6 | 70 | 引脚映射 14、外设/寄存器 14、模块接线 9、工具链命令 10、错误码 8、API 对照 9、移植/验证 6 |
| esp32-others | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 14、错误码 11、API 对照 11、移植/验证 7 |
| esp32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-esp32-c3-pinout-001.md](./r07-esp32-c3-pinout-001.md) | 引脚映射 | esp32-c3 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ESP32-C3 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-C3-WROOM-02 · R07-001） |
| [r07-esp32-c3-pinout-002.md](./r07-esp32-c3-pinout-002.md) | 引脚映射 | esp32-c3 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | ESP32-C3 引脚映射速查表：AT24C 页写与写周期（ESP32-C3-DevKitM-1 · R07-002） |
| [r07-esp32-c3-pinout-003.md](./r07-esp32-c3-pinout-003.md) | 引脚映射 | esp32-c3 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ESP32-C3 引脚映射速查表：A/B 双分区 OTA（ESP32-C3-SuperMini · R07-003） |
| [r07-esp32-c3-pinout-004.md](./r07-esp32-c3-pinout-004.md) | 引脚映射 | esp32-c3 | 分区表与启动布局：分区表偏移 0x8000 | ESP32-C3 引脚映射速查表：分区表偏移 0x8000（ESP32-C3-MINI-1 · R07-004） |
| [r07-esp32-c3-pinout-005.md](./r07-esp32-c3-pinout-005.md) | 引脚映射 | esp32-c3 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ESP32-C3 引脚映射速查表：LittleFS 挂载与恢复（ESP32-C3-DevKitC-02 · R07-005） |
| [r07-esp32-c3-pinout-006.md](./r07-esp32-c3-pinout-006.md) | 引脚映射 | esp32-c3 | Flash 读写与擦除：QSPI 四线模式与模式位 | ESP32-C3 引脚映射速查表：QSPI 四线模式与模式位（ESP32-C3-WROOM-02 · R07-006） |
| [r07-esp32-c3-pinout-007.md](./r07-esp32-c3-pinout-007.md) | 引脚映射 | esp32-c3 | EEPROM/NVS 配置存储：ACK 轮询与超时 | ESP32-C3 引脚映射速查表：ACK 轮询与超时（ESP32-C3-DevKitM-1 · R07-007） |
| [r07-esp32-c3-pinout-008.md](./r07-esp32-c3-pinout-008.md) | 引脚映射 | esp32-c3 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ESP32-C3 引脚映射速查表：OTA 回滚与确认标志（ESP32-C3-SuperMini · R07-008） |
| [r07-esp32-c3-pinout-009.md](./r07-esp32-c3-pinout-009.md) | 引脚映射 | esp32-c3 | 分区表与启动布局：NVS 分区布局 | ESP32-C3 引脚映射速查表：NVS 分区布局（ESP32-C3-MINI-1 · R07-009） |
| [r07-esp32-c3-pinout-010.md](./r07-esp32-c3-pinout-010.md) | 引脚映射 | esp32-c3 | 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS | ESP32-C3 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-C3-DevKitC-02 · R07-010） |
| [r07-esp32-c3-pinout-011.md](./r07-esp32-c3-pinout-011.md) | 引脚映射 | esp32-c3 | Flash 读写与擦除：擦除粒度与页编程 | ESP32-C3 引脚映射速查表：擦除粒度与页编程（ESP32-C3-WROOM-02 · R07-011） |
| [r07-esp32-c3-pinout-012.md](./r07-esp32-c3-pinout-012.md) | 引脚映射 | esp32-c3 | EEPROM/NVS 配置存储：WP 写保护引脚 | ESP32-C3 引脚映射速查表：WP 写保护引脚（ESP32-C3-DevKitM-1 · R07-012） |
| [r07-esp32-c3-pinout-013.md](./r07-esp32-c3-pinout-013.md) | 引脚映射 | esp32-c3 | OTA/DFU/IAP 固件升级：固件签名验证 | ESP32-C3 引脚映射速查表：固件签名验证（ESP32-C3-SuperMini · R07-013） |
| [r07-esp32-c3-periph-001.md](./r07-esp32-c3-periph-001.md) | 外设/寄存器 | esp32-c3 | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32-C3 外设/寄存器速查表：USB DFU 升级（ESP32-C3-DevKitM-1 · R07-001） |
| [r07-esp32-c3-periph-002.md](./r07-esp32-c3-periph-002.md) | 外设/寄存器 | esp32-c3 | 分区表与启动布局：otadata 与启动槽 | ESP32-C3 外设/寄存器速查表：otadata 与启动槽（ESP32-C3-SuperMini · R07-002） |
| [r07-esp32-c3-periph-003.md](./r07-esp32-c3-periph-003.md) | 外设/寄存器 | esp32-c3 | 文件系统与掉电一致性：LittleFS 根目录 | ESP32-C3 外设/寄存器速查表：LittleFS 根目录（ESP32-C3-MINI-1 · R07-003） |
| [r07-esp32-c3-periph-004.md](./r07-esp32-c3-periph-004.md) | 外设/寄存器 | esp32-c3 | Flash 读写与擦除：写保护与状态寄存器 | ESP32-C3 外设/寄存器速查表：写保护与状态寄存器（ESP32-C3-DevKitC-02 · R07-004） |
| [r07-esp32-c3-periph-005.md](./r07-esp32-c3-periph-005.md) | 外设/寄存器 | esp32-c3 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32-C3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-C3-WROOM-02 · R07-005） |
| [r07-esp32-c3-periph-006.md](./r07-esp32-c3-periph-006.md) | 外设/寄存器 | esp32-c3 | OTA/DFU/IAP 固件升级：UART IAP 升级 | ESP32-C3 外设/寄存器速查表：UART IAP 升级（ESP32-C3-DevKitM-1 · R07-006） |
| [r07-esp32-c3-periph-007.md](./r07-esp32-c3-periph-007.md) | 外设/寄存器 | esp32-c3 | 分区表与启动布局：A/B 应用分区 | ESP32-C3 外设/寄存器速查表：A/B 应用分区（ESP32-C3-SuperMini · R07-007） |
| [r07-esp32-c3-periph-008.md](./r07-esp32-c3-periph-008.md) | 外设/寄存器 | esp32-c3 | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | ESP32-C3 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-C3-MINI-1 · R07-008） |
| [r07-esp32-c3-periph-009.md](./r07-esp32-c3-periph-009.md) | 外设/寄存器 | esp32-c3 | Flash 读写与擦除：XIP 与内存映射 | ESP32-C3 外设/寄存器速查表：XIP 与内存映射（ESP32-C3-DevKitC-02 · R07-009） |
| [r07-esp32-c3-periph-010.md](./r07-esp32-c3-periph-010.md) | 外设/寄存器 | esp32-c3 | EEPROM/NVS 配置存储：NVS 键值与命名空间 | ESP32-C3 外设/寄存器速查表：NVS 键值与命名空间（ESP32-C3-WROOM-02 · R07-010） |
| [r07-esp32-c3-periph-011.md](./r07-esp32-c3-periph-011.md) | 外设/寄存器 | esp32-c3 | OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换 | ESP32-C3 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-C3-DevKitM-1 · R07-011） |
| [r07-esp32-c3-periph-012.md](./r07-esp32-c3-periph-012.md) | 外设/寄存器 | esp32-c3 | 分区表与启动布局：存储数据分区 | ESP32-C3 外设/寄存器速查表：存储数据分区（ESP32-C3-SuperMini · R07-012） |
| [r07-esp32-c3-periph-013.md](./r07-esp32-c3-periph-013.md) | 外设/寄存器 | esp32-c3 | 文件系统与掉电一致性：fsync 与原子 rename | ESP32-C3 外设/寄存器速查表：fsync 与原子 rename（ESP32-C3-MINI-1 · R07-013） |
| [r07-esp32-c3-wiring-001.md](./r07-esp32-c3-wiring-001.md) | 模块接线 | esp32-c3 | 文件系统与掉电一致性：临时文件写后替换 | ESP32-C3 模块接线速查表：临时文件写后替换（ESP32-C3-SuperMini · R07-001） |
| [r07-esp32-c3-wiring-002.md](./r07-esp32-c3-wiring-002.md) | 模块接线 | esp32-c3 | Flash 读写与擦除：双 Bank 交换与回滚 | ESP32-C3 模块接线速查表：双 Bank 交换与回滚（ESP32-C3-MINI-1 · R07-002） |
| [r07-esp32-c3-wiring-003.md](./r07-esp32-c3-wiring-003.md) | 模块接线 | esp32-c3 | EEPROM/NVS 配置存储：配置区记录与回收 | ESP32-C3 模块接线速查表：配置区记录与回收（ESP32-C3-DevKitC-02 · R07-003） |
| [r07-esp32-c3-wiring-004.md](./r07-esp32-c3-wiring-004.md) | 模块接线 | esp32-c3 | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | ESP32-C3 模块接线速查表：USB 串口下载与 OTA（ESP32-C3-WROOM-02 · R07-004） |
| [r07-esp32-c3-wiring-005.md](./r07-esp32-c3-wiring-005.md) | 模块接线 | esp32-c3 | 分区表与启动布局：链接脚本与 Flash 偏移 | ESP32-C3 模块接线速查表：链接脚本与 Flash 偏移（ESP32-C3-DevKitM-1 · R07-005） |
| [r07-esp32-c3-wiring-006.md](./r07-esp32-c3-wiring-006.md) | 模块接线 | esp32-c3 | 文件系统与掉电一致性：目录项与掉电恢复 | ESP32-C3 模块接线速查表：目录项与掉电恢复（ESP32-C3-SuperMini · R07-006） |
| [r07-esp32-c3-wiring-007.md](./r07-esp32-c3-wiring-007.md) | 模块接线 | esp32-c3 | Flash 读写与擦除：坏块与寿命管理 | ESP32-C3 模块接线速查表：坏块与寿命管理（ESP32-C3-MINI-1 · R07-007） |
| [r07-esp32-c3-wiring-008.md](./r07-esp32-c3-wiring-008.md) | 模块接线 | esp32-c3 | EEPROM/NVS 配置存储：NVS 配置后端 | ESP32-C3 模块接线速查表：NVS 配置后端（ESP32-C3-DevKitC-02 · R07-008） |
| [r07-esp32-c3-toolchain-001.md](./r07-esp32-c3-toolchain-001.md) | 工具链命令 | esp32-c3 | EEPROM/NVS 配置存储：eFuse/配置区写入 | ESP32-C3 工具链命令速查表：eFuse/配置区写入（ESP32-C3-MINI-1 · R07-001） |
| [r07-esp32-c3-toolchain-002.md](./r07-esp32-c3-toolchain-002.md) | 工具链命令 | esp32-c3 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ESP32-C3 工具链命令速查表：Bootloader 自身升级（ESP32-C3-DevKitC-02 · R07-002） |
| [r07-esp32-c3-toolchain-003.md](./r07-esp32-c3-toolchain-003.md) | 工具链命令 | esp32-c3 | 分区表与启动布局：参数页双备份 | ESP32-C3 工具链命令速查表：参数页双备份（ESP32-C3-WROOM-02 · R07-003） |
| [r07-esp32-c3-toolchain-004.md](./r07-esp32-c3-toolchain-004.md) | 工具链命令 | esp32-c3 | 文件系统与掉电一致性：挂载失败排查 | ESP32-C3 工具链命令速查表：挂载失败排查（ESP32-C3-DevKitM-1 · R07-004） |
| [r07-esp32-c3-toolchain-005.md](./r07-esp32-c3-toolchain-005.md) | 工具链命令 | esp32-c3 | Flash 读写与擦除：SPI 时序与上拉 | ESP32-C3 工具链命令速查表：SPI 时序与上拉（ESP32-C3-SuperMini · R07-005） |
| [r07-esp32-c3-toolchain-006.md](./r07-esp32-c3-toolchain-006.md) | 工具链命令 | esp32-c3 | EEPROM/NVS 配置存储：掉电配置原子写 | ESP32-C3 工具链命令速查表：掉电配置原子写（ESP32-C3-MINI-1 · R07-006） |
| [r07-esp32-c3-toolchain-007.md](./r07-esp32-c3-toolchain-007.md) | 工具链命令 | esp32-c3 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | ESP32-C3 工具链命令速查表：升级状态机与断电恢复（ESP32-C3-DevKitC-02 · R07-007） |
| [r07-esp32-c3-toolchain-008.md](./r07-esp32-c3-toolchain-008.md) | 工具链命令 | esp32-c3 | 分区表与启动布局：扇区与分区边界对齐 | ESP32-C3 工具链命令速查表：扇区与分区边界对齐（ESP32-C3-WROOM-02 · R07-008） |
| [r07-esp32-c3-toolchain-009.md](./r07-esp32-c3-toolchain-009.md) | 工具链命令 | esp32-c3 | 文件系统与掉电一致性：空间不足与扩容 | ESP32-C3 工具链命令速查表：空间不足与扩容（ESP32-C3-DevKitM-1 · R07-009） |
| [r07-esp32-c3-error-001.md](./r07-esp32-c3-error-001.md) | 错误码 | esp32-c3 | 分区表与启动布局：分区标签命名 | ESP32-C3 错误码速查表：分区标签命名（ESP32-C3-DevKitC-02 · R07-001） |
| [r07-esp32-c3-error-002.md](./r07-esp32-c3-error-002.md) | 错误码 | esp32-c3 | 文件系统与掉电一致性：磨损均衡与块分配 | ESP32-C3 错误码速查表：磨损均衡与块分配（ESP32-C3-WROOM-02 · R07-002） |
| [r07-esp32-c3-error-003.md](./r07-esp32-c3-error-003.md) | 错误码 | esp32-c3 | Flash 读写与擦除：容量识别与 0x9F 命令 | ESP32-C3 错误码速查表：容量识别与 0x9F 命令（ESP32-C3-DevKitM-1 · R07-003） |
| [r07-esp32-c3-error-004.md](./r07-esp32-c3-error-004.md) | 错误码 | esp32-c3 | EEPROM/NVS 配置存储：配置版本迁移 | ESP32-C3 错误码速查表：配置版本迁移（ESP32-C3-SuperMini · R07-004） |
| [r07-esp32-c3-error-005.md](./r07-esp32-c3-error-005.md) | 错误码 | esp32-c3 | OTA/DFU/IAP 固件升级：升级前后配置保留 | ESP32-C3 错误码速查表：升级前后配置保留（ESP32-C3-MINI-1 · R07-005） |
| [r07-esp32-c3-error-006.md](./r07-esp32-c3-error-006.md) | 错误码 | esp32-c3 | 分区表与启动布局：分区容量计算 | ESP32-C3 错误码速查表：分区容量计算（ESP32-C3-DevKitC-02 · R07-006） |
| [r07-esp32-c3-error-007.md](./r07-esp32-c3-error-007.md) | 错误码 | esp32-c3 | 文件系统与掉电一致性：文件系统块大小 | ESP32-C3 错误码速查表：文件系统块大小（ESP32-C3-WROOM-02 · R07-007） |
| [r07-esp32-c3-error-008.md](./r07-esp32-c3-error-008.md) | 错误码 | esp32-c3 | Flash 读写与擦除：页编程对齐边界 | ESP32-C3 错误码速查表：页编程对齐边界（ESP32-C3-DevKitM-1 · R07-008） |
| [r07-esp32-c3-api-001.md](./r07-esp32-c3-api-001.md) | API 对照 | esp32-c3 | Flash 读写与擦除：Flash 寿命与数据保持 | ESP32-C3 API 对照速查表：Flash 寿命与数据保持（ESP32-C3-WROOM-02 · R07-001） |
| [r07-esp32-c3-api-002.md](./r07-esp32-c3-api-002.md) | API 对照 | esp32-c3 | EEPROM/NVS 配置存储：配置区对齐与填充 | ESP32-C3 API 对照速查表：配置区对齐与填充（ESP32-C3-DevKitM-1 · R07-002） |
| [r07-esp32-c3-api-003.md](./r07-esp32-c3-api-003.md) | API 对照 | esp32-c3 | OTA/DFU/IAP 固件升级：升级日志与上报 | ESP32-C3 API 对照速查表：升级日志与上报（ESP32-C3-SuperMini · R07-003） |
| [r07-esp32-c3-api-004.md](./r07-esp32-c3-api-004.md) | API 对照 | esp32-c3 | 分区表与启动布局：FATFS 分区对齐 | ESP32-C3 API 对照速查表：FATFS 分区对齐（ESP32-C3-MINI-1 · R07-004） |
| [r07-esp32-c3-api-005.md](./r07-esp32-c3-api-005.md) | API 对照 | esp32-c3 | 文件系统与掉电一致性：文件系统日志模式 | ESP32-C3 API 对照速查表：文件系统日志模式（ESP32-C3-DevKitC-02 · R07-005） |
| [r07-esp32-c3-api-006.md](./r07-esp32-c3-api-006.md) | API 对照 | esp32-c3 | Flash 读写与擦除：外部 Flash 供电与去耦 | ESP32-C3 API 对照速查表：外部 Flash 供电与去耦（ESP32-C3-WROOM-02 · R07-006） |
| [r07-esp32-c3-api-007.md](./r07-esp32-c3-api-007.md) | API 对照 | esp32-c3 | EEPROM/NVS 配置存储：eFuse 与 OTP 存储 | ESP32-C3 API 对照速查表：eFuse 与 OTP 存储（ESP32-C3-DevKitM-1 · R07-007） |
| [r07-esp32-c3-api-008.md](./r07-esp32-c3-api-008.md) | API 对照 | esp32-c3 | OTA/DFU/IAP 固件升级：分区表匹配校验 | ESP32-C3 API 对照速查表：分区表匹配校验（ESP32-C3-SuperMini · R07-008） |
| [r07-esp32-c3-porting-001.md](./r07-esp32-c3-porting-001.md) | 移植/验证 | esp32-c3 | OTA/DFU/IAP 固件升级：密文固件与解密 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——密文固件与解密（ESP32-S3 → ESP32-C3 · R07-001） |
| [r07-esp32-c3-porting-002.md](./r07-esp32-c3-porting-002.md) | 移植/验证 | esp32-c3 | 分区表与启动布局：分区表 CSV 与偏移 | ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——分区表 CSV 与偏移（STM32F4 → ESP32-C3 · R07-002） |
| [r07-esp32-c3-porting-003.md](./r07-esp32-c3-porting-003.md) | 移植/验证 | esp32-c3 | 文件系统与掉电一致性：分区格式化 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——分区格式化（ESP32-S3 → ESP32-C3 · R07-003） |
| [r07-esp32-c3-porting-004.md](./r07-esp32-c3-porting-004.md) | 移植/验证 | esp32-c3 | Flash 读写与擦除：量产烧录与校验 | ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——量产烧录与校验（ESP32-S2 → ESP32-C3 · R07-004） |
| [r07-esp32-c3-porting-005.md](./r07-esp32-c3-porting-005.md) | 移植/验证 | esp32-c3 | EEPROM/NVS 配置存储：配置回滚与默认值 | ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——配置回滚与默认值（ESP32-S3 → ESP32-C3 · R07-005） |
| [r07-esp32-c3-porting-006.md](./r07-esp32-c3-porting-006.md) | 移植/验证 | esp32-c3 | OTA/DFU/IAP 固件升级：升级失败自动回退 | ESP32-C3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C3——升级失败自动回退（ESP32-C6 → ESP32-C3 · R07-006） |
| [r07-esp32-c6-pinout-001.md](./r07-esp32-c6-pinout-001.md) | 引脚映射 | esp32-c6 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ESP32-C6 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-C6-DevKitC-1 · R07-001） |
| [r07-esp32-c6-pinout-002.md](./r07-esp32-c6-pinout-002.md) | 引脚映射 | esp32-c6 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | ESP32-C6 引脚映射速查表：AT24C 页写与写周期（ESP32-C6-WROOM-1 · R07-002） |
| [r07-esp32-c6-pinout-003.md](./r07-esp32-c6-pinout-003.md) | 引脚映射 | esp32-c6 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ESP32-C6 引脚映射速查表：A/B 双分区 OTA（ESP32-C6-DevKitM-1 · R07-003） |
| [r07-esp32-c6-pinout-004.md](./r07-esp32-c6-pinout-004.md) | 引脚映射 | esp32-c6 | 分区表与启动布局：分区表偏移 0x8000 | ESP32-C6 引脚映射速查表：分区表偏移 0x8000（ESP32-C6-MINI-1 · R07-004） |
| [r07-esp32-c6-pinout-005.md](./r07-esp32-c6-pinout-005.md) | 引脚映射 | esp32-c6 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ESP32-C6 引脚映射速查表：LittleFS 挂载与恢复（ESP32-C6-WROOM-1-N8 · R07-005） |
| [r07-esp32-c6-pinout-006.md](./r07-esp32-c6-pinout-006.md) | 引脚映射 | esp32-c6 | Flash 读写与擦除：QSPI 四线模式与模式位 | ESP32-C6 引脚映射速查表：QSPI 四线模式与模式位（ESP32-C6-DevKitC-1 · R07-006） |
| [r07-esp32-c6-pinout-007.md](./r07-esp32-c6-pinout-007.md) | 引脚映射 | esp32-c6 | EEPROM/NVS 配置存储：ACK 轮询与超时 | ESP32-C6 引脚映射速查表：ACK 轮询与超时（ESP32-C6-WROOM-1 · R07-007） |
| [r07-esp32-c6-pinout-008.md](./r07-esp32-c6-pinout-008.md) | 引脚映射 | esp32-c6 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ESP32-C6 引脚映射速查表：OTA 回滚与确认标志（ESP32-C6-DevKitM-1 · R07-008） |
| [r07-esp32-c6-pinout-009.md](./r07-esp32-c6-pinout-009.md) | 引脚映射 | esp32-c6 | 分区表与启动布局：NVS 分区布局 | ESP32-C6 引脚映射速查表：NVS 分区布局（ESP32-C6-MINI-1 · R07-009） |
| [r07-esp32-c6-pinout-010.md](./r07-esp32-c6-pinout-010.md) | 引脚映射 | esp32-c6 | 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS | ESP32-C6 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-C6-WROOM-1-N8 · R07-010） |
| [r07-esp32-c6-pinout-011.md](./r07-esp32-c6-pinout-011.md) | 引脚映射 | esp32-c6 | Flash 读写与擦除：擦除粒度与页编程 | ESP32-C6 引脚映射速查表：擦除粒度与页编程（ESP32-C6-DevKitC-1 · R07-011） |
| [r07-esp32-c6-pinout-012.md](./r07-esp32-c6-pinout-012.md) | 引脚映射 | esp32-c6 | EEPROM/NVS 配置存储：WP 写保护引脚 | ESP32-C6 引脚映射速查表：WP 写保护引脚（ESP32-C6-WROOM-1 · R07-012） |
| [r07-esp32-c6-pinout-013.md](./r07-esp32-c6-pinout-013.md) | 引脚映射 | esp32-c6 | OTA/DFU/IAP 固件升级：固件签名验证 | ESP32-C6 引脚映射速查表：固件签名验证（ESP32-C6-DevKitM-1 · R07-013） |
| [r07-esp32-c6-pinout-014.md](./r07-esp32-c6-pinout-014.md) | 引脚映射 | esp32-c6 | 分区表与启动布局：PHY 数据分区 | ESP32-C6 引脚映射速查表：PHY 数据分区（ESP32-C6-MINI-1 · R07-014） |
| [r07-esp32-c6-periph-001.md](./r07-esp32-c6-periph-001.md) | 外设/寄存器 | esp32-c6 | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32-C6 外设/寄存器速查表：USB DFU 升级（ESP32-C6-WROOM-1 · R07-001） |
| [r07-esp32-c6-periph-002.md](./r07-esp32-c6-periph-002.md) | 外设/寄存器 | esp32-c6 | 分区表与启动布局：otadata 与启动槽 | ESP32-C6 外设/寄存器速查表：otadata 与启动槽（ESP32-C6-DevKitM-1 · R07-002） |
| [r07-esp32-c6-periph-003.md](./r07-esp32-c6-periph-003.md) | 外设/寄存器 | esp32-c6 | 文件系统与掉电一致性：LittleFS 根目录 | ESP32-C6 外设/寄存器速查表：LittleFS 根目录（ESP32-C6-MINI-1 · R07-003） |
| [r07-esp32-c6-periph-004.md](./r07-esp32-c6-periph-004.md) | 外设/寄存器 | esp32-c6 | Flash 读写与擦除：写保护与状态寄存器 | ESP32-C6 外设/寄存器速查表：写保护与状态寄存器（ESP32-C6-WROOM-1-N8 · R07-004） |
| [r07-esp32-c6-periph-005.md](./r07-esp32-c6-periph-005.md) | 外设/寄存器 | esp32-c6 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32-C6 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-C6-DevKitC-1 · R07-005） |
| [r07-esp32-c6-periph-006.md](./r07-esp32-c6-periph-006.md) | 外设/寄存器 | esp32-c6 | OTA/DFU/IAP 固件升级：UART IAP 升级 | ESP32-C6 外设/寄存器速查表：UART IAP 升级（ESP32-C6-WROOM-1 · R07-006） |
| [r07-esp32-c6-periph-007.md](./r07-esp32-c6-periph-007.md) | 外设/寄存器 | esp32-c6 | 分区表与启动布局：A/B 应用分区 | ESP32-C6 外设/寄存器速查表：A/B 应用分区（ESP32-C6-DevKitM-1 · R07-007） |
| [r07-esp32-c6-periph-008.md](./r07-esp32-c6-periph-008.md) | 外设/寄存器 | esp32-c6 | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | ESP32-C6 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-C6-MINI-1 · R07-008） |
| [r07-esp32-c6-periph-009.md](./r07-esp32-c6-periph-009.md) | 外设/寄存器 | esp32-c6 | Flash 读写与擦除：XIP 与内存映射 | ESP32-C6 外设/寄存器速查表：XIP 与内存映射（ESP32-C6-WROOM-1-N8 · R07-009） |
| [r07-esp32-c6-periph-010.md](./r07-esp32-c6-periph-010.md) | 外设/寄存器 | esp32-c6 | EEPROM/NVS 配置存储：NVS 键值与命名空间 | ESP32-C6 外设/寄存器速查表：NVS 键值与命名空间（ESP32-C6-DevKitC-1 · R07-010） |
| [r07-esp32-c6-periph-011.md](./r07-esp32-c6-periph-011.md) | 外设/寄存器 | esp32-c6 | OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换 | ESP32-C6 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-C6-WROOM-1 · R07-011） |
| [r07-esp32-c6-periph-012.md](./r07-esp32-c6-periph-012.md) | 外设/寄存器 | esp32-c6 | 分区表与启动布局：存储数据分区 | ESP32-C6 外设/寄存器速查表：存储数据分区（ESP32-C6-DevKitM-1 · R07-012） |
| [r07-esp32-c6-periph-013.md](./r07-esp32-c6-periph-013.md) | 外设/寄存器 | esp32-c6 | 文件系统与掉电一致性：fsync 与原子 rename | ESP32-C6 外设/寄存器速查表：fsync 与原子 rename（ESP32-C6-MINI-1 · R07-013） |
| [r07-esp32-c6-periph-014.md](./r07-esp32-c6-periph-014.md) | 外设/寄存器 | esp32-c6 | Flash 读写与擦除：Flash 加密与 eFuse | ESP32-C6 外设/寄存器速查表：Flash 加密与 eFuse（ESP32-C6-WROOM-1-N8 · R07-014） |
| [r07-esp32-c6-wiring-001.md](./r07-esp32-c6-wiring-001.md) | 模块接线 | esp32-c6 | 文件系统与掉电一致性：临时文件写后替换 | ESP32-C6 模块接线速查表：临时文件写后替换（ESP32-C6-DevKitM-1 · R07-001） |
| [r07-esp32-c6-wiring-002.md](./r07-esp32-c6-wiring-002.md) | 模块接线 | esp32-c6 | Flash 读写与擦除：双 Bank 交换与回滚 | ESP32-C6 模块接线速查表：双 Bank 交换与回滚（ESP32-C6-MINI-1 · R07-002） |
| [r07-esp32-c6-wiring-003.md](./r07-esp32-c6-wiring-003.md) | 模块接线 | esp32-c6 | EEPROM/NVS 配置存储：配置区记录与回收 | ESP32-C6 模块接线速查表：配置区记录与回收（ESP32-C6-WROOM-1-N8 · R07-003） |
| [r07-esp32-c6-wiring-004.md](./r07-esp32-c6-wiring-004.md) | 模块接线 | esp32-c6 | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | ESP32-C6 模块接线速查表：USB 串口下载与 OTA（ESP32-C6-DevKitC-1 · R07-004） |
| [r07-esp32-c6-wiring-005.md](./r07-esp32-c6-wiring-005.md) | 模块接线 | esp32-c6 | 分区表与启动布局：链接脚本与 Flash 偏移 | ESP32-C6 模块接线速查表：链接脚本与 Flash 偏移（ESP32-C6-WROOM-1 · R07-005） |
| [r07-esp32-c6-wiring-006.md](./r07-esp32-c6-wiring-006.md) | 模块接线 | esp32-c6 | 文件系统与掉电一致性：目录项与掉电恢复 | ESP32-C6 模块接线速查表：目录项与掉电恢复（ESP32-C6-DevKitM-1 · R07-006） |
| [r07-esp32-c6-wiring-007.md](./r07-esp32-c6-wiring-007.md) | 模块接线 | esp32-c6 | Flash 读写与擦除：坏块与寿命管理 | ESP32-C6 模块接线速查表：坏块与寿命管理（ESP32-C6-MINI-1 · R07-007） |
| [r07-esp32-c6-wiring-008.md](./r07-esp32-c6-wiring-008.md) | 模块接线 | esp32-c6 | EEPROM/NVS 配置存储：NVS 配置后端 | ESP32-C6 模块接线速查表：NVS 配置后端（ESP32-C6-WROOM-1-N8 · R07-008） |
| [r07-esp32-c6-wiring-009.md](./r07-esp32-c6-wiring-009.md) | 模块接线 | esp32-c6 | OTA/DFU/IAP 固件升级：HTTPS OTA 与断点续传 | ESP32-C6 模块接线速查表：HTTPS OTA 与断点续传（ESP32-C6-DevKitC-1 · R07-009） |
| [r07-esp32-c6-toolchain-001.md](./r07-esp32-c6-toolchain-001.md) | 工具链命令 | esp32-c6 | EEPROM/NVS 配置存储：eFuse/配置区写入 | ESP32-C6 工具链命令速查表：eFuse/配置区写入（ESP32-C6-MINI-1 · R07-001） |
| [r07-esp32-c6-toolchain-002.md](./r07-esp32-c6-toolchain-002.md) | 工具链命令 | esp32-c6 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ESP32-C6 工具链命令速查表：Bootloader 自身升级（ESP32-C6-WROOM-1-N8 · R07-002） |
| [r07-esp32-c6-toolchain-003.md](./r07-esp32-c6-toolchain-003.md) | 工具链命令 | esp32-c6 | 分区表与启动布局：参数页双备份 | ESP32-C6 工具链命令速查表：参数页双备份（ESP32-C6-DevKitC-1 · R07-003） |
| [r07-esp32-c6-toolchain-004.md](./r07-esp32-c6-toolchain-004.md) | 工具链命令 | esp32-c6 | 文件系统与掉电一致性：挂载失败排查 | ESP32-C6 工具链命令速查表：挂载失败排查（ESP32-C6-WROOM-1 · R07-004） |
| [r07-esp32-c6-toolchain-005.md](./r07-esp32-c6-toolchain-005.md) | 工具链命令 | esp32-c6 | Flash 读写与擦除：SPI 时序与上拉 | ESP32-C6 工具链命令速查表：SPI 时序与上拉（ESP32-C6-DevKitM-1 · R07-005） |
| [r07-esp32-c6-toolchain-006.md](./r07-esp32-c6-toolchain-006.md) | 工具链命令 | esp32-c6 | EEPROM/NVS 配置存储：掉电配置原子写 | ESP32-C6 工具链命令速查表：掉电配置原子写（ESP32-C6-MINI-1 · R07-006） |
| [r07-esp32-c6-toolchain-007.md](./r07-esp32-c6-toolchain-007.md) | 工具链命令 | esp32-c6 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | ESP32-C6 工具链命令速查表：升级状态机与断电恢复（ESP32-C6-WROOM-1-N8 · R07-007） |
| [r07-esp32-c6-toolchain-008.md](./r07-esp32-c6-toolchain-008.md) | 工具链命令 | esp32-c6 | 分区表与启动布局：扇区与分区边界对齐 | ESP32-C6 工具链命令速查表：扇区与分区边界对齐（ESP32-C6-DevKitC-1 · R07-008） |
| [r07-esp32-c6-toolchain-009.md](./r07-esp32-c6-toolchain-009.md) | 工具链命令 | esp32-c6 | 文件系统与掉电一致性：空间不足与扩容 | ESP32-C6 工具链命令速查表：空间不足与扩容（ESP32-C6-WROOM-1 · R07-009） |
| [r07-esp32-c6-toolchain-010.md](./r07-esp32-c6-toolchain-010.md) | 工具链命令 | esp32-c6 | Flash 读写与擦除：片选与总线共享 | ESP32-C6 工具链命令速查表：片选与总线共享（ESP32-C6-DevKitM-1 · R07-010） |
| [r07-esp32-c6-error-001.md](./r07-esp32-c6-error-001.md) | 错误码 | esp32-c6 | 分区表与启动布局：分区标签命名 | ESP32-C6 错误码速查表：分区标签命名（ESP32-C6-WROOM-1-N8 · R07-001） |
| [r07-esp32-c6-error-002.md](./r07-esp32-c6-error-002.md) | 错误码 | esp32-c6 | 文件系统与掉电一致性：磨损均衡与块分配 | ESP32-C6 错误码速查表：磨损均衡与块分配（ESP32-C6-DevKitC-1 · R07-002） |
| [r07-esp32-c6-error-003.md](./r07-esp32-c6-error-003.md) | 错误码 | esp32-c6 | Flash 读写与擦除：容量识别与 0x9F 命令 | ESP32-C6 错误码速查表：容量识别与 0x9F 命令（ESP32-C6-WROOM-1 · R07-003） |
| [r07-esp32-c6-error-004.md](./r07-esp32-c6-error-004.md) | 错误码 | esp32-c6 | EEPROM/NVS 配置存储：配置版本迁移 | ESP32-C6 错误码速查表：配置版本迁移（ESP32-C6-DevKitM-1 · R07-004） |
| [r07-esp32-c6-error-005.md](./r07-esp32-c6-error-005.md) | 错误码 | esp32-c6 | OTA/DFU/IAP 固件升级：升级前后配置保留 | ESP32-C6 错误码速查表：升级前后配置保留（ESP32-C6-MINI-1 · R07-005） |
| [r07-esp32-c6-error-006.md](./r07-esp32-c6-error-006.md) | 错误码 | esp32-c6 | 分区表与启动布局：分区容量计算 | ESP32-C6 错误码速查表：分区容量计算（ESP32-C6-WROOM-1-N8 · R07-006） |
| [r07-esp32-c6-error-007.md](./r07-esp32-c6-error-007.md) | 错误码 | esp32-c6 | 文件系统与掉电一致性：文件系统块大小 | ESP32-C6 错误码速查表：文件系统块大小（ESP32-C6-DevKitC-1 · R07-007） |
| [r07-esp32-c6-error-008.md](./r07-esp32-c6-error-008.md) | 错误码 | esp32-c6 | Flash 读写与擦除：页编程对齐边界 | ESP32-C6 错误码速查表：页编程对齐边界（ESP32-C6-WROOM-1 · R07-008） |
| [r07-esp32-c6-api-001.md](./r07-esp32-c6-api-001.md) | API 对照 | esp32-c6 | Flash 读写与擦除：Flash 寿命与数据保持 | ESP32-C6 API 对照速查表：Flash 寿命与数据保持（ESP32-C6-DevKitC-1 · R07-001） |
| [r07-esp32-c6-api-002.md](./r07-esp32-c6-api-002.md) | API 对照 | esp32-c6 | EEPROM/NVS 配置存储：配置区对齐与填充 | ESP32-C6 API 对照速查表：配置区对齐与填充（ESP32-C6-WROOM-1 · R07-002） |
| [r07-esp32-c6-api-003.md](./r07-esp32-c6-api-003.md) | API 对照 | esp32-c6 | OTA/DFU/IAP 固件升级：升级日志与上报 | ESP32-C6 API 对照速查表：升级日志与上报（ESP32-C6-DevKitM-1 · R07-003） |
| [r07-esp32-c6-api-004.md](./r07-esp32-c6-api-004.md) | API 对照 | esp32-c6 | 分区表与启动布局：FATFS 分区对齐 | ESP32-C6 API 对照速查表：FATFS 分区对齐（ESP32-C6-MINI-1 · R07-004） |
| [r07-esp32-c6-api-005.md](./r07-esp32-c6-api-005.md) | API 对照 | esp32-c6 | 文件系统与掉电一致性：文件系统日志模式 | ESP32-C6 API 对照速查表：文件系统日志模式（ESP32-C6-WROOM-1-N8 · R07-005） |
| [r07-esp32-c6-api-006.md](./r07-esp32-c6-api-006.md) | API 对照 | esp32-c6 | Flash 读写与擦除：外部 Flash 供电与去耦 | ESP32-C6 API 对照速查表：外部 Flash 供电与去耦（ESP32-C6-DevKitC-1 · R07-006） |
| [r07-esp32-c6-api-007.md](./r07-esp32-c6-api-007.md) | API 对照 | esp32-c6 | EEPROM/NVS 配置存储：eFuse 与 OTP 存储 | ESP32-C6 API 对照速查表：eFuse 与 OTP 存储（ESP32-C6-WROOM-1 · R07-007） |
| [r07-esp32-c6-api-008.md](./r07-esp32-c6-api-008.md) | API 对照 | esp32-c6 | OTA/DFU/IAP 固件升级：分区表匹配校验 | ESP32-C6 API 对照速查表：分区表匹配校验（ESP32-C6-DevKitM-1 · R07-008） |
| [r07-esp32-c6-api-009.md](./r07-esp32-c6-api-009.md) | API 对照 | esp32-c6 | 分区表与启动布局：LittleFS 分区起点 | ESP32-C6 API 对照速查表：LittleFS 分区起点（ESP32-C6-MINI-1 · R07-009） |
| [r07-esp32-c6-porting-001.md](./r07-esp32-c6-porting-001.md) | 移植/验证 | esp32-c6 | OTA/DFU/IAP 固件升级：密文固件与解密 | ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——密文固件与解密（STM32F4 → ESP32-C6 · R07-001） |
| [r07-esp32-c6-porting-002.md](./r07-esp32-c6-porting-002.md) | 移植/验证 | esp32-c6 | 分区表与启动布局：分区表 CSV 与偏移 | ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——分区表 CSV 与偏移（RP2040 → ESP32-C6 · R07-002） |
| [r07-esp32-c6-porting-003.md](./r07-esp32-c6-porting-003.md) | 移植/验证 | esp32-c6 | 文件系统与掉电一致性：分区格式化 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——分区格式化（ESP32-S3 → ESP32-C6 · R07-003） |
| [r07-esp32-c6-porting-004.md](./r07-esp32-c6-porting-004.md) | 移植/验证 | esp32-c6 | Flash 读写与擦除：量产烧录与校验 | ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——量产烧录与校验（ESP32-C3 → ESP32-C6 · R07-004） |
| [r07-esp32-c6-porting-005.md](./r07-esp32-c6-porting-005.md) | 移植/验证 | esp32-c6 | EEPROM/NVS 配置存储：配置回滚与默认值 | ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——配置回滚与默认值（RP2040 → ESP32-C6 · R07-005） |
| [r07-esp32-c6-porting-006.md](./r07-esp32-c6-porting-006.md) | 移植/验证 | esp32-c6 | OTA/DFU/IAP 固件升级：升级失败自动回退 | ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——升级失败自动回退（ESP32 classic → ESP32-C6 · R07-006） |
| [r07-esp32-classic-pinout-001.md](./r07-esp32-classic-pinout-001.md) | 引脚映射 | esp32-classic | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ESP32 classic 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-WROOM-32E · R07-001） |
| [r07-esp32-classic-pinout-002.md](./r07-esp32-classic-pinout-002.md) | 引脚映射 | esp32-classic | EEPROM/NVS 配置存储：AT24C 页写与写周期 | ESP32 classic 引脚映射速查表：AT24C 页写与写周期（ESP32-WROVER-E · R07-002） |
| [r07-esp32-classic-pinout-003.md](./r07-esp32-classic-pinout-003.md) | 引脚映射 | esp32-classic | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ESP32 classic 引脚映射速查表：A/B 双分区 OTA（ESP32-DevKitC V4 · R07-003） |
| [r07-esp32-classic-pinout-004.md](./r07-esp32-classic-pinout-004.md) | 引脚映射 | esp32-classic | 分区表与启动布局：分区表偏移 0x8000 | ESP32 classic 引脚映射速查表：分区表偏移 0x8000（ESP32-PICO-D4 · R07-004） |
| [r07-esp32-classic-pinout-005.md](./r07-esp32-classic-pinout-005.md) | 引脚映射 | esp32-classic | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ESP32 classic 引脚映射速查表：LittleFS 挂载与恢复（ESP32-WROOM-32UE · R07-005） |
| [r07-esp32-classic-pinout-006.md](./r07-esp32-classic-pinout-006.md) | 引脚映射 | esp32-classic | Flash 读写与擦除：QSPI 四线模式与模式位 | ESP32 classic 引脚映射速查表：QSPI 四线模式与模式位（ESP32-WROOM-32E · R07-006） |
| [r07-esp32-classic-pinout-007.md](./r07-esp32-classic-pinout-007.md) | 引脚映射 | esp32-classic | EEPROM/NVS 配置存储：ACK 轮询与超时 | ESP32 classic 引脚映射速查表：ACK 轮询与超时（ESP32-WROVER-E · R07-007） |
| [r07-esp32-classic-pinout-008.md](./r07-esp32-classic-pinout-008.md) | 引脚映射 | esp32-classic | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ESP32 classic 引脚映射速查表：OTA 回滚与确认标志（ESP32-DevKitC V4 · R07-008） |
| [r07-esp32-classic-pinout-009.md](./r07-esp32-classic-pinout-009.md) | 引脚映射 | esp32-classic | 分区表与启动布局：NVS 分区布局 | ESP32 classic 引脚映射速查表：NVS 分区布局（ESP32-PICO-D4 · R07-009） |
| [r07-esp32-classic-pinout-010.md](./r07-esp32-classic-pinout-010.md) | 引脚映射 | esp32-classic | 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS | ESP32 classic 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-WROOM-32UE · R07-010） |
| [r07-esp32-classic-pinout-011.md](./r07-esp32-classic-pinout-011.md) | 引脚映射 | esp32-classic | Flash 读写与擦除：擦除粒度与页编程 | ESP32 classic 引脚映射速查表：擦除粒度与页编程（ESP32-WROOM-32E · R07-011） |
| [r07-esp32-classic-pinout-012.md](./r07-esp32-classic-pinout-012.md) | 引脚映射 | esp32-classic | EEPROM/NVS 配置存储：WP 写保护引脚 | ESP32 classic 引脚映射速查表：WP 写保护引脚（ESP32-WROVER-E · R07-012） |
| [r07-esp32-classic-periph-001.md](./r07-esp32-classic-periph-001.md) | 外设/寄存器 | esp32-classic | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32 classic 外设/寄存器速查表：USB DFU 升级（ESP32-WROVER-E · R07-001） |
| [r07-esp32-classic-periph-002.md](./r07-esp32-classic-periph-002.md) | 外设/寄存器 | esp32-classic | 分区表与启动布局：otadata 与启动槽 | ESP32 classic 外设/寄存器速查表：otadata 与启动槽（ESP32-DevKitC V4 · R07-002） |
| [r07-esp32-classic-periph-003.md](./r07-esp32-classic-periph-003.md) | 外设/寄存器 | esp32-classic | 文件系统与掉电一致性：LittleFS 根目录 | ESP32 classic 外设/寄存器速查表：LittleFS 根目录（ESP32-PICO-D4 · R07-003） |
| [r07-esp32-classic-periph-004.md](./r07-esp32-classic-periph-004.md) | 外设/寄存器 | esp32-classic | Flash 读写与擦除：写保护与状态寄存器 | ESP32 classic 外设/寄存器速查表：写保护与状态寄存器（ESP32-WROOM-32UE · R07-004） |
| [r07-esp32-classic-periph-005.md](./r07-esp32-classic-periph-005.md) | 外设/寄存器 | esp32-classic | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32 classic 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-WROOM-32E · R07-005） |
| [r07-esp32-classic-periph-006.md](./r07-esp32-classic-periph-006.md) | 外设/寄存器 | esp32-classic | OTA/DFU/IAP 固件升级：UART IAP 升级 | ESP32 classic 外设/寄存器速查表：UART IAP 升级（ESP32-WROVER-E · R07-006） |
| [r07-esp32-classic-periph-007.md](./r07-esp32-classic-periph-007.md) | 外设/寄存器 | esp32-classic | 分区表与启动布局：A/B 应用分区 | ESP32 classic 外设/寄存器速查表：A/B 应用分区（ESP32-DevKitC V4 · R07-007） |
| [r07-esp32-classic-periph-008.md](./r07-esp32-classic-periph-008.md) | 外设/寄存器 | esp32-classic | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | ESP32 classic 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-PICO-D4 · R07-008） |
| [r07-esp32-classic-periph-009.md](./r07-esp32-classic-periph-009.md) | 外设/寄存器 | esp32-classic | Flash 读写与擦除：XIP 与内存映射 | ESP32 classic 外设/寄存器速查表：XIP 与内存映射（ESP32-WROOM-32UE · R07-009） |
| [r07-esp32-classic-periph-010.md](./r07-esp32-classic-periph-010.md) | 外设/寄存器 | esp32-classic | EEPROM/NVS 配置存储：NVS 键值与命名空间 | ESP32 classic 外设/寄存器速查表：NVS 键值与命名空间（ESP32-WROOM-32E · R07-010） |
| [r07-esp32-classic-periph-011.md](./r07-esp32-classic-periph-011.md) | 外设/寄存器 | esp32-classic | OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换 | ESP32 classic 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-WROVER-E · R07-011） |
| [r07-esp32-classic-periph-012.md](./r07-esp32-classic-periph-012.md) | 外设/寄存器 | esp32-classic | 分区表与启动布局：存储数据分区 | ESP32 classic 外设/寄存器速查表：存储数据分区（ESP32-DevKitC V4 · R07-012） |
| [r07-esp32-classic-wiring-001.md](./r07-esp32-classic-wiring-001.md) | 模块接线 | esp32-classic | 文件系统与掉电一致性：临时文件写后替换 | ESP32 classic 模块接线速查表：临时文件写后替换（ESP32-DevKitC V4 · R07-001） |
| [r07-esp32-classic-wiring-002.md](./r07-esp32-classic-wiring-002.md) | 模块接线 | esp32-classic | Flash 读写与擦除：双 Bank 交换与回滚 | ESP32 classic 模块接线速查表：双 Bank 交换与回滚（ESP32-PICO-D4 · R07-002） |
| [r07-esp32-classic-wiring-003.md](./r07-esp32-classic-wiring-003.md) | 模块接线 | esp32-classic | EEPROM/NVS 配置存储：配置区记录与回收 | ESP32 classic 模块接线速查表：配置区记录与回收（ESP32-WROOM-32UE · R07-003） |
| [r07-esp32-classic-wiring-004.md](./r07-esp32-classic-wiring-004.md) | 模块接线 | esp32-classic | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | ESP32 classic 模块接线速查表：USB 串口下载与 OTA（ESP32-WROOM-32E · R07-004） |
| [r07-esp32-classic-wiring-005.md](./r07-esp32-classic-wiring-005.md) | 模块接线 | esp32-classic | 分区表与启动布局：链接脚本与 Flash 偏移 | ESP32 classic 模块接线速查表：链接脚本与 Flash 偏移（ESP32-WROVER-E · R07-005） |
| [r07-esp32-classic-wiring-006.md](./r07-esp32-classic-wiring-006.md) | 模块接线 | esp32-classic | 文件系统与掉电一致性：目录项与掉电恢复 | ESP32 classic 模块接线速查表：目录项与掉电恢复（ESP32-DevKitC V4 · R07-006） |
| [r07-esp32-classic-wiring-007.md](./r07-esp32-classic-wiring-007.md) | 模块接线 | esp32-classic | Flash 读写与擦除：坏块与寿命管理 | ESP32 classic 模块接线速查表：坏块与寿命管理（ESP32-PICO-D4 · R07-007） |
| [r07-esp32-classic-toolchain-001.md](./r07-esp32-classic-toolchain-001.md) | 工具链命令 | esp32-classic | EEPROM/NVS 配置存储：eFuse/配置区写入 | ESP32 classic 工具链命令速查表：eFuse/配置区写入（ESP32-PICO-D4 · R07-001） |
| [r07-esp32-classic-toolchain-002.md](./r07-esp32-classic-toolchain-002.md) | 工具链命令 | esp32-classic | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ESP32 classic 工具链命令速查表：Bootloader 自身升级（ESP32-WROOM-32UE · R07-002） |
| [r07-esp32-classic-toolchain-003.md](./r07-esp32-classic-toolchain-003.md) | 工具链命令 | esp32-classic | 分区表与启动布局：参数页双备份 | ESP32 classic 工具链命令速查表：参数页双备份（ESP32-WROOM-32E · R07-003） |
| [r07-esp32-classic-toolchain-004.md](./r07-esp32-classic-toolchain-004.md) | 工具链命令 | esp32-classic | 文件系统与掉电一致性：挂载失败排查 | ESP32 classic 工具链命令速查表：挂载失败排查（ESP32-WROVER-E · R07-004） |
| [r07-esp32-classic-toolchain-005.md](./r07-esp32-classic-toolchain-005.md) | 工具链命令 | esp32-classic | Flash 读写与擦除：SPI 时序与上拉 | ESP32 classic 工具链命令速查表：SPI 时序与上拉（ESP32-DevKitC V4 · R07-005） |
| [r07-esp32-classic-toolchain-006.md](./r07-esp32-classic-toolchain-006.md) | 工具链命令 | esp32-classic | EEPROM/NVS 配置存储：掉电配置原子写 | ESP32 classic 工具链命令速查表：掉电配置原子写（ESP32-PICO-D4 · R07-006） |
| [r07-esp32-classic-toolchain-007.md](./r07-esp32-classic-toolchain-007.md) | 工具链命令 | esp32-classic | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | ESP32 classic 工具链命令速查表：升级状态机与断电恢复（ESP32-WROOM-32UE · R07-007） |
| [r07-esp32-classic-toolchain-008.md](./r07-esp32-classic-toolchain-008.md) | 工具链命令 | esp32-classic | 分区表与启动布局：扇区与分区边界对齐 | ESP32 classic 工具链命令速查表：扇区与分区边界对齐（ESP32-WROOM-32E · R07-008） |
| [r07-esp32-classic-toolchain-009.md](./r07-esp32-classic-toolchain-009.md) | 工具链命令 | esp32-classic | 文件系统与掉电一致性：空间不足与扩容 | ESP32 classic 工具链命令速查表：空间不足与扩容（ESP32-WROVER-E · R07-009） |
| [r07-esp32-classic-error-001.md](./r07-esp32-classic-error-001.md) | 错误码 | esp32-classic | 分区表与启动布局：分区标签命名 | ESP32 classic 错误码速查表：分区标签命名（ESP32-WROOM-32UE · R07-001） |
| [r07-esp32-classic-error-002.md](./r07-esp32-classic-error-002.md) | 错误码 | esp32-classic | 文件系统与掉电一致性：磨损均衡与块分配 | ESP32 classic 错误码速查表：磨损均衡与块分配（ESP32-WROOM-32E · R07-002） |
| [r07-esp32-classic-error-003.md](./r07-esp32-classic-error-003.md) | 错误码 | esp32-classic | Flash 读写与擦除：容量识别与 0x9F 命令 | ESP32 classic 错误码速查表：容量识别与 0x9F 命令（ESP32-WROVER-E · R07-003） |
| [r07-esp32-classic-error-004.md](./r07-esp32-classic-error-004.md) | 错误码 | esp32-classic | EEPROM/NVS 配置存储：配置版本迁移 | ESP32 classic 错误码速查表：配置版本迁移（ESP32-DevKitC V4 · R07-004） |
| [r07-esp32-classic-error-005.md](./r07-esp32-classic-error-005.md) | 错误码 | esp32-classic | OTA/DFU/IAP 固件升级：升级前后配置保留 | ESP32 classic 错误码速查表：升级前后配置保留（ESP32-PICO-D4 · R07-005） |
| [r07-esp32-classic-error-006.md](./r07-esp32-classic-error-006.md) | 错误码 | esp32-classic | 分区表与启动布局：分区容量计算 | ESP32 classic 错误码速查表：分区容量计算（ESP32-WROOM-32UE · R07-006） |
| [r07-esp32-classic-error-007.md](./r07-esp32-classic-error-007.md) | 错误码 | esp32-classic | 文件系统与掉电一致性：文件系统块大小 | ESP32 classic 错误码速查表：文件系统块大小（ESP32-WROOM-32E · R07-007） |
| [r07-esp32-classic-api-001.md](./r07-esp32-classic-api-001.md) | API 对照 | esp32-classic | Flash 读写与擦除：Flash 寿命与数据保持 | ESP32 classic API 对照速查表：Flash 寿命与数据保持（ESP32-WROOM-32E · R07-001） |
| [r07-esp32-classic-api-002.md](./r07-esp32-classic-api-002.md) | API 对照 | esp32-classic | EEPROM/NVS 配置存储：配置区对齐与填充 | ESP32 classic API 对照速查表：配置区对齐与填充（ESP32-WROVER-E · R07-002） |
| [r07-esp32-classic-api-003.md](./r07-esp32-classic-api-003.md) | API 对照 | esp32-classic | OTA/DFU/IAP 固件升级：升级日志与上报 | ESP32 classic API 对照速查表：升级日志与上报（ESP32-DevKitC V4 · R07-003） |
| [r07-esp32-classic-api-004.md](./r07-esp32-classic-api-004.md) | API 对照 | esp32-classic | 分区表与启动布局：FATFS 分区对齐 | ESP32 classic API 对照速查表：FATFS 分区对齐（ESP32-PICO-D4 · R07-004） |
| [r07-esp32-classic-api-005.md](./r07-esp32-classic-api-005.md) | API 对照 | esp32-classic | 文件系统与掉电一致性：文件系统日志模式 | ESP32 classic API 对照速查表：文件系统日志模式（ESP32-WROOM-32UE · R07-005） |
| [r07-esp32-classic-api-006.md](./r07-esp32-classic-api-006.md) | API 对照 | esp32-classic | Flash 读写与擦除：外部 Flash 供电与去耦 | ESP32 classic API 对照速查表：外部 Flash 供电与去耦（ESP32-WROOM-32E · R07-006） |
| [r07-esp32-classic-api-007.md](./r07-esp32-classic-api-007.md) | API 对照 | esp32-classic | EEPROM/NVS 配置存储：eFuse 与 OTP 存储 | ESP32 classic API 对照速查表：eFuse 与 OTP 存储（ESP32-WROVER-E · R07-007） |
| [r07-esp32-classic-porting-001.md](./r07-esp32-classic-porting-001.md) | 移植/验证 | esp32-classic | OTA/DFU/IAP 固件升级：密文固件与解密 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——密文固件与解密（ESP32-S3 → ESP32 classic · R07-001） |
| [r07-esp32-classic-porting-002.md](./r07-esp32-classic-porting-002.md) | 移植/验证 | esp32-classic | 分区表与启动布局：分区表 CSV 与偏移 | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——分区表 CSV 与偏移（STM32F4 → ESP32 classic · R07-002） |
| [r07-esp32-classic-porting-003.md](./r07-esp32-classic-porting-003.md) | 移植/验证 | esp32-classic | 文件系统与掉电一致性：分区格式化 | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——分区格式化（RP2040 → ESP32 classic · R07-003） |
| [r07-esp32-classic-porting-004.md](./r07-esp32-classic-porting-004.md) | 移植/验证 | esp32-classic | Flash 读写与擦除：量产烧录与校验 | ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——量产烧录与校验（ESP32-C3 → ESP32 classic · R07-004） |
| [r07-esp32-classic-porting-005.md](./r07-esp32-classic-porting-005.md) | 移植/验证 | esp32-classic | EEPROM/NVS 配置存储：配置回滚与默认值 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——配置回滚与默认值（ESP32-S3 → ESP32 classic · R07-005） |
| [r07-esp32-classic-porting-006.md](./r07-esp32-classic-porting-006.md) | 移植/验证 | esp32-classic | OTA/DFU/IAP 固件升级：升级失败自动回退 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——升级失败自动回退（ESP32-S3 → ESP32 classic · R07-006） |
| [r07-esp32-cross-pinout-001.md](./r07-esp32-cross-pinout-001.md) | 引脚映射 | esp32-cross | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32 classic ↔ ESP32-S2 · R07-001） |
| [r07-esp32-cross-pinout-002.md](./r07-esp32-cross-pinout-002.md) | 引脚映射 | esp32-cross | EEPROM/NVS 配置存储：AT24C 页写与写周期 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：AT24C 页写与写周期（ESP32 classic ↔ ESP32-S3 · R07-002） |
| [r07-esp32-cross-pinout-003.md](./r07-esp32-cross-pinout-003.md) | 引脚映射 | esp32-cross | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：A/B 双分区 OTA（ESP32 classic ↔ ESP32-C3 · R07-003） |
| [r07-esp32-cross-pinout-004.md](./r07-esp32-cross-pinout-004.md) | 引脚映射 | esp32-cross | 分区表与启动布局：分区表偏移 0x8000 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：分区表偏移 0x8000（ESP32 classic ↔ ESP32-C6 · R07-004） |
| [r07-esp32-cross-pinout-005.md](./r07-esp32-cross-pinout-005.md) | 引脚映射 | esp32-cross | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S2 ↔ ESP32-S3 · R07-005） |
| [r07-esp32-cross-pinout-006.md](./r07-esp32-cross-pinout-006.md) | 引脚映射 | esp32-cross | Flash 读写与擦除：QSPI 四线模式与模式位 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 引脚映射速查表：QSPI 四线模式与模式位（ESP32-S2 ↔ ESP32-C3 · R07-006） |
| [r07-esp32-cross-periph-001.md](./r07-esp32-cross-periph-001.md) | 外设/寄存器 | esp32-cross | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：USB DFU 升级（ESP32 classic ↔ ESP32-C3 · R07-001） |
| [r07-esp32-cross-periph-002.md](./r07-esp32-cross-periph-002.md) | 外设/寄存器 | esp32-cross | 分区表与启动布局：otadata 与启动槽 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：otadata 与启动槽（ESP32 classic ↔ ESP32-C6 · R07-002） |
| [r07-esp32-cross-periph-003.md](./r07-esp32-cross-periph-003.md) | 外设/寄存器 | esp32-cross | 文件系统与掉电一致性：LittleFS 根目录 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：LittleFS 根目录（ESP32-S2 ↔ ESP32-S3 · R07-003） |
| [r07-esp32-cross-periph-004.md](./r07-esp32-cross-periph-004.md) | 外设/寄存器 | esp32-cross | Flash 读写与擦除：写保护与状态寄存器 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：写保护与状态寄存器（ESP32-S2 ↔ ESP32-C3 · R07-004） |
| [r07-esp32-cross-periph-005.md](./r07-esp32-cross-periph-005.md) | 外设/寄存器 | esp32-cross | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S2 ↔ ESP32-C6 · R07-005） |
| [r07-esp32-cross-periph-006.md](./r07-esp32-cross-periph-006.md) | 外设/寄存器 | esp32-cross | OTA/DFU/IAP 固件升级：UART IAP 升级 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 外设/寄存器速查表：UART IAP 升级（ESP32-S3 ↔ ESP32-C3 · R07-006） |
| [r07-esp32-cross-wiring-001.md](./r07-esp32-cross-wiring-001.md) | 模块接线 | esp32-cross | 文件系统与掉电一致性：临时文件写后替换 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：临时文件写后替换（ESP32-S2 ↔ ESP32-S3 · R07-001） |
| [r07-esp32-cross-wiring-002.md](./r07-esp32-cross-wiring-002.md) | 模块接线 | esp32-cross | Flash 读写与擦除：双 Bank 交换与回滚 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：双 Bank 交换与回滚（ESP32-S2 ↔ ESP32-C3 · R07-002） |
| [r07-esp32-cross-wiring-003.md](./r07-esp32-cross-wiring-003.md) | 模块接线 | esp32-cross | EEPROM/NVS 配置存储：配置区记录与回收 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：配置区记录与回收（ESP32-S2 ↔ ESP32-C6 · R07-003） |
| [r07-esp32-cross-toolchain-001.md](./r07-esp32-cross-toolchain-001.md) | 工具链命令 | esp32-cross | EEPROM/NVS 配置存储：eFuse/配置区写入 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 工具链命令速查表：eFuse/配置区写入（ESP32-S2 ↔ ESP32-C6 · R07-001） |
| [r07-esp32-cross-toolchain-002.md](./r07-esp32-cross-toolchain-002.md) | 工具链命令 | esp32-cross | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：Bootloader 自身升级（ESP32-S3 ↔ ESP32-C3 · R07-002） |
| [r07-esp32-cross-toolchain-003.md](./r07-esp32-cross-toolchain-003.md) | 工具链命令 | esp32-cross | 分区表与启动布局：参数页双备份 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 工具链命令速查表：参数页双备份（ESP32-S3 ↔ ESP32-C6 · R07-003） |
| [r07-esp32-cross-toolchain-004.md](./r07-esp32-cross-toolchain-004.md) | 工具链命令 | esp32-cross | 文件系统与掉电一致性：挂载失败排查 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ ESP32-C6 · R07-004） |
| [r07-esp32-cross-error-001.md](./r07-esp32-cross-error-001.md) | 错误码 | esp32-cross | 分区表与启动布局：分区标签命名 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：分区标签命名（ESP32-S3 ↔ ESP32-C6 · R07-001） |
| [r07-esp32-cross-error-002.md](./r07-esp32-cross-error-002.md) | 错误码 | esp32-cross | 文件系统与掉电一致性：磨损均衡与块分配 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ ESP32-C6 · R07-002） |
| [r07-esp32-cross-error-003.md](./r07-esp32-cross-error-003.md) | 错误码 | esp32-cross | Flash 读写与擦除：容量识别与 0x9F 命令 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 错误码速查表：容量识别与 0x9F 命令（ESP32 classic ↔ ESP32-S2 · R07-003） |
| [r07-esp32-cross-error-004.md](./r07-esp32-cross-error-004.md) | 错误码 | esp32-cross | EEPROM/NVS 配置存储：配置版本迁移 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 错误码速查表：配置版本迁移（ESP32 classic ↔ ESP32-S3 · R07-004） |
| [r07-esp32-cross-api-001.md](./r07-esp32-cross-api-001.md) | API 对照 | esp32-cross | Flash 读写与擦除：Flash 寿命与数据保持 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 API 对照速查表：Flash 寿命与数据保持（ESP32 classic ↔ ESP32-S2 · R07-001） |
| [r07-esp32-cross-api-002.md](./r07-esp32-cross-api-002.md) | API 对照 | esp32-cross | EEPROM/NVS 配置存储：配置区对齐与填充 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 API 对照速查表：配置区对齐与填充（ESP32 classic ↔ ESP32-S3 · R07-002） |
| [r07-esp32-cross-api-003.md](./r07-esp32-cross-api-003.md) | API 对照 | esp32-cross | OTA/DFU/IAP 固件升级：升级日志与上报 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 API 对照速查表：升级日志与上报（ESP32 classic ↔ ESP32-C3 · R07-003） |
| [r07-esp32-cross-api-004.md](./r07-esp32-cross-api-004.md) | API 对照 | esp32-cross | 分区表与启动布局：FATFS 分区对齐 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 API 对照速查表：FATFS 分区对齐（ESP32 classic ↔ ESP32-C6 · R07-004） |
| [r07-esp32-cross-porting-001.md](./r07-esp32-cross-porting-001.md) | 移植/验证 | esp32-cross | OTA/DFU/IAP 固件升级：密文固件与解密 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——密文固件与解密（R07-001） |
| [r07-esp32-cross-porting-002.md](./r07-esp32-cross-porting-002.md) | 移植/验证 | esp32-cross | 分区表与启动布局：分区表 CSV 与偏移 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——分区表 CSV 与偏移（R07-002） |
| [r07-esp32-cross-porting-003.md](./r07-esp32-cross-porting-003.md) | 移植/验证 | esp32-cross | 文件系统与掉电一致性：分区格式化 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——分区格式化（R07-003） |
| [r07-esp32-others-pinout-001.md](./r07-esp32-others-pinout-001.md) | 引脚映射 | esp32-others | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ESP32-C2 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-C2-DevKitM-1 · R07-001） |
| [r07-esp32-others-pinout-002.md](./r07-esp32-others-pinout-002.md) | 引脚映射 | esp32-others | EEPROM/NVS 配置存储：AT24C 页写与写周期 | ESP32-C5 引脚映射速查表：AT24C 页写与写周期（ESP32-C5-DevKitC-1 · R07-002） |
| [r07-esp32-others-pinout-003.md](./r07-esp32-others-pinout-003.md) | 引脚映射 | esp32-others | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ESP32-C61 引脚映射速查表：A/B 双分区 OTA（ESP32-C61-DevKitC-1 · R07-003） |
| [r07-esp32-others-pinout-004.md](./r07-esp32-others-pinout-004.md) | 引脚映射 | esp32-others | 分区表与启动布局：分区表偏移 0x8000 | ESP32-H2 引脚映射速查表：分区表偏移 0x8000（ESP32-H2-DevKitM-1 · R07-004） |
| [r07-esp32-others-pinout-005.md](./r07-esp32-others-pinout-005.md) | 引脚映射 | esp32-others | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ESP32-P4 引脚映射速查表：LittleFS 挂载与恢复（ESP32-P4-Function-EV-Board · R07-005） |
| [r07-esp32-others-pinout-006.md](./r07-esp32-others-pinout-006.md) | 引脚映射 | esp32-others | Flash 读写与擦除：QSPI 四线模式与模式位 | ESP32-C2 引脚映射速查表：QSPI 四线模式与模式位（ESP32-C2-DevKitM-1 · R07-006） |
| [r07-esp32-others-pinout-007.md](./r07-esp32-others-pinout-007.md) | 引脚映射 | esp32-others | EEPROM/NVS 配置存储：ACK 轮询与超时 | ESP32-C5 引脚映射速查表：ACK 轮询与超时（ESP32-C5-DevKitC-1 · R07-007） |
| [r07-esp32-others-pinout-008.md](./r07-esp32-others-pinout-008.md) | 引脚映射 | esp32-others | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ESP32-C61 引脚映射速查表：OTA 回滚与确认标志（ESP32-C61-DevKitC-1 · R07-008） |
| [r07-esp32-others-pinout-009.md](./r07-esp32-others-pinout-009.md) | 引脚映射 | esp32-others | 分区表与启动布局：NVS 分区布局 | ESP32-H2 引脚映射速查表：NVS 分区布局（ESP32-H2-DevKitM-1 · R07-009） |
| [r07-esp32-others-pinout-010.md](./r07-esp32-others-pinout-010.md) | 引脚映射 | esp32-others | 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS | ESP32-P4 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-P4-Function-EV-Board · R07-010） |
| [r07-esp32-others-pinout-011.md](./r07-esp32-others-pinout-011.md) | 引脚映射 | esp32-others | Flash 读写与擦除：擦除粒度与页编程 | ESP32-C2 引脚映射速查表：擦除粒度与页编程（ESP32-C2-DevKitM-1 · R07-011） |
| [r07-esp32-others-pinout-012.md](./r07-esp32-others-pinout-012.md) | 引脚映射 | esp32-others | EEPROM/NVS 配置存储：WP 写保护引脚 | ESP32-C5 引脚映射速查表：WP 写保护引脚（ESP32-C5-DevKitC-1 · R07-012） |
| [r07-esp32-others-pinout-013.md](./r07-esp32-others-pinout-013.md) | 引脚映射 | esp32-others | OTA/DFU/IAP 固件升级：固件签名验证 | ESP32-C61 引脚映射速查表：固件签名验证（ESP32-C61-DevKitC-1 · R07-013） |
| [r07-esp32-others-pinout-014.md](./r07-esp32-others-pinout-014.md) | 引脚映射 | esp32-others | 分区表与启动布局：PHY 数据分区 | ESP32-H2 引脚映射速查表：PHY 数据分区（ESP32-H2-DevKitM-1 · R07-014） |
| [r07-esp32-others-pinout-015.md](./r07-esp32-others-pinout-015.md) | 引脚映射 | esp32-others | 文件系统与掉电一致性：FATFS 长文件名配置 | ESP32-P4 引脚映射速查表：FATFS 长文件名配置（ESP32-P4-Function-EV-Board · R07-015） |
| [r07-esp32-others-pinout-016.md](./r07-esp32-others-pinout-016.md) | 引脚映射 | esp32-others | Flash 读写与擦除：写保护与状态寄存器 | ESP32-C2 引脚映射速查表：写保护与状态寄存器（ESP32-C2-DevKitM-1 · R07-016） |
| [r07-esp32-others-pinout-017.md](./r07-esp32-others-pinout-017.md) | 引脚映射 | esp32-others | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32-C5 引脚映射速查表：I2C 地址偏移与 A2-A0（ESP32-C5-DevKitC-1 · R07-017） |
| [r07-esp32-others-pinout-018.md](./r07-esp32-others-pinout-018.md) | 引脚映射 | esp32-others | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32-C61 引脚映射速查表：USB DFU 升级（ESP32-C61-DevKitC-1 · R07-018） |
| [r07-esp32-others-periph-001.md](./r07-esp32-others-periph-001.md) | 外设/寄存器 | esp32-others | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32-C5 外设/寄存器速查表：USB DFU 升级（ESP32-C5-DevKitC-1 · R07-001） |
| [r07-esp32-others-periph-002.md](./r07-esp32-others-periph-002.md) | 外设/寄存器 | esp32-others | 分区表与启动布局：otadata 与启动槽 | ESP32-C61 外设/寄存器速查表：otadata 与启动槽（ESP32-C61-DevKitC-1 · R07-002） |
| [r07-esp32-others-periph-003.md](./r07-esp32-others-periph-003.md) | 外设/寄存器 | esp32-others | 文件系统与掉电一致性：LittleFS 根目录 | ESP32-H2 外设/寄存器速查表：LittleFS 根目录（ESP32-H2-DevKitM-1 · R07-003） |
| [r07-esp32-others-periph-004.md](./r07-esp32-others-periph-004.md) | 外设/寄存器 | esp32-others | Flash 读写与擦除：写保护与状态寄存器 | ESP32-P4 外设/寄存器速查表：写保护与状态寄存器（ESP32-P4-Function-EV-Board · R07-004） |
| [r07-esp32-others-periph-005.md](./r07-esp32-others-periph-005.md) | 外设/寄存器 | esp32-others | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32-C2 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-C2-DevKitM-1 · R07-005） |
| [r07-esp32-others-periph-006.md](./r07-esp32-others-periph-006.md) | 外设/寄存器 | esp32-others | OTA/DFU/IAP 固件升级：UART IAP 升级 | ESP32-C5 外设/寄存器速查表：UART IAP 升级（ESP32-C5-DevKitC-1 · R07-006） |
| [r07-esp32-others-periph-007.md](./r07-esp32-others-periph-007.md) | 外设/寄存器 | esp32-others | 分区表与启动布局：A/B 应用分区 | ESP32-C61 外设/寄存器速查表：A/B 应用分区（ESP32-C61-DevKitC-1 · R07-007） |
| [r07-esp32-others-periph-008.md](./r07-esp32-others-periph-008.md) | 外设/寄存器 | esp32-others | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | ESP32-H2 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-H2-DevKitM-1 · R07-008） |
| [r07-esp32-others-periph-009.md](./r07-esp32-others-periph-009.md) | 外设/寄存器 | esp32-others | Flash 读写与擦除：XIP 与内存映射 | ESP32-P4 外设/寄存器速查表：XIP 与内存映射（ESP32-P4-Function-EV-Board · R07-009） |
| [r07-esp32-others-periph-010.md](./r07-esp32-others-periph-010.md) | 外设/寄存器 | esp32-others | EEPROM/NVS 配置存储：NVS 键值与命名空间 | ESP32-C2 外设/寄存器速查表：NVS 键值与命名空间（ESP32-C2-DevKitM-1 · R07-010） |
| [r07-esp32-others-periph-011.md](./r07-esp32-others-periph-011.md) | 外设/寄存器 | esp32-others | OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换 | ESP32-C5 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-C5-DevKitC-1 · R07-011） |
| [r07-esp32-others-periph-012.md](./r07-esp32-others-periph-012.md) | 外设/寄存器 | esp32-others | 分区表与启动布局：存储数据分区 | ESP32-C61 外设/寄存器速查表：存储数据分区（ESP32-C61-DevKitC-1 · R07-012） |
| [r07-esp32-others-periph-013.md](./r07-esp32-others-periph-013.md) | 外设/寄存器 | esp32-others | 文件系统与掉电一致性：fsync 与原子 rename | ESP32-H2 外设/寄存器速查表：fsync 与原子 rename（ESP32-H2-DevKitM-1 · R07-013） |
| [r07-esp32-others-periph-014.md](./r07-esp32-others-periph-014.md) | 外设/寄存器 | esp32-others | Flash 读写与擦除：Flash 加密与 eFuse | ESP32-P4 外设/寄存器速查表：Flash 加密与 eFuse（ESP32-P4-Function-EV-Board · R07-014） |
| [r07-esp32-others-periph-015.md](./r07-esp32-others-periph-015.md) | 外设/寄存器 | esp32-others | EEPROM/NVS 配置存储：NVS 页满与垃圾回收 | ESP32-C2 外设/寄存器速查表：NVS 页满与垃圾回收（ESP32-C2-DevKitM-1 · R07-015） |
| [r07-esp32-others-periph-016.md](./r07-esp32-others-periph-016.md) | 外设/寄存器 | esp32-others | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | ESP32-C5 外设/寄存器速查表：USB 串口下载与 OTA（ESP32-C5-DevKitC-1 · R07-016） |
| [r07-esp32-others-periph-017.md](./r07-esp32-others-periph-017.md) | 外设/寄存器 | esp32-others | 分区表与启动布局：链接脚本与 Flash 偏移 | ESP32-C61 外设/寄存器速查表：链接脚本与 Flash 偏移（ESP32-C61-DevKitC-1 · R07-017） |
| [r07-esp32-others-periph-018.md](./r07-esp32-others-periph-018.md) | 外设/寄存器 | esp32-others | 文件系统与掉电一致性：临时文件写后替换 | ESP32-H2 外设/寄存器速查表：临时文件写后替换（ESP32-H2-DevKitM-1 · R07-018） |
| [r07-esp32-others-wiring-001.md](./r07-esp32-others-wiring-001.md) | 模块接线 | esp32-others | 文件系统与掉电一致性：临时文件写后替换 | ESP32-C61 模块接线速查表：临时文件写后替换（ESP32-C61-DevKitC-1 · R07-001） |
| [r07-esp32-others-wiring-002.md](./r07-esp32-others-wiring-002.md) | 模块接线 | esp32-others | Flash 读写与擦除：双 Bank 交换与回滚 | ESP32-H2 模块接线速查表：双 Bank 交换与回滚（ESP32-H2-DevKitM-1 · R07-002） |
| [r07-esp32-others-wiring-003.md](./r07-esp32-others-wiring-003.md) | 模块接线 | esp32-others | EEPROM/NVS 配置存储：配置区记录与回收 | ESP32-P4 模块接线速查表：配置区记录与回收（ESP32-P4-Function-EV-Board · R07-003） |
| [r07-esp32-others-wiring-004.md](./r07-esp32-others-wiring-004.md) | 模块接线 | esp32-others | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | ESP32-C2 模块接线速查表：USB 串口下载与 OTA（ESP32-C2-DevKitM-1 · R07-004） |
| [r07-esp32-others-wiring-005.md](./r07-esp32-others-wiring-005.md) | 模块接线 | esp32-others | 分区表与启动布局：链接脚本与 Flash 偏移 | ESP32-C5 模块接线速查表：链接脚本与 Flash 偏移（ESP32-C5-DevKitC-1 · R07-005） |
| [r07-esp32-others-wiring-006.md](./r07-esp32-others-wiring-006.md) | 模块接线 | esp32-others | 文件系统与掉电一致性：目录项与掉电恢复 | ESP32-C61 模块接线速查表：目录项与掉电恢复（ESP32-C61-DevKitC-1 · R07-006） |
| [r07-esp32-others-wiring-007.md](./r07-esp32-others-wiring-007.md) | 模块接线 | esp32-others | Flash 读写与擦除：坏块与寿命管理 | ESP32-H2 模块接线速查表：坏块与寿命管理（ESP32-H2-DevKitM-1 · R07-007） |
| [r07-esp32-others-wiring-008.md](./r07-esp32-others-wiring-008.md) | 模块接线 | esp32-others | EEPROM/NVS 配置存储：NVS 配置后端 | ESP32-P4 模块接线速查表：NVS 配置后端（ESP32-P4-Function-EV-Board · R07-008） |
| [r07-esp32-others-wiring-009.md](./r07-esp32-others-wiring-009.md) | 模块接线 | esp32-others | OTA/DFU/IAP 固件升级：HTTPS OTA 与断点续传 | ESP32-C2 模块接线速查表：HTTPS OTA 与断点续传（ESP32-C2-DevKitM-1 · R07-009） |
| [r07-esp32-others-wiring-010.md](./r07-esp32-others-wiring-010.md) | 模块接线 | esp32-others | 分区表与启动布局：Bootloader 保留区 | ESP32-C5 模块接线速查表：Bootloader 保留区（ESP32-C5-DevKitC-1 · R07-010） |
| [r07-esp32-others-wiring-011.md](./r07-esp32-others-wiring-011.md) | 模块接线 | esp32-others | 文件系统与掉电一致性：LittleFS 挂载校验 | ESP32-C61 模块接线速查表：LittleFS 挂载校验（ESP32-C61-DevKitC-1 · R07-011） |
| [r07-esp32-others-toolchain-001.md](./r07-esp32-others-toolchain-001.md) | 工具链命令 | esp32-others | EEPROM/NVS 配置存储：eFuse/配置区写入 | ESP32-H2 工具链命令速查表：eFuse/配置区写入（ESP32-H2-DevKitM-1 · R07-001） |
| [r07-esp32-others-toolchain-002.md](./r07-esp32-others-toolchain-002.md) | 工具链命令 | esp32-others | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ESP32-P4 工具链命令速查表：Bootloader 自身升级（ESP32-P4-Function-EV-Board · R07-002） |
| [r07-esp32-others-toolchain-003.md](./r07-esp32-others-toolchain-003.md) | 工具链命令 | esp32-others | 分区表与启动布局：参数页双备份 | ESP32-C2 工具链命令速查表：参数页双备份（ESP32-C2-DevKitM-1 · R07-003） |
| [r07-esp32-others-toolchain-004.md](./r07-esp32-others-toolchain-004.md) | 工具链命令 | esp32-others | 文件系统与掉电一致性：挂载失败排查 | ESP32-C5 工具链命令速查表：挂载失败排查（ESP32-C5-DevKitC-1 · R07-004） |
| [r07-esp32-others-toolchain-005.md](./r07-esp32-others-toolchain-005.md) | 工具链命令 | esp32-others | Flash 读写与擦除：SPI 时序与上拉 | ESP32-C61 工具链命令速查表：SPI 时序与上拉（ESP32-C61-DevKitC-1 · R07-005） |
| [r07-esp32-others-toolchain-006.md](./r07-esp32-others-toolchain-006.md) | 工具链命令 | esp32-others | EEPROM/NVS 配置存储：掉电配置原子写 | ESP32-H2 工具链命令速查表：掉电配置原子写（ESP32-H2-DevKitM-1 · R07-006） |
| [r07-esp32-others-toolchain-007.md](./r07-esp32-others-toolchain-007.md) | 工具链命令 | esp32-others | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | ESP32-P4 工具链命令速查表：升级状态机与断电恢复（ESP32-P4-Function-EV-Board · R07-007） |
| [r07-esp32-others-toolchain-008.md](./r07-esp32-others-toolchain-008.md) | 工具链命令 | esp32-others | 分区表与启动布局：扇区与分区边界对齐 | ESP32-C2 工具链命令速查表：扇区与分区边界对齐（ESP32-C2-DevKitM-1 · R07-008） |
| [r07-esp32-others-toolchain-009.md](./r07-esp32-others-toolchain-009.md) | 工具链命令 | esp32-others | 文件系统与掉电一致性：空间不足与扩容 | ESP32-C5 工具链命令速查表：空间不足与扩容（ESP32-C5-DevKitC-1 · R07-009） |
| [r07-esp32-others-toolchain-010.md](./r07-esp32-others-toolchain-010.md) | 工具链命令 | esp32-others | Flash 读写与擦除：片选与总线共享 | ESP32-C61 工具链命令速查表：片选与总线共享（ESP32-C61-DevKitC-1 · R07-010） |
| [r07-esp32-others-toolchain-011.md](./r07-esp32-others-toolchain-011.md) | 工具链命令 | esp32-others | EEPROM/NVS 配置存储：双备份 CRC 配置块 | ESP32-H2 工具链命令速查表：双备份 CRC 配置块（ESP32-H2-DevKitM-1 · R07-011） |
| [r07-esp32-others-toolchain-012.md](./r07-esp32-others-toolchain-012.md) | 工具链命令 | esp32-others | OTA/DFU/IAP 固件升级：防降级与版本号检查 | ESP32-P4 工具链命令速查表：防降级与版本号检查（ESP32-P4-Function-EV-Board · R07-012） |
| [r07-esp32-others-toolchain-013.md](./r07-esp32-others-toolchain-013.md) | 工具链命令 | esp32-others | 分区表与启动布局：分区表二进制校验 | ESP32-C2 工具链命令速查表：分区表二进制校验（ESP32-C2-DevKitM-1 · R07-013） |
| [r07-esp32-others-toolchain-014.md](./r07-esp32-others-toolchain-014.md) | 工具链命令 | esp32-others | 文件系统与掉电一致性：只读文件系统恢复 | ESP32-C5 工具链命令速查表：只读文件系统恢复（ESP32-C5-DevKitC-1 · R07-014） |
| [r07-esp32-others-error-001.md](./r07-esp32-others-error-001.md) | 错误码 | esp32-others | 分区表与启动布局：分区标签命名 | ESP32-P4 错误码速查表：分区标签命名（ESP32-P4-Function-EV-Board · R07-001） |
| [r07-esp32-others-error-002.md](./r07-esp32-others-error-002.md) | 错误码 | esp32-others | 文件系统与掉电一致性：磨损均衡与块分配 | ESP32-C2 错误码速查表：磨损均衡与块分配（ESP32-C2-DevKitM-1 · R07-002） |
| [r07-esp32-others-error-003.md](./r07-esp32-others-error-003.md) | 错误码 | esp32-others | Flash 读写与擦除：容量识别与 0x9F 命令 | ESP32-C5 错误码速查表：容量识别与 0x9F 命令（ESP32-C5-DevKitC-1 · R07-003） |
| [r07-esp32-others-error-004.md](./r07-esp32-others-error-004.md) | 错误码 | esp32-others | EEPROM/NVS 配置存储：配置版本迁移 | ESP32-C61 错误码速查表：配置版本迁移（ESP32-C61-DevKitC-1 · R07-004） |
| [r07-esp32-others-error-005.md](./r07-esp32-others-error-005.md) | 错误码 | esp32-others | OTA/DFU/IAP 固件升级：升级前后配置保留 | ESP32-H2 错误码速查表：升级前后配置保留（ESP32-H2-DevKitM-1 · R07-005） |
| [r07-esp32-others-error-006.md](./r07-esp32-others-error-006.md) | 错误码 | esp32-others | 分区表与启动布局：分区容量计算 | ESP32-P4 错误码速查表：分区容量计算（ESP32-P4-Function-EV-Board · R07-006） |
| [r07-esp32-others-error-007.md](./r07-esp32-others-error-007.md) | 错误码 | esp32-others | 文件系统与掉电一致性：文件系统块大小 | ESP32-C2 错误码速查表：文件系统块大小（ESP32-C2-DevKitM-1 · R07-007） |
| [r07-esp32-others-error-008.md](./r07-esp32-others-error-008.md) | 错误码 | esp32-others | Flash 读写与擦除：页编程对齐边界 | ESP32-C5 错误码速查表：页编程对齐边界（ESP32-C5-DevKitC-1 · R07-008） |
| [r07-esp32-others-error-009.md](./r07-esp32-others-error-009.md) | 错误码 | esp32-others | EEPROM/NVS 配置存储：写次数寿命预算 | ESP32-C61 错误码速查表：写次数寿命预算（ESP32-C61-DevKitC-1 · R07-009） |
| [r07-esp32-others-error-010.md](./r07-esp32-others-error-010.md) | 错误码 | esp32-others | OTA/DFU/IAP 固件升级：双 Bank 交换 | ESP32-H2 错误码速查表：双 Bank 交换（ESP32-H2-DevKitM-1 · R07-010） |
| [r07-esp32-others-error-011.md](./r07-esp32-others-error-011.md) | 错误码 | esp32-others | 分区表与启动布局：OTA 分区最小尺寸 | ESP32-P4 错误码速查表：OTA 分区最小尺寸（ESP32-P4-Function-EV-Board · R07-011） |
| [r07-esp32-others-api-001.md](./r07-esp32-others-api-001.md) | API 对照 | esp32-others | Flash 读写与擦除：Flash 寿命与数据保持 | ESP32-C2 API 对照速查表：Flash 寿命与数据保持（ESP32-C2-DevKitM-1 · R07-001） |
| [r07-esp32-others-api-002.md](./r07-esp32-others-api-002.md) | API 对照 | esp32-others | EEPROM/NVS 配置存储：配置区对齐与填充 | ESP32-C5 API 对照速查表：配置区对齐与填充（ESP32-C5-DevKitC-1 · R07-002） |
| [r07-esp32-others-api-003.md](./r07-esp32-others-api-003.md) | API 对照 | esp32-others | OTA/DFU/IAP 固件升级：升级日志与上报 | ESP32-C61 API 对照速查表：升级日志与上报（ESP32-C61-DevKitC-1 · R07-003） |
| [r07-esp32-others-api-004.md](./r07-esp32-others-api-004.md) | API 对照 | esp32-others | 分区表与启动布局：FATFS 分区对齐 | ESP32-H2 API 对照速查表：FATFS 分区对齐（ESP32-H2-DevKitM-1 · R07-004） |
| [r07-esp32-others-api-005.md](./r07-esp32-others-api-005.md) | API 对照 | esp32-others | 文件系统与掉电一致性：文件系统日志模式 | ESP32-P4 API 对照速查表：文件系统日志模式（ESP32-P4-Function-EV-Board · R07-005） |
| [r07-esp32-others-api-006.md](./r07-esp32-others-api-006.md) | API 对照 | esp32-others | Flash 读写与擦除：外部 Flash 供电与去耦 | ESP32-C2 API 对照速查表：外部 Flash 供电与去耦（ESP32-C2-DevKitM-1 · R07-006） |
| [r07-esp32-others-api-007.md](./r07-esp32-others-api-007.md) | API 对照 | esp32-others | EEPROM/NVS 配置存储：eFuse 与 OTP 存储 | ESP32-C5 API 对照速查表：eFuse 与 OTP 存储（ESP32-C5-DevKitC-1 · R07-007） |
| [r07-esp32-others-api-008.md](./r07-esp32-others-api-008.md) | API 对照 | esp32-others | OTA/DFU/IAP 固件升级：分区表匹配校验 | ESP32-C61 API 对照速查表：分区表匹配校验（ESP32-C61-DevKitC-1 · R07-008） |
| [r07-esp32-others-api-009.md](./r07-esp32-others-api-009.md) | API 对照 | esp32-others | 分区表与启动布局：LittleFS 分区起点 | ESP32-H2 API 对照速查表：LittleFS 分区起点（ESP32-H2-DevKitM-1 · R07-009） |
| [r07-esp32-others-api-010.md](./r07-esp32-others-api-010.md) | API 对照 | esp32-others | 文件系统与掉电一致性：镜像制作与烧录 | ESP32-P4 API 对照速查表：镜像制作与烧录（ESP32-P4-Function-EV-Board · R07-010） |
| [r07-esp32-others-api-011.md](./r07-esp32-others-api-011.md) | API 对照 | esp32-others | Flash 读写与擦除：SPI 模式 0/3 核对 | ESP32-C2 API 对照速查表：SPI 模式 0/3 核对（ESP32-C2-DevKitM-1 · R07-011） |
| [r07-esp32-others-porting-001.md](./r07-esp32-others-porting-001.md) | 移植/验证 | esp32-others | OTA/DFU/IAP 固件升级：密文固件与解密 | ESP32-C5 移植/验证速查表：从 RP2040 迁到 ESP32-C5——密文固件与解密（RP2040 → ESP32-C5 · R07-001） |
| [r07-esp32-others-porting-002.md](./r07-esp32-others-porting-002.md) | 移植/验证 | esp32-others | 分区表与启动布局：分区表 CSV 与偏移 | ESP32-C61 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C61——分区表 CSV 与偏移（ESP32-C3 → ESP32-C61 · R07-002） |
| [r07-esp32-others-porting-003.md](./r07-esp32-others-porting-003.md) | 移植/验证 | esp32-others | 文件系统与掉电一致性：分区格式化 | ESP32-H2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-H2——分区格式化（ESP32-C3 → ESP32-H2 · R07-003） |
| [r07-esp32-others-porting-004.md](./r07-esp32-others-porting-004.md) | 移植/验证 | esp32-others | Flash 读写与擦除：量产烧录与校验 | ESP32-P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-P4——量产烧录与校验（ESP32-C3 → ESP32-P4 · R07-004） |
| [r07-esp32-others-porting-005.md](./r07-esp32-others-porting-005.md) | 移植/验证 | esp32-others | EEPROM/NVS 配置存储：配置回滚与默认值 | ESP32-C2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2——配置回滚与默认值（ESP32 classic → ESP32-C2 · R07-005） |
| [r07-esp32-others-porting-006.md](./r07-esp32-others-porting-006.md) | 移植/验证 | esp32-others | OTA/DFU/IAP 固件升级：升级失败自动回退 | ESP32-C5 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C5——升级失败自动回退（ESP32-S3 → ESP32-C5 · R07-006） |
| [r07-esp32-others-porting-007.md](./r07-esp32-others-porting-007.md) | 移植/验证 | esp32-others | 分区表与启动布局：Flash 分区表校验 | ESP32-C61 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C61——Flash 分区表校验（ESP32-C6 → ESP32-C61 · R07-007） |
| [r07-esp32-s2-pinout-001.md](./r07-esp32-s2-pinout-001.md) | 引脚映射 | esp32-s2 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ESP32-S2 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S2-WROVER · R07-001） |
| [r07-esp32-s2-pinout-002.md](./r07-esp32-s2-pinout-002.md) | 引脚映射 | esp32-s2 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | ESP32-S2 引脚映射速查表：AT24C 页写与写周期（ESP32-S2-Saola-1 · R07-002） |
| [r07-esp32-s2-pinout-003.md](./r07-esp32-s2-pinout-003.md) | 引脚映射 | esp32-s2 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ESP32-S2 引脚映射速查表：A/B 双分区 OTA（ESP32-S2-DevKitM-1 · R07-003） |
| [r07-esp32-s2-pinout-004.md](./r07-esp32-s2-pinout-004.md) | 引脚映射 | esp32-s2 | 分区表与启动布局：分区表偏移 0x8000 | ESP32-S2 引脚映射速查表：分区表偏移 0x8000（ESP32-S2-MINI-1 · R07-004） |
| [r07-esp32-s2-pinout-005.md](./r07-esp32-s2-pinout-005.md) | 引脚映射 | esp32-s2 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ESP32-S2 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S2-Kaluga-1 · R07-005） |
| [r07-esp32-s2-pinout-006.md](./r07-esp32-s2-pinout-006.md) | 引脚映射 | esp32-s2 | Flash 读写与擦除：QSPI 四线模式与模式位 | ESP32-S2 引脚映射速查表：QSPI 四线模式与模式位（ESP32-S2-WROVER · R07-006） |
| [r07-esp32-s2-pinout-007.md](./r07-esp32-s2-pinout-007.md) | 引脚映射 | esp32-s2 | EEPROM/NVS 配置存储：ACK 轮询与超时 | ESP32-S2 引脚映射速查表：ACK 轮询与超时（ESP32-S2-Saola-1 · R07-007） |
| [r07-esp32-s2-pinout-008.md](./r07-esp32-s2-pinout-008.md) | 引脚映射 | esp32-s2 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ESP32-S2 引脚映射速查表：OTA 回滚与确认标志（ESP32-S2-DevKitM-1 · R07-008） |
| [r07-esp32-s2-pinout-009.md](./r07-esp32-s2-pinout-009.md) | 引脚映射 | esp32-s2 | 分区表与启动布局：NVS 分区布局 | ESP32-S2 引脚映射速查表：NVS 分区布局（ESP32-S2-MINI-1 · R07-009） |
| [r07-esp32-s2-periph-001.md](./r07-esp32-s2-periph-001.md) | 外设/寄存器 | esp32-s2 | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32-S2 外设/寄存器速查表：USB DFU 升级（ESP32-S2-Saola-1 · R07-001） |
| [r07-esp32-s2-periph-002.md](./r07-esp32-s2-periph-002.md) | 外设/寄存器 | esp32-s2 | 分区表与启动布局：otadata 与启动槽 | ESP32-S2 外设/寄存器速查表：otadata 与启动槽（ESP32-S2-DevKitM-1 · R07-002） |
| [r07-esp32-s2-periph-003.md](./r07-esp32-s2-periph-003.md) | 外设/寄存器 | esp32-s2 | 文件系统与掉电一致性：LittleFS 根目录 | ESP32-S2 外设/寄存器速查表：LittleFS 根目录（ESP32-S2-MINI-1 · R07-003） |
| [r07-esp32-s2-periph-004.md](./r07-esp32-s2-periph-004.md) | 外设/寄存器 | esp32-s2 | Flash 读写与擦除：写保护与状态寄存器 | ESP32-S2 外设/寄存器速查表：写保护与状态寄存器（ESP32-S2-Kaluga-1 · R07-004） |
| [r07-esp32-s2-periph-005.md](./r07-esp32-s2-periph-005.md) | 外设/寄存器 | esp32-s2 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32-S2 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S2-WROVER · R07-005） |
| [r07-esp32-s2-periph-006.md](./r07-esp32-s2-periph-006.md) | 外设/寄存器 | esp32-s2 | OTA/DFU/IAP 固件升级：UART IAP 升级 | ESP32-S2 外设/寄存器速查表：UART IAP 升级（ESP32-S2-Saola-1 · R07-006） |
| [r07-esp32-s2-periph-007.md](./r07-esp32-s2-periph-007.md) | 外设/寄存器 | esp32-s2 | 分区表与启动布局：A/B 应用分区 | ESP32-S2 外设/寄存器速查表：A/B 应用分区（ESP32-S2-DevKitM-1 · R07-007） |
| [r07-esp32-s2-periph-008.md](./r07-esp32-s2-periph-008.md) | 外设/寄存器 | esp32-s2 | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | ESP32-S2 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-S2-MINI-1 · R07-008） |
| [r07-esp32-s2-periph-009.md](./r07-esp32-s2-periph-009.md) | 外设/寄存器 | esp32-s2 | Flash 读写与擦除：XIP 与内存映射 | ESP32-S2 外设/寄存器速查表：XIP 与内存映射（ESP32-S2-Kaluga-1 · R07-009） |
| [r07-esp32-s2-wiring-001.md](./r07-esp32-s2-wiring-001.md) | 模块接线 | esp32-s2 | 文件系统与掉电一致性：临时文件写后替换 | ESP32-S2 模块接线速查表：临时文件写后替换（ESP32-S2-DevKitM-1 · R07-001） |
| [r07-esp32-s2-wiring-002.md](./r07-esp32-s2-wiring-002.md) | 模块接线 | esp32-s2 | Flash 读写与擦除：双 Bank 交换与回滚 | ESP32-S2 模块接线速查表：双 Bank 交换与回滚（ESP32-S2-MINI-1 · R07-002） |
| [r07-esp32-s2-wiring-003.md](./r07-esp32-s2-wiring-003.md) | 模块接线 | esp32-s2 | EEPROM/NVS 配置存储：配置区记录与回收 | ESP32-S2 模块接线速查表：配置区记录与回收（ESP32-S2-Kaluga-1 · R07-003） |
| [r07-esp32-s2-wiring-004.md](./r07-esp32-s2-wiring-004.md) | 模块接线 | esp32-s2 | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | ESP32-S2 模块接线速查表：USB 串口下载与 OTA（ESP32-S2-WROVER · R07-004） |
| [r07-esp32-s2-wiring-005.md](./r07-esp32-s2-wiring-005.md) | 模块接线 | esp32-s2 | 分区表与启动布局：链接脚本与 Flash 偏移 | ESP32-S2 模块接线速查表：链接脚本与 Flash 偏移（ESP32-S2-Saola-1 · R07-005） |
| [r07-esp32-s2-wiring-006.md](./r07-esp32-s2-wiring-006.md) | 模块接线 | esp32-s2 | 文件系统与掉电一致性：目录项与掉电恢复 | ESP32-S2 模块接线速查表：目录项与掉电恢复（ESP32-S2-DevKitM-1 · R07-006） |
| [r07-esp32-s2-toolchain-001.md](./r07-esp32-s2-toolchain-001.md) | 工具链命令 | esp32-s2 | EEPROM/NVS 配置存储：eFuse/配置区写入 | ESP32-S2 工具链命令速查表：eFuse/配置区写入（ESP32-S2-MINI-1 · R07-001） |
| [r07-esp32-s2-toolchain-002.md](./r07-esp32-s2-toolchain-002.md) | 工具链命令 | esp32-s2 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ESP32-S2 工具链命令速查表：Bootloader 自身升级（ESP32-S2-Kaluga-1 · R07-002） |
| [r07-esp32-s2-toolchain-003.md](./r07-esp32-s2-toolchain-003.md) | 工具链命令 | esp32-s2 | 分区表与启动布局：参数页双备份 | ESP32-S2 工具链命令速查表：参数页双备份（ESP32-S2-WROVER · R07-003） |
| [r07-esp32-s2-toolchain-004.md](./r07-esp32-s2-toolchain-004.md) | 工具链命令 | esp32-s2 | 文件系统与掉电一致性：挂载失败排查 | ESP32-S2 工具链命令速查表：挂载失败排查（ESP32-S2-Saola-1 · R07-004） |
| [r07-esp32-s2-toolchain-005.md](./r07-esp32-s2-toolchain-005.md) | 工具链命令 | esp32-s2 | Flash 读写与擦除：SPI 时序与上拉 | ESP32-S2 工具链命令速查表：SPI 时序与上拉（ESP32-S2-DevKitM-1 · R07-005） |
| [r07-esp32-s2-toolchain-006.md](./r07-esp32-s2-toolchain-006.md) | 工具链命令 | esp32-s2 | EEPROM/NVS 配置存储：掉电配置原子写 | ESP32-S2 工具链命令速查表：掉电配置原子写（ESP32-S2-MINI-1 · R07-006） |
| [r07-esp32-s2-error-001.md](./r07-esp32-s2-error-001.md) | 错误码 | esp32-s2 | 分区表与启动布局：分区标签命名 | ESP32-S2 错误码速查表：分区标签命名（ESP32-S2-Kaluga-1 · R07-001） |
| [r07-esp32-s2-error-002.md](./r07-esp32-s2-error-002.md) | 错误码 | esp32-s2 | 文件系统与掉电一致性：磨损均衡与块分配 | ESP32-S2 错误码速查表：磨损均衡与块分配（ESP32-S2-WROVER · R07-002） |
| [r07-esp32-s2-error-003.md](./r07-esp32-s2-error-003.md) | 错误码 | esp32-s2 | Flash 读写与擦除：容量识别与 0x9F 命令 | ESP32-S2 错误码速查表：容量识别与 0x9F 命令（ESP32-S2-Saola-1 · R07-003） |
| [r07-esp32-s2-error-004.md](./r07-esp32-s2-error-004.md) | 错误码 | esp32-s2 | EEPROM/NVS 配置存储：配置版本迁移 | ESP32-S2 错误码速查表：配置版本迁移（ESP32-S2-DevKitM-1 · R07-004） |
| [r07-esp32-s2-error-005.md](./r07-esp32-s2-error-005.md) | 错误码 | esp32-s2 | OTA/DFU/IAP 固件升级：升级前后配置保留 | ESP32-S2 错误码速查表：升级前后配置保留（ESP32-S2-MINI-1 · R07-005） |
| [r07-esp32-s2-error-006.md](./r07-esp32-s2-error-006.md) | 错误码 | esp32-s2 | 分区表与启动布局：分区容量计算 | ESP32-S2 错误码速查表：分区容量计算（ESP32-S2-Kaluga-1 · R07-006） |
| [r07-esp32-s2-api-001.md](./r07-esp32-s2-api-001.md) | API 对照 | esp32-s2 | Flash 读写与擦除：Flash 寿命与数据保持 | ESP32-S2 API 对照速查表：Flash 寿命与数据保持（ESP32-S2-WROVER · R07-001） |
| [r07-esp32-s2-api-002.md](./r07-esp32-s2-api-002.md) | API 对照 | esp32-s2 | EEPROM/NVS 配置存储：配置区对齐与填充 | ESP32-S2 API 对照速查表：配置区对齐与填充（ESP32-S2-Saola-1 · R07-002） |
| [r07-esp32-s2-api-003.md](./r07-esp32-s2-api-003.md) | API 对照 | esp32-s2 | OTA/DFU/IAP 固件升级：升级日志与上报 | ESP32-S2 API 对照速查表：升级日志与上报（ESP32-S2-DevKitM-1 · R07-003） |
| [r07-esp32-s2-api-004.md](./r07-esp32-s2-api-004.md) | API 对照 | esp32-s2 | 分区表与启动布局：FATFS 分区对齐 | ESP32-S2 API 对照速查表：FATFS 分区对齐（ESP32-S2-MINI-1 · R07-004） |
| [r07-esp32-s2-api-005.md](./r07-esp32-s2-api-005.md) | API 对照 | esp32-s2 | 文件系统与掉电一致性：文件系统日志模式 | ESP32-S2 API 对照速查表：文件系统日志模式（ESP32-S2-Kaluga-1 · R07-005） |
| [r07-esp32-s2-porting-001.md](./r07-esp32-s2-porting-001.md) | 移植/验证 | esp32-s2 | OTA/DFU/IAP 固件升级：密文固件与解密 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——密文固件与解密（ESP32-S3 → ESP32-S2 · R07-001） |
| [r07-esp32-s2-porting-002.md](./r07-esp32-s2-porting-002.md) | 移植/验证 | esp32-s2 | 分区表与启动布局：分区表 CSV 与偏移 | ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区表 CSV 与偏移（ESP32-C6 → ESP32-S2 · R07-002） |
| [r07-esp32-s2-porting-003.md](./r07-esp32-s2-porting-003.md) | 移植/验证 | esp32-s2 | 文件系统与掉电一致性：分区格式化 | ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区格式化（ESP32-C6 → ESP32-S2 · R07-003） |
| [r07-esp32-s2-porting-004.md](./r07-esp32-s2-porting-004.md) | 移植/验证 | esp32-s2 | Flash 读写与擦除：量产烧录与校验 | ESP32-S2 移植/验证速查表：从 RP2040 迁到 ESP32-S2——量产烧录与校验（RP2040 → ESP32-S2 · R07-004） |
| [r07-esp32-s3-pinout-001.md](./r07-esp32-s3-pinout-001.md) | 引脚映射 | esp32-s3 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | ESP32-S3 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3-WROOM-1 N16R8 · R07-001） |
| [r07-esp32-s3-pinout-002.md](./r07-esp32-s3-pinout-002.md) | 引脚映射 | esp32-s3 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | ESP32-S3 引脚映射速查表：AT24C 页写与写周期（ESP32-S3-DevKitC-1 · R07-002） |
| [r07-esp32-s3-pinout-003.md](./r07-esp32-s3-pinout-003.md) | 引脚映射 | esp32-s3 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | ESP32-S3 引脚映射速查表：A/B 双分区 OTA（ESP32-S3-DevKitM-1 · R07-003） |
| [r07-esp32-s3-pinout-004.md](./r07-esp32-s3-pinout-004.md) | 引脚映射 | esp32-s3 | 分区表与启动布局：分区表偏移 0x8000 | ESP32-S3 引脚映射速查表：分区表偏移 0x8000（ESP32-S3-Zero · R07-004） |
| [r07-esp32-s3-pinout-005.md](./r07-esp32-s3-pinout-005.md) | 引脚映射 | esp32-s3 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | ESP32-S3 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3-WROOM-1U · R07-005） |
| [r07-esp32-s3-pinout-006.md](./r07-esp32-s3-pinout-006.md) | 引脚映射 | esp32-s3 | Flash 读写与擦除：QSPI 四线模式与模式位 | ESP32-S3 引脚映射速查表：QSPI 四线模式与模式位（ESP32-S3-WROOM-1 N16R8 · R07-006） |
| [r07-esp32-s3-pinout-007.md](./r07-esp32-s3-pinout-007.md) | 引脚映射 | esp32-s3 | EEPROM/NVS 配置存储：ACK 轮询与超时 | ESP32-S3 引脚映射速查表：ACK 轮询与超时（ESP32-S3-DevKitC-1 · R07-007） |
| [r07-esp32-s3-pinout-008.md](./r07-esp32-s3-pinout-008.md) | 引脚映射 | esp32-s3 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | ESP32-S3 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3-DevKitM-1 · R07-008） |
| [r07-esp32-s3-pinout-009.md](./r07-esp32-s3-pinout-009.md) | 引脚映射 | esp32-s3 | 分区表与启动布局：NVS 分区布局 | ESP32-S3 引脚映射速查表：NVS 分区布局（ESP32-S3-Zero · R07-009） |
| [r07-esp32-s3-pinout-010.md](./r07-esp32-s3-pinout-010.md) | 引脚映射 | esp32-s3 | 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS | ESP32-S3 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-S3-WROOM-1U · R07-010） |
| [r07-esp32-s3-pinout-011.md](./r07-esp32-s3-pinout-011.md) | 引脚映射 | esp32-s3 | Flash 读写与擦除：擦除粒度与页编程 | ESP32-S3 引脚映射速查表：擦除粒度与页编程（ESP32-S3-WROOM-1 N16R8 · R07-011） |
| [r07-esp32-s3-pinout-012.md](./r07-esp32-s3-pinout-012.md) | 引脚映射 | esp32-s3 | EEPROM/NVS 配置存储：WP 写保护引脚 | ESP32-S3 引脚映射速查表：WP 写保护引脚（ESP32-S3-DevKitC-1 · R07-012） |
| [r07-esp32-s3-pinout-013.md](./r07-esp32-s3-pinout-013.md) | 引脚映射 | esp32-s3 | OTA/DFU/IAP 固件升级：固件签名验证 | ESP32-S3 引脚映射速查表：固件签名验证（ESP32-S3-DevKitM-1 · R07-013） |
| [r07-esp32-s3-pinout-014.md](./r07-esp32-s3-pinout-014.md) | 引脚映射 | esp32-s3 | 分区表与启动布局：PHY 数据分区 | ESP32-S3 引脚映射速查表：PHY 数据分区（ESP32-S3-Zero · R07-014） |
| [r07-esp32-s3-pinout-015.md](./r07-esp32-s3-pinout-015.md) | 引脚映射 | esp32-s3 | 文件系统与掉电一致性：FATFS 长文件名配置 | ESP32-S3 引脚映射速查表：FATFS 长文件名配置（ESP32-S3-WROOM-1U · R07-015） |
| [r07-esp32-s3-pinout-016.md](./r07-esp32-s3-pinout-016.md) | 引脚映射 | esp32-s3 | Flash 读写与擦除：写保护与状态寄存器 | ESP32-S3 引脚映射速查表：写保护与状态寄存器（ESP32-S3-WROOM-1 N16R8 · R07-016） |
| [r07-esp32-s3-pinout-017.md](./r07-esp32-s3-pinout-017.md) | 引脚映射 | esp32-s3 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32-S3 引脚映射速查表：I2C 地址偏移与 A2-A0（ESP32-S3-DevKitC-1 · R07-017） |
| [r07-esp32-s3-pinout-018.md](./r07-esp32-s3-pinout-018.md) | 引脚映射 | esp32-s3 | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32-S3 引脚映射速查表：USB DFU 升级（ESP32-S3-DevKitM-1 · R07-018） |
| [r07-esp32-s3-periph-001.md](./r07-esp32-s3-periph-001.md) | 外设/寄存器 | esp32-s3 | OTA/DFU/IAP 固件升级：USB DFU 升级 | ESP32-S3 外设/寄存器速查表：USB DFU 升级（ESP32-S3-DevKitC-1 · R07-001） |
| [r07-esp32-s3-periph-002.md](./r07-esp32-s3-periph-002.md) | 外设/寄存器 | esp32-s3 | 分区表与启动布局：otadata 与启动槽 | ESP32-S3 外设/寄存器速查表：otadata 与启动槽（ESP32-S3-DevKitM-1 · R07-002） |
| [r07-esp32-s3-periph-003.md](./r07-esp32-s3-periph-003.md) | 外设/寄存器 | esp32-s3 | 文件系统与掉电一致性：LittleFS 根目录 | ESP32-S3 外设/寄存器速查表：LittleFS 根目录（ESP32-S3-Zero · R07-003） |
| [r07-esp32-s3-periph-004.md](./r07-esp32-s3-periph-004.md) | 外设/寄存器 | esp32-s3 | Flash 读写与擦除：写保护与状态寄存器 | ESP32-S3 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3-WROOM-1U · R07-004） |
| [r07-esp32-s3-periph-005.md](./r07-esp32-s3-periph-005.md) | 外设/寄存器 | esp32-s3 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | ESP32-S3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S3-WROOM-1 N16R8 · R07-005） |
| [r07-esp32-s3-periph-006.md](./r07-esp32-s3-periph-006.md) | 外设/寄存器 | esp32-s3 | OTA/DFU/IAP 固件升级：UART IAP 升级 | ESP32-S3 外设/寄存器速查表：UART IAP 升级（ESP32-S3-DevKitC-1 · R07-006） |
| [r07-esp32-s3-periph-007.md](./r07-esp32-s3-periph-007.md) | 外设/寄存器 | esp32-s3 | 分区表与启动布局：A/B 应用分区 | ESP32-S3 外设/寄存器速查表：A/B 应用分区（ESP32-S3-DevKitM-1 · R07-007） |
| [r07-esp32-s3-periph-008.md](./r07-esp32-s3-periph-008.md) | 外设/寄存器 | esp32-s3 | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | ESP32-S3 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-S3-Zero · R07-008） |
| [r07-esp32-s3-periph-009.md](./r07-esp32-s3-periph-009.md) | 外设/寄存器 | esp32-s3 | Flash 读写与擦除：XIP 与内存映射 | ESP32-S3 外设/寄存器速查表：XIP 与内存映射（ESP32-S3-WROOM-1U · R07-009） |
| [r07-esp32-s3-periph-010.md](./r07-esp32-s3-periph-010.md) | 外设/寄存器 | esp32-s3 | EEPROM/NVS 配置存储：NVS 键值与命名空间 | ESP32-S3 外设/寄存器速查表：NVS 键值与命名空间（ESP32-S3-WROOM-1 N16R8 · R07-010） |
| [r07-esp32-s3-periph-011.md](./r07-esp32-s3-periph-011.md) | 外设/寄存器 | esp32-s3 | OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换 | ESP32-S3 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-S3-DevKitC-1 · R07-011） |
| [r07-esp32-s3-periph-012.md](./r07-esp32-s3-periph-012.md) | 外设/寄存器 | esp32-s3 | 分区表与启动布局：存储数据分区 | ESP32-S3 外设/寄存器速查表：存储数据分区（ESP32-S3-DevKitM-1 · R07-012） |
| [r07-esp32-s3-periph-013.md](./r07-esp32-s3-periph-013.md) | 外设/寄存器 | esp32-s3 | 文件系统与掉电一致性：fsync 与原子 rename | ESP32-S3 外设/寄存器速查表：fsync 与原子 rename（ESP32-S3-Zero · R07-013） |
| [r07-esp32-s3-periph-014.md](./r07-esp32-s3-periph-014.md) | 外设/寄存器 | esp32-s3 | Flash 读写与擦除：Flash 加密与 eFuse | ESP32-S3 外设/寄存器速查表：Flash 加密与 eFuse（ESP32-S3-WROOM-1U · R07-014） |
| [r07-esp32-s3-periph-015.md](./r07-esp32-s3-periph-015.md) | 外设/寄存器 | esp32-s3 | EEPROM/NVS 配置存储：NVS 页满与垃圾回收 | ESP32-S3 外设/寄存器速查表：NVS 页满与垃圾回收（ESP32-S3-WROOM-1 N16R8 · R07-015） |
| [r07-esp32-s3-periph-016.md](./r07-esp32-s3-periph-016.md) | 外设/寄存器 | esp32-s3 | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | ESP32-S3 外设/寄存器速查表：USB 串口下载与 OTA（ESP32-S3-DevKitC-1 · R07-016） |
| [r07-esp32-s3-periph-017.md](./r07-esp32-s3-periph-017.md) | 外设/寄存器 | esp32-s3 | 分区表与启动布局：链接脚本与 Flash 偏移 | ESP32-S3 外设/寄存器速查表：链接脚本与 Flash 偏移（ESP32-S3-DevKitM-1 · R07-017） |
| [r07-esp32-s3-periph-018.md](./r07-esp32-s3-periph-018.md) | 外设/寄存器 | esp32-s3 | 文件系统与掉电一致性：临时文件写后替换 | ESP32-S3 外设/寄存器速查表：临时文件写后替换（ESP32-S3-Zero · R07-018） |
| [r07-esp32-s3-wiring-001.md](./r07-esp32-s3-wiring-001.md) | 模块接线 | esp32-s3 | 文件系统与掉电一致性：临时文件写后替换 | ESP32-S3 模块接线速查表：临时文件写后替换（ESP32-S3-DevKitM-1 · R07-001） |
| [r07-esp32-s3-wiring-002.md](./r07-esp32-s3-wiring-002.md) | 模块接线 | esp32-s3 | Flash 读写与擦除：双 Bank 交换与回滚 | ESP32-S3 模块接线速查表：双 Bank 交换与回滚（ESP32-S3-Zero · R07-002） |
| [r07-esp32-s3-wiring-003.md](./r07-esp32-s3-wiring-003.md) | 模块接线 | esp32-s3 | EEPROM/NVS 配置存储：配置区记录与回收 | ESP32-S3 模块接线速查表：配置区记录与回收（ESP32-S3-WROOM-1U · R07-003） |
| [r07-esp32-s3-wiring-004.md](./r07-esp32-s3-wiring-004.md) | 模块接线 | esp32-s3 | OTA/DFU/IAP 固件升级：USB 串口下载与 OTA | ESP32-S3 模块接线速查表：USB 串口下载与 OTA（ESP32-S3-WROOM-1 N16R8 · R07-004） |
| [r07-esp32-s3-wiring-005.md](./r07-esp32-s3-wiring-005.md) | 模块接线 | esp32-s3 | 分区表与启动布局：链接脚本与 Flash 偏移 | ESP32-S3 模块接线速查表：链接脚本与 Flash 偏移（ESP32-S3-DevKitC-1 · R07-005） |
| [r07-esp32-s3-wiring-006.md](./r07-esp32-s3-wiring-006.md) | 模块接线 | esp32-s3 | 文件系统与掉电一致性：目录项与掉电恢复 | ESP32-S3 模块接线速查表：目录项与掉电恢复（ESP32-S3-DevKitM-1 · R07-006） |
| [r07-esp32-s3-wiring-007.md](./r07-esp32-s3-wiring-007.md) | 模块接线 | esp32-s3 | Flash 读写与擦除：坏块与寿命管理 | ESP32-S3 模块接线速查表：坏块与寿命管理（ESP32-S3-Zero · R07-007） |
| [r07-esp32-s3-wiring-008.md](./r07-esp32-s3-wiring-008.md) | 模块接线 | esp32-s3 | EEPROM/NVS 配置存储：NVS 配置后端 | ESP32-S3 模块接线速查表：NVS 配置后端（ESP32-S3-WROOM-1U · R07-008） |
| [r07-esp32-s3-wiring-009.md](./r07-esp32-s3-wiring-009.md) | 模块接线 | esp32-s3 | OTA/DFU/IAP 固件升级：HTTPS OTA 与断点续传 | ESP32-S3 模块接线速查表：HTTPS OTA 与断点续传（ESP32-S3-WROOM-1 N16R8 · R07-009） |
| [r07-esp32-s3-wiring-010.md](./r07-esp32-s3-wiring-010.md) | 模块接线 | esp32-s3 | 分区表与启动布局：Bootloader 保留区 | ESP32-S3 模块接线速查表：Bootloader 保留区（ESP32-S3-DevKitC-1 · R07-010） |
| [r07-esp32-s3-wiring-011.md](./r07-esp32-s3-wiring-011.md) | 模块接线 | esp32-s3 | 文件系统与掉电一致性：LittleFS 挂载校验 | ESP32-S3 模块接线速查表：LittleFS 挂载校验（ESP32-S3-DevKitM-1 · R07-011） |
| [r07-esp32-s3-toolchain-001.md](./r07-esp32-s3-toolchain-001.md) | 工具链命令 | esp32-s3 | EEPROM/NVS 配置存储：eFuse/配置区写入 | ESP32-S3 工具链命令速查表：eFuse/配置区写入（ESP32-S3-Zero · R07-001） |
| [r07-esp32-s3-toolchain-002.md](./r07-esp32-s3-toolchain-002.md) | 工具链命令 | esp32-s3 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | ESP32-S3 工具链命令速查表：Bootloader 自身升级（ESP32-S3-WROOM-1U · R07-002） |
| [r07-esp32-s3-toolchain-003.md](./r07-esp32-s3-toolchain-003.md) | 工具链命令 | esp32-s3 | 分区表与启动布局：参数页双备份 | ESP32-S3 工具链命令速查表：参数页双备份（ESP32-S3-WROOM-1 N16R8 · R07-003） |
| [r07-esp32-s3-toolchain-004.md](./r07-esp32-s3-toolchain-004.md) | 工具链命令 | esp32-s3 | 文件系统与掉电一致性：挂载失败排查 | ESP32-S3 工具链命令速查表：挂载失败排查（ESP32-S3-DevKitC-1 · R07-004） |
| [r07-esp32-s3-toolchain-005.md](./r07-esp32-s3-toolchain-005.md) | 工具链命令 | esp32-s3 | Flash 读写与擦除：SPI 时序与上拉 | ESP32-S3 工具链命令速查表：SPI 时序与上拉（ESP32-S3-DevKitM-1 · R07-005） |
| [r07-esp32-s3-toolchain-006.md](./r07-esp32-s3-toolchain-006.md) | 工具链命令 | esp32-s3 | EEPROM/NVS 配置存储：掉电配置原子写 | ESP32-S3 工具链命令速查表：掉电配置原子写（ESP32-S3-Zero · R07-006） |
| [r07-esp32-s3-toolchain-007.md](./r07-esp32-s3-toolchain-007.md) | 工具链命令 | esp32-s3 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | ESP32-S3 工具链命令速查表：升级状态机与断电恢复（ESP32-S3-WROOM-1U · R07-007） |
| [r07-esp32-s3-toolchain-008.md](./r07-esp32-s3-toolchain-008.md) | 工具链命令 | esp32-s3 | 分区表与启动布局：扇区与分区边界对齐 | ESP32-S3 工具链命令速查表：扇区与分区边界对齐（ESP32-S3-WROOM-1 N16R8 · R07-008） |
| [r07-esp32-s3-toolchain-009.md](./r07-esp32-s3-toolchain-009.md) | 工具链命令 | esp32-s3 | 文件系统与掉电一致性：空间不足与扩容 | ESP32-S3 工具链命令速查表：空间不足与扩容（ESP32-S3-DevKitC-1 · R07-009） |
| [r07-esp32-s3-toolchain-010.md](./r07-esp32-s3-toolchain-010.md) | 工具链命令 | esp32-s3 | Flash 读写与擦除：片选与总线共享 | ESP32-S3 工具链命令速查表：片选与总线共享（ESP32-S3-DevKitM-1 · R07-010） |
| [r07-esp32-s3-toolchain-011.md](./r07-esp32-s3-toolchain-011.md) | 工具链命令 | esp32-s3 | EEPROM/NVS 配置存储：双备份 CRC 配置块 | ESP32-S3 工具链命令速查表：双备份 CRC 配置块（ESP32-S3-Zero · R07-011） |
| [r07-esp32-s3-toolchain-012.md](./r07-esp32-s3-toolchain-012.md) | 工具链命令 | esp32-s3 | OTA/DFU/IAP 固件升级：防降级与版本号检查 | ESP32-S3 工具链命令速查表：防降级与版本号检查（ESP32-S3-WROOM-1U · R07-012） |
| [r07-esp32-s3-toolchain-013.md](./r07-esp32-s3-toolchain-013.md) | 工具链命令 | esp32-s3 | 分区表与启动布局：分区表二进制校验 | ESP32-S3 工具链命令速查表：分区表二进制校验（ESP32-S3-WROOM-1 N16R8 · R07-013） |
| [r07-esp32-s3-error-001.md](./r07-esp32-s3-error-001.md) | 错误码 | esp32-s3 | 分区表与启动布局：分区标签命名 | ESP32-S3 错误码速查表：分区标签命名（ESP32-S3-WROOM-1U · R07-001） |
| [r07-esp32-s3-error-002.md](./r07-esp32-s3-error-002.md) | 错误码 | esp32-s3 | 文件系统与掉电一致性：磨损均衡与块分配 | ESP32-S3 错误码速查表：磨损均衡与块分配（ESP32-S3-WROOM-1 N16R8 · R07-002） |
| [r07-esp32-s3-error-003.md](./r07-esp32-s3-error-003.md) | 错误码 | esp32-s3 | Flash 读写与擦除：容量识别与 0x9F 命令 | ESP32-S3 错误码速查表：容量识别与 0x9F 命令（ESP32-S3-DevKitC-1 · R07-003） |
| [r07-esp32-s3-error-004.md](./r07-esp32-s3-error-004.md) | 错误码 | esp32-s3 | EEPROM/NVS 配置存储：配置版本迁移 | ESP32-S3 错误码速查表：配置版本迁移（ESP32-S3-DevKitM-1 · R07-004） |
| [r07-esp32-s3-error-005.md](./r07-esp32-s3-error-005.md) | 错误码 | esp32-s3 | OTA/DFU/IAP 固件升级：升级前后配置保留 | ESP32-S3 错误码速查表：升级前后配置保留（ESP32-S3-Zero · R07-005） |
| [r07-esp32-s3-error-006.md](./r07-esp32-s3-error-006.md) | 错误码 | esp32-s3 | 分区表与启动布局：分区容量计算 | ESP32-S3 错误码速查表：分区容量计算（ESP32-S3-WROOM-1U · R07-006） |
| [r07-esp32-s3-error-007.md](./r07-esp32-s3-error-007.md) | 错误码 | esp32-s3 | 文件系统与掉电一致性：文件系统块大小 | ESP32-S3 错误码速查表：文件系统块大小（ESP32-S3-WROOM-1 N16R8 · R07-007） |
| [r07-esp32-s3-error-008.md](./r07-esp32-s3-error-008.md) | 错误码 | esp32-s3 | Flash 读写与擦除：页编程对齐边界 | ESP32-S3 错误码速查表：页编程对齐边界（ESP32-S3-DevKitC-1 · R07-008） |
| [r07-esp32-s3-error-009.md](./r07-esp32-s3-error-009.md) | 错误码 | esp32-s3 | EEPROM/NVS 配置存储：写次数寿命预算 | ESP32-S3 错误码速查表：写次数寿命预算（ESP32-S3-DevKitM-1 · R07-009） |
| [r07-esp32-s3-error-010.md](./r07-esp32-s3-error-010.md) | 错误码 | esp32-s3 | OTA/DFU/IAP 固件升级：双 Bank 交换 | ESP32-S3 错误码速查表：双 Bank 交换（ESP32-S3-Zero · R07-010） |
| [r07-esp32-s3-error-011.md](./r07-esp32-s3-error-011.md) | 错误码 | esp32-s3 | 分区表与启动布局：OTA 分区最小尺寸 | ESP32-S3 错误码速查表：OTA 分区最小尺寸（ESP32-S3-WROOM-1U · R07-011） |
| [r07-esp32-s3-api-001.md](./r07-esp32-s3-api-001.md) | API 对照 | esp32-s3 | Flash 读写与擦除：Flash 寿命与数据保持 | ESP32-S3 API 对照速查表：Flash 寿命与数据保持（ESP32-S3-WROOM-1 N16R8 · R07-001） |
| [r07-esp32-s3-api-002.md](./r07-esp32-s3-api-002.md) | API 对照 | esp32-s3 | EEPROM/NVS 配置存储：配置区对齐与填充 | ESP32-S3 API 对照速查表：配置区对齐与填充（ESP32-S3-DevKitC-1 · R07-002） |
| [r07-esp32-s3-api-003.md](./r07-esp32-s3-api-003.md) | API 对照 | esp32-s3 | OTA/DFU/IAP 固件升级：升级日志与上报 | ESP32-S3 API 对照速查表：升级日志与上报（ESP32-S3-DevKitM-1 · R07-003） |
| [r07-esp32-s3-api-004.md](./r07-esp32-s3-api-004.md) | API 对照 | esp32-s3 | 分区表与启动布局：FATFS 分区对齐 | ESP32-S3 API 对照速查表：FATFS 分区对齐（ESP32-S3-Zero · R07-004） |
| [r07-esp32-s3-api-005.md](./r07-esp32-s3-api-005.md) | API 对照 | esp32-s3 | 文件系统与掉电一致性：文件系统日志模式 | ESP32-S3 API 对照速查表：文件系统日志模式（ESP32-S3-WROOM-1U · R07-005） |
| [r07-esp32-s3-api-006.md](./r07-esp32-s3-api-006.md) | API 对照 | esp32-s3 | Flash 读写与擦除：外部 Flash 供电与去耦 | ESP32-S3 API 对照速查表：外部 Flash 供电与去耦（ESP32-S3-WROOM-1 N16R8 · R07-006） |
| [r07-esp32-s3-api-007.md](./r07-esp32-s3-api-007.md) | API 对照 | esp32-s3 | EEPROM/NVS 配置存储：eFuse 与 OTP 存储 | ESP32-S3 API 对照速查表：eFuse 与 OTP 存储（ESP32-S3-DevKitC-1 · R07-007） |
| [r07-esp32-s3-api-008.md](./r07-esp32-s3-api-008.md) | API 对照 | esp32-s3 | OTA/DFU/IAP 固件升级：分区表匹配校验 | ESP32-S3 API 对照速查表：分区表匹配校验（ESP32-S3-DevKitM-1 · R07-008） |
| [r07-esp32-s3-api-009.md](./r07-esp32-s3-api-009.md) | API 对照 | esp32-s3 | 分区表与启动布局：LittleFS 分区起点 | ESP32-S3 API 对照速查表：LittleFS 分区起点（ESP32-S3-Zero · R07-009） |
| [r07-esp32-s3-api-010.md](./r07-esp32-s3-api-010.md) | API 对照 | esp32-s3 | 文件系统与掉电一致性：镜像制作与烧录 | ESP32-S3 API 对照速查表：镜像制作与烧录（ESP32-S3-WROOM-1U · R07-010） |
| [r07-esp32-s3-api-011.md](./r07-esp32-s3-api-011.md) | API 对照 | esp32-s3 | Flash 读写与擦除：SPI 模式 0/3 核对 | ESP32-S3 API 对照速查表：SPI 模式 0/3 核对（ESP32-S3-WROOM-1 N16R8 · R07-011） |
| [r07-esp32-s3-porting-001.md](./r07-esp32-s3-porting-001.md) | 移植/验证 | esp32-s3 | OTA/DFU/IAP 固件升级：密文固件与解密 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——密文固件与解密（ESP32 classic → ESP32-S3 · R07-001） |
| [r07-esp32-s3-porting-002.md](./r07-esp32-s3-porting-002.md) | 移植/验证 | esp32-s3 | 分区表与启动布局：分区表 CSV 与偏移 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——分区表 CSV 与偏移（ESP32 classic → ESP32-S3 · R07-002） |
| [r07-esp32-s3-porting-003.md](./r07-esp32-s3-porting-003.md) | 移植/验证 | esp32-s3 | 文件系统与掉电一致性：分区格式化 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——分区格式化（ESP32-S2 → ESP32-S3 · R07-003） |
| [r07-esp32-s3-porting-004.md](./r07-esp32-s3-porting-004.md) | 移植/验证 | esp32-s3 | Flash 读写与擦除：量产烧录与校验 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——量产烧录与校验（ESP32-S2 → ESP32-S3 · R07-004） |
| [r07-esp32-s3-porting-005.md](./r07-esp32-s3-porting-005.md) | 移植/验证 | esp32-s3 | EEPROM/NVS 配置存储：配置回滚与默认值 | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——配置回滚与默认值（ESP32-C3 → ESP32-S3 · R07-005） |
| [r07-esp32-s3-porting-006.md](./r07-esp32-s3-porting-006.md) | 移植/验证 | esp32-s3 | OTA/DFU/IAP 固件升级：升级失败自动回退 | ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——升级失败自动回退（STM32F4 → ESP32-S3 · R07-006） |
| [r07-esp32-s3-porting-007.md](./r07-esp32-s3-porting-007.md) | 移植/验证 | esp32-s3 | 分区表与启动布局：Flash 分区表校验 | ESP32-S3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S3——Flash 分区表校验（ESP32-C6 → ESP32-S3 · R07-007） |
| [r07-esp32-s3-porting-008.md](./r07-esp32-s3-porting-008.md) | 移植/验证 | esp32-s3 | 文件系统与掉电一致性：挂载点与 fstab | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——挂载点与 fstab（ESP32-C3 → ESP32-S3 · R07-008） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 450 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 7 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 89 |
| 音频接口与采集（`i2s-audio`） | 86 |
| 摄像头采集与接口（`camera`） | 94 |
| 显示接口与图形（`display`） | 92 |
| 边缘 AI 推理与加速（`edge-ai`） | 89 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| esp32-classic | 60 | 引脚映射 12、外设/寄存器 12、模块接线 7、工具链命令 9、错误码 7、API 对照 7、移植/验证 6 |
| esp32-s2 | 45 | 引脚映射 9、外设/寄存器 9、模块接线 6、工具链命令 6、错误码 6、API 对照 5、移植/验证 4 |
| esp32-s3 | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 13、错误码 11、API 对照 11、移植/验证 8 |
| esp32-c3 | 65 | 引脚映射 13、外设/寄存器 13、模块接线 8、工具链命令 9、错误码 8、API 对照 8、移植/验证 6 |
| esp32-c6 | 70 | 引脚映射 14、外设/寄存器 14、模块接线 9、工具链命令 10、错误码 8、API 对照 9、移植/验证 6 |
| esp32-others | 90 | 引脚映射 18、外设/寄存器 18、模块接线 11、工具链命令 14、错误码 11、API 对照 11、移植/验证 7 |
| esp32-cross | 30 | 引脚映射 6、外设/寄存器 6、模块接线 3、工具链命令 4、错误码 4、API 对照 4、移植/验证 3 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-esp32-c3-pinout-001.md](./r08-esp32-c3-pinout-001.md) | 引脚映射 | esp32-c3 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ESP32-C3 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-C3-WROOM-02 · R08-001） |
| [r08-esp32-c3-pinout-002.md](./r08-esp32-c3-pinout-002.md) | 引脚映射 | esp32-c3 | 音频接口与采集：I2S 主从时钟与采样率 | ESP32-C3 引脚映射速查表：I2S 主从时钟与采样率（ESP32-C3-DevKitM-1 · R08-002） |
| [r08-esp32-c3-pinout-003.md](./r08-esp32-c3-pinout-003.md) | 引脚映射 | esp32-c3 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ESP32-C3 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32-C3-SuperMini · R08-003） |
| [r08-esp32-c3-pinout-004.md](./r08-esp32-c3-pinout-004.md) | 引脚映射 | esp32-c3 | 显示接口与图形：小尺寸 SPI 屏行场同步 | ESP32-C3 引脚映射速查表：小尺寸 SPI 屏行场同步（ESP32-C3-MINI-1 · R08-004） |
| [r08-esp32-c3-pinout-005.md](./r08-esp32-c3-pinout-005.md) | 引脚映射 | esp32-c3 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ESP32-C3 引脚映射速查表：TinyML 模型量化 int8（ESP32-C3-DevKitC-02 · R08-005） |
| [r08-esp32-c3-pinout-006.md](./r08-esp32-c3-pinout-006.md) | 引脚映射 | esp32-c3 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ESP32-C3 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-C3-WROOM-02 · R08-006） |
| [r08-esp32-c3-pinout-007.md](./r08-esp32-c3-pinout-007.md) | 引脚映射 | esp32-c3 | 音频接口与采集：I2S 位深与帧格式 | ESP32-C3 引脚映射速查表：I2S 位深与帧格式（ESP32-C3-DevKitM-1 · R08-007） |
| [r08-esp32-c3-pinout-008.md](./r08-esp32-c3-pinout-008.md) | 引脚映射 | esp32-c3 | 摄像头采集与接口：摄像头串口链路 通道与速率 | ESP32-C3 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-C3-SuperMini · R08-008） |
| [r08-esp32-c3-pinout-009.md](./r08-esp32-c3-pinout-009.md) | 引脚映射 | esp32-c3 | 显示接口与图形：SPI 屏初始化与通道核对 | ESP32-C3 引脚映射速查表：SPI 屏初始化与通道核对（ESP32-C3-MINI-1 · R08-009） |
| [r08-esp32-c3-pinout-010.md](./r08-esp32-c3-pinout-010.md) | 引脚映射 | esp32-c3 | 边缘 AI 推理与加速：模型算子与内存规划 | ESP32-C3 引脚映射速查表：模型算子与内存规划（ESP32-C3-DevKitC-02 · R08-010） |
| [r08-esp32-c3-pinout-011.md](./r08-esp32-c3-pinout-011.md) | 引脚映射 | esp32-c3 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | ESP32-C3 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-C3-WROOM-02 · R08-011） |
| [r08-esp32-c3-pinout-012.md](./r08-esp32-c3-pinout-012.md) | 引脚映射 | esp32-c3 | 音频接口与采集：I2S DMA 循环缓冲 | ESP32-C3 引脚映射速查表：I2S DMA 循环缓冲（ESP32-C3-DevKitM-1 · R08-012） |
| [r08-esp32-c3-pinout-013.md](./r08-esp32-c3-pinout-013.md) | 引脚映射 | esp32-c3 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | ESP32-C3 引脚映射速查表：摄像头 I2C 配置寄存器（ESP32-C3-SuperMini · R08-013） |
| [r08-esp32-c3-periph-001.md](./r08-esp32-c3-periph-001.md) | 外设/寄存器 | esp32-c3 | 摄像头采集与接口：摄像头模块时钟与帧同步 | ESP32-C3 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32-C3-DevKitM-1 · R08-001） |
| [r08-esp32-c3-periph-002.md](./r08-esp32-c3-periph-002.md) | 外设/寄存器 | esp32-c3 | 显示接口与图形：小屏显示输出配置 | ESP32-C3 外设/寄存器速查表：小屏显示输出配置（ESP32-C3-SuperMini · R08-002） |
| [r08-esp32-c3-periph-003.md](./r08-esp32-c3-periph-003.md) | 外设/寄存器 | esp32-c3 | 边缘 AI 推理与加速：推理时延测量 | ESP32-C3 外设/寄存器速查表：推理时延测量（ESP32-C3-MINI-1 · R08-003） |
| [r08-esp32-c3-periph-004.md](./r08-esp32-c3-periph-004.md) | 外设/寄存器 | esp32-c3 | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32-C3 外设/寄存器速查表：字库与位图存储布局（ESP32-C3-DevKitC-02 · R08-004） |
| [r08-esp32-c3-periph-005.md](./r08-esp32-c3-periph-005.md) | 外设/寄存器 | esp32-c3 | 音频接口与采集：数字麦克风 I2S 采集 | ESP32-C3 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32-C3-WROOM-02 · R08-005） |
| [r08-esp32-c3-periph-006.md](./r08-esp32-c3-periph-006.md) | 外设/寄存器 | esp32-c3 | 摄像头采集与接口：帧缓冲与 DMA 采集 | ESP32-C3 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-C3-DevKitM-1 · R08-006） |
| [r08-esp32-c3-periph-007.md](./r08-esp32-c3-periph-007.md) | 外设/寄存器 | esp32-c3 | 显示接口与图形：显示图层与窗口裁剪 | ESP32-C3 外设/寄存器速查表：显示图层与窗口裁剪（ESP32-C3-SuperMini · R08-007） |
| [r08-esp32-c3-periph-008.md](./r08-esp32-c3-periph-008.md) | 外设/寄存器 | esp32-c3 | 边缘 AI 推理与加速：摄像头推理流水线 | ESP32-C3 外设/寄存器速查表：摄像头推理流水线（ESP32-C3-MINI-1 · R08-008） |
| [r08-esp32-c3-periph-009.md](./r08-esp32-c3-periph-009.md) | 外设/寄存器 | esp32-c3 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ESP32-C3 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32-C3-DevKitC-02 · R08-009） |
| [r08-esp32-c3-periph-010.md](./r08-esp32-c3-periph-010.md) | 外设/寄存器 | esp32-c3 | 音频接口与采集：I2S 与 I2S 接口差异 | ESP32-C3 外设/寄存器速查表：I2S 与 I2S 接口差异（ESP32-C3-WROOM-02 · R08-010） |
| [r08-esp32-c3-periph-011.md](./r08-esp32-c3-periph-011.md) | 外设/寄存器 | esp32-c3 | 摄像头采集与接口：JPEG 帧获取与解码 | ESP32-C3 外设/寄存器速查表：JPEG 帧获取与解码（ESP32-C3-DevKitM-1 · R08-011） |
| [r08-esp32-c3-periph-012.md](./r08-esp32-c3-periph-012.md) | 外设/寄存器 | esp32-c3 | 显示接口与图形：DMA/CPU 图形填充 | ESP32-C3 外设/寄存器速查表：DMA/CPU 图形填充（ESP32-C3-SuperMini · R08-012） |
| [r08-esp32-c3-periph-013.md](./r08-esp32-c3-periph-013.md) | 外设/寄存器 | esp32-c3 | 边缘 AI 推理与加速：TinyML 算子适配 | ESP32-C3 外设/寄存器速查表：TinyML 算子适配（ESP32-C3-MINI-1 · R08-013） |
| [r08-esp32-c3-wiring-001.md](./r08-esp32-c3-wiring-001.md) | 模块接线 | esp32-c3 | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32-C3 模块接线速查表：CPU/TinyML 推理（ESP32-C3-SuperMini · R08-001） |
| [r08-esp32-c3-wiring-002.md](./r08-esp32-c3-wiring-002.md) | 模块接线 | esp32-c3 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ESP32-C3 模块接线速查表：背光 PWM 调光频率（ESP32-C3-MINI-1 · R08-002） |
| [r08-esp32-c3-wiring-003.md](./r08-esp32-c3-wiring-003.md) | 模块接线 | esp32-c3 | 音频接口与采集：ADC 麦克风采样与偏置 | ESP32-C3 模块接线速查表：ADC 麦克风采样与偏置（ESP32-C3-DevKitC-02 · R08-003） |
| [r08-esp32-c3-wiring-004.md](./r08-esp32-c3-wiring-004.md) | 模块接线 | esp32-c3 | 摄像头采集与接口：自动曝光与白平衡 | ESP32-C3 模块接线速查表：自动曝光与白平衡（ESP32-C3-WROOM-02 · R08-004） |
| [r08-esp32-c3-wiring-005.md](./r08-esp32-c3-wiring-005.md) | 模块接线 | esp32-c3 | 显示接口与图形：帧缓冲双缓冲与撕裂 | ESP32-C3 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32-C3-DevKitM-1 · R08-005） |
| [r08-esp32-c3-wiring-006.md](./r08-esp32-c3-wiring-006.md) | 模块接线 | esp32-c3 | 边缘 AI 推理与加速：模型转换与校准集 | ESP32-C3 模块接线速查表：模型转换与校准集（ESP32-C3-SuperMini · R08-006） |
| [r08-esp32-c3-wiring-007.md](./r08-esp32-c3-wiring-007.md) | 模块接线 | esp32-c3 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | ESP32-C3 模块接线速查表：SPI 屏初始化序列（ESP32-C3-MINI-1 · R08-007） |
| [r08-esp32-c3-wiring-008.md](./r08-esp32-c3-wiring-008.md) | 模块接线 | esp32-c3 | 音频接口与采集：DAC 与功放使能时序 | ESP32-C3 模块接线速查表：DAC 与功放使能时序（ESP32-C3-DevKitC-02 · R08-008） |
| [r08-esp32-c3-toolchain-001.md](./r08-esp32-c3-toolchain-001.md) | 工具链命令 | esp32-c3 | 音频接口与采集：音频采样率换算 | ESP32-C3 工具链命令速查表：音频采样率换算（ESP32-C3-MINI-1 · R08-001） |
| [r08-esp32-c3-toolchain-002.md](./r08-esp32-c3-toolchain-002.md) | 工具链命令 | esp32-c3 | 摄像头采集与接口：摄像头供电与去耦 | ESP32-C3 工具链命令速查表：摄像头供电与去耦（ESP32-C3-DevKitC-02 · R08-002） |
| [r08-esp32-c3-toolchain-003.md](./r08-esp32-c3-toolchain-003.md) | 工具链命令 | esp32-c3 | 显示接口与图形：显示电源上电时序 | ESP32-C3 工具链命令速查表：显示电源上电时序（ESP32-C3-WROOM-02 · R08-003） |
| [r08-esp32-c3-toolchain-004.md](./r08-esp32-c3-toolchain-004.md) | 工具链命令 | esp32-c3 | 边缘 AI 推理与加速：关键词唤醒 KWS | ESP32-C3 工具链命令速查表：关键词唤醒 KWS（ESP32-C3-DevKitM-1 · R08-004） |
| [r08-esp32-c3-toolchain-005.md](./r08-esp32-c3-toolchain-005.md) | 工具链命令 | esp32-c3 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | ESP32-C3 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3-SuperMini · R08-005） |
| [r08-esp32-c3-toolchain-006.md](./r08-esp32-c3-toolchain-006.md) | 工具链命令 | esp32-c3 | 音频接口与采集：音频缓冲欠载处理 | ESP32-C3 工具链命令速查表：音频缓冲欠载处理（ESP32-C3-MINI-1 · R08-006） |
| [r08-esp32-c3-toolchain-007.md](./r08-esp32-c3-toolchain-007.md) | 工具链命令 | esp32-c3 | 摄像头采集与接口：排线长度与信号完整性 | ESP32-C3 工具链命令速查表：排线长度与信号完整性（ESP32-C3-DevKitC-02 · R08-007） |
| [r08-esp32-c3-toolchain-008.md](./r08-esp32-c3-toolchain-008.md) | 工具链命令 | esp32-c3 | 显示接口与图形：屏初始化命令序列 | ESP32-C3 工具链命令速查表：屏初始化命令序列（ESP32-C3-WROOM-02 · R08-008） |
| [r08-esp32-c3-toolchain-009.md](./r08-esp32-c3-toolchain-009.md) | 工具链命令 | esp32-c3 | 边缘 AI 推理与加速：视觉唤醒词 | ESP32-C3 工具链命令速查表：视觉唤醒词（ESP32-C3-DevKitM-1 · R08-009） |
| [r08-esp32-c3-error-001.md](./r08-esp32-c3-error-001.md) | 错误码 | esp32-c3 | 显示接口与图形：窗口叠加与透明色 | ESP32-C3 错误码速查表：窗口叠加与透明色（ESP32-C3-DevKitC-02 · R08-001） |
| [r08-esp32-c3-error-002.md](./r08-esp32-c3-error-002.md) | 错误码 | esp32-c3 | 边缘 AI 推理与加速：内存带宽与推理 | ESP32-C3 错误码速查表：内存带宽与推理（ESP32-C3-WROOM-02 · R08-002） |
| [r08-esp32-c3-error-003.md](./r08-esp32-c3-error-003.md) | 错误码 | esp32-c3 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ESP32-C3 错误码速查表：RGB565 颜色格式转换（ESP32-C3-DevKitM-1 · R08-003） |
| [r08-esp32-c3-error-004.md](./r08-esp32-c3-error-004.md) | 错误码 | esp32-c3 | 音频接口与采集：音频回环测试方法 | ESP32-C3 错误码速查表：音频回环测试方法（ESP32-C3-SuperMini · R08-004） |
| [r08-esp32-c3-error-005.md](./r08-esp32-c3-error-005.md) | 错误码 | esp32-c3 | 摄像头采集与接口：摄像头帧丢弃排查 | ESP32-C3 错误码速查表：摄像头帧丢弃排查（ESP32-C3-MINI-1 · R08-005） |
| [r08-esp32-c3-error-006.md](./r08-esp32-c3-error-006.md) | 错误码 | esp32-c3 | 显示接口与图形：显示色彩格式与色深 | ESP32-C3 错误码速查表：显示色彩格式与色深（ESP32-C3-DevKitC-02 · R08-006） |
| [r08-esp32-c3-error-007.md](./r08-esp32-c3-error-007.md) | 错误码 | esp32-c3 | 边缘 AI 推理与加速：双缓冲采集推理 | ESP32-C3 错误码速查表：双缓冲采集推理（ESP32-C3-WROOM-02 · R08-007） |
| [r08-esp32-c3-error-008.md](./r08-esp32-c3-error-008.md) | 错误码 | esp32-c3 | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | ESP32-C3 错误码速查表：SPI 屏双缓冲与撕裂（ESP32-C3-DevKitM-1 · R08-008） |
| [r08-esp32-c3-api-001.md](./r08-esp32-c3-api-001.md) | API 对照 | esp32-c3 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ESP32-C3 API 对照速查表：OLED 对比度与偏压设置（ESP32-C3-WROOM-02 · R08-001） |
| [r08-esp32-c3-api-002.md](./r08-esp32-c3-api-002.md) | API 对照 | esp32-c3 | 音频接口与采集：麦克风增益与高通滤波 | ESP32-C3 API 对照速查表：麦克风增益与高通滤波（ESP32-C3-DevKitM-1 · R08-002） |
| [r08-esp32-c3-api-003.md](./r08-esp32-c3-api-003.md) | API 对照 | esp32-c3 | 摄像头采集与接口：摄像头时钟干扰 | ESP32-C3 API 对照速查表：摄像头时钟干扰（ESP32-C3-SuperMini · R08-003） |
| [r08-esp32-c3-api-004.md](./r08-esp32-c3-api-004.md) | API 对照 | esp32-c3 | 显示接口与图形：图形显示管线 | ESP32-C3 API 对照速查表：图形显示管线（ESP32-C3-MINI-1 · R08-004） |
| [r08-esp32-c3-api-005.md](./r08-esp32-c3-api-005.md) | API 对照 | esp32-c3 | 边缘 AI 推理与加速：推理功耗与散热 | ESP32-C3 API 对照速查表：推理功耗与散热（ESP32-C3-DevKitC-02 · R08-005） |
| [r08-esp32-c3-api-006.md](./r08-esp32-c3-api-006.md) | API 对照 | esp32-c3 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | ESP32-C3 API 对照速查表：TFT 复位与上电时序（ESP32-C3-WROOM-02 · R08-006） |
| [r08-esp32-c3-api-007.md](./r08-esp32-c3-api-007.md) | API 对照 | esp32-c3 | 音频接口与采集：麦克风偏置与隔直电容 | ESP32-C3 API 对照速查表：麦克风偏置与隔直电容（ESP32-C3-DevKitM-1 · R08-007） |
| [r08-esp32-c3-api-008.md](./r08-esp32-c3-api-008.md) | API 对照 | esp32-c3 | 摄像头采集与接口：图像格式 RGB/YUV | ESP32-C3 API 对照速查表：图像格式 RGB/YUV（ESP32-C3-SuperMini · R08-008） |
| [r08-esp32-c3-porting-001.md](./r08-esp32-c3-porting-001.md) | 移植/验证 | esp32-c3 | 摄像头采集与接口：摄像头待机功耗 | ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——摄像头待机功耗（RP2040 → ESP32-C3 · R08-001） |
| [r08-esp32-c3-porting-002.md](./r08-esp32-c3-porting-002.md) | 移植/验证 | esp32-c3 | 显示接口与图形：显示撕裂与刷新同步 | ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——显示撕裂与刷新同步（ESP32-S2 → ESP32-C3 · R08-002） |
| [r08-esp32-c3-porting-003.md](./r08-esp32-c3-porting-003.md) | 移植/验证 | esp32-c3 | 边缘 AI 推理与加速：边缘模型存储与加载 | ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——边缘模型存储与加载（ESP32-S2 → ESP32-C3 · R08-003） |
| [r08-esp32-c3-porting-004.md](./r08-esp32-c3-porting-004.md) | 移植/验证 | esp32-c3 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——低功耗显示刷新策略（ESP32-S2 → ESP32-C3 · R08-004） |
| [r08-esp32-c3-porting-005.md](./r08-esp32-c3-porting-005.md) | 移植/验证 | esp32-c3 | 音频接口与采集：音频 THD 测量 | ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——音频 THD 测量（ESP32-S2 → ESP32-C3 · R08-005） |
| [r08-esp32-c3-porting-006.md](./r08-esp32-c3-porting-006.md) | 移植/验证 | esp32-c3 | 摄像头采集与接口：图像校验与坏帧 | ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——图像校验与坏帧（STM32F4 → ESP32-C3 · R08-006） |
| [r08-esp32-c6-pinout-001.md](./r08-esp32-c6-pinout-001.md) | 引脚映射 | esp32-c6 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ESP32-C6 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-C6-DevKitC-1 · R08-001） |
| [r08-esp32-c6-pinout-002.md](./r08-esp32-c6-pinout-002.md) | 引脚映射 | esp32-c6 | 音频接口与采集：I2S 主从时钟与采样率 | ESP32-C6 引脚映射速查表：I2S 主从时钟与采样率（ESP32-C6-WROOM-1 · R08-002） |
| [r08-esp32-c6-pinout-003.md](./r08-esp32-c6-pinout-003.md) | 引脚映射 | esp32-c6 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ESP32-C6 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32-C6-DevKitM-1 · R08-003） |
| [r08-esp32-c6-pinout-004.md](./r08-esp32-c6-pinout-004.md) | 引脚映射 | esp32-c6 | 显示接口与图形：小尺寸 SPI 屏行场同步 | ESP32-C6 引脚映射速查表：小尺寸 SPI 屏行场同步（ESP32-C6-MINI-1 · R08-004） |
| [r08-esp32-c6-pinout-005.md](./r08-esp32-c6-pinout-005.md) | 引脚映射 | esp32-c6 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ESP32-C6 引脚映射速查表：TinyML 模型量化 int8（ESP32-C6-WROOM-1-N8 · R08-005） |
| [r08-esp32-c6-pinout-006.md](./r08-esp32-c6-pinout-006.md) | 引脚映射 | esp32-c6 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ESP32-C6 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-C6-DevKitC-1 · R08-006） |
| [r08-esp32-c6-pinout-007.md](./r08-esp32-c6-pinout-007.md) | 引脚映射 | esp32-c6 | 音频接口与采集：I2S 位深与帧格式 | ESP32-C6 引脚映射速查表：I2S 位深与帧格式（ESP32-C6-WROOM-1 · R08-007） |
| [r08-esp32-c6-pinout-008.md](./r08-esp32-c6-pinout-008.md) | 引脚映射 | esp32-c6 | 摄像头采集与接口：摄像头串口链路 通道与速率 | ESP32-C6 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-C6-DevKitM-1 · R08-008） |
| [r08-esp32-c6-pinout-009.md](./r08-esp32-c6-pinout-009.md) | 引脚映射 | esp32-c6 | 显示接口与图形：SPI 屏初始化与通道核对 | ESP32-C6 引脚映射速查表：SPI 屏初始化与通道核对（ESP32-C6-MINI-1 · R08-009） |
| [r08-esp32-c6-pinout-010.md](./r08-esp32-c6-pinout-010.md) | 引脚映射 | esp32-c6 | 边缘 AI 推理与加速：模型算子与内存规划 | ESP32-C6 引脚映射速查表：模型算子与内存规划（ESP32-C6-WROOM-1-N8 · R08-010） |
| [r08-esp32-c6-pinout-011.md](./r08-esp32-c6-pinout-011.md) | 引脚映射 | esp32-c6 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | ESP32-C6 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-C6-DevKitC-1 · R08-011） |
| [r08-esp32-c6-pinout-012.md](./r08-esp32-c6-pinout-012.md) | 引脚映射 | esp32-c6 | 音频接口与采集：I2S DMA 循环缓冲 | ESP32-C6 引脚映射速查表：I2S DMA 循环缓冲（ESP32-C6-WROOM-1 · R08-012） |
| [r08-esp32-c6-pinout-013.md](./r08-esp32-c6-pinout-013.md) | 引脚映射 | esp32-c6 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | ESP32-C6 引脚映射速查表：摄像头 I2C 配置寄存器（ESP32-C6-DevKitM-1 · R08-013） |
| [r08-esp32-c6-pinout-014.md](./r08-esp32-c6-pinout-014.md) | 引脚映射 | esp32-c6 | 显示接口与图形：SPI 屏与排线 | ESP32-C6 引脚映射速查表：SPI 屏与排线（ESP32-C6-MINI-1 · R08-014） |
| [r08-esp32-c6-periph-001.md](./r08-esp32-c6-periph-001.md) | 外设/寄存器 | esp32-c6 | 摄像头采集与接口：摄像头模块时钟与帧同步 | ESP32-C6 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32-C6-WROOM-1 · R08-001） |
| [r08-esp32-c6-periph-002.md](./r08-esp32-c6-periph-002.md) | 外设/寄存器 | esp32-c6 | 显示接口与图形：小屏显示输出配置 | ESP32-C6 外设/寄存器速查表：小屏显示输出配置（ESP32-C6-DevKitM-1 · R08-002） |
| [r08-esp32-c6-periph-003.md](./r08-esp32-c6-periph-003.md) | 外设/寄存器 | esp32-c6 | 边缘 AI 推理与加速：推理时延测量 | ESP32-C6 外设/寄存器速查表：推理时延测量（ESP32-C6-MINI-1 · R08-003） |
| [r08-esp32-c6-periph-004.md](./r08-esp32-c6-periph-004.md) | 外设/寄存器 | esp32-c6 | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32-C6 外设/寄存器速查表：字库与位图存储布局（ESP32-C6-WROOM-1-N8 · R08-004） |
| [r08-esp32-c6-periph-005.md](./r08-esp32-c6-periph-005.md) | 外设/寄存器 | esp32-c6 | 音频接口与采集：数字麦克风 I2S 采集 | ESP32-C6 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32-C6-DevKitC-1 · R08-005） |
| [r08-esp32-c6-periph-006.md](./r08-esp32-c6-periph-006.md) | 外设/寄存器 | esp32-c6 | 摄像头采集与接口：帧缓冲与 DMA 采集 | ESP32-C6 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-C6-WROOM-1 · R08-006） |
| [r08-esp32-c6-periph-007.md](./r08-esp32-c6-periph-007.md) | 外设/寄存器 | esp32-c6 | 显示接口与图形：显示图层与窗口裁剪 | ESP32-C6 外设/寄存器速查表：显示图层与窗口裁剪（ESP32-C6-DevKitM-1 · R08-007） |
| [r08-esp32-c6-periph-008.md](./r08-esp32-c6-periph-008.md) | 外设/寄存器 | esp32-c6 | 边缘 AI 推理与加速：摄像头推理流水线 | ESP32-C6 外设/寄存器速查表：摄像头推理流水线（ESP32-C6-MINI-1 · R08-008） |
| [r08-esp32-c6-periph-009.md](./r08-esp32-c6-periph-009.md) | 外设/寄存器 | esp32-c6 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ESP32-C6 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32-C6-WROOM-1-N8 · R08-009） |
| [r08-esp32-c6-periph-010.md](./r08-esp32-c6-periph-010.md) | 外设/寄存器 | esp32-c6 | 音频接口与采集：I2S 与 I2S 接口差异 | ESP32-C6 外设/寄存器速查表：I2S 与 I2S 接口差异（ESP32-C6-DevKitC-1 · R08-010） |
| [r08-esp32-c6-periph-011.md](./r08-esp32-c6-periph-011.md) | 外设/寄存器 | esp32-c6 | 摄像头采集与接口：JPEG 帧获取与解码 | ESP32-C6 外设/寄存器速查表：JPEG 帧获取与解码（ESP32-C6-WROOM-1 · R08-011） |
| [r08-esp32-c6-periph-012.md](./r08-esp32-c6-periph-012.md) | 外设/寄存器 | esp32-c6 | 显示接口与图形：DMA/CPU 图形填充 | ESP32-C6 外设/寄存器速查表：DMA/CPU 图形填充（ESP32-C6-DevKitM-1 · R08-012） |
| [r08-esp32-c6-periph-013.md](./r08-esp32-c6-periph-013.md) | 外设/寄存器 | esp32-c6 | 边缘 AI 推理与加速：TinyML 算子适配 | ESP32-C6 外设/寄存器速查表：TinyML 算子适配（ESP32-C6-MINI-1 · R08-013） |
| [r08-esp32-c6-periph-014.md](./r08-esp32-c6-periph-014.md) | 外设/寄存器 | esp32-c6 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | ESP32-C6 外设/寄存器速查表：触摸 I2C 读取与坐标校准（ESP32-C6-WROOM-1-N8 · R08-014） |
| [r08-esp32-c6-wiring-001.md](./r08-esp32-c6-wiring-001.md) | 模块接线 | esp32-c6 | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32-C6 模块接线速查表：CPU/TinyML 推理（ESP32-C6-DevKitM-1 · R08-001） |
| [r08-esp32-c6-wiring-002.md](./r08-esp32-c6-wiring-002.md) | 模块接线 | esp32-c6 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ESP32-C6 模块接线速查表：背光 PWM 调光频率（ESP32-C6-MINI-1 · R08-002） |
| [r08-esp32-c6-wiring-003.md](./r08-esp32-c6-wiring-003.md) | 模块接线 | esp32-c6 | 音频接口与采集：ADC 麦克风采样与偏置 | ESP32-C6 模块接线速查表：ADC 麦克风采样与偏置（ESP32-C6-WROOM-1-N8 · R08-003） |
| [r08-esp32-c6-wiring-004.md](./r08-esp32-c6-wiring-004.md) | 模块接线 | esp32-c6 | 摄像头采集与接口：自动曝光与白平衡 | ESP32-C6 模块接线速查表：自动曝光与白平衡（ESP32-C6-DevKitC-1 · R08-004） |
| [r08-esp32-c6-wiring-005.md](./r08-esp32-c6-wiring-005.md) | 模块接线 | esp32-c6 | 显示接口与图形：帧缓冲双缓冲与撕裂 | ESP32-C6 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32-C6-WROOM-1 · R08-005） |
| [r08-esp32-c6-wiring-006.md](./r08-esp32-c6-wiring-006.md) | 模块接线 | esp32-c6 | 边缘 AI 推理与加速：模型转换与校准集 | ESP32-C6 模块接线速查表：模型转换与校准集（ESP32-C6-DevKitM-1 · R08-006） |
| [r08-esp32-c6-wiring-007.md](./r08-esp32-c6-wiring-007.md) | 模块接线 | esp32-c6 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | ESP32-C6 模块接线速查表：SPI 屏初始化序列（ESP32-C6-MINI-1 · R08-007） |
| [r08-esp32-c6-wiring-008.md](./r08-esp32-c6-wiring-008.md) | 模块接线 | esp32-c6 | 音频接口与采集：DAC 与功放使能时序 | ESP32-C6 模块接线速查表：DAC 与功放使能时序（ESP32-C6-WROOM-1-N8 · R08-008） |
| [r08-esp32-c6-wiring-009.md](./r08-esp32-c6-wiring-009.md) | 模块接线 | esp32-c6 | 摄像头采集与接口：摄像头分辨率与帧率 | ESP32-C6 模块接线速查表：摄像头分辨率与帧率（ESP32-C6-DevKitC-1 · R08-009） |
| [r08-esp32-c6-toolchain-001.md](./r08-esp32-c6-toolchain-001.md) | 工具链命令 | esp32-c6 | 音频接口与采集：音频采样率换算 | ESP32-C6 工具链命令速查表：音频采样率换算（ESP32-C6-MINI-1 · R08-001） |
| [r08-esp32-c6-toolchain-002.md](./r08-esp32-c6-toolchain-002.md) | 工具链命令 | esp32-c6 | 摄像头采集与接口：摄像头供电与去耦 | ESP32-C6 工具链命令速查表：摄像头供电与去耦（ESP32-C6-WROOM-1-N8 · R08-002） |
| [r08-esp32-c6-toolchain-003.md](./r08-esp32-c6-toolchain-003.md) | 工具链命令 | esp32-c6 | 显示接口与图形：显示电源上电时序 | ESP32-C6 工具链命令速查表：显示电源上电时序（ESP32-C6-DevKitC-1 · R08-003） |
| [r08-esp32-c6-toolchain-004.md](./r08-esp32-c6-toolchain-004.md) | 工具链命令 | esp32-c6 | 边缘 AI 推理与加速：关键词唤醒 KWS | ESP32-C6 工具链命令速查表：关键词唤醒 KWS（ESP32-C6-WROOM-1 · R08-004） |
| [r08-esp32-c6-toolchain-005.md](./r08-esp32-c6-toolchain-005.md) | 工具链命令 | esp32-c6 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | ESP32-C6 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C6-DevKitM-1 · R08-005） |
| [r08-esp32-c6-toolchain-006.md](./r08-esp32-c6-toolchain-006.md) | 工具链命令 | esp32-c6 | 音频接口与采集：音频缓冲欠载处理 | ESP32-C6 工具链命令速查表：音频缓冲欠载处理（ESP32-C6-MINI-1 · R08-006） |
| [r08-esp32-c6-toolchain-007.md](./r08-esp32-c6-toolchain-007.md) | 工具链命令 | esp32-c6 | 摄像头采集与接口：排线长度与信号完整性 | ESP32-C6 工具链命令速查表：排线长度与信号完整性（ESP32-C6-WROOM-1-N8 · R08-007） |
| [r08-esp32-c6-toolchain-008.md](./r08-esp32-c6-toolchain-008.md) | 工具链命令 | esp32-c6 | 显示接口与图形：屏初始化命令序列 | ESP32-C6 工具链命令速查表：屏初始化命令序列（ESP32-C6-DevKitC-1 · R08-008） |
| [r08-esp32-c6-toolchain-009.md](./r08-esp32-c6-toolchain-009.md) | 工具链命令 | esp32-c6 | 边缘 AI 推理与加速：视觉唤醒词 | ESP32-C6 工具链命令速查表：视觉唤醒词（ESP32-C6-WROOM-1 · R08-009） |
| [r08-esp32-c6-toolchain-010.md](./r08-esp32-c6-toolchain-010.md) | 工具链命令 | esp32-c6 | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | ESP32-C6 工具链命令速查表：显示屏排线与电平匹配（ESP32-C6-DevKitM-1 · R08-010） |
| [r08-esp32-c6-error-001.md](./r08-esp32-c6-error-001.md) | 错误码 | esp32-c6 | 显示接口与图形：窗口叠加与透明色 | ESP32-C6 错误码速查表：窗口叠加与透明色（ESP32-C6-WROOM-1-N8 · R08-001） |
| [r08-esp32-c6-error-002.md](./r08-esp32-c6-error-002.md) | 错误码 | esp32-c6 | 边缘 AI 推理与加速：内存带宽与推理 | ESP32-C6 错误码速查表：内存带宽与推理（ESP32-C6-DevKitC-1 · R08-002） |
| [r08-esp32-c6-error-003.md](./r08-esp32-c6-error-003.md) | 错误码 | esp32-c6 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ESP32-C6 错误码速查表：RGB565 颜色格式转换（ESP32-C6-WROOM-1 · R08-003） |
| [r08-esp32-c6-error-004.md](./r08-esp32-c6-error-004.md) | 错误码 | esp32-c6 | 音频接口与采集：音频回环测试方法 | ESP32-C6 错误码速查表：音频回环测试方法（ESP32-C6-DevKitM-1 · R08-004） |
| [r08-esp32-c6-error-005.md](./r08-esp32-c6-error-005.md) | 错误码 | esp32-c6 | 摄像头采集与接口：摄像头帧丢弃排查 | ESP32-C6 错误码速查表：摄像头帧丢弃排查（ESP32-C6-MINI-1 · R08-005） |
| [r08-esp32-c6-error-006.md](./r08-esp32-c6-error-006.md) | 错误码 | esp32-c6 | 显示接口与图形：显示色彩格式与色深 | ESP32-C6 错误码速查表：显示色彩格式与色深（ESP32-C6-WROOM-1-N8 · R08-006） |
| [r08-esp32-c6-error-007.md](./r08-esp32-c6-error-007.md) | 错误码 | esp32-c6 | 边缘 AI 推理与加速：双缓冲采集推理 | ESP32-C6 错误码速查表：双缓冲采集推理（ESP32-C6-DevKitC-1 · R08-007） |
| [r08-esp32-c6-error-008.md](./r08-esp32-c6-error-008.md) | 错误码 | esp32-c6 | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | ESP32-C6 错误码速查表：SPI 屏双缓冲与撕裂（ESP32-C6-WROOM-1 · R08-008） |
| [r08-esp32-c6-api-001.md](./r08-esp32-c6-api-001.md) | API 对照 | esp32-c6 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ESP32-C6 API 对照速查表：OLED 对比度与偏压设置（ESP32-C6-DevKitC-1 · R08-001） |
| [r08-esp32-c6-api-002.md](./r08-esp32-c6-api-002.md) | API 对照 | esp32-c6 | 音频接口与采集：麦克风增益与高通滤波 | ESP32-C6 API 对照速查表：麦克风增益与高通滤波（ESP32-C6-WROOM-1 · R08-002） |
| [r08-esp32-c6-api-003.md](./r08-esp32-c6-api-003.md) | API 对照 | esp32-c6 | 摄像头采集与接口：摄像头时钟干扰 | ESP32-C6 API 对照速查表：摄像头时钟干扰（ESP32-C6-DevKitM-1 · R08-003） |
| [r08-esp32-c6-api-004.md](./r08-esp32-c6-api-004.md) | API 对照 | esp32-c6 | 显示接口与图形：图形显示管线 | ESP32-C6 API 对照速查表：图形显示管线（ESP32-C6-MINI-1 · R08-004） |
| [r08-esp32-c6-api-005.md](./r08-esp32-c6-api-005.md) | API 对照 | esp32-c6 | 边缘 AI 推理与加速：推理功耗与散热 | ESP32-C6 API 对照速查表：推理功耗与散热（ESP32-C6-WROOM-1-N8 · R08-005） |
| [r08-esp32-c6-api-006.md](./r08-esp32-c6-api-006.md) | API 对照 | esp32-c6 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | ESP32-C6 API 对照速查表：TFT 复位与上电时序（ESP32-C6-DevKitC-1 · R08-006） |
| [r08-esp32-c6-api-007.md](./r08-esp32-c6-api-007.md) | API 对照 | esp32-c6 | 音频接口与采集：麦克风偏置与隔直电容 | ESP32-C6 API 对照速查表：麦克风偏置与隔直电容（ESP32-C6-WROOM-1 · R08-007） |
| [r08-esp32-c6-api-008.md](./r08-esp32-c6-api-008.md) | API 对照 | esp32-c6 | 摄像头采集与接口：图像格式 RGB/YUV | ESP32-C6 API 对照速查表：图像格式 RGB/YUV（ESP32-C6-DevKitM-1 · R08-008） |
| [r08-esp32-c6-api-009.md](./r08-esp32-c6-api-009.md) | API 对照 | esp32-c6 | 显示接口与图形：显示图案与刷新调试 | ESP32-C6 API 对照速查表：显示图案与刷新调试（ESP32-C6-MINI-1 · R08-009） |
| [r08-esp32-c6-porting-001.md](./r08-esp32-c6-porting-001.md) | 移植/验证 | esp32-c6 | 摄像头采集与接口：摄像头待机功耗 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——摄像头待机功耗（ESP32-S3 → ESP32-C6 · R08-001） |
| [r08-esp32-c6-porting-002.md](./r08-esp32-c6-porting-002.md) | 移植/验证 | esp32-c6 | 显示接口与图形：显示撕裂与刷新同步 | ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——显示撕裂与刷新同步（ESP32-S2 → ESP32-C6 · R08-002） |
| [r08-esp32-c6-porting-003.md](./r08-esp32-c6-porting-003.md) | 移植/验证 | esp32-c6 | 边缘 AI 推理与加速：边缘模型存储与加载 | ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——边缘模型存储与加载（STM32F4 → ESP32-C6 · R08-003） |
| [r08-esp32-c6-porting-004.md](./r08-esp32-c6-porting-004.md) | 移植/验证 | esp32-c6 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——低功耗显示刷新策略（ESP32-S2 → ESP32-C6 · R08-004） |
| [r08-esp32-c6-porting-005.md](./r08-esp32-c6-porting-005.md) | 移植/验证 | esp32-c6 | 音频接口与采集：音频 THD 测量 | ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——音频 THD 测量（ESP32-S3 → ESP32-C6 · R08-005） |
| [r08-esp32-c6-porting-006.md](./r08-esp32-c6-porting-006.md) | 移植/验证 | esp32-c6 | 摄像头采集与接口：图像校验与坏帧 | ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——图像校验与坏帧（ESP32 classic → ESP32-C6 · R08-006） |
| [r08-esp32-classic-pinout-001.md](./r08-esp32-classic-pinout-001.md) | 引脚映射 | esp32-classic | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ESP32 classic 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-WROOM-32E · R08-001） |
| [r08-esp32-classic-pinout-002.md](./r08-esp32-classic-pinout-002.md) | 引脚映射 | esp32-classic | 音频接口与采集：I2S 主从时钟与采样率 | ESP32 classic 引脚映射速查表：I2S 主从时钟与采样率（ESP32-WROVER-E · R08-002） |
| [r08-esp32-classic-pinout-003.md](./r08-esp32-classic-pinout-003.md) | 引脚映射 | esp32-classic | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ESP32 classic 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32-DevKitC V4 · R08-003） |
| [r08-esp32-classic-pinout-004.md](./r08-esp32-classic-pinout-004.md) | 引脚映射 | esp32-classic | 显示接口与图形：并口 RGB 屏行场同步 | ESP32 classic 引脚映射速查表：并口 RGB 屏行场同步（ESP32-PICO-D4 · R08-004） |
| [r08-esp32-classic-pinout-005.md](./r08-esp32-classic-pinout-005.md) | 引脚映射 | esp32-classic | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ESP32 classic 引脚映射速查表：TinyML 模型量化 int8（ESP32-WROOM-32UE · R08-005） |
| [r08-esp32-classic-pinout-006.md](./r08-esp32-classic-pinout-006.md) | 引脚映射 | esp32-classic | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ESP32 classic 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-WROOM-32E · R08-006） |
| [r08-esp32-classic-pinout-007.md](./r08-esp32-classic-pinout-007.md) | 引脚映射 | esp32-classic | 音频接口与采集：I2S 位深与帧格式 | ESP32 classic 引脚映射速查表：I2S 位深与帧格式（ESP32-WROVER-E · R08-007） |
| [r08-esp32-classic-pinout-008.md](./r08-esp32-classic-pinout-008.md) | 引脚映射 | esp32-classic | 摄像头采集与接口：摄像头串口链路 通道与速率 | ESP32 classic 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-DevKitC V4 · R08-008） |
| [r08-esp32-classic-pinout-009.md](./r08-esp32-classic-pinout-009.md) | 引脚映射 | esp32-classic | 显示接口与图形：SPI 显示 通道初始化 | ESP32 classic 引脚映射速查表：SPI 显示 通道初始化（ESP32-PICO-D4 · R08-009） |
| [r08-esp32-classic-pinout-010.md](./r08-esp32-classic-pinout-010.md) | 引脚映射 | esp32-classic | 边缘 AI 推理与加速：模型算子与内存规划 | ESP32 classic 引脚映射速查表：模型算子与内存规划（ESP32-WROOM-32UE · R08-010） |
| [r08-esp32-classic-pinout-011.md](./r08-esp32-classic-pinout-011.md) | 引脚映射 | esp32-classic | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | ESP32 classic 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-WROOM-32E · R08-011） |
| [r08-esp32-classic-pinout-012.md](./r08-esp32-classic-pinout-012.md) | 引脚映射 | esp32-classic | 音频接口与采集：I2S DMA 循环缓冲 | ESP32 classic 引脚映射速查表：I2S DMA 循环缓冲（ESP32-WROVER-E · R08-012） |
| [r08-esp32-classic-periph-001.md](./r08-esp32-classic-periph-001.md) | 外设/寄存器 | esp32-classic | 摄像头采集与接口：摄像头模块时钟与帧同步 | ESP32 classic 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32-WROVER-E · R08-001） |
| [r08-esp32-classic-periph-002.md](./r08-esp32-classic-periph-002.md) | 外设/寄存器 | esp32-classic | 显示接口与图形：显示/显示 输出配置 | ESP32 classic 外设/寄存器速查表：显示/显示 输出配置（ESP32-DevKitC V4 · R08-002） |
| [r08-esp32-classic-periph-003.md](./r08-esp32-classic-periph-003.md) | 外设/寄存器 | esp32-classic | 边缘 AI 推理与加速：推理时延测量 | ESP32 classic 外设/寄存器速查表：推理时延测量（ESP32-PICO-D4 · R08-003） |
| [r08-esp32-classic-periph-004.md](./r08-esp32-classic-periph-004.md) | 外设/寄存器 | esp32-classic | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32 classic 外设/寄存器速查表：字库与位图存储布局（ESP32-WROOM-32UE · R08-004） |
| [r08-esp32-classic-periph-005.md](./r08-esp32-classic-periph-005.md) | 外设/寄存器 | esp32-classic | 音频接口与采集：数字麦克风 I2S 采集 | ESP32 classic 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32-WROOM-32E · R08-005） |
| [r08-esp32-classic-periph-006.md](./r08-esp32-classic-periph-006.md) | 外设/寄存器 | esp32-classic | 摄像头采集与接口：帧缓冲与 DMA 采集 | ESP32 classic 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-WROVER-E · R08-006） |
| [r08-esp32-classic-periph-007.md](./r08-esp32-classic-periph-007.md) | 外设/寄存器 | esp32-classic | 显示接口与图形：显示控制器图层叠加 | ESP32 classic 外设/寄存器速查表：显示控制器图层叠加（ESP32-DevKitC V4 · R08-007） |
| [r08-esp32-classic-periph-008.md](./r08-esp32-classic-periph-008.md) | 外设/寄存器 | esp32-classic | 边缘 AI 推理与加速：摄像头推理流水线 | ESP32 classic 外设/寄存器速查表：摄像头推理流水线（ESP32-PICO-D4 · R08-008） |
| [r08-esp32-classic-periph-009.md](./r08-esp32-classic-periph-009.md) | 外设/寄存器 | esp32-classic | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ESP32 classic 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32-WROOM-32UE · R08-009） |
| [r08-esp32-classic-periph-010.md](./r08-esp32-classic-periph-010.md) | 外设/寄存器 | esp32-classic | 音频接口与采集：I2S 与 I2S 接口差异 | ESP32 classic 外设/寄存器速查表：I2S 与 I2S 接口差异（ESP32-WROOM-32E · R08-010） |
| [r08-esp32-classic-periph-011.md](./r08-esp32-classic-periph-011.md) | 外设/寄存器 | esp32-classic | 摄像头采集与接口：JPEG 帧获取与解码 | ESP32 classic 外设/寄存器速查表：JPEG 帧获取与解码（ESP32-WROVER-E · R08-011） |
| [r08-esp32-classic-periph-012.md](./r08-esp32-classic-periph-012.md) | 外设/寄存器 | esp32-classic | 显示接口与图形：DMA 图形填充 图形加速 | ESP32 classic 外设/寄存器速查表：DMA 图形填充 图形加速（ESP32-DevKitC V4 · R08-012） |
| [r08-esp32-classic-wiring-001.md](./r08-esp32-classic-wiring-001.md) | 模块接线 | esp32-classic | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32 classic 模块接线速查表：CPU/TinyML 推理（ESP32-DevKitC V4 · R08-001） |
| [r08-esp32-classic-wiring-002.md](./r08-esp32-classic-wiring-002.md) | 模块接线 | esp32-classic | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ESP32 classic 模块接线速查表：背光 PWM 调光频率（ESP32-PICO-D4 · R08-002） |
| [r08-esp32-classic-wiring-003.md](./r08-esp32-classic-wiring-003.md) | 模块接线 | esp32-classic | 音频接口与采集：ADC 麦克风采样与偏置 | ESP32 classic 模块接线速查表：ADC 麦克风采样与偏置（ESP32-WROOM-32UE · R08-003） |
| [r08-esp32-classic-wiring-004.md](./r08-esp32-classic-wiring-004.md) | 模块接线 | esp32-classic | 摄像头采集与接口：自动曝光与白平衡 | ESP32 classic 模块接线速查表：自动曝光与白平衡（ESP32-WROOM-32E · R08-004） |
| [r08-esp32-classic-wiring-005.md](./r08-esp32-classic-wiring-005.md) | 模块接线 | esp32-classic | 显示接口与图形：帧缓冲双缓冲与撕裂 | ESP32 classic 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32-WROVER-E · R08-005） |
| [r08-esp32-classic-wiring-006.md](./r08-esp32-classic-wiring-006.md) | 模块接线 | esp32-classic | 边缘 AI 推理与加速：模型转换与校准集 | ESP32 classic 模块接线速查表：模型转换与校准集（ESP32-DevKitC V4 · R08-006） |
| [r08-esp32-classic-wiring-007.md](./r08-esp32-classic-wiring-007.md) | 模块接线 | esp32-classic | SPI/I2C 屏与触摸：SPI 屏初始化序列 | ESP32 classic 模块接线速查表：SPI 屏初始化序列（ESP32-PICO-D4 · R08-007） |
| [r08-esp32-classic-toolchain-001.md](./r08-esp32-classic-toolchain-001.md) | 工具链命令 | esp32-classic | 音频接口与采集：音频采样率换算 | ESP32 classic 工具链命令速查表：音频采样率换算（ESP32-PICO-D4 · R08-001） |
| [r08-esp32-classic-toolchain-002.md](./r08-esp32-classic-toolchain-002.md) | 工具链命令 | esp32-classic | 摄像头采集与接口：摄像头供电与去耦 | ESP32 classic 工具链命令速查表：摄像头供电与去耦（ESP32-WROOM-32UE · R08-002） |
| [r08-esp32-classic-toolchain-003.md](./r08-esp32-classic-toolchain-003.md) | 工具链命令 | esp32-classic | 显示接口与图形：显示电源上电时序 | ESP32 classic 工具链命令速查表：显示电源上电时序（ESP32-WROOM-32E · R08-003） |
| [r08-esp32-classic-toolchain-004.md](./r08-esp32-classic-toolchain-004.md) | 工具链命令 | esp32-classic | 边缘 AI 推理与加速：关键词唤醒 KWS | ESP32 classic 工具链命令速查表：关键词唤醒 KWS（ESP32-WROVER-E · R08-004） |
| [r08-esp32-classic-toolchain-005.md](./r08-esp32-classic-toolchain-005.md) | 工具链命令 | esp32-classic | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | ESP32 classic 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-DevKitC V4 · R08-005） |
| [r08-esp32-classic-toolchain-006.md](./r08-esp32-classic-toolchain-006.md) | 工具链命令 | esp32-classic | 音频接口与采集：音频缓冲欠载处理 | ESP32 classic 工具链命令速查表：音频缓冲欠载处理（ESP32-PICO-D4 · R08-006） |
| [r08-esp32-classic-toolchain-007.md](./r08-esp32-classic-toolchain-007.md) | 工具链命令 | esp32-classic | 摄像头采集与接口：排线长度与信号完整性 | ESP32 classic 工具链命令速查表：排线长度与信号完整性（ESP32-WROOM-32UE · R08-007） |
| [r08-esp32-classic-toolchain-008.md](./r08-esp32-classic-toolchain-008.md) | 工具链命令 | esp32-classic | 显示接口与图形：显示 命令与 DCS | ESP32 classic 工具链命令速查表：显示 命令与 DCS（ESP32-WROOM-32E · R08-008） |
| [r08-esp32-classic-toolchain-009.md](./r08-esp32-classic-toolchain-009.md) | 工具链命令 | esp32-classic | 边缘 AI 推理与加速：视觉唤醒词 | ESP32 classic 工具链命令速查表：视觉唤醒词（ESP32-WROVER-E · R08-009） |
| [r08-esp32-classic-error-001.md](./r08-esp32-classic-error-001.md) | 错误码 | esp32-classic | 显示接口与图形：多图层透明度混合 | ESP32 classic 错误码速查表：多图层透明度混合（ESP32-WROOM-32UE · R08-001） |
| [r08-esp32-classic-error-002.md](./r08-esp32-classic-error-002.md) | 错误码 | esp32-classic | 边缘 AI 推理与加速：内存带宽与推理 | ESP32 classic 错误码速查表：内存带宽与推理（ESP32-WROOM-32E · R08-002） |
| [r08-esp32-classic-error-003.md](./r08-esp32-classic-error-003.md) | 错误码 | esp32-classic | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ESP32 classic 错误码速查表：RGB565 颜色格式转换（ESP32-WROVER-E · R08-003） |
| [r08-esp32-classic-error-004.md](./r08-esp32-classic-error-004.md) | 错误码 | esp32-classic | 音频接口与采集：音频回环测试方法 | ESP32 classic 错误码速查表：音频回环测试方法（ESP32-DevKitC V4 · R08-004） |
| [r08-esp32-classic-error-005.md](./r08-esp32-classic-error-005.md) | 错误码 | esp32-classic | 摄像头采集与接口：摄像头帧丢弃排查 | ESP32 classic 错误码速查表：摄像头帧丢弃排查（ESP32-PICO-D4 · R08-005） |
| [r08-esp32-classic-error-006.md](./r08-esp32-classic-error-006.md) | 错误码 | esp32-classic | 显示接口与图形：显示色彩格式与色深 | ESP32 classic 错误码速查表：显示色彩格式与色深（ESP32-WROOM-32UE · R08-006） |
| [r08-esp32-classic-error-007.md](./r08-esp32-classic-error-007.md) | 错误码 | esp32-classic | 边缘 AI 推理与加速：双缓冲采集推理 | ESP32 classic 错误码速查表：双缓冲采集推理（ESP32-WROOM-32E · R08-007） |
| [r08-esp32-classic-api-001.md](./r08-esp32-classic-api-001.md) | API 对照 | esp32-classic | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ESP32 classic API 对照速查表：OLED 对比度与偏压设置（ESP32-WROOM-32E · R08-001） |
| [r08-esp32-classic-api-002.md](./r08-esp32-classic-api-002.md) | API 对照 | esp32-classic | 音频接口与采集：麦克风增益与高通滤波 | ESP32 classic API 对照速查表：麦克风增益与高通滤波（ESP32-WROVER-E · R08-002） |
| [r08-esp32-classic-api-003.md](./r08-esp32-classic-api-003.md) | API 对照 | esp32-classic | 摄像头采集与接口：摄像头时钟干扰 | ESP32 classic API 对照速查表：摄像头时钟干扰（ESP32-DevKitC V4 · R08-003） |
| [r08-esp32-classic-api-004.md](./r08-esp32-classic-api-004.md) | API 对照 | esp32-classic | 显示接口与图形：DRM/KMS 显示管线 | ESP32 classic API 对照速查表：DRM/KMS 显示管线（ESP32-PICO-D4 · R08-004） |
| [r08-esp32-classic-api-005.md](./r08-esp32-classic-api-005.md) | API 对照 | esp32-classic | 边缘 AI 推理与加速：推理功耗与散热 | ESP32 classic API 对照速查表：推理功耗与散热（ESP32-WROOM-32UE · R08-005） |
| [r08-esp32-classic-api-006.md](./r08-esp32-classic-api-006.md) | API 对照 | esp32-classic | SPI/I2C 屏与触摸：TFT 复位与上电时序 | ESP32 classic API 对照速查表：TFT 复位与上电时序（ESP32-WROOM-32E · R08-006） |
| [r08-esp32-classic-api-007.md](./r08-esp32-classic-api-007.md) | API 对照 | esp32-classic | 音频接口与采集：麦克风偏置与隔直电容 | ESP32 classic API 对照速查表：麦克风偏置与隔直电容（ESP32-WROVER-E · R08-007） |
| [r08-esp32-classic-porting-001.md](./r08-esp32-classic-porting-001.md) | 移植/验证 | esp32-classic | 摄像头采集与接口：摄像头待机功耗 | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——摄像头待机功耗（ESP32-S3 → ESP32 classic · R08-001） |
| [r08-esp32-classic-porting-002.md](./r08-esp32-classic-porting-002.md) | 移植/验证 | esp32-classic | 显示接口与图形：显示撕裂与 VSYNC | ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——显示撕裂与 VSYNC（ESP32-S3 → ESP32 classic · R08-002） |
| [r08-esp32-classic-porting-003.md](./r08-esp32-classic-porting-003.md) | 移植/验证 | esp32-classic | 边缘 AI 推理与加速：边缘模型存储与加载 | ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——边缘模型存储与加载（ESP32-C3 → ESP32 classic · R08-003） |
| [r08-esp32-classic-porting-004.md](./r08-esp32-classic-porting-004.md) | 移植/验证 | esp32-classic | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——低功耗显示刷新策略（STM32F4 → ESP32 classic · R08-004） |
| [r08-esp32-classic-porting-005.md](./r08-esp32-classic-porting-005.md) | 移植/验证 | esp32-classic | 音频接口与采集：音频 THD 测量 | ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——音频 THD 测量（RP2040 → ESP32 classic · R08-005） |
| [r08-esp32-classic-porting-006.md](./r08-esp32-classic-porting-006.md) | 移植/验证 | esp32-classic | 摄像头采集与接口：图像校验与坏帧 | ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——图像校验与坏帧（ESP32-S2 → ESP32 classic · R08-006） |
| [r08-esp32-cross-pinout-001.md](./r08-esp32-cross-pinout-001.md) | 引脚映射 | esp32-cross | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32 classic ↔ ESP32-S2 · R08-001） |
| [r08-esp32-cross-pinout-002.md](./r08-esp32-cross-pinout-002.md) | 引脚映射 | esp32-cross | 音频接口与采集：I2S 主从时钟与采样率 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：I2S 主从时钟与采样率（ESP32 classic ↔ ESP32-S3 · R08-002） |
| [r08-esp32-cross-pinout-003.md](./r08-esp32-cross-pinout-003.md) | 引脚映射 | esp32-cross | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32 classic ↔ ESP32-C3 · R08-003） |
| [r08-esp32-cross-pinout-004.md](./r08-esp32-cross-pinout-004.md) | 引脚映射 | esp32-cross | 显示接口与图形：并口 RGB 屏行场同步 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：并口 RGB 屏行场同步（ESP32 classic ↔ ESP32-C6 · R08-004） |
| [r08-esp32-cross-pinout-005.md](./r08-esp32-cross-pinout-005.md) | 引脚映射 | esp32-cross | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：TinyML 模型量化 int8（ESP32-S2 ↔ ESP32-S3 · R08-005） |
| [r08-esp32-cross-pinout-006.md](./r08-esp32-cross-pinout-006.md) | 引脚映射 | esp32-cross | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S2 ↔ ESP32-C3 · R08-006） |
| [r08-esp32-cross-periph-001.md](./r08-esp32-cross-periph-001.md) | 外设/寄存器 | esp32-cross | 摄像头采集与接口：摄像头模块时钟与帧同步 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32 classic ↔ ESP32-C3 · R08-001） |
| [r08-esp32-cross-periph-002.md](./r08-esp32-cross-periph-002.md) | 外设/寄存器 | esp32-cross | 显示接口与图形：显示/显示 输出配置 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：显示/显示 输出配置（ESP32 classic ↔ ESP32-C6 · R08-002） |
| [r08-esp32-cross-periph-003.md](./r08-esp32-cross-periph-003.md) | 外设/寄存器 | esp32-cross | 边缘 AI 推理与加速：推理时延测量 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：推理时延测量（ESP32-S2 ↔ ESP32-S3 · R08-003） |
| [r08-esp32-cross-periph-004.md](./r08-esp32-cross-periph-004.md) | 外设/寄存器 | esp32-cross | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：字库与位图存储布局（ESP32-S2 ↔ ESP32-C3 · R08-004） |
| [r08-esp32-cross-periph-005.md](./r08-esp32-cross-periph-005.md) | 外设/寄存器 | esp32-cross | 音频接口与采集：数字麦克风 I2S 采集 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32-S2 ↔ ESP32-C6 · R08-005） |
| [r08-esp32-cross-periph-006.md](./r08-esp32-cross-periph-006.md) | 外设/寄存器 | esp32-cross | 摄像头采集与接口：帧缓冲与 DMA 采集 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-S3 ↔ ESP32-C3 · R08-006） |
| [r08-esp32-cross-wiring-001.md](./r08-esp32-cross-wiring-001.md) | 模块接线 | esp32-cross | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：CPU/TinyML 推理（ESP32-S2 ↔ ESP32-S3 · R08-001） |
| [r08-esp32-cross-wiring-002.md](./r08-esp32-cross-wiring-002.md) | 模块接线 | esp32-cross | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：背光 PWM 调光频率（ESP32-S2 ↔ ESP32-C3 · R08-002） |
| [r08-esp32-cross-wiring-003.md](./r08-esp32-cross-wiring-003.md) | 模块接线 | esp32-cross | 音频接口与采集：ADC 麦克风采样与偏置 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：ADC 麦克风采样与偏置（ESP32-S2 ↔ ESP32-C6 · R08-003） |
| [r08-esp32-cross-toolchain-001.md](./r08-esp32-cross-toolchain-001.md) | 工具链命令 | esp32-cross | 音频接口与采集：音频采样率换算 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 工具链命令速查表：音频采样率换算（ESP32-S2 ↔ ESP32-C6 · R08-001） |
| [r08-esp32-cross-toolchain-002.md](./r08-esp32-cross-toolchain-002.md) | 工具链命令 | esp32-cross | 摄像头采集与接口：摄像头供电与去耦 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：摄像头供电与去耦（ESP32-S3 ↔ ESP32-C3 · R08-002） |
| [r08-esp32-cross-toolchain-003.md](./r08-esp32-cross-toolchain-003.md) | 工具链命令 | esp32-cross | 显示接口与图形：显示电源上电时序 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 工具链命令速查表：显示电源上电时序（ESP32-S3 ↔ ESP32-C6 · R08-003） |
| [r08-esp32-cross-toolchain-004.md](./r08-esp32-cross-toolchain-004.md) | 工具链命令 | esp32-cross | 边缘 AI 推理与加速：关键词唤醒 KWS | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ ESP32-C6 · R08-004） |
| [r08-esp32-cross-error-001.md](./r08-esp32-cross-error-001.md) | 错误码 | esp32-cross | 显示接口与图形：多图层透明度混合 | ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：多图层透明度混合（ESP32-S3 ↔ ESP32-C6 · R08-001） |
| [r08-esp32-cross-error-002.md](./r08-esp32-cross-error-002.md) | 错误码 | esp32-cross | 边缘 AI 推理与加速：内存带宽与推理 | ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 错误码速查表：内存带宽与推理（ESP32-C3 ↔ ESP32-C6 · R08-002） |
| [r08-esp32-cross-error-003.md](./r08-esp32-cross-error-003.md) | 错误码 | esp32-cross | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 错误码速查表：RGB565 颜色格式转换（ESP32 classic ↔ ESP32-S2 · R08-003） |
| [r08-esp32-cross-error-004.md](./r08-esp32-cross-error-004.md) | 错误码 | esp32-cross | 音频接口与采集：音频回环测试方法 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 错误码速查表：音频回环测试方法（ESP32 classic ↔ ESP32-S3 · R08-004） |
| [r08-esp32-cross-api-001.md](./r08-esp32-cross-api-001.md) | API 对照 | esp32-cross | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 API 对照速查表：OLED 对比度与偏压设置（ESP32 classic ↔ ESP32-S2 · R08-001） |
| [r08-esp32-cross-api-002.md](./r08-esp32-cross-api-002.md) | API 对照 | esp32-cross | 音频接口与采集：PDM 增益与高通滤波 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 API 对照速查表：PDM 增益与高通滤波（ESP32 classic ↔ ESP32-S3 · R08-002） |
| [r08-esp32-cross-api-003.md](./r08-esp32-cross-api-003.md) | API 对照 | esp32-cross | 摄像头采集与接口：摄像头时钟干扰 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 API 对照速查表：摄像头时钟干扰（ESP32 classic ↔ ESP32-C3 · R08-003） |
| [r08-esp32-cross-api-004.md](./r08-esp32-cross-api-004.md) | API 对照 | esp32-cross | 显示接口与图形：DRM/KMS 显示管线 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 API 对照速查表：DRM/KMS 显示管线（ESP32 classic ↔ ESP32-C6 · R08-004） |
| [r08-esp32-cross-porting-001.md](./r08-esp32-cross-porting-001.md) | 移植/验证 | esp32-cross | 摄像头采集与接口：摄像头待机功耗 | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——摄像头待机功耗（R08-001） |
| [r08-esp32-cross-porting-002.md](./r08-esp32-cross-porting-002.md) | 移植/验证 | esp32-cross | 显示接口与图形：显示撕裂与 VSYNC | ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——显示撕裂与 VSYNC（R08-002） |
| [r08-esp32-cross-porting-003.md](./r08-esp32-cross-porting-003.md) | 移植/验证 | esp32-cross | 边缘 AI 推理与加速：边缘模型存储与加载 | ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——边缘模型存储与加载（R08-003） |
| [r08-esp32-others-pinout-001.md](./r08-esp32-others-pinout-001.md) | 引脚映射 | esp32-others | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ESP32-C2 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-C2-DevKitM-1 · R08-001） |
| [r08-esp32-others-pinout-002.md](./r08-esp32-others-pinout-002.md) | 引脚映射 | esp32-others | 音频接口与采集：I2S 主从时钟与采样率 | ESP32-C5 引脚映射速查表：I2S 主从时钟与采样率（ESP32-C5-DevKitC-1 · R08-002） |
| [r08-esp32-others-pinout-003.md](./r08-esp32-others-pinout-003.md) | 引脚映射 | esp32-others | 摄像头采集与接口：SPI/UART 摄像头模块时序 | ESP32-C61 引脚映射速查表：SPI/UART 摄像头模块时序（ESP32-C61-DevKitC-1 · R08-003） |
| [r08-esp32-others-pinout-004.md](./r08-esp32-others-pinout-004.md) | 引脚映射 | esp32-others | 显示接口与图形：小尺寸 SPI 屏行场同步 | ESP32-H2 引脚映射速查表：小尺寸 SPI 屏行场同步（ESP32-H2-DevKitM-1 · R08-004） |
| [r08-esp32-others-pinout-005.md](./r08-esp32-others-pinout-005.md) | 引脚映射 | esp32-others | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ESP32-P4 引脚映射速查表：TinyML 模型量化 int8（ESP32-P4-Function-EV-Board · R08-005） |
| [r08-esp32-others-pinout-006.md](./r08-esp32-others-pinout-006.md) | 引脚映射 | esp32-others | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ESP32-C2 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-C2-DevKitM-1 · R08-006） |
| [r08-esp32-others-pinout-007.md](./r08-esp32-others-pinout-007.md) | 引脚映射 | esp32-others | 音频接口与采集：I2S 位深与帧格式 | ESP32-C5 引脚映射速查表：I2S 位深与帧格式（ESP32-C5-DevKitC-1 · R08-007） |
| [r08-esp32-others-pinout-008.md](./r08-esp32-others-pinout-008.md) | 引脚映射 | esp32-others | 摄像头采集与接口：摄像头串口链路 通道与速率 | ESP32-C61 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-C61-DevKitC-1 · R08-008） |
| [r08-esp32-others-pinout-009.md](./r08-esp32-others-pinout-009.md) | 引脚映射 | esp32-others | 显示接口与图形：SPI 屏初始化与通道核对 | ESP32-H2 引脚映射速查表：SPI 屏初始化与通道核对（ESP32-H2-DevKitM-1 · R08-009） |
| [r08-esp32-others-pinout-010.md](./r08-esp32-others-pinout-010.md) | 引脚映射 | esp32-others | 边缘 AI 推理与加速：模型算子与内存规划 | ESP32-P4 引脚映射速查表：模型算子与内存规划（ESP32-P4-Function-EV-Board · R08-010） |
| [r08-esp32-others-pinout-011.md](./r08-esp32-others-pinout-011.md) | 引脚映射 | esp32-others | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | ESP32-C2 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-C2-DevKitM-1 · R08-011） |
| [r08-esp32-others-pinout-012.md](./r08-esp32-others-pinout-012.md) | 引脚映射 | esp32-others | 音频接口与采集：I2S DMA 循环缓冲 | ESP32-C5 引脚映射速查表：I2S DMA 循环缓冲（ESP32-C5-DevKitC-1 · R08-012） |
| [r08-esp32-others-pinout-013.md](./r08-esp32-others-pinout-013.md) | 引脚映射 | esp32-others | 摄像头采集与接口：摄像头 I2C 配置寄存器 | ESP32-C61 引脚映射速查表：摄像头 I2C 配置寄存器（ESP32-C61-DevKitC-1 · R08-013） |
| [r08-esp32-others-pinout-014.md](./r08-esp32-others-pinout-014.md) | 引脚映射 | esp32-others | 显示接口与图形：SPI 屏与排线 | ESP32-H2 引脚映射速查表：SPI 屏与排线（ESP32-H2-DevKitM-1 · R08-014） |
| [r08-esp32-others-pinout-015.md](./r08-esp32-others-pinout-015.md) | 引脚映射 | esp32-others | 边缘 AI 推理与加速：Tensor Arena 大小估算 | ESP32-P4 引脚映射速查表：Tensor Arena 大小估算（ESP32-P4-Function-EV-Board · R08-015） |
| [r08-esp32-others-pinout-016.md](./r08-esp32-others-pinout-016.md) | 引脚映射 | esp32-others | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32-C2 引脚映射速查表：字库与位图存储布局（ESP32-C2-DevKitM-1 · R08-016） |
| [r08-esp32-others-pinout-017.md](./r08-esp32-others-pinout-017.md) | 引脚映射 | esp32-others | 音频接口与采集：数字麦克风 I2S 采集 | ESP32-C5 引脚映射速查表：数字麦克风 I2S 采集（ESP32-C5-DevKitC-1 · R08-017） |
| [r08-esp32-others-pinout-018.md](./r08-esp32-others-pinout-018.md) | 引脚映射 | esp32-others | 摄像头采集与接口：摄像头模块时钟与帧同步 | ESP32-C61 引脚映射速查表：摄像头模块时钟与帧同步（ESP32-C61-DevKitC-1 · R08-018） |
| [r08-esp32-others-periph-001.md](./r08-esp32-others-periph-001.md) | 外设/寄存器 | esp32-others | 摄像头采集与接口：摄像头模块时钟与帧同步 | ESP32-C5 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32-C5-DevKitC-1 · R08-001） |
| [r08-esp32-others-periph-002.md](./r08-esp32-others-periph-002.md) | 外设/寄存器 | esp32-others | 显示接口与图形：小屏显示输出配置 | ESP32-C61 外设/寄存器速查表：小屏显示输出配置（ESP32-C61-DevKitC-1 · R08-002） |
| [r08-esp32-others-periph-003.md](./r08-esp32-others-periph-003.md) | 外设/寄存器 | esp32-others | 边缘 AI 推理与加速：推理时延测量 | ESP32-H2 外设/寄存器速查表：推理时延测量（ESP32-H2-DevKitM-1 · R08-003） |
| [r08-esp32-others-periph-004.md](./r08-esp32-others-periph-004.md) | 外设/寄存器 | esp32-others | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32-P4 外设/寄存器速查表：字库与位图存储布局（ESP32-P4-Function-EV-Board · R08-004） |
| [r08-esp32-others-periph-005.md](./r08-esp32-others-periph-005.md) | 外设/寄存器 | esp32-others | 音频接口与采集：数字麦克风 I2S 采集 | ESP32-C2 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32-C2-DevKitM-1 · R08-005） |
| [r08-esp32-others-periph-006.md](./r08-esp32-others-periph-006.md) | 外设/寄存器 | esp32-others | 摄像头采集与接口：帧缓冲与 DMA 采集 | ESP32-C5 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-C5-DevKitC-1 · R08-006） |
| [r08-esp32-others-periph-007.md](./r08-esp32-others-periph-007.md) | 外设/寄存器 | esp32-others | 显示接口与图形：显示图层与窗口裁剪 | ESP32-C61 外设/寄存器速查表：显示图层与窗口裁剪（ESP32-C61-DevKitC-1 · R08-007） |
| [r08-esp32-others-periph-008.md](./r08-esp32-others-periph-008.md) | 外设/寄存器 | esp32-others | 边缘 AI 推理与加速：摄像头推理流水线 | ESP32-H2 外设/寄存器速查表：摄像头推理流水线（ESP32-H2-DevKitM-1 · R08-008） |
| [r08-esp32-others-periph-009.md](./r08-esp32-others-periph-009.md) | 外设/寄存器 | esp32-others | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ESP32-P4 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32-P4-Function-EV-Board · R08-009） |
| [r08-esp32-others-periph-010.md](./r08-esp32-others-periph-010.md) | 外设/寄存器 | esp32-others | 音频接口与采集：I2S 与 I2S 接口差异 | ESP32-C2 外设/寄存器速查表：I2S 与 I2S 接口差异（ESP32-C2-DevKitM-1 · R08-010） |
| [r08-esp32-others-periph-011.md](./r08-esp32-others-periph-011.md) | 外设/寄存器 | esp32-others | 摄像头采集与接口：JPEG 帧获取与解码 | ESP32-C5 外设/寄存器速查表：JPEG 帧获取与解码（ESP32-C5-DevKitC-1 · R08-011） |
| [r08-esp32-others-periph-012.md](./r08-esp32-others-periph-012.md) | 外设/寄存器 | esp32-others | 显示接口与图形：DMA/CPU 图形填充 | ESP32-C61 外设/寄存器速查表：DMA/CPU 图形填充（ESP32-C61-DevKitC-1 · R08-012） |
| [r08-esp32-others-periph-013.md](./r08-esp32-others-periph-013.md) | 外设/寄存器 | esp32-others | 边缘 AI 推理与加速：TinyML 算子适配 | ESP32-H2 外设/寄存器速查表：TinyML 算子适配（ESP32-H2-DevKitM-1 · R08-013） |
| [r08-esp32-others-periph-014.md](./r08-esp32-others-periph-014.md) | 外设/寄存器 | esp32-others | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | ESP32-P4 外设/寄存器速查表：触摸 I2C 读取与坐标校准（ESP32-P4-Function-EV-Board · R08-014） |
| [r08-esp32-others-periph-015.md](./r08-esp32-others-periph-015.md) | 外设/寄存器 | esp32-others | 音频接口与采集：PWM 音频与低通滤波 | ESP32-C2 外设/寄存器速查表：PWM 音频与低通滤波（ESP32-C2-DevKitM-1 · R08-015） |
| [r08-esp32-others-periph-016.md](./r08-esp32-others-periph-016.md) | 外设/寄存器 | esp32-others | 摄像头采集与接口：自动曝光与白平衡 | ESP32-C5 外设/寄存器速查表：自动曝光与白平衡（ESP32-C5-DevKitC-1 · R08-016） |
| [r08-esp32-others-periph-017.md](./r08-esp32-others-periph-017.md) | 外设/寄存器 | esp32-others | 显示接口与图形：帧缓冲双缓冲与撕裂 | ESP32-C61 外设/寄存器速查表：帧缓冲双缓冲与撕裂（ESP32-C61-DevKitC-1 · R08-017） |
| [r08-esp32-others-periph-018.md](./r08-esp32-others-periph-018.md) | 外设/寄存器 | esp32-others | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32-H2 外设/寄存器速查表：CPU/TinyML 推理（ESP32-H2-DevKitM-1 · R08-018） |
| [r08-esp32-others-wiring-001.md](./r08-esp32-others-wiring-001.md) | 模块接线 | esp32-others | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32-C61 模块接线速查表：CPU/TinyML 推理（ESP32-C61-DevKitC-1 · R08-001） |
| [r08-esp32-others-wiring-002.md](./r08-esp32-others-wiring-002.md) | 模块接线 | esp32-others | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ESP32-H2 模块接线速查表：背光 PWM 调光频率（ESP32-H2-DevKitM-1 · R08-002） |
| [r08-esp32-others-wiring-003.md](./r08-esp32-others-wiring-003.md) | 模块接线 | esp32-others | 音频接口与采集：ADC 麦克风采样与偏置 | ESP32-P4 模块接线速查表：ADC 麦克风采样与偏置（ESP32-P4-Function-EV-Board · R08-003） |
| [r08-esp32-others-wiring-004.md](./r08-esp32-others-wiring-004.md) | 模块接线 | esp32-others | 摄像头采集与接口：自动曝光与白平衡 | ESP32-C2 模块接线速查表：自动曝光与白平衡（ESP32-C2-DevKitM-1 · R08-004） |
| [r08-esp32-others-wiring-005.md](./r08-esp32-others-wiring-005.md) | 模块接线 | esp32-others | 显示接口与图形：帧缓冲双缓冲与撕裂 | ESP32-C5 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32-C5-DevKitC-1 · R08-005） |
| [r08-esp32-others-wiring-006.md](./r08-esp32-others-wiring-006.md) | 模块接线 | esp32-others | 边缘 AI 推理与加速：模型转换与校准集 | ESP32-C61 模块接线速查表：模型转换与校准集（ESP32-C61-DevKitC-1 · R08-006） |
| [r08-esp32-others-wiring-007.md](./r08-esp32-others-wiring-007.md) | 模块接线 | esp32-others | SPI/I2C 屏与触摸：SPI 屏初始化序列 | ESP32-H2 模块接线速查表：SPI 屏初始化序列（ESP32-H2-DevKitM-1 · R08-007） |
| [r08-esp32-others-wiring-008.md](./r08-esp32-others-wiring-008.md) | 模块接线 | esp32-others | 音频接口与采集：DAC 与功放使能时序 | ESP32-P4 模块接线速查表：DAC 与功放使能时序（ESP32-P4-Function-EV-Board · R08-008） |
| [r08-esp32-others-wiring-009.md](./r08-esp32-others-wiring-009.md) | 模块接线 | esp32-others | 摄像头采集与接口：摄像头分辨率与帧率 | ESP32-C2 模块接线速查表：摄像头分辨率与帧率（ESP32-C2-DevKitM-1 · R08-009） |
| [r08-esp32-others-wiring-010.md](./r08-esp32-others-wiring-010.md) | 模块接线 | esp32-others | 显示接口与图形：SPI 时钟与刷新率 | ESP32-C5 模块接线速查表：SPI 时钟与刷新率（ESP32-C5-DevKitC-1 · R08-010） |
| [r08-esp32-others-wiring-011.md](./r08-esp32-others-wiring-011.md) | 模块接线 | esp32-others | 边缘 AI 推理与加速：NMS 后处理 | ESP32-C61 模块接线速查表：NMS 后处理（ESP32-C61-DevKitC-1 · R08-011） |
| [r08-esp32-others-toolchain-001.md](./r08-esp32-others-toolchain-001.md) | 工具链命令 | esp32-others | 音频接口与采集：音频采样率换算 | ESP32-H2 工具链命令速查表：音频采样率换算（ESP32-H2-DevKitM-1 · R08-001） |
| [r08-esp32-others-toolchain-002.md](./r08-esp32-others-toolchain-002.md) | 工具链命令 | esp32-others | 摄像头采集与接口：摄像头供电与去耦 | ESP32-P4 工具链命令速查表：摄像头供电与去耦（ESP32-P4-Function-EV-Board · R08-002） |
| [r08-esp32-others-toolchain-003.md](./r08-esp32-others-toolchain-003.md) | 工具链命令 | esp32-others | 显示接口与图形：显示电源上电时序 | ESP32-C2 工具链命令速查表：显示电源上电时序（ESP32-C2-DevKitM-1 · R08-003） |
| [r08-esp32-others-toolchain-004.md](./r08-esp32-others-toolchain-004.md) | 工具链命令 | esp32-others | 边缘 AI 推理与加速：关键词唤醒 KWS | ESP32-C5 工具链命令速查表：关键词唤醒 KWS（ESP32-C5-DevKitC-1 · R08-004） |
| [r08-esp32-others-toolchain-005.md](./r08-esp32-others-toolchain-005.md) | 工具链命令 | esp32-others | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | ESP32-C61 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C61-DevKitC-1 · R08-005） |
| [r08-esp32-others-toolchain-006.md](./r08-esp32-others-toolchain-006.md) | 工具链命令 | esp32-others | 音频接口与采集：音频缓冲欠载处理 | ESP32-H2 工具链命令速查表：音频缓冲欠载处理（ESP32-H2-DevKitM-1 · R08-006） |
| [r08-esp32-others-toolchain-007.md](./r08-esp32-others-toolchain-007.md) | 工具链命令 | esp32-others | 摄像头采集与接口：排线长度与信号完整性 | ESP32-P4 工具链命令速查表：排线长度与信号完整性（ESP32-P4-Function-EV-Board · R08-007） |
| [r08-esp32-others-toolchain-008.md](./r08-esp32-others-toolchain-008.md) | 工具链命令 | esp32-others | 显示接口与图形：屏初始化命令序列 | ESP32-C2 工具链命令速查表：屏初始化命令序列（ESP32-C2-DevKitM-1 · R08-008） |
| [r08-esp32-others-toolchain-009.md](./r08-esp32-others-toolchain-009.md) | 工具链命令 | esp32-others | 边缘 AI 推理与加速：视觉唤醒词 | ESP32-C5 工具链命令速查表：视觉唤醒词（ESP32-C5-DevKitC-1 · R08-009） |
| [r08-esp32-others-toolchain-010.md](./r08-esp32-others-toolchain-010.md) | 工具链命令 | esp32-others | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | ESP32-C61 工具链命令速查表：显示屏排线与电平匹配（ESP32-C61-DevKitC-1 · R08-010） |
| [r08-esp32-others-toolchain-011.md](./r08-esp32-others-toolchain-011.md) | 工具链命令 | esp32-others | 音频接口与采集：音量调节与限幅 | ESP32-H2 工具链命令速查表：音量调节与限幅（ESP32-H2-DevKitM-1 · R08-011） |
| [r08-esp32-others-toolchain-012.md](./r08-esp32-others-toolchain-012.md) | 工具链命令 | esp32-others | 摄像头采集与接口：串口/SPI 帧协议解析 | ESP32-P4 工具链命令速查表：串口/SPI 帧协议解析（ESP32-P4-Function-EV-Board · R08-012） |
| [r08-esp32-others-toolchain-013.md](./r08-esp32-others-toolchain-013.md) | 工具链命令 | esp32-others | 显示接口与图形：显示旋转与镜像 | ESP32-C2 工具链命令速查表：显示旋转与镜像（ESP32-C2-DevKitM-1 · R08-013） |
| [r08-esp32-others-toolchain-014.md](./r08-esp32-others-toolchain-014.md) | 工具链命令 | esp32-others | 边缘 AI 推理与加速：模型剪枝与蒸馏 | ESP32-C5 工具链命令速查表：模型剪枝与蒸馏（ESP32-C5-DevKitC-1 · R08-014） |
| [r08-esp32-others-error-001.md](./r08-esp32-others-error-001.md) | 错误码 | esp32-others | 显示接口与图形：多图层透明度混合 | ESP32-P4 错误码速查表：多图层透明度混合（ESP32-P4-Function-EV-Board · R08-001） |
| [r08-esp32-others-error-002.md](./r08-esp32-others-error-002.md) | 错误码 | esp32-others | 边缘 AI 推理与加速：内存带宽与推理 | ESP32-C2 错误码速查表：内存带宽与推理（ESP32-C2-DevKitM-1 · R08-002） |
| [r08-esp32-others-error-003.md](./r08-esp32-others-error-003.md) | 错误码 | esp32-others | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ESP32-C5 错误码速查表：RGB565 颜色格式转换（ESP32-C5-DevKitC-1 · R08-003） |
| [r08-esp32-others-error-004.md](./r08-esp32-others-error-004.md) | 错误码 | esp32-others | 音频接口与采集：音频回环测试方法 | ESP32-C61 错误码速查表：音频回环测试方法（ESP32-C61-DevKitC-1 · R08-004） |
| [r08-esp32-others-error-005.md](./r08-esp32-others-error-005.md) | 错误码 | esp32-others | 摄像头采集与接口：摄像头帧丢弃排查 | ESP32-H2 错误码速查表：摄像头帧丢弃排查（ESP32-H2-DevKitM-1 · R08-005） |
| [r08-esp32-others-error-006.md](./r08-esp32-others-error-006.md) | 错误码 | esp32-others | 显示接口与图形：显示色彩格式与色深 | ESP32-P4 错误码速查表：显示色彩格式与色深（ESP32-P4-Function-EV-Board · R08-006） |
| [r08-esp32-others-error-007.md](./r08-esp32-others-error-007.md) | 错误码 | esp32-others | 边缘 AI 推理与加速：双缓冲采集推理 | ESP32-C2 错误码速查表：双缓冲采集推理（ESP32-C2-DevKitM-1 · R08-007） |
| [r08-esp32-others-error-008.md](./r08-esp32-others-error-008.md) | 错误码 | esp32-others | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | ESP32-C5 错误码速查表：SPI 屏双缓冲与撕裂（ESP32-C5-DevKitC-1 · R08-008） |
| [r08-esp32-others-error-009.md](./r08-esp32-others-error-009.md) | 错误码 | esp32-others | 音频接口与采集：I2S 引脚复用核对 | ESP32-C61 错误码速查表：I2S 引脚复用核对（ESP32-C61-DevKitC-1 · R08-009） |
| [r08-esp32-others-error-010.md](./r08-esp32-others-error-010.md) | 错误码 | esp32-others | 摄像头采集与接口：图像旋转与裁剪 | ESP32-H2 错误码速查表：图像旋转与裁剪（ESP32-H2-DevKitM-1 · R08-010） |
| [r08-esp32-others-error-011.md](./r08-esp32-others-error-011.md) | 错误码 | esp32-others | 显示接口与图形：大屏帧缓冲内存预算 | ESP32-P4 错误码速查表：大屏帧缓冲内存预算（ESP32-P4-Function-EV-Board · R08-011） |
| [r08-esp32-others-api-001.md](./r08-esp32-others-api-001.md) | API 对照 | esp32-others | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ESP32-C2 API 对照速查表：OLED 对比度与偏压设置（ESP32-C2-DevKitM-1 · R08-001） |
| [r08-esp32-others-api-002.md](./r08-esp32-others-api-002.md) | API 对照 | esp32-others | 音频接口与采集：麦克风增益与高通滤波 | ESP32-C5 API 对照速查表：麦克风增益与高通滤波（ESP32-C5-DevKitC-1 · R08-002） |
| [r08-esp32-others-api-003.md](./r08-esp32-others-api-003.md) | API 对照 | esp32-others | 摄像头采集与接口：摄像头时钟干扰 | ESP32-C61 API 对照速查表：摄像头时钟干扰（ESP32-C61-DevKitC-1 · R08-003） |
| [r08-esp32-others-api-004.md](./r08-esp32-others-api-004.md) | API 对照 | esp32-others | 显示接口与图形：图形显示管线 | ESP32-H2 API 对照速查表：图形显示管线（ESP32-H2-DevKitM-1 · R08-004） |
| [r08-esp32-others-api-005.md](./r08-esp32-others-api-005.md) | API 对照 | esp32-others | 边缘 AI 推理与加速：推理功耗与散热 | ESP32-P4 API 对照速查表：推理功耗与散热（ESP32-P4-Function-EV-Board · R08-005） |
| [r08-esp32-others-api-006.md](./r08-esp32-others-api-006.md) | API 对照 | esp32-others | SPI/I2C 屏与触摸：TFT 复位与上电时序 | ESP32-C2 API 对照速查表：TFT 复位与上电时序（ESP32-C2-DevKitM-1 · R08-006） |
| [r08-esp32-others-api-007.md](./r08-esp32-others-api-007.md) | API 对照 | esp32-others | 音频接口与采集：麦克风偏置与隔直电容 | ESP32-C5 API 对照速查表：麦克风偏置与隔直电容（ESP32-C5-DevKitC-1 · R08-007） |
| [r08-esp32-others-api-008.md](./r08-esp32-others-api-008.md) | API 对照 | esp32-others | 摄像头采集与接口：图像格式 RGB/YUV | ESP32-C61 API 对照速查表：图像格式 RGB/YUV（ESP32-C61-DevKitC-1 · R08-008） |
| [r08-esp32-others-api-009.md](./r08-esp32-others-api-009.md) | API 对照 | esp32-others | 显示接口与图形：显示图案与刷新调试 | ESP32-H2 API 对照速查表：显示图案与刷新调试（ESP32-H2-DevKitM-1 · R08-009） |
| [r08-esp32-others-api-010.md](./r08-esp32-others-api-010.md) | API 对照 | esp32-others | 边缘 AI 推理与加速：量化误差评估 | ESP32-P4 API 对照速查表：量化误差评估（ESP32-P4-Function-EV-Board · R08-010） |
| [r08-esp32-others-api-011.md](./r08-esp32-others-api-011.md) | API 对照 | esp32-others | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | ESP32-C2 API 对照速查表：SPI 屏窗口裁剪（ESP32-C2-DevKitM-1 · R08-011） |
| [r08-esp32-others-porting-001.md](./r08-esp32-others-porting-001.md) | 移植/验证 | esp32-others | 摄像头采集与接口：摄像头待机功耗 | ESP32-C5 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C5——摄像头待机功耗（ESP32-C6 → ESP32-C5 · R08-001） |
| [r08-esp32-others-porting-002.md](./r08-esp32-others-porting-002.md) | 移植/验证 | esp32-others | 显示接口与图形：显示撕裂与刷新同步 | ESP32-C61 移植/验证速查表：从 STM32F4 迁到 ESP32-C61——显示撕裂与刷新同步（STM32F4 → ESP32-C61 · R08-002） |
| [r08-esp32-others-porting-003.md](./r08-esp32-others-porting-003.md) | 移植/验证 | esp32-others | 边缘 AI 推理与加速：边缘模型存储与加载 | ESP32-H2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-H2——边缘模型存储与加载（ESP32-C3 → ESP32-H2 · R08-003） |
| [r08-esp32-others-porting-004.md](./r08-esp32-others-porting-004.md) | 移植/验证 | esp32-others | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ESP32-P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-P4——低功耗显示刷新策略（ESP32-C3 → ESP32-P4 · R08-004） |
| [r08-esp32-others-porting-005.md](./r08-esp32-others-porting-005.md) | 移植/验证 | esp32-others | 音频接口与采集：音频 THD 测量 | ESP32-C2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2——音频 THD 测量（ESP32-C3 → ESP32-C2 · R08-005） |
| [r08-esp32-others-porting-006.md](./r08-esp32-others-porting-006.md) | 移植/验证 | esp32-others | 摄像头采集与接口：图像校验与坏帧 | ESP32-C5 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C5——图像校验与坏帧（ESP32-S2 → ESP32-C5 · R08-006） |
| [r08-esp32-others-porting-007.md](./r08-esp32-others-porting-007.md) | 移植/验证 | esp32-others | 显示接口与图形：屏初始化参数读取 | ESP32-C61 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C61——屏初始化参数读取（ESP32-S3 → ESP32-C61 · R08-007） |
| [r08-esp32-s2-pinout-001.md](./r08-esp32-s2-pinout-001.md) | 引脚映射 | esp32-s2 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ESP32-S2 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S2-WROVER · R08-001） |
| [r08-esp32-s2-pinout-002.md](./r08-esp32-s2-pinout-002.md) | 引脚映射 | esp32-s2 | 音频接口与采集：I2S 主从时钟与采样率 | ESP32-S2 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S2-Saola-1 · R08-002） |
| [r08-esp32-s2-pinout-003.md](./r08-esp32-s2-pinout-003.md) | 引脚映射 | esp32-s2 | 摄像头采集与接口：摄像头 DVP 并口时序 | ESP32-S2 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S2-DevKitM-1 · R08-003） |
| [r08-esp32-s2-pinout-004.md](./r08-esp32-s2-pinout-004.md) | 引脚映射 | esp32-s2 | 显示接口与图形：并口 RGB 屏行场同步 | ESP32-S2 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S2-MINI-1 · R08-004） |
| [r08-esp32-s2-pinout-005.md](./r08-esp32-s2-pinout-005.md) | 引脚映射 | esp32-s2 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ESP32-S2 引脚映射速查表：TinyML 模型量化 int8（ESP32-S2-Kaluga-1 · R08-005） |
| [r08-esp32-s2-pinout-006.md](./r08-esp32-s2-pinout-006.md) | 引脚映射 | esp32-s2 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ESP32-S2 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S2-WROVER · R08-006） |
| [r08-esp32-s2-pinout-007.md](./r08-esp32-s2-pinout-007.md) | 引脚映射 | esp32-s2 | 音频接口与采集：I2S 位深与帧格式 | ESP32-S2 引脚映射速查表：I2S 位深与帧格式（ESP32-S2-Saola-1 · R08-007） |
| [r08-esp32-s2-pinout-008.md](./r08-esp32-s2-pinout-008.md) | 引脚映射 | esp32-s2 | 摄像头采集与接口：摄像头串口链路 通道与速率 | ESP32-S2 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-S2-DevKitM-1 · R08-008） |
| [r08-esp32-s2-pinout-009.md](./r08-esp32-s2-pinout-009.md) | 引脚映射 | esp32-s2 | 显示接口与图形：SPI 显示 通道初始化 | ESP32-S2 引脚映射速查表：SPI 显示 通道初始化（ESP32-S2-MINI-1 · R08-009） |
| [r08-esp32-s2-periph-001.md](./r08-esp32-s2-periph-001.md) | 外设/寄存器 | esp32-s2 | 摄像头采集与接口：摄像头 MCLK 与 PCLK | ESP32-S2 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S2-Saola-1 · R08-001） |
| [r08-esp32-s2-periph-002.md](./r08-esp32-s2-periph-002.md) | 外设/寄存器 | esp32-s2 | 显示接口与图形：显示/显示 输出配置 | ESP32-S2 外设/寄存器速查表：显示/显示 输出配置（ESP32-S2-DevKitM-1 · R08-002） |
| [r08-esp32-s2-periph-003.md](./r08-esp32-s2-periph-003.md) | 外设/寄存器 | esp32-s2 | 边缘 AI 推理与加速：推理时延测量 | ESP32-S2 外设/寄存器速查表：推理时延测量（ESP32-S2-MINI-1 · R08-003） |
| [r08-esp32-s2-periph-004.md](./r08-esp32-s2-periph-004.md) | 外设/寄存器 | esp32-s2 | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32-S2 外设/寄存器速查表：字库与位图存储布局（ESP32-S2-Kaluga-1 · R08-004） |
| [r08-esp32-s2-periph-005.md](./r08-esp32-s2-periph-005.md) | 外设/寄存器 | esp32-s2 | 音频接口与采集：数字麦克风 I2S 采集 | ESP32-S2 外设/寄存器速查表：数字麦克风 I2S 采集（ESP32-S2-WROVER · R08-005） |
| [r08-esp32-s2-periph-006.md](./r08-esp32-s2-periph-006.md) | 外设/寄存器 | esp32-s2 | 摄像头采集与接口：帧缓冲与 DMA 采集 | ESP32-S2 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-S2-Saola-1 · R08-006） |
| [r08-esp32-s2-periph-007.md](./r08-esp32-s2-periph-007.md) | 外设/寄存器 | esp32-s2 | 显示接口与图形：显示控制器图层叠加 | ESP32-S2 外设/寄存器速查表：显示控制器图层叠加（ESP32-S2-DevKitM-1 · R08-007） |
| [r08-esp32-s2-periph-008.md](./r08-esp32-s2-periph-008.md) | 外设/寄存器 | esp32-s2 | 边缘 AI 推理与加速：摄像头推理流水线 | ESP32-S2 外设/寄存器速查表：摄像头推理流水线（ESP32-S2-MINI-1 · R08-008） |
| [r08-esp32-s2-periph-009.md](./r08-esp32-s2-periph-009.md) | 外设/寄存器 | esp32-s2 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ESP32-S2 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32-S2-Kaluga-1 · R08-009） |
| [r08-esp32-s2-wiring-001.md](./r08-esp32-s2-wiring-001.md) | 模块接线 | esp32-s2 | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32-S2 模块接线速查表：CPU/TinyML 推理（ESP32-S2-DevKitM-1 · R08-001） |
| [r08-esp32-s2-wiring-002.md](./r08-esp32-s2-wiring-002.md) | 模块接线 | esp32-s2 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ESP32-S2 模块接线速查表：背光 PWM 调光频率（ESP32-S2-MINI-1 · R08-002） |
| [r08-esp32-s2-wiring-003.md](./r08-esp32-s2-wiring-003.md) | 模块接线 | esp32-s2 | 音频接口与采集：ADC 麦克风采样与偏置 | ESP32-S2 模块接线速查表：ADC 麦克风采样与偏置（ESP32-S2-Kaluga-1 · R08-003） |
| [r08-esp32-s2-wiring-004.md](./r08-esp32-s2-wiring-004.md) | 模块接线 | esp32-s2 | 摄像头采集与接口：自动曝光与白平衡 | ESP32-S2 模块接线速查表：自动曝光与白平衡（ESP32-S2-WROVER · R08-004） |
| [r08-esp32-s2-wiring-005.md](./r08-esp32-s2-wiring-005.md) | 模块接线 | esp32-s2 | 显示接口与图形：帧缓冲双缓冲与撕裂 | ESP32-S2 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32-S2-Saola-1 · R08-005） |
| [r08-esp32-s2-wiring-006.md](./r08-esp32-s2-wiring-006.md) | 模块接线 | esp32-s2 | 边缘 AI 推理与加速：模型转换与校准集 | ESP32-S2 模块接线速查表：模型转换与校准集（ESP32-S2-DevKitM-1 · R08-006） |
| [r08-esp32-s2-toolchain-001.md](./r08-esp32-s2-toolchain-001.md) | 工具链命令 | esp32-s2 | 音频接口与采集：音频采样率换算 | ESP32-S2 工具链命令速查表：音频采样率换算（ESP32-S2-MINI-1 · R08-001） |
| [r08-esp32-s2-toolchain-002.md](./r08-esp32-s2-toolchain-002.md) | 工具链命令 | esp32-s2 | 摄像头采集与接口：摄像头供电与去耦 | ESP32-S2 工具链命令速查表：摄像头供电与去耦（ESP32-S2-Kaluga-1 · R08-002） |
| [r08-esp32-s2-toolchain-003.md](./r08-esp32-s2-toolchain-003.md) | 工具链命令 | esp32-s2 | 显示接口与图形：显示电源上电时序 | ESP32-S2 工具链命令速查表：显示电源上电时序（ESP32-S2-WROVER · R08-003） |
| [r08-esp32-s2-toolchain-004.md](./r08-esp32-s2-toolchain-004.md) | 工具链命令 | esp32-s2 | 边缘 AI 推理与加速：关键词唤醒 KWS | ESP32-S2 工具链命令速查表：关键词唤醒 KWS（ESP32-S2-Saola-1 · R08-004） |
| [r08-esp32-s2-toolchain-005.md](./r08-esp32-s2-toolchain-005.md) | 工具链命令 | esp32-s2 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | ESP32-S2 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-S2-DevKitM-1 · R08-005） |
| [r08-esp32-s2-toolchain-006.md](./r08-esp32-s2-toolchain-006.md) | 工具链命令 | esp32-s2 | 音频接口与采集：音频缓冲欠载处理 | ESP32-S2 工具链命令速查表：音频缓冲欠载处理（ESP32-S2-MINI-1 · R08-006） |
| [r08-esp32-s2-error-001.md](./r08-esp32-s2-error-001.md) | 错误码 | esp32-s2 | 显示接口与图形：多图层透明度混合 | ESP32-S2 错误码速查表：多图层透明度混合（ESP32-S2-Kaluga-1 · R08-001） |
| [r08-esp32-s2-error-002.md](./r08-esp32-s2-error-002.md) | 错误码 | esp32-s2 | 边缘 AI 推理与加速：内存带宽与推理 | ESP32-S2 错误码速查表：内存带宽与推理（ESP32-S2-WROVER · R08-002） |
| [r08-esp32-s2-error-003.md](./r08-esp32-s2-error-003.md) | 错误码 | esp32-s2 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ESP32-S2 错误码速查表：RGB565 颜色格式转换（ESP32-S2-Saola-1 · R08-003） |
| [r08-esp32-s2-error-004.md](./r08-esp32-s2-error-004.md) | 错误码 | esp32-s2 | 音频接口与采集：音频回环测试方法 | ESP32-S2 错误码速查表：音频回环测试方法（ESP32-S2-DevKitM-1 · R08-004） |
| [r08-esp32-s2-error-005.md](./r08-esp32-s2-error-005.md) | 错误码 | esp32-s2 | 摄像头采集与接口：摄像头帧丢弃排查 | ESP32-S2 错误码速查表：摄像头帧丢弃排查（ESP32-S2-MINI-1 · R08-005） |
| [r08-esp32-s2-error-006.md](./r08-esp32-s2-error-006.md) | 错误码 | esp32-s2 | 显示接口与图形：显示色彩格式与色深 | ESP32-S2 错误码速查表：显示色彩格式与色深（ESP32-S2-Kaluga-1 · R08-006） |
| [r08-esp32-s2-api-001.md](./r08-esp32-s2-api-001.md) | API 对照 | esp32-s2 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ESP32-S2 API 对照速查表：OLED 对比度与偏压设置（ESP32-S2-WROVER · R08-001） |
| [r08-esp32-s2-api-002.md](./r08-esp32-s2-api-002.md) | API 对照 | esp32-s2 | 音频接口与采集：麦克风增益与高通滤波 | ESP32-S2 API 对照速查表：麦克风增益与高通滤波（ESP32-S2-Saola-1 · R08-002） |
| [r08-esp32-s2-api-003.md](./r08-esp32-s2-api-003.md) | API 对照 | esp32-s2 | 摄像头采集与接口：摄像头时钟干扰 | ESP32-S2 API 对照速查表：摄像头时钟干扰（ESP32-S2-DevKitM-1 · R08-003） |
| [r08-esp32-s2-api-004.md](./r08-esp32-s2-api-004.md) | API 对照 | esp32-s2 | 显示接口与图形：DRM/KMS 显示管线 | ESP32-S2 API 对照速查表：DRM/KMS 显示管线（ESP32-S2-MINI-1 · R08-004） |
| [r08-esp32-s2-api-005.md](./r08-esp32-s2-api-005.md) | API 对照 | esp32-s2 | 边缘 AI 推理与加速：推理功耗与散热 | ESP32-S2 API 对照速查表：推理功耗与散热（ESP32-S2-Kaluga-1 · R08-005） |
| [r08-esp32-s2-porting-001.md](./r08-esp32-s2-porting-001.md) | 移植/验证 | esp32-s2 | 摄像头采集与接口：摄像头待机功耗 | ESP32-S2 移植/验证速查表：从 STM32F4 迁到 ESP32-S2——摄像头待机功耗（STM32F4 → ESP32-S2 · R08-001） |
| [r08-esp32-s2-porting-002.md](./r08-esp32-s2-porting-002.md) | 移植/验证 | esp32-s2 | 显示接口与图形：显示撕裂与 VSYNC | ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——显示撕裂与 VSYNC（ESP32 classic → ESP32-S2 · R08-002） |
| [r08-esp32-s2-porting-003.md](./r08-esp32-s2-porting-003.md) | 移植/验证 | esp32-s2 | 边缘 AI 推理与加速：边缘模型存储与加载 | ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——边缘模型存储与加载（ESP32 classic → ESP32-S2 · R08-003） |
| [r08-esp32-s2-porting-004.md](./r08-esp32-s2-porting-004.md) | 移植/验证 | esp32-s2 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——低功耗显示刷新策略（ESP32-S3 → ESP32-S2 · R08-004） |
| [r08-esp32-s3-pinout-001.md](./r08-esp32-s3-pinout-001.md) | 引脚映射 | esp32-s3 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | ESP32-S3 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3-WROOM-1 N16R8 · R08-001） |
| [r08-esp32-s3-pinout-002.md](./r08-esp32-s3-pinout-002.md) | 引脚映射 | esp32-s3 | 音频接口与采集：I2S 主从时钟与采样率 | ESP32-S3 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3-DevKitC-1 · R08-002） |
| [r08-esp32-s3-pinout-003.md](./r08-esp32-s3-pinout-003.md) | 引脚映射 | esp32-s3 | 摄像头采集与接口：摄像头 DVP 并口时序 | ESP32-S3 引脚映射速查表：摄像头 DVP 并口时序（ESP32-S3-DevKitM-1 · R08-003） |
| [r08-esp32-s3-pinout-004.md](./r08-esp32-s3-pinout-004.md) | 引脚映射 | esp32-s3 | 显示接口与图形：并口 RGB 屏行场同步 | ESP32-S3 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3-Zero · R08-004） |
| [r08-esp32-s3-pinout-005.md](./r08-esp32-s3-pinout-005.md) | 引脚映射 | esp32-s3 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | ESP32-S3 引脚映射速查表：TinyML 模型量化 int8（ESP32-S3-WROOM-1U · R08-005） |
| [r08-esp32-s3-pinout-006.md](./r08-esp32-s3-pinout-006.md) | 引脚映射 | esp32-s3 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | ESP32-S3 引脚映射速查表：SPI 时钟频率与刷新率（ESP32-S3-WROOM-1 N16R8 · R08-006） |
| [r08-esp32-s3-pinout-007.md](./r08-esp32-s3-pinout-007.md) | 引脚映射 | esp32-s3 | 音频接口与采集：I2S 位深与帧格式 | ESP32-S3 引脚映射速查表：I2S 位深与帧格式（ESP32-S3-DevKitC-1 · R08-007） |
| [r08-esp32-s3-pinout-008.md](./r08-esp32-s3-pinout-008.md) | 引脚映射 | esp32-s3 | 摄像头采集与接口：摄像头串口链路 通道与速率 | ESP32-S3 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-S3-DevKitM-1 · R08-008） |
| [r08-esp32-s3-pinout-009.md](./r08-esp32-s3-pinout-009.md) | 引脚映射 | esp32-s3 | 显示接口与图形：SPI 显示 通道初始化 | ESP32-S3 引脚映射速查表：SPI 显示 通道初始化（ESP32-S3-Zero · R08-009） |
| [r08-esp32-s3-pinout-010.md](./r08-esp32-s3-pinout-010.md) | 引脚映射 | esp32-s3 | 边缘 AI 推理与加速：模型算子与内存规划 | ESP32-S3 引脚映射速查表：模型算子与内存规划（ESP32-S3-WROOM-1U · R08-010） |
| [r08-esp32-s3-pinout-011.md](./r08-esp32-s3-pinout-011.md) | 引脚映射 | esp32-s3 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | ESP32-S3 引脚映射速查表：I2C OLED 地址与页刷新（ESP32-S3-WROOM-1 N16R8 · R08-011） |
| [r08-esp32-s3-pinout-012.md](./r08-esp32-s3-pinout-012.md) | 引脚映射 | esp32-s3 | 音频接口与采集：I2S DMA 循环缓冲 | ESP32-S3 引脚映射速查表：I2S DMA 循环缓冲（ESP32-S3-DevKitC-1 · R08-012） |
| [r08-esp32-s3-pinout-013.md](./r08-esp32-s3-pinout-013.md) | 引脚映射 | esp32-s3 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | ESP32-S3 引脚映射速查表：摄像头 I2C 配置寄存器（ESP32-S3-DevKitM-1 · R08-013） |
| [r08-esp32-s3-pinout-014.md](./r08-esp32-s3-pinout-014.md) | 引脚映射 | esp32-s3 | 显示接口与图形：SPI 屏 屏与串行器 | ESP32-S3 引脚映射速查表：SPI 屏 屏与串行器（ESP32-S3-Zero · R08-014） |
| [r08-esp32-s3-pinout-015.md](./r08-esp32-s3-pinout-015.md) | 引脚映射 | esp32-s3 | 边缘 AI 推理与加速：Tensor Arena 大小估算 | ESP32-S3 引脚映射速查表：Tensor Arena 大小估算（ESP32-S3-WROOM-1U · R08-015） |
| [r08-esp32-s3-pinout-016.md](./r08-esp32-s3-pinout-016.md) | 引脚映射 | esp32-s3 | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32-S3 引脚映射速查表：字库与位图存储布局（ESP32-S3-WROOM-1 N16R8 · R08-016） |
| [r08-esp32-s3-pinout-017.md](./r08-esp32-s3-pinout-017.md) | 引脚映射 | esp32-s3 | 音频接口与采集：PDM 数字麦克风抽取 | ESP32-S3 引脚映射速查表：PDM 数字麦克风抽取（ESP32-S3-DevKitC-1 · R08-017） |
| [r08-esp32-s3-pinout-018.md](./r08-esp32-s3-pinout-018.md) | 引脚映射 | esp32-s3 | 摄像头采集与接口：摄像头 MCLK 与 PCLK | ESP32-S3 引脚映射速查表：摄像头 MCLK 与 PCLK（ESP32-S3-DevKitM-1 · R08-018） |
| [r08-esp32-s3-periph-001.md](./r08-esp32-s3-periph-001.md) | 外设/寄存器 | esp32-s3 | 摄像头采集与接口：摄像头 MCLK 与 PCLK | ESP32-S3 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3-DevKitC-1 · R08-001） |
| [r08-esp32-s3-periph-002.md](./r08-esp32-s3-periph-002.md) | 外设/寄存器 | esp32-s3 | 显示接口与图形：显示/显示 输出配置 | ESP32-S3 外设/寄存器速查表：显示/显示 输出配置（ESP32-S3-DevKitM-1 · R08-002） |
| [r08-esp32-s3-periph-003.md](./r08-esp32-s3-periph-003.md) | 外设/寄存器 | esp32-s3 | 边缘 AI 推理与加速：推理时延测量 | ESP32-S3 外设/寄存器速查表：推理时延测量（ESP32-S3-Zero · R08-003） |
| [r08-esp32-s3-periph-004.md](./r08-esp32-s3-periph-004.md) | 外设/寄存器 | esp32-s3 | SPI/I2C 屏与触摸：字库与位图存储布局 | ESP32-S3 外设/寄存器速查表：字库与位图存储布局（ESP32-S3-WROOM-1U · R08-004） |
| [r08-esp32-s3-periph-005.md](./r08-esp32-s3-periph-005.md) | 外设/寄存器 | esp32-s3 | 音频接口与采集：PDM 数字麦克风抽取 | ESP32-S3 外设/寄存器速查表：PDM 数字麦克风抽取（ESP32-S3-WROOM-1 N16R8 · R08-005） |
| [r08-esp32-s3-periph-006.md](./r08-esp32-s3-periph-006.md) | 外设/寄存器 | esp32-s3 | 摄像头采集与接口：帧缓冲与 DMA 采集 | ESP32-S3 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-S3-DevKitC-1 · R08-006） |
| [r08-esp32-s3-periph-007.md](./r08-esp32-s3-periph-007.md) | 外设/寄存器 | esp32-s3 | 显示接口与图形：显示控制器图层叠加 | ESP32-S3 外设/寄存器速查表：显示控制器图层叠加（ESP32-S3-DevKitM-1 · R08-007） |
| [r08-esp32-s3-periph-008.md](./r08-esp32-s3-periph-008.md) | 外设/寄存器 | esp32-s3 | 边缘 AI 推理与加速：摄像头推理流水线 | ESP32-S3 外设/寄存器速查表：摄像头推理流水线（ESP32-S3-Zero · R08-008） |
| [r08-esp32-s3-periph-009.md](./r08-esp32-s3-periph-009.md) | 外设/寄存器 | esp32-s3 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | ESP32-S3 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32-S3-WROOM-1U · R08-009） |
| [r08-esp32-s3-periph-010.md](./r08-esp32-s3-periph-010.md) | 外设/寄存器 | esp32-s3 | 音频接口与采集：I2S 与 I2S 接口差异 | ESP32-S3 外设/寄存器速查表：I2S 与 I2S 接口差异（ESP32-S3-WROOM-1 N16R8 · R08-010） |
| [r08-esp32-s3-periph-011.md](./r08-esp32-s3-periph-011.md) | 外设/寄存器 | esp32-s3 | 摄像头采集与接口：JPEG 帧获取与解码 | ESP32-S3 外设/寄存器速查表：JPEG 帧获取与解码（ESP32-S3-DevKitC-1 · R08-011） |
| [r08-esp32-s3-periph-012.md](./r08-esp32-s3-periph-012.md) | 外设/寄存器 | esp32-s3 | 显示接口与图形：DMA 图形填充 图形加速 | ESP32-S3 外设/寄存器速查表：DMA 图形填充 图形加速（ESP32-S3-DevKitM-1 · R08-012） |
| [r08-esp32-s3-periph-013.md](./r08-esp32-s3-periph-013.md) | 外设/寄存器 | esp32-s3 | 边缘 AI 推理与加速：TinyML 算子适配 | ESP32-S3 外设/寄存器速查表：TinyML 算子适配（ESP32-S3-Zero · R08-013） |
| [r08-esp32-s3-periph-014.md](./r08-esp32-s3-periph-014.md) | 外设/寄存器 | esp32-s3 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | ESP32-S3 外设/寄存器速查表：触摸 I2C 读取与坐标校准（ESP32-S3-WROOM-1U · R08-014） |
| [r08-esp32-s3-periph-015.md](./r08-esp32-s3-periph-015.md) | 外设/寄存器 | esp32-s3 | 音频接口与采集：PWM 音频与低通滤波 | ESP32-S3 外设/寄存器速查表：PWM 音频与低通滤波（ESP32-S3-WROOM-1 N16R8 · R08-015） |
| [r08-esp32-s3-periph-016.md](./r08-esp32-s3-periph-016.md) | 外设/寄存器 | esp32-s3 | 摄像头采集与接口：自动曝光与白平衡 | ESP32-S3 外设/寄存器速查表：自动曝光与白平衡（ESP32-S3-DevKitC-1 · R08-016） |
| [r08-esp32-s3-periph-017.md](./r08-esp32-s3-periph-017.md) | 外设/寄存器 | esp32-s3 | 显示接口与图形：帧缓冲双缓冲与撕裂 | ESP32-S3 外设/寄存器速查表：帧缓冲双缓冲与撕裂（ESP32-S3-DevKitM-1 · R08-017） |
| [r08-esp32-s3-periph-018.md](./r08-esp32-s3-periph-018.md) | 外设/寄存器 | esp32-s3 | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32-S3 外设/寄存器速查表：CPU/TinyML 推理（ESP32-S3-Zero · R08-018） |
| [r08-esp32-s3-wiring-001.md](./r08-esp32-s3-wiring-001.md) | 模块接线 | esp32-s3 | 边缘 AI 推理与加速：CPU/TinyML 推理 | ESP32-S3 模块接线速查表：CPU/TinyML 推理（ESP32-S3-DevKitM-1 · R08-001） |
| [r08-esp32-s3-wiring-002.md](./r08-esp32-s3-wiring-002.md) | 模块接线 | esp32-s3 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | ESP32-S3 模块接线速查表：背光 PWM 调光频率（ESP32-S3-Zero · R08-002） |
| [r08-esp32-s3-wiring-003.md](./r08-esp32-s3-wiring-003.md) | 模块接线 | esp32-s3 | 音频接口与采集：ADC 麦克风采样与偏置 | ESP32-S3 模块接线速查表：ADC 麦克风采样与偏置（ESP32-S3-WROOM-1U · R08-003） |
| [r08-esp32-s3-wiring-004.md](./r08-esp32-s3-wiring-004.md) | 模块接线 | esp32-s3 | 摄像头采集与接口：自动曝光与白平衡 | ESP32-S3 模块接线速查表：自动曝光与白平衡（ESP32-S3-WROOM-1 N16R8 · R08-004） |
| [r08-esp32-s3-wiring-005.md](./r08-esp32-s3-wiring-005.md) | 模块接线 | esp32-s3 | 显示接口与图形：帧缓冲双缓冲与撕裂 | ESP32-S3 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32-S3-DevKitC-1 · R08-005） |
| [r08-esp32-s3-wiring-006.md](./r08-esp32-s3-wiring-006.md) | 模块接线 | esp32-s3 | 边缘 AI 推理与加速：模型转换与校准集 | ESP32-S3 模块接线速查表：模型转换与校准集（ESP32-S3-DevKitM-1 · R08-006） |
| [r08-esp32-s3-wiring-007.md](./r08-esp32-s3-wiring-007.md) | 模块接线 | esp32-s3 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | ESP32-S3 模块接线速查表：SPI 屏初始化序列（ESP32-S3-Zero · R08-007） |
| [r08-esp32-s3-wiring-008.md](./r08-esp32-s3-wiring-008.md) | 模块接线 | esp32-s3 | 音频接口与采集：DAC 与功放使能时序 | ESP32-S3 模块接线速查表：DAC 与功放使能时序（ESP32-S3-WROOM-1U · R08-008） |
| [r08-esp32-s3-wiring-009.md](./r08-esp32-s3-wiring-009.md) | 模块接线 | esp32-s3 | 摄像头采集与接口：摄像头分辨率与帧率 | ESP32-S3 模块接线速查表：摄像头分辨率与帧率（ESP32-S3-WROOM-1 N16R8 · R08-009） |
| [r08-esp32-s3-wiring-010.md](./r08-esp32-s3-wiring-010.md) | 模块接线 | esp32-s3 | 显示接口与图形：像素时钟与刷新率 | ESP32-S3 模块接线速查表：像素时钟与刷新率（ESP32-S3-DevKitC-1 · R08-010） |
| [r08-esp32-s3-wiring-011.md](./r08-esp32-s3-wiring-011.md) | 模块接线 | esp32-s3 | 边缘 AI 推理与加速：NMS 后处理 | ESP32-S3 模块接线速查表：NMS 后处理（ESP32-S3-DevKitM-1 · R08-011） |
| [r08-esp32-s3-toolchain-001.md](./r08-esp32-s3-toolchain-001.md) | 工具链命令 | esp32-s3 | 音频接口与采集：音频采样率换算 | ESP32-S3 工具链命令速查表：音频采样率换算（ESP32-S3-Zero · R08-001） |
| [r08-esp32-s3-toolchain-002.md](./r08-esp32-s3-toolchain-002.md) | 工具链命令 | esp32-s3 | 摄像头采集与接口：摄像头供电与去耦 | ESP32-S3 工具链命令速查表：摄像头供电与去耦（ESP32-S3-WROOM-1U · R08-002） |
| [r08-esp32-s3-toolchain-003.md](./r08-esp32-s3-toolchain-003.md) | 工具链命令 | esp32-s3 | 显示接口与图形：显示电源上电时序 | ESP32-S3 工具链命令速查表：显示电源上电时序（ESP32-S3-WROOM-1 N16R8 · R08-003） |
| [r08-esp32-s3-toolchain-004.md](./r08-esp32-s3-toolchain-004.md) | 工具链命令 | esp32-s3 | 边缘 AI 推理与加速：关键词唤醒 KWS | ESP32-S3 工具链命令速查表：关键词唤醒 KWS（ESP32-S3-DevKitC-1 · R08-004） |
| [r08-esp32-s3-toolchain-005.md](./r08-esp32-s3-toolchain-005.md) | 工具链命令 | esp32-s3 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | ESP32-S3 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-S3-DevKitM-1 · R08-005） |
| [r08-esp32-s3-toolchain-006.md](./r08-esp32-s3-toolchain-006.md) | 工具链命令 | esp32-s3 | 音频接口与采集：音频缓冲欠载处理 | ESP32-S3 工具链命令速查表：音频缓冲欠载处理（ESP32-S3-Zero · R08-006） |
| [r08-esp32-s3-toolchain-007.md](./r08-esp32-s3-toolchain-007.md) | 工具链命令 | esp32-s3 | 摄像头采集与接口：排线长度与信号完整性 | ESP32-S3 工具链命令速查表：排线长度与信号完整性（ESP32-S3-WROOM-1U · R08-007） |
| [r08-esp32-s3-toolchain-008.md](./r08-esp32-s3-toolchain-008.md) | 工具链命令 | esp32-s3 | 显示接口与图形：显示 命令与 DCS | ESP32-S3 工具链命令速查表：显示 命令与 DCS（ESP32-S3-WROOM-1 N16R8 · R08-008） |
| [r08-esp32-s3-toolchain-009.md](./r08-esp32-s3-toolchain-009.md) | 工具链命令 | esp32-s3 | 边缘 AI 推理与加速：视觉唤醒词 | ESP32-S3 工具链命令速查表：视觉唤醒词（ESP32-S3-DevKitC-1 · R08-009） |
| [r08-esp32-s3-toolchain-010.md](./r08-esp32-s3-toolchain-010.md) | 工具链命令 | esp32-s3 | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | ESP32-S3 工具链命令速查表：显示屏排线与电平匹配（ESP32-S3-DevKitM-1 · R08-010） |
| [r08-esp32-s3-toolchain-011.md](./r08-esp32-s3-toolchain-011.md) | 工具链命令 | esp32-s3 | 音频接口与采集：音量调节与限幅 | ESP32-S3 工具链命令速查表：音量调节与限幅（ESP32-S3-Zero · R08-011） |
| [r08-esp32-s3-toolchain-012.md](./r08-esp32-s3-toolchain-012.md) | 工具链命令 | esp32-s3 | 摄像头采集与接口：V4L2 采集链路 | ESP32-S3 工具链命令速查表：V4L2 采集链路（ESP32-S3-WROOM-1U · R08-012） |
| [r08-esp32-s3-toolchain-013.md](./r08-esp32-s3-toolchain-013.md) | 工具链命令 | esp32-s3 | 显示接口与图形：显示旋转与镜像 | ESP32-S3 工具链命令速查表：显示旋转与镜像（ESP32-S3-WROOM-1 N16R8 · R08-013） |
| [r08-esp32-s3-error-001.md](./r08-esp32-s3-error-001.md) | 错误码 | esp32-s3 | 显示接口与图形：多图层透明度混合 | ESP32-S3 错误码速查表：多图层透明度混合（ESP32-S3-WROOM-1U · R08-001） |
| [r08-esp32-s3-error-002.md](./r08-esp32-s3-error-002.md) | 错误码 | esp32-s3 | 边缘 AI 推理与加速：内存带宽与推理 | ESP32-S3 错误码速查表：内存带宽与推理（ESP32-S3-WROOM-1 N16R8 · R08-002） |
| [r08-esp32-s3-error-003.md](./r08-esp32-s3-error-003.md) | 错误码 | esp32-s3 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | ESP32-S3 错误码速查表：RGB565 颜色格式转换（ESP32-S3-DevKitC-1 · R08-003） |
| [r08-esp32-s3-error-004.md](./r08-esp32-s3-error-004.md) | 错误码 | esp32-s3 | 音频接口与采集：音频回环测试方法 | ESP32-S3 错误码速查表：音频回环测试方法（ESP32-S3-DevKitM-1 · R08-004） |
| [r08-esp32-s3-error-005.md](./r08-esp32-s3-error-005.md) | 错误码 | esp32-s3 | 摄像头采集与接口：摄像头帧丢弃排查 | ESP32-S3 错误码速查表：摄像头帧丢弃排查（ESP32-S3-Zero · R08-005） |
| [r08-esp32-s3-error-006.md](./r08-esp32-s3-error-006.md) | 错误码 | esp32-s3 | 显示接口与图形：显示色彩格式与色深 | ESP32-S3 错误码速查表：显示色彩格式与色深（ESP32-S3-WROOM-1U · R08-006） |
| [r08-esp32-s3-error-007.md](./r08-esp32-s3-error-007.md) | 错误码 | esp32-s3 | 边缘 AI 推理与加速：双缓冲采集推理 | ESP32-S3 错误码速查表：双缓冲采集推理（ESP32-S3-WROOM-1 N16R8 · R08-007） |
| [r08-esp32-s3-error-008.md](./r08-esp32-s3-error-008.md) | 错误码 | esp32-s3 | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | ESP32-S3 错误码速查表：SPI 屏双缓冲与撕裂（ESP32-S3-DevKitC-1 · R08-008） |
| [r08-esp32-s3-error-009.md](./r08-esp32-s3-error-009.md) | 错误码 | esp32-s3 | 音频接口与采集：I2S 引脚复用核对 | ESP32-S3 错误码速查表：I2S 引脚复用核对（ESP32-S3-DevKitM-1 · R08-009） |
| [r08-esp32-s3-error-010.md](./r08-esp32-s3-error-010.md) | 错误码 | esp32-s3 | 摄像头采集与接口：图像旋转与裁剪 | ESP32-S3 错误码速查表：图像旋转与裁剪（ESP32-S3-Zero · R08-010） |
| [r08-esp32-s3-error-011.md](./r08-esp32-s3-error-011.md) | 错误码 | esp32-s3 | 显示接口与图形：大屏帧缓冲内存预算 | ESP32-S3 错误码速查表：大屏帧缓冲内存预算（ESP32-S3-WROOM-1U · R08-011） |
| [r08-esp32-s3-api-001.md](./r08-esp32-s3-api-001.md) | API 对照 | esp32-s3 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | ESP32-S3 API 对照速查表：OLED 对比度与偏压设置（ESP32-S3-WROOM-1 N16R8 · R08-001） |
| [r08-esp32-s3-api-002.md](./r08-esp32-s3-api-002.md) | API 对照 | esp32-s3 | 音频接口与采集：PDM 增益与高通滤波 | ESP32-S3 API 对照速查表：PDM 增益与高通滤波（ESP32-S3-DevKitC-1 · R08-002） |
| [r08-esp32-s3-api-003.md](./r08-esp32-s3-api-003.md) | API 对照 | esp32-s3 | 摄像头采集与接口：摄像头时钟干扰 | ESP32-S3 API 对照速查表：摄像头时钟干扰（ESP32-S3-DevKitM-1 · R08-003） |
| [r08-esp32-s3-api-004.md](./r08-esp32-s3-api-004.md) | API 对照 | esp32-s3 | 显示接口与图形：DRM/KMS 显示管线 | ESP32-S3 API 对照速查表：DRM/KMS 显示管线（ESP32-S3-Zero · R08-004） |
| [r08-esp32-s3-api-005.md](./r08-esp32-s3-api-005.md) | API 对照 | esp32-s3 | 边缘 AI 推理与加速：推理功耗与散热 | ESP32-S3 API 对照速查表：推理功耗与散热（ESP32-S3-WROOM-1U · R08-005） |
| [r08-esp32-s3-api-006.md](./r08-esp32-s3-api-006.md) | API 对照 | esp32-s3 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | ESP32-S3 API 对照速查表：TFT 复位与上电时序（ESP32-S3-WROOM-1 N16R8 · R08-006） |
| [r08-esp32-s3-api-007.md](./r08-esp32-s3-api-007.md) | API 对照 | esp32-s3 | 音频接口与采集：麦克风偏置与隔直电容 | ESP32-S3 API 对照速查表：麦克风偏置与隔直电容（ESP32-S3-DevKitC-1 · R08-007） |
| [r08-esp32-s3-api-008.md](./r08-esp32-s3-api-008.md) | API 对照 | esp32-s3 | 摄像头采集与接口：图像格式 RGB/YUV | ESP32-S3 API 对照速查表：图像格式 RGB/YUV（ESP32-S3-DevKitM-1 · R08-008） |
| [r08-esp32-s3-api-009.md](./r08-esp32-s3-api-009.md) | API 对照 | esp32-s3 | 显示接口与图形：modetest 与显示调试 | ESP32-S3 API 对照速查表：modetest 与显示调试（ESP32-S3-Zero · R08-009） |
| [r08-esp32-s3-api-010.md](./r08-esp32-s3-api-010.md) | API 对照 | esp32-s3 | 边缘 AI 推理与加速：量化误差评估 | ESP32-S3 API 对照速查表：量化误差评估（ESP32-S3-WROOM-1U · R08-010） |
| [r08-esp32-s3-api-011.md](./r08-esp32-s3-api-011.md) | API 对照 | esp32-s3 | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | ESP32-S3 API 对照速查表：SPI 屏窗口裁剪（ESP32-S3-WROOM-1 N16R8 · R08-011） |
| [r08-esp32-s3-porting-001.md](./r08-esp32-s3-porting-001.md) | 移植/验证 | esp32-s3 | 摄像头采集与接口：摄像头待机功耗 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——摄像头待机功耗（ESP32-S2 → ESP32-S3 · R08-001） |
| [r08-esp32-s3-porting-002.md](./r08-esp32-s3-porting-002.md) | 移植/验证 | esp32-s3 | 显示接口与图形：显示撕裂与 VSYNC | ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——显示撕裂与 VSYNC（ESP32-C3 → ESP32-S3 · R08-002） |
| [r08-esp32-s3-porting-003.md](./r08-esp32-s3-porting-003.md) | 移植/验证 | esp32-s3 | 边缘 AI 推理与加速：边缘模型存储与加载 | ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——边缘模型存储与加载（ESP32-S2 → ESP32-S3 · R08-003） |
| [r08-esp32-s3-porting-004.md](./r08-esp32-s3-porting-004.md) | 移植/验证 | esp32-s3 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——低功耗显示刷新策略（ESP32 classic → ESP32-S3 · R08-004） |
| [r08-esp32-s3-porting-005.md](./r08-esp32-s3-porting-005.md) | 移植/验证 | esp32-s3 | 音频接口与采集：音频 THD 测量 | ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——音频 THD 测量（RP2040 → ESP32-S3 · R08-005） |
| [r08-esp32-s3-porting-006.md](./r08-esp32-s3-porting-006.md) | 移植/验证 | esp32-s3 | 摄像头采集与接口：图像校验与坏帧 | ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——图像校验与坏帧（ESP32 classic → ESP32-S3 · R08-006） |
| [r08-esp32-s3-porting-007.md](./r08-esp32-s3-porting-007.md) | 移植/验证 | esp32-s3 | 显示接口与图形：面板时序参数读取 | ESP32-S3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S3——面板时序参数读取（ESP32-C6 → ESP32-S3 · R08-007） |
| [r08-esp32-s3-porting-008.md](./r08-esp32-s3-porting-008.md) | 移植/验证 | esp32-s3 | 边缘 AI 推理与加速：外部推理模块调用 | ESP32-S3 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S3——外部推理模块调用（ESP32-C6 → ESP32-S3 · R08-008） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
