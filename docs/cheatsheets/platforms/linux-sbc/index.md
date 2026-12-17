---
title: "Linux 开发板 硬件速查表（R01）"
sidebar_label: "Linux 开发板"
---

# Linux 开发板 硬件速查表（R01）

> 本组共 500 张速查表，覆盖 5 个细项；核验日期 2026-12-16；每张表含 12 个编号要点、对照表、命令/代码片段、来源与易错边界。

## 细项分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rpi（树莓派 3/4/5/Zero） | 150 | 引脚映射 33、外设/寄存器 24、模块接线 16、工具链命令 24、错误码 18、API 对照 20、移植/验证 15 |
| rockchip（RK3568/RK3566/RK3588） | 110 | 引脚映射 24、外设/寄存器 18、模块接线 12、工具链命令 18、错误码 13、API 对照 14、移植/验证 11 |
| allwinner（全志 H3/H6/A64/D1） | 90 | 引脚映射 20、外设/寄存器 14、模块接线 10、工具链命令 14、错误码 11、API 对照 12、移植/验证 9 |
| other-sbc（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | 100 | 引脚映射 22、外设/寄存器 16、模块接线 11、工具链命令 16、错误码 12、API 对照 13、移植/验证 10 |
| linux-tools（Linux pinmux/设备树/工具） | 50 | 引脚映射 11、外设/寄存器 8、模块接线 6、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |

## 全部速查表

| 路径 | 表型 | 细分 | 标题 |
| --- | --- | --- | --- |
| [r01-allwinner-api-001.md](./r01-allwinner-api-001.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：PWM（sysfs）（Orange Pi PC (H3) · R01-001） |
| [r01-allwinner-api-002.md](./r01-allwinner-api-002.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：系统服务（Orange Pi 3 LTS (H6) · R01-002） |
| [r01-allwinner-api-003.md](./r01-allwinner-api-003.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：交叉编译（Pine64 A64-LTS · R01-003） |
| [r01-allwinner-api-004.md](./r01-allwinner-api-004.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：树莓派/板卡信息（MangoPi MQ-R (D1) · R01-004） |
| [r01-allwinner-api-005.md](./r01-allwinner-api-005.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：GPIO 输入/中断（Allwinner D1 · R01-005） |
| [r01-allwinner-api-006.md](./r01-allwinner-api-006.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：系统服务（Orange Pi PC (H3) · R01-006） |
| [r01-allwinner-api-007.md](./r01-allwinner-api-007.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：ADC/IIO 读取（Orange Pi 3 LTS (H6) · R01-007） |
| [r01-allwinner-api-008.md](./r01-allwinner-api-008.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：设备树 overlay（config.txt）（Pine64 A64-LTS · R01-008） |
| [r01-allwinner-api-009.md](./r01-allwinner-api-009.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：GPIO 引脚/功能查询（MangoPi MQ-R (D1) · R01-009） |
| [r01-allwinner-api-010.md](./r01-allwinner-api-010.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：I2C（shell）（Allwinner D1 · R01-010） |
| [r01-allwinner-api-011.md](./r01-allwinner-api-011.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：PWM（sysfs）（Orange Pi PC (H3) · R01-011） |
| [r01-allwinner-api-012.md](./r01-allwinner-api-012.md) | API 对照 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 API 对照速查表：GPIO 输入/中断（Orange Pi 3 LTS (H6) · R01-012） |
| [r01-allwinner-error-001.md](./r01-allwinner-error-001.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：i2cdetect 显示大量 UU / 扫描变慢或总线挂死（Orange Pi PC (H3) · R01-001） |
| [r01-allwinner-error-002.md](./r01-allwinner-error-002.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：Unable to open /dev/spidev0.0: No …（Orange Pi 3 LTS (H6) · R01-002） |
| [r01-allwinner-error-003.md](./r01-allwinner-error-003.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：I2C/SPI 外设驱动 probe 失败（Pine64 A64-LTS · R01-003） |
| [r01-allwinner-error-004.md](./r01-allwinner-error-004.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：内核模块 insmod 报 invalid module forma…（MangoPi MQ-R (D1) · R01-004） |
| [r01-allwinner-error-005.md](./r01-allwinner-error-005.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：i2c-tools 操作后设备异常/总线卡死（Allwinner D1 · R01-005） |
| [r01-allwinner-error-006.md](./r01-allwinner-error-006.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：can0: error -ENODEV / ip link set …（Orange Pi PC (H3) · R01-006） |
| [r01-allwinner-error-007.md](./r01-allwinner-error-007.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：Device or resource busy (GPIO/pinm…（Orange Pi 3 LTS (H6) · R01-007） |
| [r01-allwinner-error-008.md](./r01-allwinner-error-008.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i2c-1 / /d…（Pine64 A64-LTS · R01-008） |
| [r01-allwinner-error-009.md](./r01-allwinner-error-009.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：内核模块 insmod 报 invalid module forma…（MangoPi MQ-R (D1) · R01-009） |
| [r01-allwinner-error-010.md](./r01-allwinner-error-010.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i2c-1 / /d…（Allwinner D1 · R01-010） |
| [r01-allwinner-error-011.md](./r01-allwinner-error-011.md) | 错误码 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 错误码速查表：i2cdetect 显示大量 UU / 扫描变慢或总线挂死（Orange Pi PC (H3) · R01-011） |
| [r01-allwinner-periph-001.md](./r01-allwinner-periph-001.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 控制器（Orange Pi PC (H3) · R01-001） |
| [r01-allwinner-periph-002.md](./r01-allwinner-periph-002.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：权限 / 用户 / 安全（Orange Pi 3 LTS (H6) · R01-002） |
| [r01-allwinner-periph-003.md](./r01-allwinner-periph-003.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：设备树（Pine64 A64-LTS · R01-003） |
| [r01-allwinner-periph-004.md](./r01-allwinner-periph-004.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN / SocketCAN（MangoPi MQ-R (D1) · R01-004） |
| [r01-allwinner-periph-005.md](./r01-allwinner-periph-005.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：UART / console（Allwinner D1 · R01-005） |
| [r01-allwinner-periph-006.md](./r01-allwinner-periph-006.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：GPIO 字符设备（Orange Pi PC (H3) · R01-006） |
| [r01-allwinner-periph-007.md](./r01-allwinner-periph-007.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：网络与远程访问（Orange Pi 3 LTS (H6) · R01-007） |
| [r01-allwinner-periph-008.md](./r01-allwinner-periph-008.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：网络与远程访问（Pine64 A64-LTS · R01-008） |
| [r01-allwinner-periph-009.md](./r01-allwinner-periph-009.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：SPI（MangoPi MQ-R (D1) · R01-009） |
| [r01-allwinner-periph-010.md](./r01-allwinner-periph-010.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：权限 / 用户 / 安全（Allwinner D1 · R01-010） |
| [r01-allwinner-periph-011.md](./r01-allwinner-periph-011.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：系统服务 / 日志（Orange Pi PC (H3) · R01-011） |
| [r01-allwinner-periph-012.md](./r01-allwinner-periph-012.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：电源与热管理（Orange Pi 3 LTS (H6) · R01-012） |
| [r01-allwinner-periph-013.md](./r01-allwinner-periph-013.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM（Pine64 A64-LTS · R01-013） |
| [r01-allwinner-periph-014.md](./r01-allwinner-periph-014.md) | 外设/寄存器 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN / SocketCAN（MangoPi MQ-R (D1) · R01-014） |
| [r01-allwinner-pinout-001.md](./r01-allwinner-pinout-001.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：FEL / USB OTG（Orange Pi PC (H3) · R01-001） |
| [r01-allwinner-pinout-002.md](./r01-allwinner-pinout-002.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：SPI0（Orange Pi 3 LTS (H6) · R01-002） |
| [r01-allwinner-pinout-003.md](./r01-allwinner-pinout-003.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：FEL / USB OTG（Pine64 A64-LTS · R01-003） |
| [r01-allwinner-pinout-004.md](./r01-allwinner-pinout-004.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：PC0–PC3（MangoPi MQ-R (D1) · R01-004） |
| [r01-allwinner-pinout-005.md](./r01-allwinner-pinout-005.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：PG0–PG7（Allwinner D1 · R01-005） |
| [r01-allwinner-pinout-006.md](./r01-allwinner-pinout-006.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：PA0–PA7（Orange Pi PC (H3) · R01-006） |
| [r01-allwinner-pinout-007.md](./r01-allwinner-pinout-007.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：PB0–PB7（Orange Pi 3 LTS (H6) · R01-007） |
| [r01-allwinner-pinout-008.md](./r01-allwinner-pinout-008.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（Pine64 A64-LTS · R01-008） |
| [r01-allwinner-pinout-009.md](./r01-allwinner-pinout-009.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：3.3V 逻辑（MangoPi MQ-R (D1) · R01-009） |
| [r01-allwinner-pinout-010.md](./r01-allwinner-pinout-010.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：3.3V 逻辑（Allwinner D1 · R01-010） |
| [r01-allwinner-pinout-011.md](./r01-allwinner-pinout-011.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：电气与驱动能力（全志 H3/H6/A64/D1）（Orange Pi PC (H3) · R01-011） |
| [r01-allwinner-pinout-012.md](./r01-allwinner-pinout-012.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：GPIO 全局编号（Orange Pi 3 LTS (H6) · R01-012） |
| [r01-allwinner-pinout-013.md](./r01-allwinner-pinout-013.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：PF0–PF6（Pine64 A64-LTS · R01-013） |
| [r01-allwinner-pinout-014.md](./r01-allwinner-pinout-014.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：UART0 TX/RX（MangoPi MQ-R (D1) · R01-014） |
| [r01-allwinner-pinout-015.md](./r01-allwinner-pinout-015.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（Allwinner D1 · R01-015） |
| [r01-allwinner-pinout-016.md](./r01-allwinner-pinout-016.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：PWM/定时器资源（全志 H3/H6/A64/D1）（Orange Pi PC (H3) · R01-016） |
| [r01-allwinner-pinout-017.md](./r01-allwinner-pinout-017.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：Flash/PSRAM/存储占用（全志 H3/H6/A64/D1）（Orange Pi 3 LTS (H6) · R01-017） |
| [r01-allwinner-pinout-018.md](./r01-allwinner-pinout-018.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（Pine64 A64-LTS · R01-018） |
| [r01-allwinner-pinout-019.md](./r01-allwinner-pinout-019.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（MangoPi MQ-R (D1) · R01-019） |
| [r01-allwinner-pinout-020.md](./r01-allwinner-pinout-020.md) | 引脚映射 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 引脚映射速查表：引脚分配与 strapping 检查（全志 H3/H6/A64/D1）（Allwinner D1 · R01-020） |
| [r01-allwinner-porting-001.md](./r01-allwinner-porting-001.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射（Orange Pi PC (H3) · R01-001） |
| [r01-allwinner-porting-002.md](./r01-allwinner-porting-002.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时（Orange Pi 3 LTS (H6) · R01-002） |
| [r01-allwinner-porting-003.md](./r01-allwinner-porting-003.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：UART/I2C/SPI 外设（Pine64 A64-LTS · R01-003） |
| [r01-allwinner-porting-004.md](./r01-allwinner-porting-004.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：中断与定时器（MangoPi MQ-R (D1) · R01-004） |
| [r01-allwinner-porting-005.md](./r01-allwinner-porting-005.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ADC/PWM 模拟外设（Allwinner D1 · R01-005） |
| [r01-allwinner-porting-006.md](./r01-allwinner-porting-006.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：DMA 与缓冲（Orange Pi PC (H3) · R01-006） |
| [r01-allwinner-porting-007.md](./r01-allwinner-porting-007.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：低功耗与唤醒（Orange Pi 3 LTS (H6) · R01-007） |
| [r01-allwinner-porting-008.md](./r01-allwinner-porting-008.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护（Pine64 A64-LTS · R01-008） |
| [r01-allwinner-porting-009.md](./r01-allwinner-porting-009.md) | 移植/验证 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：工具链与烧录（MangoPi MQ-R (D1) · R01-009） |
| [r01-allwinner-toolchain-001.md](./r01-allwinner-toolchain-001.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI 配置查看（Orange Pi PC (H3) · R01-001） |
| [r01-allwinner-toolchain-002.md](./r01-allwinner-toolchain-002.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：树莓派启动/固件更新（Orange Pi 3 LTS (H6) · R01-002） |
| [r01-allwinner-toolchain-003.md](./r01-allwinner-toolchain-003.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：树莓派配置/overlay（Pine64 A64-LTS · R01-003） |
| [r01-allwinner-toolchain-004.md](./r01-allwinner-toolchain-004.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名（MangoPi MQ-R (D1) · R01-004） |
| [r01-allwinner-toolchain-005.md](./r01-allwinner-toolchain-005.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：发送 CAN 帧（Allwinner D1 · R01-005） |
| [r01-allwinner-toolchain-006.md](./r01-allwinner-toolchain-006.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：PWM 配置（Orange Pi PC (H3) · R01-006） |
| [r01-allwinner-toolchain-007.md](./r01-allwinner-toolchain-007.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：全志 FEL 工具（Orange Pi 3 LTS (H6) · R01-007） |
| [r01-allwinner-toolchain-008.md](./r01-allwinner-toolchain-008.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：USB/串口权限（Pine64 A64-LTS · R01-008） |
| [r01-allwinner-toolchain-009.md](./r01-allwinner-toolchain-009.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名（MangoPi MQ-R (D1) · R01-009） |
| [r01-allwinner-toolchain-010.md](./r01-allwinner-toolchain-010.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：I2C 读写（Allwinner D1 · R01-010） |
| [r01-allwinner-toolchain-011.md](./r01-allwinner-toolchain-011.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：I2C 传输（i2ctransfer）（Orange Pi PC (H3) · R01-011） |
| [r01-allwinner-toolchain-012.md](./r01-allwinner-toolchain-012.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI 配置查看（Orange Pi 3 LTS (H6) · R01-012） |
| [r01-allwinner-toolchain-013.md](./r01-allwinner-toolchain-013.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：I2C 传输（i2ctransfer）（Pine64 A64-LTS · R01-013） |
| [r01-allwinner-toolchain-014.md](./r01-allwinner-toolchain-014.md) | 工具链命令 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 工具链命令速查表：镜像写卡（MangoPi MQ-R (D1) · R01-014） |
| [r01-allwinner-wiring-001.md](./r01-allwinner-wiring-001.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：I2C OLED SSD1306（Orange Pi PC (H3) · R01-001） |
| [r01-allwinner-wiring-002.md](./r01-allwinner-wiring-002.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：HX711 称重（Orange Pi 3 LTS (H6) · R01-002） |
| [r01-allwinner-wiring-003.md](./r01-allwinner-wiring-003.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：BME280/BMP280（Pine64 A64-LTS · R01-003） |
| [r01-allwinner-wiring-004.md](./r01-allwinner-wiring-004.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：BME280/BMP280（MangoPi MQ-R (D1) · R01-004） |
| [r01-allwinner-wiring-005.md](./r01-allwinner-wiring-005.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：MPU6050（Allwinner D1 · R01-005） |
| [r01-allwinner-wiring-006.md](./r01-allwinner-wiring-006.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：HC-SR04（Orange Pi PC (H3) · R01-006） |
| [r01-allwinner-wiring-007.md](./r01-allwinner-wiring-007.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：DHT22/DHT11（Orange Pi 3 LTS (H6) · R01-007） |
| [r01-allwinner-wiring-008.md](./r01-allwinner-wiring-008.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：SG90/MG996R 舵机（Pine64 A64-LTS · R01-008） |
| [r01-allwinner-wiring-009.md](./r01-allwinner-wiring-009.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：MCP2515/2518 CAN HAT（MangoPi MQ-R (D1) · R01-009） |
| [r01-allwinner-wiring-010.md](./r01-allwinner-wiring-010.md) | 模块接线 | 全志 H3/H6/A64/D1 | 全志 H3/H6/A64/D1 模块接线速查表：HDMI/DSI 显示屏（Allwinner D1 · R01-010） |
| [r01-linux-tools-api-001.md](./r01-linux-tools-api-001.md) | API 对照 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 API 对照速查表：GPIO 输出（shell/libgpiod）（Raspberry Pi 4B/5 · R01-001） |
| [r01-linux-tools-api-002.md](./r01-linux-tools-api-002.md) | API 对照 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 API 对照速查表：固件/启动配置（Radxa Rock 3A (RK3568) · R01-002） |
| [r01-linux-tools-api-003.md](./r01-linux-tools-api-003.md) | API 对照 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 API 对照速查表：交叉编译（Orange Pi (Allwinner H3/H6) · R01-003） |
| [r01-linux-tools-api-004.md](./r01-linux-tools-api-004.md) | API 对照 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 API 对照速查表：SPI（shell）（BeagleBone Black · R01-004） |
| [r01-linux-tools-api-005.md](./r01-linux-tools-api-005.md) | API 对照 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 API 对照速查表：串口调试（Jetson Orin Nano · R01-005） |
| [r01-linux-tools-api-006.md](./r01-linux-tools-api-006.md) | API 对照 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 API 对照速查表：ADC/IIO 读取（Raspberry Pi 4B/5 · R01-006） |
| [r01-linux-tools-error-001.md](./r01-linux-tools-error-001.md) | 错误码 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统（Raspberry Pi 4B/5 · R01-001） |
| [r01-linux-tools-error-002.md](./r01-linux-tools-error-002.md) | 错误码 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 错误码速查表：gpioset/gpioget: unknown option / …（Radxa Rock 3A (RK3568) · R01-002） |
| [r01-linux-tools-error-003.md](./r01-linux-tools-error-003.md) | 错误码 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 错误码速查表：Permission denied: /dev/i2c-1 / /d…（Orange Pi (Allwinner H3/H6) · R01-003） |
| [r01-linux-tools-error-004.md](./r01-linux-tools-error-004.md) | 错误码 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 错误码速查表：串口乱码/无输出（BeagleBone Black · R01-004） |
| [r01-linux-tools-error-005.md](./r01-linux-tools-error-005.md) | 错误码 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 错误码速查表：ADC/IIO 读数为 0 或设备不存在（Jetson Orin Nano · R01-005） |
| [r01-linux-tools-error-006.md](./r01-linux-tools-error-006.md) | 错误码 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 错误码速查表：dtc: command not found / dtoverlay…（Raspberry Pi 4B/5 · R01-006） |
| [r01-linux-tools-periph-001.md](./r01-linux-tools-periph-001.md) | 外设/寄存器 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 外设/寄存器速查表：温度/供电/时钟（Raspberry Pi 4B/5 · R01-001） |
| [r01-linux-tools-periph-002.md](./r01-linux-tools-periph-002.md) | 外设/寄存器 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 外设/寄存器速查表：ADC / IIO（Radxa Rock 3A (RK3568) · R01-002） |
| [r01-linux-tools-periph-003.md](./r01-linux-tools-periph-003.md) | 外设/寄存器 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 外设/寄存器速查表：PWM（Orange Pi (Allwinner H3/H6) · R01-003） |
| [r01-linux-tools-periph-004.md](./r01-linux-tools-periph-004.md) | 外设/寄存器 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 外设/寄存器速查表：CAN / SocketCAN（BeagleBone Black · R01-004） |
| [r01-linux-tools-periph-005.md](./r01-linux-tools-periph-005.md) | 外设/寄存器 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 外设/寄存器速查表：UART（Jetson Orin Nano · R01-005） |
| [r01-linux-tools-periph-006.md](./r01-linux-tools-periph-006.md) | 外设/寄存器 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 外设/寄存器速查表：内核模块（Raspberry Pi 4B/5 · R01-006） |
| [r01-linux-tools-periph-007.md](./r01-linux-tools-periph-007.md) | 外设/寄存器 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 外设/寄存器速查表：GPIO 字符设备（Radxa Rock 3A (RK3568) · R01-007） |
| [r01-linux-tools-periph-008.md](./r01-linux-tools-periph-008.md) | 外设/寄存器 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 外设/寄存器速查表：SPI（Orange Pi (Allwinner H3/H6) · R01-008） |
| [r01-linux-tools-pinout-001.md](./r01-linux-tools-pinout-001.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：GPIO 2 (I2C1 SDA)（Raspberry Pi 4B/5 · R01-001） |
| [r01-linux-tools-pinout-002.md](./r01-linux-tools-pinout-002.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：ADC / IIO（Radxa Rock 3A (RK3568) · R01-002） |
| [r01-linux-tools-pinout-003.md](./r01-linux-tools-pinout-003.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：SPI 设备（Orange Pi (Allwinner H3/H6) · R01-003） |
| [r01-linux-tools-pinout-004.md](./r01-linux-tools-pinout-004.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：下载与调试接口（Linux pinmux/设备树/工具）（BeagleBone Black · R01-004） |
| [r01-linux-tools-pinout-005.md](./r01-linux-tools-pinout-005.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）（Jetson Orin Nano · R01-005） |
| [r01-linux-tools-pinout-006.md](./r01-linux-tools-pinout-006.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：ADC / IIO（Raspberry Pi 4B/5 · R01-006） |
| [r01-linux-tools-pinout-007.md](./r01-linux-tools-pinout-007.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：设备树查看（Radxa Rock 3A (RK3568) · R01-007） |
| [r01-linux-tools-pinout-008.md](./r01-linux-tools-pinout-008.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：sysfs GPIO（旧）（Orange Pi (Allwinner H3/H6) · R01-008） |
| [r01-linux-tools-pinout-009.md](./r01-linux-tools-pinout-009.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：GPIO 12 / 13 / 18 / 19（BeagleBone Black · R01-009） |
| [r01-linux-tools-pinout-010.md](./r01-linux-tools-pinout-010.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：交叉编译（Jetson Orin Nano · R01-010） |
| [r01-linux-tools-pinout-011.md](./r01-linux-tools-pinout-011.md) | 引脚映射 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 引脚映射速查表：设备树查看（Raspberry Pi 4B/5 · R01-011） |
| [r01-linux-tools-porting-001.md](./r01-linux-tools-porting-001.md) | 移植/验证 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：GPIO 与引脚映射（Raspberry Pi 4B/5 · R01-001） |
| [r01-linux-tools-porting-002.md](./r01-linux-tools-porting-002.md) | 移植/验证 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时（Radxa Rock 3A (RK3568) · R01-002） |
| [r01-linux-tools-porting-003.md](./r01-linux-tools-porting-003.md) | 移植/验证 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：UART/I2C/SPI 外设（Orange Pi (Allwinner H3/H6) · R01-003） |
| [r01-linux-tools-porting-004.md](./r01-linux-tools-porting-004.md) | 移植/验证 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：中断与定时器（BeagleBone Black · R01-004） |
| [r01-linux-tools-porting-005.md](./r01-linux-tools-porting-005.md) | 移植/验证 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：ADC/PWM 模拟外设（Jetson Orin Nano · R01-005） |
| [r01-linux-tools-toolchain-001.md](./r01-linux-tools-toolchain-001.md) | 工具链命令 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 工具链命令速查表：libgpiod v2 请求线（Raspberry Pi 4B/5 · R01-001） |
| [r01-linux-tools-toolchain-002.md](./r01-linux-tools-toolchain-002.md) | 工具链命令 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 工具链命令速查表：系统服务（Radxa Rock 3A (RK3568) · R01-002） |
| [r01-linux-tools-toolchain-003.md](./r01-linux-tools-toolchain-003.md) | 工具链命令 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 工具链命令速查表：按树莓派启用 I2C/SPI（Orange Pi (Allwinner H3/H6) · R01-003） |
| [r01-linux-tools-toolchain-004.md](./r01-linux-tools-toolchain-004.md) | 工具链命令 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 工具链命令速查表：设备树编译部署（BeagleBone Black · R01-004） |
| [r01-linux-tools-toolchain-005.md](./r01-linux-tools-toolchain-005.md) | 工具链命令 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 工具链命令速查表：Jetson 引脚配置（Jetson Orin Nano · R01-005） |
| [r01-linux-tools-toolchain-006.md](./r01-linux-tools-toolchain-006.md) | 工具链命令 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 工具链命令速查表：设置 GPIO 输出（Raspberry Pi 4B/5 · R01-006） |
| [r01-linux-tools-toolchain-007.md](./r01-linux-tools-toolchain-007.md) | 工具链命令 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 工具链命令速查表：RK 烧录（rkdeveloptool）（Radxa Rock 3A (RK3568) · R01-007） |
| [r01-linux-tools-toolchain-008.md](./r01-linux-tools-toolchain-008.md) | 工具链命令 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 工具链命令速查表：查看系统/CPU 温度（Orange Pi (Allwinner H3/H6) · R01-008） |
| [r01-linux-tools-wiring-001.md](./r01-linux-tools-wiring-001.md) | 模块接线 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 模块接线速查表：SG90/MG996R 舵机（Raspberry Pi 4B/5 · R01-001） |
| [r01-linux-tools-wiring-002.md](./r01-linux-tools-wiring-002.md) | 模块接线 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 模块接线速查表：HC-SR04（Radxa Rock 3A (RK3568) · R01-002） |
| [r01-linux-tools-wiring-003.md](./r01-linux-tools-wiring-003.md) | 模块接线 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 模块接线速查表：INA219 / ADS1115（Orange Pi (Allwinner H3/H6) · R01-003） |
| [r01-linux-tools-wiring-004.md](./r01-linux-tools-wiring-004.md) | 模块接线 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 模块接线速查表：HX711 称重（BeagleBone Black · R01-004） |
| [r01-linux-tools-wiring-005.md](./r01-linux-tools-wiring-005.md) | 模块接线 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 模块接线速查表：BME280/BMP280（Jetson Orin Nano · R01-005） |
| [r01-linux-tools-wiring-006.md](./r01-linux-tools-wiring-006.md) | 模块接线 | Linux pinmux/设备树/工具 | Linux pinmux/设备树/工具 模块接线速查表：L298N/TB6612 电机驱动（Raspberry Pi 4B/5 · R01-006） |
| [r01-other-sbc-api-001.md](./r01-other-sbc-api-001.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：本机编译/打包（BeagleBone Black · R01-001） |
| [r01-other-sbc-api-002.md](./r01-other-sbc-api-002.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 输入/中断（Orange Pi 5 · R01-002） |
| [r01-other-sbc-api-003.md](./r01-other-sbc-api-003.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 输入/中断（NanoPi R5S · R01-003） |
| [r01-other-sbc-api-004.md](./r01-other-sbc-api-004.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART（shell）（LicheeRV Dock (D1) · R01-004） |
| [r01-other-sbc-api-005.md](./r01-other-sbc-api-005.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI（shell）（Jetson Orin Nano · R01-005） |
| [r01-other-sbc-api-006.md](./r01-other-sbc-api-006.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：网络配置（BeagleBone Black · R01-006） |
| [r01-other-sbc-api-007.md](./r01-other-sbc-api-007.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：交叉编译（Orange Pi 5 · R01-007） |
| [r01-other-sbc-api-008.md](./r01-other-sbc-api-008.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART（shell）（NanoPi R5S · R01-008） |
| [r01-other-sbc-api-009.md](./r01-other-sbc-api-009.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：系统服务（LicheeRV Dock (D1) · R01-009） |
| [r01-other-sbc-api-010.md](./r01-other-sbc-api-010.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 引脚/功能查询（Jetson Orin Nano · R01-010） |
| [r01-other-sbc-api-011.md](./r01-other-sbc-api-011.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：CAN（shell）（BeagleBone Black · R01-011） |
| [r01-other-sbc-api-012.md](./r01-other-sbc-api-012.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 引脚/功能查询（Orange Pi 5 · R01-012） |
| [r01-other-sbc-api-013.md](./r01-other-sbc-api-013.md) | API 对照 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 输出（shell/libgpiod）（NanoPi R5S · R01-013） |
| [r01-other-sbc-error-001.md](./r01-other-sbc-error-001.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：内核模块 insmod 报 invalid module forma…（BeagleBone Black · R01-001） |
| [r01-other-sbc-error-002.md](./r01-other-sbc-error-002.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：vcgencmd: command not found / get_…（Orange Pi 5 · R01-002） |
| [r01-other-sbc-error-003.md](./r01-other-sbc-error-003.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：串口乱码/无输出（NanoPi R5S · R01-003） |
| [r01-other-sbc-error-004.md](./r01-other-sbc-error-004.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 传输返回 -1 / 数据全 0xFF 或全 0（LicheeRV Dock (D1) · R01-004） |
| [r01-other-sbc-error-005.md](./r01-other-sbc-error-005.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：系统随机重启/掉盘/USB 设备掉线（Jetson Orin Nano · R01-005） |
| [r01-other-sbc-error-006.md](./r01-other-sbc-error-006.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：dtc: command not found / dtoverlay…（BeagleBone Black · R01-006） |
| [r01-other-sbc-error-007.md](./r01-other-sbc-error-007.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：CAN bus-off / 收不到帧（Orange Pi 5 · R01-007） |
| [r01-other-sbc-error-008.md](./r01-other-sbc-error-008.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：rkdeveloptool / sunxi-fel 检测不到设备（NanoPi R5S · R01-008） |
| [r01-other-sbc-error-009.md](./r01-other-sbc-error-009.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C/SPI 外设驱动 probe 失败（LicheeRV Dock (D1) · R01-009） |
| [r01-other-sbc-error-010.md](./r01-other-sbc-error-010.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：i2c-tools 操作后设备异常/总线卡死（Jetson Orin Nano · R01-010） |
| [r01-other-sbc-error-011.md](./r01-other-sbc-error-011.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Unable to open /dev/spidev0.0: No …（BeagleBone Black · R01-011） |
| [r01-other-sbc-error-012.md](./r01-other-sbc-error-012.md) | 错误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：gpioset: error: gpiochip 'gpiochip…（Orange Pi 5 · R01-012） |
| [r01-other-sbc-periph-001.md](./r01-other-sbc-periph-001.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：PWM（BeagleBone Black · R01-001） |
| [r01-other-sbc-periph-002.md](./r01-other-sbc-periph-002.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：内核模块（Orange Pi 5 · R01-002） |
| [r01-other-sbc-periph-003.md](./r01-other-sbc-periph-003.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：PWM（NanoPi R5S · R01-003） |
| [r01-other-sbc-periph-004.md](./r01-other-sbc-periph-004.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI（LicheeRV Dock (D1) · R01-004） |
| [r01-other-sbc-periph-005.md](./r01-other-sbc-periph-005.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：PWM（Jetson Orin Nano · R01-005） |
| [r01-other-sbc-periph-006.md](./r01-other-sbc-periph-006.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：GPIO 字符设备（BeagleBone Black · R01-006） |
| [r01-other-sbc-periph-007.md](./r01-other-sbc-periph-007.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：网络与远程访问（Orange Pi 5 · R01-007） |
| [r01-other-sbc-periph-008.md](./r01-other-sbc-periph-008.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 控制器（NanoPi R5S · R01-008） |
| [r01-other-sbc-periph-009.md](./r01-other-sbc-periph-009.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：交叉编译 / 部署（LicheeRV Dock (D1) · R01-009） |
| [r01-other-sbc-periph-010.md](./r01-other-sbc-periph-010.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：网络与远程访问（Jetson Orin Nano · R01-010） |
| [r01-other-sbc-periph-011.md](./r01-other-sbc-periph-011.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：网络（BeagleBone Black · R01-011） |
| [r01-other-sbc-periph-012.md](./r01-other-sbc-periph-012.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：pinctrl / pinmux（Orange Pi 5 · R01-012） |
| [r01-other-sbc-periph-013.md](./r01-other-sbc-periph-013.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：pinctrl / pinmux（NanoPi R5S · R01-013） |
| [r01-other-sbc-periph-014.md](./r01-other-sbc-periph-014.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：交叉编译/部署（LicheeRV Dock (D1) · R01-014） |
| [r01-other-sbc-periph-015.md](./r01-other-sbc-periph-015.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：硬件监控 / 调试（Jetson Orin Nano · R01-015） |
| [r01-other-sbc-periph-016.md](./r01-other-sbc-periph-016.md) | 外设/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：GPIO 字符设备（BeagleBone Black · R01-016） |
| [r01-other-sbc-pinout-001.md](./r01-other-sbc-pinout-001.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源/复位/按键（BeagleBone Black · R01-001） |
| [r01-other-sbc-pinout-002.md](./r01-other-sbc-pinout-002.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P8_14 / P8_16（Orange Pi 5 · R01-002） |
| [r01-other-sbc-pinout-003.md](./r01-other-sbc-pinout-003.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（NanoPi R5S · R01-003） |
| [r01-other-sbc-pinout-004.md](./r01-other-sbc-pinout-004.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源/复位/按键（LicheeRV Dock (D1) · R01-004） |
| [r01-other-sbc-pinout-005.md](./r01-other-sbc-pinout-005.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson Orin Nano 40-pin（Jetson Orin Nano · R01-005） |
| [r01-other-sbc-pinout-006.md](./r01-other-sbc-pinout-006.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM/定时器资源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（BeagleBone Black · R01-006） |
| [r01-other-sbc-pinout-007.md](./r01-other-sbc-pinout-007.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：摄像头/显示接口（Orange Pi 5 · R01-007） |
| [r01-other-sbc-pinout-008.md](./r01-other-sbc-pinout-008.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson pinmux（NanoPi R5S · R01-008） |
| [r01-other-sbc-pinout-009.md](./r01-other-sbc-pinout-009.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson GPIO09/GPIO12（LicheeRV Dock (D1) · R01-009） |
| [r01-other-sbc-pinout-010.md](./r01-other-sbc-pinout-010.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P9_14（Jetson Orin Nano · R01-010） |
| [r01-other-sbc-pinout-011.md](./r01-other-sbc-pinout-011.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：启动介质（BeagleBone Black · R01-011） |
| [r01-other-sbc-pinout-012.md](./r01-other-sbc-pinout-012.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：GPIO 全局编号（Orange Pi 5 · R01-012） |
| [r01-other-sbc-pinout-013.md](./r01-other-sbc-pinout-013.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson Orin Nano 40-pin（NanoPi R5S · R01-013） |
| [r01-other-sbc-pinout-014.md](./r01-other-sbc-pinout-014.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P8_11（LicheeRV Dock (D1) · R01-014） |
| [r01-other-sbc-pinout-015.md](./r01-other-sbc-pinout-015.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：NanoPi / Orange Pi 排针（Jetson Orin Nano · R01-015） |
| [r01-other-sbc-pinout-016.md](./r01-other-sbc-pinout-016.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson pinmux（BeagleBone Black · R01-016） |
| [r01-other-sbc-pinout-017.md](./r01-other-sbc-pinout-017.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（Orange Pi 5 · R01-017） |
| [r01-other-sbc-pinout-018.md](./r01-other-sbc-pinout-018.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：串口/总线默认引脚（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（NanoPi R5S · R01-018） |
| [r01-other-sbc-pinout-019.md](./r01-other-sbc-pinout-019.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（LicheeRV Dock (D1) · R01-019） |
| [r01-other-sbc-pinout-020.md](./r01-other-sbc-pinout-020.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P8_11（Jetson Orin Nano · R01-020） |
| [r01-other-sbc-pinout-021.md](./r01-other-sbc-pinout-021.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P9_21 / P9_22（BeagleBone Black · R01-021） |
| [r01-other-sbc-pinout-022.md](./r01-other-sbc-pinout-022.md) | 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：串口/总线默认引脚（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（Orange Pi 5 · R01-022） |
| [r01-other-sbc-porting-001.md](./r01-other-sbc-porting-001.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射（BeagleBone Black · R01-001） |
| [r01-other-sbc-porting-002.md](./r01-other-sbc-porting-002.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时（Orange Pi 5 · R01-002） |
| [r01-other-sbc-porting-003.md](./r01-other-sbc-porting-003.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：UART/I2C/SPI 外设（NanoPi R5S · R01-003） |
| [r01-other-sbc-porting-004.md](./r01-other-sbc-porting-004.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：中断与定时器（LicheeRV Dock (D1) · R01-004） |
| [r01-other-sbc-porting-005.md](./r01-other-sbc-porting-005.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ADC/PWM 模拟外设（Jetson Orin Nano · R01-005） |
| [r01-other-sbc-porting-006.md](./r01-other-sbc-porting-006.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：DMA 与缓冲（BeagleBone Black · R01-006） |
| [r01-other-sbc-porting-007.md](./r01-other-sbc-porting-007.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：低功耗与唤醒（Orange Pi 5 · R01-007） |
| [r01-other-sbc-porting-008.md](./r01-other-sbc-porting-008.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护（NanoPi R5S · R01-008） |
| [r01-other-sbc-porting-009.md](./r01-other-sbc-porting-009.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：工具链与烧录（LicheeRV Dock (D1) · R01-009） |
| [r01-other-sbc-porting-010.md](./r01-other-sbc-porting-010.md) | 移植/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：调试/日志与错误码（Jetson Orin Nano · R01-010） |
| [r01-other-sbc-toolchain-001.md](./r01-other-sbc-toolchain-001.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：查看运行时设备树（BeagleBone Black · R01-001） |
| [r01-other-sbc-toolchain-002.md](./r01-other-sbc-toolchain-002.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 回环测试（Orange Pi 5 · R01-002） |
| [r01-other-sbc-toolchain-003.md](./r01-other-sbc-toolchain-003.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 扫描（NanoPi R5S · R01-003） |
| [r01-other-sbc-toolchain-004.md](./r01-other-sbc-toolchain-004.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：树莓派启动/固件更新（LicheeRV Dock (D1) · R01-004） |
| [r01-other-sbc-toolchain-005.md](./r01-other-sbc-toolchain-005.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Linux 内核日志（Jetson Orin Nano · R01-005） |
| [r01-other-sbc-toolchain-006.md](./r01-other-sbc-toolchain-006.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SSH/SCP 传输（BeagleBone Black · R01-006） |
| [r01-other-sbc-toolchain-007.md](./r01-other-sbc-toolchain-007.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Jetson 引脚配置（Orange Pi 5 · R01-007） |
| [r01-other-sbc-toolchain-008.md](./r01-other-sbc-toolchain-008.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：树莓派配置/overlay（NanoPi R5S · R01-008） |
| [r01-other-sbc-toolchain-009.md](./r01-other-sbc-toolchain-009.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：BeagleBone pinmux（LicheeRV Dock (D1) · R01-009） |
| [r01-other-sbc-toolchain-010.md](./r01-other-sbc-toolchain-010.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：树莓派供电/降频状态（Jetson Orin Nano · R01-010） |
| [r01-other-sbc-toolchain-011.md](./r01-other-sbc-toolchain-011.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 配置查看（BeagleBone Black · R01-011） |
| [r01-other-sbc-toolchain-012.md](./r01-other-sbc-toolchain-012.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：模块编译加载（Orange Pi 5 · R01-012） |
| [r01-other-sbc-toolchain-013.md](./r01-other-sbc-toolchain-013.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：查找 GPIO 名（NanoPi R5S · R01-013） |
| [r01-other-sbc-toolchain-014.md](./r01-other-sbc-toolchain-014.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：读取 GPIO（LicheeRV Dock (D1) · R01-014） |
| [r01-other-sbc-toolchain-015.md](./r01-other-sbc-toolchain-015.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：RK 烧录（rkdeveloptool）（Jetson Orin Nano · R01-015） |
| [r01-other-sbc-toolchain-016.md](./r01-other-sbc-toolchain-016.md) | 工具链命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：按树莓派启用 I2C/SPI（BeagleBone Black · R01-016） |
| [r01-other-sbc-wiring-001.md](./r01-other-sbc-wiring-001.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：ST7789/ILI9341 SPI TFT（BeagleBone Black · R01-001） |
| [r01-other-sbc-wiring-002.md](./r01-other-sbc-wiring-002.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：WS2812B 灯带（Orange Pi 5 · R01-002） |
| [r01-other-sbc-wiring-003.md](./r01-other-sbc-wiring-003.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：BME280/BMP280（NanoPi R5S · R01-003） |
| [r01-other-sbc-wiring-004.md](./r01-other-sbc-wiring-004.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：BME280/BMP280（LicheeRV Dock (D1) · R01-004） |
| [r01-other-sbc-wiring-005.md](./r01-other-sbc-wiring-005.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：HDMI/DSI 显示屏（Jetson Orin Nano · R01-005） |
| [r01-other-sbc-wiring-006.md](./r01-other-sbc-wiring-006.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：microSD/USB 存储（BeagleBone Black · R01-006） |
| [r01-other-sbc-wiring-007.md](./r01-other-sbc-wiring-007.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：WS2812B 灯带（Orange Pi 5 · R01-007） |
| [r01-other-sbc-wiring-008.md](./r01-other-sbc-wiring-008.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：旋转编码器/按键（NanoPi R5S · R01-008） |
| [r01-other-sbc-wiring-009.md](./r01-other-sbc-wiring-009.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：HX711 称重（LicheeRV Dock (D1) · R01-009） |
| [r01-other-sbc-wiring-010.md](./r01-other-sbc-wiring-010.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：MCP2515/2518 CAN HAT（Jetson Orin Nano · R01-010） |
| [r01-other-sbc-wiring-011.md](./r01-other-sbc-wiring-011.md) | 模块接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：HDMI/DSI 显示屏（BeagleBone Black · R01-011） |
| [r01-rockchip-api-001.md](./r01-rockchip-api-001.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：GPIO 输出（shell/libgpiod）（Radxa Rock 3A (RK3568) · R01-001） |
| [r01-rockchip-api-002.md](./r01-rockchip-api-002.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：CAN（shell）（Orange Pi 3B (RK3566) · R01-002） |
| [r01-rockchip-api-003.md](./r01-rockchip-api-003.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：网络配置（Rock 5B (RK3588) · R01-003） |
| [r01-rockchip-api-004.md](./r01-rockchip-api-004.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：ADC/IIO 读取（Firefly ITX-3568JQ · R01-004） |
| [r01-rockchip-api-005.md](./r01-rockchip-api-005.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：ADC/IIO 读取（Radxa Rock 3A (RK3568) · R01-005） |
| [r01-rockchip-api-006.md](./r01-rockchip-api-006.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：UART（shell）（Orange Pi 3B (RK3566) · R01-006） |
| [r01-rockchip-api-007.md](./r01-rockchip-api-007.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：GPIO 输出（shell/libgpiod）（Rock 5B (RK3588) · R01-007） |
| [r01-rockchip-api-008.md](./r01-rockchip-api-008.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：系统服务（Firefly ITX-3568JQ · R01-008） |
| [r01-rockchip-api-009.md](./r01-rockchip-api-009.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：I2C（shell）（Radxa Rock 3A (RK3568) · R01-009） |
| [r01-rockchip-api-010.md](./r01-rockchip-api-010.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：UART（shell）（Orange Pi 3B (RK3566) · R01-010） |
| [r01-rockchip-api-011.md](./r01-rockchip-api-011.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：系统服务（Rock 5B (RK3588) · R01-011） |
| [r01-rockchip-api-012.md](./r01-rockchip-api-012.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：SPI（shell）（Firefly ITX-3568JQ · R01-012） |
| [r01-rockchip-api-013.md](./r01-rockchip-api-013.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：设备树 overlay（config.txt）（Radxa Rock 3A (RK3568) · R01-013） |
| [r01-rockchip-api-014.md](./r01-rockchip-api-014.md) | API 对照 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 API 对照速查表：串口调试（Orange Pi 3B (RK3566) · R01-014） |
| [r01-rockchip-error-001.md](./r01-rockchip-error-001.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：SPI 传输返回 -1 / 数据全 0xFF 或全 0（Radxa Rock 3A (RK3568) · R01-001） |
| [r01-rockchip-error-002.md](./r01-rockchip-error-002.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：dtc: command not found / dtoverlay…（Orange Pi 3B (RK3566) · R01-002） |
| [r01-rockchip-error-003.md](./r01-rockchip-error-003.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command not found / gpi…（Rock 5B (RK3588) · R01-003） |
| [r01-rockchip-error-004.md](./r01-rockchip-error-004.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：内核模块 insmod 报 invalid module forma…（Firefly ITX-3568JQ · R01-004） |
| [r01-rockchip-error-005.md](./r01-rockchip-error-005.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：I2C/SPI 外设驱动 probe 失败（Radxa Rock 3A (RK3568) · R01-005） |
| [r01-rockchip-error-006.md](./r01-rockchip-error-006.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：minicom: cannot open /dev/ttyS0: P…（Orange Pi 3B (RK3566) · R01-006） |
| [r01-rockchip-error-007.md](./r01-rockchip-error-007.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：minicom: cannot open /dev/ttyS0: P…（Rock 5B (RK3588) · R01-007） |
| [r01-rockchip-error-008.md](./r01-rockchip-error-008.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：i2c-tools 操作后设备异常/总线卡死（Firefly ITX-3568JQ · R01-008） |
| [r01-rockchip-error-009.md](./r01-rockchip-error-009.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：I2C/SPI 外设驱动 probe 失败（Radxa Rock 3A (RK3568) · R01-009） |
| [r01-rockchip-error-010.md](./r01-rockchip-error-010.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：Permission denied: /dev/i2c-1 / /d…（Orange Pi 3B (RK3566) · R01-010） |
| [r01-rockchip-error-011.md](./r01-rockchip-error-011.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command not found / gpi…（Rock 5B (RK3588) · R01-011） |
| [r01-rockchip-error-012.md](./r01-rockchip-error-012.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统（Firefly ITX-3568JQ · R01-012） |
| [r01-rockchip-error-013.md](./r01-rockchip-error-013.md) | 错误码 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 错误码速查表：i2cdetect 显示大量 UU / 扫描变慢或总线挂死（Radxa Rock 3A (RK3568) · R01-013） |
| [r01-rockchip-periph-001.md](./r01-rockchip-periph-001.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：I2C（Radxa Rock 3A (RK3568) · R01-001） |
| [r01-rockchip-periph-002.md](./r01-rockchip-periph-002.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：启动与固件（Orange Pi 3B (RK3566) · R01-002） |
| [r01-rockchip-periph-003.md](./r01-rockchip-periph-003.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：SPI（Rock 5B (RK3588) · R01-003） |
| [r01-rockchip-periph-004.md](./r01-rockchip-periph-004.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 字符设备（libgpiod）（Firefly ITX-3568JQ · R01-004） |
| [r01-rockchip-periph-005.md](./r01-rockchip-periph-005.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：UART（Radxa Rock 3A (RK3568) · R01-005） |
| [r01-rockchip-periph-006.md](./r01-rockchip-periph-006.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 控制器（Orange Pi 3B (RK3566) · R01-006） |
| [r01-rockchip-periph-007.md](./r01-rockchip-periph-007.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：交叉编译/部署（Rock 5B (RK3588) · R01-007） |
| [r01-rockchip-periph-008.md](./r01-rockchip-periph-008.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：I2C（Firefly ITX-3568JQ · R01-008） |
| [r01-rockchip-periph-009.md](./r01-rockchip-periph-009.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：ADC / IIO（Radxa Rock 3A (RK3568) · R01-009） |
| [r01-rockchip-periph-010.md](./r01-rockchip-periph-010.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：网络与远程访问（Orange Pi 3B (RK3566) · R01-010） |
| [r01-rockchip-periph-011.md](./r01-rockchip-periph-011.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM（Rock 5B (RK3588) · R01-011） |
| [r01-rockchip-periph-012.md](./r01-rockchip-periph-012.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：CAN / SocketCAN（Firefly ITX-3568JQ · R01-012） |
| [r01-rockchip-periph-013.md](./r01-rockchip-periph-013.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：内核模块（Radxa Rock 3A (RK3568) · R01-013） |
| [r01-rockchip-periph-014.md](./r01-rockchip-periph-014.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：USB / 外设热插拔（Orange Pi 3B (RK3566) · R01-014） |
| [r01-rockchip-periph-015.md](./r01-rockchip-periph-015.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 字符设备（libgpiod）（Rock 5B (RK3588) · R01-015） |
| [r01-rockchip-periph-016.md](./r01-rockchip-periph-016.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：网络（Firefly ITX-3568JQ · R01-016） |
| [r01-rockchip-periph-017.md](./r01-rockchip-periph-017.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：ADC / IIO（Radxa Rock 3A (RK3568) · R01-017） |
| [r01-rockchip-periph-018.md](./r01-rockchip-periph-018.md) | 外设/寄存器 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 外设/寄存器速查表：系统服务 / 日志（Orange Pi 3B (RK3566) · R01-018） |
| [r01-rockchip-pinout-001.md](./r01-rockchip-pinout-001.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：PWM/定时器资源（RK3568/RK3566/RK3588）（Radxa Rock 3A (RK3568) · R01-001） |
| [r01-rockchip-pinout-002.md](./r01-rockchip-pinout-002.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK3566/RK3588）（Orange Pi 3B (RK3566) · R01-002） |
| [r01-rockchip-pinout-003.md](./r01-rockchip-pinout-003.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：GPIO 电源域（Rock 5B (RK3588) · R01-003） |
| [r01-rockchip-pinout-004.md](./r01-rockchip-pinout-004.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：GPIO3_A0–GPIO3_A7（Firefly ITX-3568JQ · R01-004） |
| [r01-rockchip-pinout-005.md](./r01-rockchip-pinout-005.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：SARADC_IN0–INx（Radxa Rock 3A (RK3568) · R01-005） |
| [r01-rockchip-pinout-006.md](./r01-rockchip-pinout-006.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：40-pin 排针（Orange Pi 3B (RK3566) · R01-006） |
| [r01-rockchip-pinout-007.md](./r01-rockchip-pinout-007.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：eMMC / SPI NOR（Rock 5B (RK3588) · R01-007） |
| [r01-rockchip-pinout-008.md](./r01-rockchip-pinout-008.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：UART3 / UART5（Firefly ITX-3568JQ · R01-008） |
| [r01-rockchip-pinout-009.md](./r01-rockchip-pinout-009.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：PWM0–PWMx（Radxa Rock 3A (RK3568) · R01-009） |
| [r01-rockchip-pinout-010.md](./r01-rockchip-pinout-010.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK3566/RK3588）（Orange Pi 3B (RK3566) · R01-010） |
| [r01-rockchip-pinout-011.md](./r01-rockchip-pinout-011.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）（Rock 5B (RK3588) · R01-011） |
| [r01-rockchip-pinout-012.md](./r01-rockchip-pinout-012.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：引脚分配与 strapping 检查（RK3568/RK3566/RK3588）（Firefly ITX-3568JQ · R01-012） |
| [r01-rockchip-pinout-013.md](./r01-rockchip-pinout-013.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：3.3V 逻辑（Radxa Rock 3A (RK3568) · R01-013） |
| [r01-rockchip-pinout-014.md](./r01-rockchip-pinout-014.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：UART2_TX / RX（Orange Pi 3B (RK3566) · R01-014） |
| [r01-rockchip-pinout-015.md](./r01-rockchip-pinout-015.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：eMMC / SPI NOR（Rock 5B (RK3588) · R01-015） |
| [r01-rockchip-pinout-016.md](./r01-rockchip-pinout-016.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：UART2_TX / RX（Firefly ITX-3568JQ · R01-016） |
| [r01-rockchip-pinout-017.md](./r01-rockchip-pinout-017.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：PWM1–PWMx（Radxa Rock 3A (RK3568) · R01-017） |
| [r01-rockchip-pinout-018.md](./r01-rockchip-pinout-018.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：PWM/定时器资源（RK3568/RK3566/RK3588）（Orange Pi 3B (RK3566) · R01-018） |
| [r01-rockchip-pinout-019.md](./r01-rockchip-pinout-019.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：SARADC_IN0–INx（Rock 5B (RK3588) · R01-019） |
| [r01-rockchip-pinout-020.md](./r01-rockchip-pinout-020.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：引脚分配与 strapping 检查（RK3568/RK3566/RK3588）（Firefly ITX-3568JQ · R01-020） |
| [r01-rockchip-pinout-021.md](./r01-rockchip-pinout-021.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：GPIO1_A0–GPIO1_D7（Radxa Rock 3A (RK3568) · R01-021） |
| [r01-rockchip-pinout-022.md](./r01-rockchip-pinout-022.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：ADC/模拟输入（RK3568/RK3566/RK3588）（Orange Pi 3B (RK3566) · R01-022） |
| [r01-rockchip-pinout-023.md](./r01-rockchip-pinout-023.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：I2C2_SDA / I2C2_SCL（Rock 5B (RK3588) · R01-023） |
| [r01-rockchip-pinout-024.md](./r01-rockchip-pinout-024.md) | 引脚映射 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 引脚映射速查表：电源与复位（Firefly ITX-3568JQ · R01-024） |
| [r01-rockchip-porting-001.md](./r01-rockchip-porting-001.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：GPIO 与引脚映射（Radxa Rock 3A (RK3568) · R01-001） |
| [r01-rockchip-porting-002.md](./r01-rockchip-porting-002.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时（Orange Pi 3B (RK3566) · R01-002） |
| [r01-rockchip-porting-003.md](./r01-rockchip-porting-003.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：UART/I2C/SPI 外设（Rock 5B (RK3588) · R01-003） |
| [r01-rockchip-porting-004.md](./r01-rockchip-porting-004.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：中断与定时器（Firefly ITX-3568JQ · R01-004） |
| [r01-rockchip-porting-005.md](./r01-rockchip-porting-005.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：ADC/PWM 模拟外设（Radxa Rock 3A (RK3568) · R01-005） |
| [r01-rockchip-porting-006.md](./r01-rockchip-porting-006.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：DMA 与缓冲（Orange Pi 3B (RK3566) · R01-006） |
| [r01-rockchip-porting-007.md](./r01-rockchip-porting-007.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：低功耗与唤醒（Rock 5B (RK3588) · R01-007） |
| [r01-rockchip-porting-008.md](./r01-rockchip-porting-008.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护（Firefly ITX-3568JQ · R01-008） |
| [r01-rockchip-porting-009.md](./r01-rockchip-porting-009.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：工具链与烧录（Radxa Rock 3A (RK3568) · R01-009） |
| [r01-rockchip-porting-010.md](./r01-rockchip-porting-010.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：调试/日志与错误码（Orange Pi 3B (RK3566) · R01-010） |
| [r01-rockchip-porting-011.md](./r01-rockchip-porting-011.md) | 移植/验证 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：回归验证清单（Rock 5B (RK3588) · R01-011） |
| [r01-rockchip-toolchain-001.md](./r01-rockchip-toolchain-001.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：CAN 总线上线（Radxa Rock 3A (RK3568) · R01-001） |
| [r01-rockchip-toolchain-002.md](./r01-rockchip-toolchain-002.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 扫描（Orange Pi 3B (RK3566) · R01-002） |
| [r01-rockchip-toolchain-003.md](./r01-rockchip-toolchain-003.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：读取 GPIO（Rock 5B (RK3588) · R01-003） |
| [r01-rockchip-toolchain-004.md](./r01-rockchip-toolchain-004.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：全志 FEL 工具（Firefly ITX-3568JQ · R01-004） |
| [r01-rockchip-toolchain-005.md](./r01-rockchip-toolchain-005.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：树莓派供电/降频状态（Radxa Rock 3A (RK3568) · R01-005） |
| [r01-rockchip-toolchain-006.md](./r01-rockchip-toolchain-006.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：树莓派配置/overlay（Orange Pi 3B (RK3566) · R01-006） |
| [r01-rockchip-toolchain-007.md](./r01-rockchip-toolchain-007.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：查看运行时设备树（Rock 5B (RK3588) · R01-007） |
| [r01-rockchip-toolchain-008.md](./r01-rockchip-toolchain-008.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：SPI 回环测试（Firefly ITX-3568JQ · R01-008） |
| [r01-rockchip-toolchain-009.md](./r01-rockchip-toolchain-009.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：树莓派配置/overlay（Radxa Rock 3A (RK3568) · R01-009） |
| [r01-rockchip-toolchain-010.md](./r01-rockchip-toolchain-010.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：BeagleBone pinmux（Orange Pi 3B (RK3566) · R01-010） |
| [r01-rockchip-toolchain-011.md](./r01-rockchip-toolchain-011.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 扫描（Rock 5B (RK3588) · R01-011） |
| [r01-rockchip-toolchain-012.md](./r01-rockchip-toolchain-012.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：Linux 内核日志（Firefly ITX-3568JQ · R01-012） |
| [r01-rockchip-toolchain-013.md](./r01-rockchip-toolchain-013.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：全志 FEL 工具（Radxa Rock 3A (RK3568) · R01-013） |
| [r01-rockchip-toolchain-014.md](./r01-rockchip-toolchain-014.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：查看运行时设备树（Orange Pi 3B (RK3566) · R01-014） |
| [r01-rockchip-toolchain-015.md](./r01-rockchip-toolchain-015.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：串口配置/监控（Rock 5B (RK3588) · R01-015） |
| [r01-rockchip-toolchain-016.md](./r01-rockchip-toolchain-016.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：GPIO 总览（Firefly ITX-3568JQ · R01-016） |
| [r01-rockchip-toolchain-017.md](./r01-rockchip-toolchain-017.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：SSH/SCP 传输（Radxa Rock 3A (RK3568) · R01-017） |
| [r01-rockchip-toolchain-018.md](./r01-rockchip-toolchain-018.md) | 工具链命令 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 工具链命令速查表：BeagleBone pinmux（Orange Pi 3B (RK3566) · R01-018） |
| [r01-rockchip-wiring-001.md](./r01-rockchip-wiring-001.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：HX711 称重（Radxa Rock 3A (RK3568) · R01-001） |
| [r01-rockchip-wiring-002.md](./r01-rockchip-wiring-002.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：GPS NEO-6M（Orange Pi 3B (RK3566) · R01-002） |
| [r01-rockchip-wiring-003.md](./r01-rockchip-wiring-003.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：GPS NEO-6M（Rock 5B (RK3588) · R01-003） |
| [r01-rockchip-wiring-004.md](./r01-rockchip-wiring-004.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：MCP2515/2518 CAN HAT（Firefly ITX-3568JQ · R01-004） |
| [r01-rockchip-wiring-005.md](./r01-rockchip-wiring-005.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：DHT22/DHT11（Radxa Rock 3A (RK3568) · R01-005） |
| [r01-rockchip-wiring-006.md](./r01-rockchip-wiring-006.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：DHT22/DHT11（Orange Pi 3B (RK3566) · R01-006） |
| [r01-rockchip-wiring-007.md](./r01-rockchip-wiring-007.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：旋转编码器/按键（Rock 5B (RK3588) · R01-007） |
| [r01-rockchip-wiring-008.md](./r01-rockchip-wiring-008.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：NRF24L01+/LoRa（SPI）（Firefly ITX-3568JQ · R01-008） |
| [r01-rockchip-wiring-009.md](./r01-rockchip-wiring-009.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：BME280/BMP280（Radxa Rock 3A (RK3568) · R01-009） |
| [r01-rockchip-wiring-010.md](./r01-rockchip-wiring-010.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：ST7789/ILI9341 SPI TFT（Orange Pi 3B (RK3566) · R01-010） |
| [r01-rockchip-wiring-011.md](./r01-rockchip-wiring-011.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：MPU6050（Rock 5B (RK3588) · R01-011） |
| [r01-rockchip-wiring-012.md](./r01-rockchip-wiring-012.md) | 模块接线 | RK3568/RK3566/RK3588 | RK3568/RK3566/RK3588 模块接线速查表：I2S 音频 codec/功放（Firefly ITX-3568JQ · R01-012） |
| [r01-rpi-api-001.md](./r01-rpi-api-001.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：固件/启动配置（Raspberry Pi 3B+ · R01-001） |
| [r01-rpi-api-002.md](./r01-rpi-api-002.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：GPIO 中断/事件（libgpiod）（Raspberry Pi 4B (4/8GB) · R01-002） |
| [r01-rpi-api-003.md](./r01-rpi-api-003.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：UART（shell）（Raspberry Pi 5 (4/8GB) · R01-003） |
| [r01-rpi-api-004.md](./r01-rpi-api-004.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：本机编译/打包（Raspberry Pi Zero 2 W · R01-004） |
| [r01-rpi-api-005.md](./r01-rpi-api-005.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：GPIO 引脚/功能查询（Raspberry Pi Zero W · R01-005） |
| [r01-rpi-api-006.md](./r01-rpi-api-006.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：网络配置（Raspberry Pi 3B+ · R01-006） |
| [r01-rpi-api-007.md](./r01-rpi-api-007.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：I2C（shell）（Raspberry Pi 4B (4/8GB) · R01-007） |
| [r01-rpi-api-008.md](./r01-rpi-api-008.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：串口调试（Raspberry Pi 5 (4/8GB) · R01-008） |
| [r01-rpi-api-009.md](./r01-rpi-api-009.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：用户/权限管理（Raspberry Pi Zero 2 W · R01-009） |
| [r01-rpi-api-010.md](./r01-rpi-api-010.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：CAN（shell）（Raspberry Pi Zero W · R01-010） |
| [r01-rpi-api-011.md](./r01-rpi-api-011.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：UART/串口（termios vs pyserial）（Raspberry Pi 3B+ · R01-011） |
| [r01-rpi-api-012.md](./r01-rpi-api-012.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：UART/串口（termios vs pyserial）（Raspberry Pi 4B (4/8GB) · R01-012） |
| [r01-rpi-api-013.md](./r01-rpi-api-013.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：ADC/IIO 读取（Raspberry Pi 5 (4/8GB) · R01-013） |
| [r01-rpi-api-014.md](./r01-rpi-api-014.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：UART（shell）（Raspberry Pi Zero 2 W · R01-014） |
| [r01-rpi-api-015.md](./r01-rpi-api-015.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：网络配置（Raspberry Pi Zero W · R01-015） |
| [r01-rpi-api-016.md](./r01-rpi-api-016.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：UART/串口（termios vs pyserial）（Raspberry Pi 3B+ · R01-016） |
| [r01-rpi-api-017.md](./r01-rpi-api-017.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：CAN（shell）（Raspberry Pi 4B (4/8GB) · R01-017） |
| [r01-rpi-api-018.md](./r01-rpi-api-018.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：固件/启动配置（Raspberry Pi 5 (4/8GB) · R01-018） |
| [r01-rpi-api-019.md](./r01-rpi-api-019.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：SPI 传输（spidev_test vs spidev 库）（Raspberry Pi Zero 2 W · R01-019） |
| [r01-rpi-api-020.md](./r01-rpi-api-020.md) | API 对照 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero API 对照速查表：ADC/IIO 读取（Raspberry Pi Zero W · R01-020） |
| [r01-rpi-error-001.md](./r01-rpi-error-001.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：i2c transfer failed: Remote I/O er…（Raspberry Pi 3B+ · R01-001） |
| [r01-rpi-error-002.md](./r01-rpi-error-002.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：Permission denied: /dev/i2c-1 / /d…（Raspberry Pi 4B (4/8GB) · R01-002） |
| [r01-rpi-error-003.md](./r01-rpi-error-003.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：gpioset/gpioget: unknown option / …（Raspberry Pi 5 (4/8GB) · R01-003） |
| [r01-rpi-error-004.md](./r01-rpi-error-004.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统（Raspberry Pi Zero 2 W · R01-004） |
| [r01-rpi-error-005.md](./r01-rpi-error-005.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：Permission denied: /dev/i2c-1 / /d…（Raspberry Pi Zero W · R01-005） |
| [r01-rpi-error-006.md](./r01-rpi-error-006.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：dtc: command not found / dtoverlay…（Raspberry Pi 3B+ · R01-006） |
| [r01-rpi-error-007.md](./r01-rpi-error-007.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：minicom: cannot open /dev/ttyS0: P…（Raspberry Pi 4B (4/8GB) · R01-007） |
| [r01-rpi-error-008.md](./r01-rpi-error-008.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：SPI 传输返回 -1 / 数据全 0xFF 或全 0（Raspberry Pi 5 (4/8GB) · R01-008） |
| [r01-rpi-error-009.md](./r01-rpi-error-009.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：树莓派 SSH 无法连接/首次启动无网络（Raspberry Pi Zero 2 W · R01-009） |
| [r01-rpi-error-010.md](./r01-rpi-error-010.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：内核模块 insmod 报 invalid module forma…（Raspberry Pi Zero W · R01-010） |
| [r01-rpi-error-011.md](./r01-rpi-error-011.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：can0: error -ENODEV / ip link set …（Raspberry Pi 3B+ · R01-011） |
| [r01-rpi-error-012.md](./r01-rpi-error-012.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：交叉编译/运行报 Exec format error / GLIBC…（Raspberry Pi 4B (4/8GB) · R01-012） |
| [r01-rpi-error-013.md](./r01-rpi-error-013.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：Unable to open /dev/spidev0.0: No …（Raspberry Pi 5 (4/8GB) · R01-013） |
| [r01-rpi-error-014.md](./r01-rpi-error-014.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：Unable to open /dev/spidev0.0: No …（Raspberry Pi Zero 2 W · R01-014） |
| [r01-rpi-error-015.md](./r01-rpi-error-015.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：can0: error -ENODEV / ip link set …（Raspberry Pi Zero W · R01-015） |
| [r01-rpi-error-016.md](./r01-rpi-error-016.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：rkdeveloptool / sunxi-fel 检测不到设备（Raspberry Pi 3B+ · R01-016） |
| [r01-rpi-error-017.md](./r01-rpi-error-017.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：Permission denied: /dev/i2c-1 / /d…（Raspberry Pi 4B (4/8GB) · R01-017） |
| [r01-rpi-error-018.md](./r01-rpi-error-018.md) | 错误码 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 错误码速查表：dtc: command not found / dtoverlay…（Raspberry Pi 5 (4/8GB) · R01-018） |
| [r01-rpi-periph-001.md](./r01-rpi-periph-001.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：DMA（Raspberry Pi 3B+ · R01-001） |
| [r01-rpi-periph-002.md](./r01-rpi-periph-002.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：存储与启动（Raspberry Pi 4B (4/8GB) · R01-002） |
| [r01-rpi-periph-003.md](./r01-rpi-periph-003.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：系统服务 / 日志（Raspberry Pi 5 (4/8GB) · R01-003） |
| [r01-rpi-periph-004.md](./r01-rpi-periph-004.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：ADC / IIO（Raspberry Pi Zero 2 W · R01-004） |
| [r01-rpi-periph-005.md](./r01-rpi-periph-005.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：硬件监控 / 调试（Raspberry Pi Zero W · R01-005） |
| [r01-rpi-periph-006.md](./r01-rpi-periph-006.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi 3B+ · R01-006） |
| [r01-rpi-periph-007.md](./r01-rpi-periph-007.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：网络（Raspberry Pi 4B (4/8GB) · R01-007） |
| [r01-rpi-periph-008.md](./r01-rpi-periph-008.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：音频 / 显示 / 摄像头（Raspberry Pi 5 (4/8GB) · R01-008） |
| [r01-rpi-periph-009.md](./r01-rpi-periph-009.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：GPIO 字符设备（Raspberry Pi Zero 2 W · R01-009） |
| [r01-rpi-periph-010.md](./r01-rpi-periph-010.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：DMA（Raspberry Pi Zero W · R01-010） |
| [r01-rpi-periph-011.md](./r01-rpi-periph-011.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：网络（Raspberry Pi 3B+ · R01-011） |
| [r01-rpi-periph-012.md](./r01-rpi-periph-012.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：网络（Raspberry Pi 4B (4/8GB) · R01-012） |
| [r01-rpi-periph-013.md](./r01-rpi-periph-013.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：内核模块（Raspberry Pi 5 (4/8GB) · R01-013） |
| [r01-rpi-periph-014.md](./r01-rpi-periph-014.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：GPIO 字符设备（Raspberry Pi Zero 2 W · R01-014） |
| [r01-rpi-periph-015.md](./r01-rpi-periph-015.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：XIP / QSPI Flash（Raspberry Pi Zero W · R01-015） |
| [r01-rpi-periph-016.md](./r01-rpi-periph-016.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：内核模块（Raspberry Pi 3B+ · R01-016） |
| [r01-rpi-periph-017.md](./r01-rpi-periph-017.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：设备树 DT / Overlay（Raspberry Pi 4B (4/8GB) · R01-017） |
| [r01-rpi-periph-018.md](./r01-rpi-periph-018.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：SIO / 双核（Raspberry Pi 5 (4/8GB) · R01-018） |
| [r01-rpi-periph-019.md](./r01-rpi-periph-019.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi Zero 2 W · R01-019） |
| [r01-rpi-periph-020.md](./r01-rpi-periph-020.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi Zero W · R01-020） |
| [r01-rpi-periph-021.md](./r01-rpi-periph-021.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：网络（Raspberry Pi 3B+ · R01-021） |
| [r01-rpi-periph-022.md](./r01-rpi-periph-022.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制器（Raspberry Pi 4B (4/8GB) · R01-022） |
| [r01-rpi-periph-023.md](./r01-rpi-periph-023.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：pinctrl / pinmux（Raspberry Pi 5 (4/8GB) · R01-023） |
| [r01-rpi-periph-024.md](./r01-rpi-periph-024.md) | 外设/寄存器 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN / SocketCAN（Raspberry Pi Zero 2 W · R01-024） |
| [r01-rpi-pinout-001.md](./r01-rpi-pinout-001.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：低功耗/唤醒（树莓派 3/4/5/Zero）（Raspberry Pi 3B+ · R01-001） |
| [r01-rpi-pinout-002.md](./r01-rpi-pinout-002.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM/存储占用（树莓派 3/4/5/Zero）（Raspberry Pi 4B (4/8GB) · R01-002） |
| [r01-rpi-pinout-003.md](./r01-rpi-pinout-003.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO18 (pin 12)（Raspberry Pi 5 (4/8GB) · R01-003） |
| [r01-rpi-pinout-004.md](./r01-rpi-pinout-004.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry Pi Zero 2 W · R01-004） |
| [r01-rpi-pinout-005.md](./r01-rpi-pinout-005.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO0/GPIO1 (pin 27/28)（Raspberry Pi Zero W · R01-005） |
| [r01-rpi-pinout-006.md](./r01-rpi-pinout-006.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：低功耗/唤醒（树莓派 3/4/5/Zero）（Raspberry Pi 3B+ · R01-006） |
| [r01-rpi-pinout-007.md](./r01-rpi-pinout-007.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO11 (pin 23)（Raspberry Pi 4B (4/8GB) · R01-007） |
| [r01-rpi-pinout-008.md](./r01-rpi-pinout-008.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO0/GPIO1 (pin 27/28)（Raspberry Pi 5 (4/8GB) · R01-008） |
| [r01-rpi-pinout-009.md](./r01-rpi-pinout-009.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO14 (pin 8)（Raspberry Pi Zero 2 W · R01-009） |
| [r01-rpi-pinout-010.md](./r01-rpi-pinout-010.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO19 (pin 35)（Raspberry Pi Zero W · R01-010） |
| [r01-rpi-pinout-011.md](./r01-rpi-pinout-011.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：ADC/模拟输入（树莓派 3/4/5/Zero）（Raspberry Pi 3B+ · R01-011） |
| [r01-rpi-pinout-012.md](./r01-rpi-pinout-012.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO7 (pin 26)（Raspberry Pi 4B (4/8GB) · R01-012） |
| [r01-rpi-pinout-013.md](./r01-rpi-pinout-013.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM/存储占用（树莓派 3/4/5/Zero）（Raspberry Pi 5 (4/8GB) · R01-013） |
| [r01-rpi-pinout-014.md](./r01-rpi-pinout-014.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO17 (pin 11)（Raspberry Pi Zero 2 W · R01-014） |
| [r01-rpi-pinout-015.md](./r01-rpi-pinout-015.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO7 (pin 26)（Raspberry Pi Zero W · R01-015） |
| [r01-rpi-pinout-016.md](./r01-rpi-pinout-016.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：3V3 / 5V / GND（Raspberry Pi 3B+ · R01-016） |
| [r01-rpi-pinout-017.md](./r01-rpi-pinout-017.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO10 (pin 19)（Raspberry Pi 4B (4/8GB) · R01-017） |
| [r01-rpi-pinout-018.md](./r01-rpi-pinout-018.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：电源与去耦（树莓派 3/4/5/Zero）（Raspberry Pi 5 (4/8GB) · R01-018） |
| [r01-rpi-pinout-019.md](./r01-rpi-pinout-019.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO10 (pin 19)（Raspberry Pi Zero 2 W · R01-019） |
| [r01-rpi-pinout-020.md](./r01-rpi-pinout-020.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO15 (pin 10)（Raspberry Pi Zero W · R01-020） |
| [r01-rpi-pinout-021.md](./r01-rpi-pinout-021.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO5 (pin 29)（Raspberry Pi 3B+ · R01-021） |
| [r01-rpi-pinout-022.md](./r01-rpi-pinout-022.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：下载与调试接口（树莓派 3/4/5/Zero）（Raspberry Pi 4B (4/8GB) · R01-022） |
| [r01-rpi-pinout-023.md](./r01-rpi-pinout-023.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry Pi 5 (4/8GB) · R01-023） |
| [r01-rpi-pinout-024.md](./r01-rpi-pinout-024.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO6 (pin 31)（Raspberry Pi Zero 2 W · R01-024） |
| [r01-rpi-pinout-025.md](./r01-rpi-pinout-025.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：Pi 5 特有（Raspberry Pi Zero W · R01-025） |
| [r01-rpi-pinout-026.md](./r01-rpi-pinout-026.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO9 (pin 21)（Raspberry Pi 3B+ · R01-026） |
| [r01-rpi-pinout-027.md](./r01-rpi-pinout-027.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO18 (pin 12)（Raspberry Pi 4B (4/8GB) · R01-027） |
| [r01-rpi-pinout-028.md](./r01-rpi-pinout-028.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：3V3 / 5V / GND（Raspberry Pi 5 (4/8GB) · R01-028） |
| [r01-rpi-pinout-029.md](./r01-rpi-pinout-029.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO21 (pin 40)（Raspberry Pi Zero 2 W · R01-029） |
| [r01-rpi-pinout-030.md](./r01-rpi-pinout-030.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO3 (pin 5)（Raspberry Pi Zero W · R01-030） |
| [r01-rpi-pinout-031.md](./r01-rpi-pinout-031.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO14 (pin 8)（Raspberry Pi 3B+ · R01-031） |
| [r01-rpi-pinout-032.md](./r01-rpi-pinout-032.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO5 (pin 29)（Raspberry Pi 4B (4/8GB) · R01-032） |
| [r01-rpi-pinout-033.md](./r01-rpi-pinout-033.md) | 引脚映射 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO13 (pin 33)（Raspberry Pi 5 (4/8GB) · R01-033） |
| [r01-rpi-porting-001.md](./r01-rpi-porting-001.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射（Raspberry Pi 3B+ · R01-001） |
| [r01-rpi-porting-002.md](./r01-rpi-porting-002.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时（Raspberry Pi 4B (4/8GB) · R01-002） |
| [r01-rpi-porting-003.md](./r01-rpi-porting-003.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：UART/I2C/SPI 外设（Raspberry Pi 5 (4/8GB) · R01-003） |
| [r01-rpi-porting-004.md](./r01-rpi-porting-004.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：中断与定时器（Raspberry Pi Zero 2 W · R01-004） |
| [r01-rpi-porting-005.md](./r01-rpi-porting-005.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ADC/PWM 模拟外设（Raspberry Pi Zero W · R01-005） |
| [r01-rpi-porting-006.md](./r01-rpi-porting-006.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：DMA 与缓冲（Raspberry Pi 3B+ · R01-006） |
| [r01-rpi-porting-007.md](./r01-rpi-porting-007.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：低功耗与唤醒（Raspberry Pi 4B (4/8GB) · R01-007） |
| [r01-rpi-porting-008.md](./r01-rpi-porting-008.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护（Raspberry Pi 5 (4/8GB) · R01-008） |
| [r01-rpi-porting-009.md](./r01-rpi-porting-009.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：工具链与烧录（Raspberry Pi Zero 2 W · R01-009） |
| [r01-rpi-porting-010.md](./r01-rpi-porting-010.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：调试/日志与错误码（Raspberry Pi Zero W · R01-010） |
| [r01-rpi-porting-011.md](./r01-rpi-porting-011.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：回归验证清单（Raspberry Pi 3B+ · R01-011） |
| [r01-rpi-porting-012.md](./r01-rpi-porting-012.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：量产与恢复路径（Raspberry Pi 4B (4/8GB) · R01-012） |
| [r01-rpi-porting-013.md](./r01-rpi-porting-013.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射（Raspberry Pi 5 (4/8GB) · R01-013） |
| [r01-rpi-porting-014.md](./r01-rpi-porting-014.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时（Raspberry Pi Zero 2 W · R01-014） |
| [r01-rpi-porting-015.md](./r01-rpi-porting-015.md) | 移植/验证 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：UART/I2C/SPI 外设（Raspberry Pi Zero W · R01-015） |
| [r01-rpi-toolchain-001.md](./r01-rpi-toolchain-001.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi 3B+ · R01-001） |
| [r01-rpi-toolchain-002.md](./r01-rpi-toolchain-002.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：libgpiod 版本/引脚（Raspberry Pi 4B (4/8GB) · R01-002） |
| [r01-rpi-toolchain-003.md](./r01-rpi-toolchain-003.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：I2C 扫描（Raspberry Pi 5 (4/8GB) · R01-003） |
| [r01-rpi-toolchain-004.md](./r01-rpi-toolchain-004.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：Linux 内核日志（Raspberry Pi Zero 2 W · R01-004） |
| [r01-rpi-toolchain-005.md](./r01-rpi-toolchain-005.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：SSH/SCP 传输（Raspberry Pi Zero W · R01-005） |
| [r01-rpi-toolchain-006.md](./r01-rpi-toolchain-006.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：按树莓派启用 I2C/SPI（Raspberry Pi 3B+ · R01-006） |
| [r01-rpi-toolchain-007.md](./r01-rpi-toolchain-007.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：SSH/SCP 传输（Raspberry Pi 4B (4/8GB) · R01-007） |
| [r01-rpi-toolchain-008.md](./r01-rpi-toolchain-008.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：树莓派配置/overlay（Raspberry Pi 5 (4/8GB) · R01-008） |
| [r01-rpi-toolchain-009.md](./r01-rpi-toolchain-009.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：SPI 配置查看（Raspberry Pi Zero 2 W · R01-009） |
| [r01-rpi-toolchain-010.md](./r01-rpi-toolchain-010.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi Zero W · R01-010） |
| [r01-rpi-toolchain-011.md](./r01-rpi-toolchain-011.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：按树莓派启用 I2C/SPI（Raspberry Pi 3B+ · R01-011） |
| [r01-rpi-toolchain-012.md](./r01-rpi-toolchain-012.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：RK 烧录（rkdeveloptool）（Raspberry Pi 4B (4/8GB) · R01-012） |
| [r01-rpi-toolchain-013.md](./r01-rpi-toolchain-013.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi 5 (4/8GB) · R01-013） |
| [r01-rpi-toolchain-014.md](./r01-rpi-toolchain-014.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：树莓派设备树反编译（Raspberry Pi Zero 2 W · R01-014） |
| [r01-rpi-toolchain-015.md](./r01-rpi-toolchain-015.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：SPI 配置查看（Raspberry Pi Zero W · R01-015） |
| [r01-rpi-toolchain-016.md](./r01-rpi-toolchain-016.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：树莓派设备树反编译（Raspberry Pi 3B+ · R01-016） |
| [r01-rpi-toolchain-017.md](./r01-rpi-toolchain-017.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：发送 CAN 帧（Raspberry Pi 4B (4/8GB) · R01-017） |
| [r01-rpi-toolchain-018.md](./r01-rpi-toolchain-018.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：RK 烧录（rkdeveloptool）（Raspberry Pi 5 (4/8GB) · R01-018） |
| [r01-rpi-toolchain-019.md](./r01-rpi-toolchain-019.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：树莓派 UART 释放 console（Raspberry Pi Zero 2 W · R01-019） |
| [r01-rpi-toolchain-020.md](./r01-rpi-toolchain-020.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：交叉编译（Raspberry Pi Zero W · R01-020） |
| [r01-rpi-toolchain-021.md](./r01-rpi-toolchain-021.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：Jetson 引脚配置（Raspberry Pi 3B+ · R01-021） |
| [r01-rpi-toolchain-022.md](./r01-rpi-toolchain-022.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：BeagleBone pinmux（Raspberry Pi 4B (4/8GB) · R01-022） |
| [r01-rpi-toolchain-023.md](./r01-rpi-toolchain-023.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：Jetson 引脚配置（Raspberry Pi 5 (4/8GB) · R01-023） |
| [r01-rpi-toolchain-024.md](./r01-rpi-toolchain-024.md) | 工具链命令 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi Zero 2 W · R01-024） |
| [r01-rpi-wiring-001.md](./r01-rpi-wiring-001.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：旋转编码器/按键（Raspberry Pi 3B+ · R01-001） |
| [r01-rpi-wiring-002.md](./r01-rpi-wiring-002.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：I2C OLED SSD1306（Raspberry Pi 4B (4/8GB) · R01-002） |
| [r01-rpi-wiring-003.md](./r01-rpi-wiring-003.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：microSD/USB 存储（Raspberry Pi 5 (4/8GB) · R01-003） |
| [r01-rpi-wiring-004.md](./r01-rpi-wiring-004.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：HC-SR04（Raspberry Pi Zero 2 W · R01-004） |
| [r01-rpi-wiring-005.md](./r01-rpi-wiring-005.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：HC-SR04（Raspberry Pi Zero W · R01-005） |
| [r01-rpi-wiring-006.md](./r01-rpi-wiring-006.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：继电器模块（Raspberry Pi 3B+ · R01-006） |
| [r01-rpi-wiring-007.md](./r01-rpi-wiring-007.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：ST7789/ILI9341 SPI TFT（Raspberry Pi 4B (4/8GB) · R01-007） |
| [r01-rpi-wiring-008.md](./r01-rpi-wiring-008.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：HC-SR04（Raspberry Pi 5 (4/8GB) · R01-008） |
| [r01-rpi-wiring-009.md](./r01-rpi-wiring-009.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：GPS NEO-6M（Raspberry Pi Zero 2 W · R01-009） |
| [r01-rpi-wiring-010.md](./r01-rpi-wiring-010.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：旋转编码器/按键（Raspberry Pi Zero W · R01-010） |
| [r01-rpi-wiring-011.md](./r01-rpi-wiring-011.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：MCP2515/2518 CAN HAT（Raspberry Pi 3B+ · R01-011） |
| [r01-rpi-wiring-012.md](./r01-rpi-wiring-012.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：USB 摄像头/CSI 摄像头（Raspberry Pi 4B (4/8GB) · R01-012） |
| [r01-rpi-wiring-013.md](./r01-rpi-wiring-013.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：I2C OLED SSD1306（Raspberry Pi 5 (4/8GB) · R01-013） |
| [r01-rpi-wiring-014.md](./r01-rpi-wiring-014.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：MCP2515/2518 CAN HAT（Raspberry Pi Zero 2 W · R01-014） |
| [r01-rpi-wiring-015.md](./r01-rpi-wiring-015.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：I2C OLED SSD1306（Raspberry Pi Zero W · R01-015） |
| [r01-rpi-wiring-016.md](./r01-rpi-wiring-016.md) | 模块接线 | 树莓派 3/4/5/Zero | 树莓派 3/4/5/Zero 模块接线速查表：SG90/MG996R 舵机（Raspberry Pi 3B+ · R01-016） |

## 相关入口

- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
<!-- R02-INDEX-BEGIN -->

# R02 速查表（GPIO / 中断 / 定时器 / PWM / 低功耗）

> 本组 R02 新增 500 张速查表（与 R01 不重复，R01 仍保留在上方）；涵盖 5 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R02 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rpi | 150 | 引脚映射 33、外设/寄存器 24、模块接线 16、工具链命令 24、错误码 18、API 对照 20、移植/验证 15 |
| rockchip | 110 | 引脚映射 24、外设/寄存器 18、模块接线 12、工具链命令 18、错误码 13、API 对照 14、移植/验证 11 |
| allwinner | 90 | 引脚映射 20、外设/寄存器 14、模块接线 10、工具链命令 14、错误码 11、API 对照 12、移植/验证 9 |
| other-sbc | 100 | 引脚映射 22、外设/寄存器 16、模块接线 11、工具链命令 16、错误码 12、API 对照 13、移植/验证 10 |
| linux-tools | 50 | 引脚映射 11、外设/寄存器 8、模块接线 6、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |

## 全部 R02 速查表

| 路径 | 表型 | 细分 | 主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r02-allwinner-pinout-001.md](./r02-allwinner-pinout-001.md) | 引脚映射 | allwinner | GPIO 输入输出与上下拉 | 全志 H3/H6/A64/D1 引脚映射速查表：GPIO 输入输出与上下拉（Allwinner H3（Orange Pi PC/Zero） · R02-001） |
| [r02-allwinner-pinout-002.md](./r02-allwinner-pinout-002.md) | 引脚映射 | allwinner | 中断引脚与边沿触发映射 | 全志 H3/H6/A64/D1 引脚映射速查表：中断引脚与边沿触发映射（Allwinner H6（Orange Pi 3/One Plus） · R02-002） |
| [r02-allwinner-pinout-003.md](./r02-allwinner-pinout-003.md) | 引脚映射 | allwinner | 定时器通道与 PWM 输出引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：定时器通道与 PWM 输出引脚（Allwinner A64（Pine64/Orange Pi Win） · R02-003） |
| [r02-allwinner-pinout-004.md](./r02-allwinner-pinout-004.md) | 引脚映射 | allwinner | pinctrl 引脚复用与调试串口 | 全志 H3/H6/A64/D1 引脚映射速查表：pinctrl 引脚复用与调试串口（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-004） |
| [r02-allwinner-pinout-005.md](./r02-allwinner-pinout-005.md) | 引脚映射 | allwinner | 低功耗唤醒引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：低功耗唤醒引脚（Allwinner H616（Orange Pi Zero 2/3） · R02-005） |
| [r02-allwinner-pinout-006.md](./r02-allwinner-pinout-006.md) | 引脚映射 | allwinner | 启动/Strapping 与复位引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：启动/Strapping 与复位引脚（Allwinner H3（Orange Pi PC/Zero） · R02-006） |
| [r02-allwinner-pinout-007.md](./r02-allwinner-pinout-007.md) | 引脚映射 | allwinner | ADC/模拟输入与参考电压 | 全志 H3/H6/A64/D1 引脚映射速查表：ADC/模拟输入与参考电压（Allwinner H6（Orange Pi 3/One Plus） · R02-007） |
| [r02-allwinner-pinout-008.md](./r02-allwinner-pinout-008.md) | 引脚映射 | allwinner | I2C/SPI/UART 复用引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：I2C/SPI/UART 复用引脚（Allwinner A64（Pine64/Orange Pi Win） · R02-008） |
| [r02-allwinner-pinout-009.md](./r02-allwinner-pinout-009.md) | 引脚映射 | allwinner | 板载 LED 与按键引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：板载 LED 与按键引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-009） |
| [r02-allwinner-pinout-010.md](./r02-allwinner-pinout-010.md) | 引脚映射 | allwinner | 电源、地与去耦引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：电源、地与去耦引脚（Allwinner H616（Orange Pi Zero 2/3） · R02-010） |
| [r02-allwinner-pinout-011.md](./r02-allwinner-pinout-011.md) | 引脚映射 | allwinner | 晶振与时钟引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：晶振与时钟引脚（Allwinner H3（Orange Pi PC/Zero） · R02-011） |
| [r02-allwinner-pinout-012.md](./r02-allwinner-pinout-012.md) | 引脚映射 | allwinner | USB/SWD/JTAG/ISP 调试接口 | 全志 H3/H6/A64/D1 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Allwinner H6（Orange Pi 3/One Plus） · R02-012） |
| [r02-allwinner-pinout-013.md](./r02-allwinner-pinout-013.md) | 引脚映射 | allwinner | Flash/PSRAM 占用引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：Flash/PSRAM 占用引脚（Allwinner A64（Pine64/Orange Pi Win） · R02-013） |
| [r02-allwinner-pinout-014.md](./r02-allwinner-pinout-014.md) | 引脚映射 | allwinner | 外部中断引脚优先级与分组 | 全志 H3/H6/A64/D1 引脚映射速查表：外部中断引脚优先级与分组（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-014） |
| [r02-allwinner-pinout-015.md](./r02-allwinner-pinout-015.md) | 引脚映射 | allwinner | 定时器输入捕获/编码器引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：定时器输入捕获/编码器引脚（Allwinner H616（Orange Pi Zero 2/3） · R02-015） |
| [r02-allwinner-pinout-016.md](./r02-allwinner-pinout-016.md) | 引脚映射 | allwinner | 看门狗与低功耗定时引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：看门狗与低功耗定时引脚（Allwinner H3（Orange Pi PC/Zero） · R02-016） |
| [r02-allwinner-pinout-017.md](./r02-allwinner-pinout-017.md) | 引脚映射 | allwinner | 电机驱动/舵机 PWM 引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：电机驱动/舵机 PWM 引脚（Allwinner H6（Orange Pi 3/One Plus） · R02-017） |
| [r02-allwinner-pinout-018.md](./r02-allwinner-pinout-018.md) | 引脚映射 | allwinner | LCD/射频/高速接口占用 | 全志 H3/H6/A64/D1 引脚映射速查表：LCD/射频/高速接口占用（Allwinner A64（Pine64/Orange Pi Win） · R02-018） |
| [r02-allwinner-pinout-019.md](./r02-allwinner-pinout-019.md) | 引脚映射 | allwinner | GPIO 驱动能力与电流预算 | 全志 H3/H6/A64/D1 引脚映射速查表：GPIO 驱动能力与电流预算（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-019） |
| [r02-allwinner-pinout-020.md](./r02-allwinner-pinout-020.md) | 引脚映射 | allwinner | 跨封装引脚兼容性 | 全志 H3/H6/A64/D1 引脚映射速查表：跨封装引脚兼容性（Allwinner H616（Orange Pi Zero 2/3） · R02-020） |
| [r02-allwinner-periph-001.md](./r02-allwinner-periph-001.md) | 外设/寄存器 | allwinner | pwmchip sysfs 通道配置 | 全志 H3/H6/A64/D1 外设/寄存器速查表：pwmchip sysfs 通道配置（Allwinner H3（Orange Pi PC/Zero） · R02-001） |
| [r02-allwinner-periph-002.md](./r02-allwinner-periph-002.md) | 外设/寄存器 | allwinner | PWM 禁用与安全极性 | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 禁用与安全极性（Allwinner H6（Orange Pi 3/One Plus） · R02-002） |
| [r02-allwinner-periph-003.md](./r02-allwinner-periph-003.md) | 外设/寄存器 | allwinner | 低功耗模式与唤醒寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗模式与唤醒寄存器（Allwinner A64（Pine64/Orange Pi Win） · R02-003） |
| [r02-allwinner-periph-004.md](./r02-allwinner-periph-004.md) | 外设/寄存器 | allwinner | /dev/watchdog 与系统守护 | 全志 H3/H6/A64/D1 外设/寄存器速查表：/dev/watchdog 与系统守护（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-004） |
| [r02-allwinner-periph-005.md](./r02-allwinner-periph-005.md) | 外设/寄存器 | allwinner | 外设时钟使能与复位 | 全志 H3/H6/A64/D1 外设/寄存器速查表：外设时钟使能与复位（Allwinner H616（Orange Pi Zero 2/3） · R02-005） |
| [r02-allwinner-periph-006.md](./r02-allwinner-periph-006.md) | 外设/寄存器 | allwinner | pinctrl 设备树 pinmux 配置 | 全志 H3/H6/A64/D1 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（Allwinner H3（Orange Pi PC/Zero） · R02-006） |
| [r02-allwinner-periph-007.md](./r02-allwinner-periph-007.md) | 外设/寄存器 | allwinner | gpiod 边沿计数与正交解码 | 全志 H3/H6/A64/D1 外设/寄存器速查表：gpiod 边沿计数与正交解码（Allwinner H6（Orange Pi 3/One Plus） · R02-007） |
| [r02-allwinner-periph-008.md](./r02-allwinner-periph-008.md) | 外设/寄存器 | allwinner | ADC/比较器触发与采样寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Allwinner A64（Pine64/Orange Pi Win） · R02-008） |
| [r02-allwinner-periph-009.md](./r02-allwinner-periph-009.md) | 外设/寄存器 | allwinner | RTC wakealarm 与 timerfd 定时 | 全志 H3/H6/A64/D1 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-009） |
| [r02-allwinner-periph-010.md](./r02-allwinner-periph-010.md) | 外设/寄存器 | allwinner | DMA/IIO 触发与 timerfd 事件 | 全志 H3/H6/A64/D1 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（Allwinner H616（Orange Pi Zero 2/3） · R02-010） |
| [r02-allwinner-periph-011.md](./r02-allwinner-periph-011.md) | 外设/寄存器 | allwinner | 中断优先级与向量表配置 | 全志 H3/H6/A64/D1 外设/寄存器速查表：中断优先级与向量表配置（Allwinner H3（Orange Pi PC/Zero） · R02-011） |
| [r02-allwinner-periph-012.md](./r02-allwinner-periph-012.md) | 外设/寄存器 | allwinner | 复位源/启动配置/BOOT 寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Allwinner H6（Orange Pi 3/One Plus） · R02-012） |
| [r02-allwinner-periph-013.md](./r02-allwinner-periph-013.md) | 外设/寄存器 | allwinner | 调试寄存器与断点观测 | 全志 H3/H6/A64/D1 外设/寄存器速查表：调试寄存器与断点观测（Allwinner A64（Pine64/Orange Pi Win） · R02-013） |
| [r02-allwinner-periph-014.md](./r02-allwinner-periph-014.md) | 外设/寄存器 | allwinner | GPIO 原子置位/翻转寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-014） |
| [r02-allwinner-wiring-001.md](./r02-allwinner-wiring-001.md) | 模块接线 | allwinner | 光敏/LDR 与 ADC 分压 | 全志 H3/H6/A64/D1 模块接线速查表：光敏/LDR 与 ADC 分压（Allwinner H3（Orange Pi PC/Zero） · R02-001） |
| [r02-allwinner-wiring-002.md](./r02-allwinner-wiring-002.md) | 模块接线 | allwinner | 1-Wire DS18B20 温度传感器 | 全志 H3/H6/A64/D1 模块接线速查表：1-Wire DS18B20 温度传感器（Allwinner H6（Orange Pi 3/One Plus） · R02-002） |
| [r02-allwinner-wiring-003.md](./r02-allwinner-wiring-003.md) | 模块接线 | allwinner | 电机驱动 A4988/TB6612 | 全志 H3/H6/A64/D1 模块接线速查表：电机驱动 A4988/TB6612（Allwinner A64（Pine64/Orange Pi Win） · R02-003） |
| [r02-allwinner-wiring-004.md](./r02-allwinner-wiring-004.md) | 模块接线 | allwinner | 旋转编码器 + 定时器正交解码 | 全志 H3/H6/A64/D1 模块接线速查表：旋转编码器 + 定时器正交解码（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-004） |
| [r02-allwinner-wiring-005.md](./r02-allwinner-wiring-005.md) | 模块接线 | allwinner | 中断按键与低功耗唤醒 | 全志 H3/H6/A64/D1 模块接线速查表：中断按键与低功耗唤醒（Allwinner H616（Orange Pi Zero 2/3） · R02-005） |
| [r02-allwinner-wiring-006.md](./r02-allwinner-wiring-006.md) | 模块接线 | allwinner | 多模块共地与电源分配 | 全志 H3/H6/A64/D1 模块接线速查表：多模块共地与电源分配（Allwinner H3（Orange Pi PC/Zero） · R02-006） |
| [r02-allwinner-wiring-007.md](./r02-allwinner-wiring-007.md) | 模块接线 | allwinner | 电平转换 3.3V/5V 模块 | 全志 H3/H6/A64/D1 模块接线速查表：电平转换 3.3V/5V 模块（Allwinner H6（Orange Pi 3/One Plus） · R02-007） |
| [r02-allwinner-wiring-008.md](./r02-allwinner-wiring-008.md) | 模块接线 | allwinner | 看门狗复位与外部复位电路 | 全志 H3/H6/A64/D1 模块接线速查表：看门狗复位与外部复位电路（Allwinner A64（Pine64/Orange Pi Win） · R02-008） |
| [r02-allwinner-wiring-009.md](./r02-allwinner-wiring-009.md) | 模块接线 | allwinner | 模拟传感器 I2C/SPI 读取 | 全志 H3/H6/A64/D1 模块接线速查表：模拟传感器 I2C/SPI 读取（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-009） |
| [r02-allwinner-wiring-010.md](./r02-allwinner-wiring-010.md) | 模块接线 | allwinner | RTC/时钟模块与唤醒接线 | 全志 H3/H6/A64/D1 模块接线速查表：RTC/时钟模块与唤醒接线（Allwinner H616（Orange Pi Zero 2/3） · R02-010） |
| [r02-allwinner-toolchain-001.md](./r02-allwinner-toolchain-001.md) | 工具链命令 | allwinner | CMake/Kconfig 配置 | 全志 H3/H6/A64/D1 工具链命令速查表：CMake/Kconfig 配置（Allwinner H3（Orange Pi PC/Zero） · R02-001） |
| [r02-allwinner-toolchain-002.md](./r02-allwinner-toolchain-002.md) | 工具链命令 | allwinner | OpenOCD/GDB 脚本 | 全志 H3/H6/A64/D1 工具链命令速查表：OpenOCD/GDB 脚本（Allwinner H6（Orange Pi 3/One Plus） · R02-002） |
| [r02-allwinner-toolchain-003.md](./r02-allwinner-toolchain-003.md) | 工具链命令 | allwinner | USB/串口设备权限排查 | 全志 H3/H6/A64/D1 工具链命令速查表：USB/串口设备权限排查（Allwinner A64（Pine64/Orange Pi Win） · R02-003） |
| [r02-allwinner-toolchain-004.md](./r02-allwinner-toolchain-004.md) | 工具链命令 | allwinner | 批量编译与复现构建 | 全志 H3/H6/A64/D1 工具链命令速查表：批量编译与复现构建（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-004） |
| [r02-allwinner-toolchain-005.md](./r02-allwinner-toolchain-005.md) | 工具链命令 | allwinner | 迁移后的工具链切换 | 全志 H3/H6/A64/D1 工具链命令速查表：迁移后的工具链切换（Allwinner H616（Orange Pi Zero 2/3） · R02-005） |
| [r02-allwinner-toolchain-006.md](./r02-allwinner-toolchain-006.md) | 工具链命令 | allwinner | SDK 安装与版本检查 | 全志 H3/H6/A64/D1 工具链命令速查表：SDK 安装与版本检查（Allwinner H3（Orange Pi PC/Zero） · R02-006） |
| [r02-allwinner-toolchain-007.md](./r02-allwinner-toolchain-007.md) | 工具链命令 | allwinner | 目标芯片/板级选择 | 全志 H3/H6/A64/D1 工具链命令速查表：目标芯片/板级选择（Allwinner H6（Orange Pi 3/One Plus） · R02-007） |
| [r02-allwinner-toolchain-008.md](./r02-allwinner-toolchain-008.md) | 工具链命令 | allwinner | 构建与编译命令 | 全志 H3/H6/A64/D1 工具链命令速查表：构建与编译命令（Allwinner A64（Pine64/Orange Pi Win） · R02-008） |
| [r02-allwinner-toolchain-009.md](./r02-allwinner-toolchain-009.md) | 工具链命令 | allwinner | 烧录与下载命令 | 全志 H3/H6/A64/D1 工具链命令速查表：烧录与下载命令（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-009） |
| [r02-allwinner-toolchain-010.md](./r02-allwinner-toolchain-010.md) | 工具链命令 | allwinner | 调试器连接与 GDB | 全志 H3/H6/A64/D1 工具链命令速查表：调试器连接与 GDB（Allwinner H616（Orange Pi Zero 2/3） · R02-010） |
| [r02-allwinner-toolchain-011.md](./r02-allwinner-toolchain-011.md) | 工具链命令 | allwinner | GPIO/寄存器查看命令 | 全志 H3/H6/A64/D1 工具链命令速查表：GPIO/寄存器查看命令（Allwinner H3（Orange Pi PC/Zero） · R02-011） |
| [r02-allwinner-toolchain-012.md](./r02-allwinner-toolchain-012.md) | 工具链命令 | allwinner | 构建产物大小分析 | 全志 H3/H6/A64/D1 工具链命令速查表：构建产物大小分析（Allwinner H6（Orange Pi 3/One Plus） · R02-012） |
| [r02-allwinner-toolchain-013.md](./r02-allwinner-toolchain-013.md) | 工具链命令 | allwinner | 配置菜单与宏开关 | 全志 H3/H6/A64/D1 工具链命令速查表：配置菜单与宏开关（Allwinner A64（Pine64/Orange Pi Win） · R02-013） |
| [r02-allwinner-toolchain-014.md](./r02-allwinner-toolchain-014.md) | 工具链命令 | allwinner | 串口监视与日志过滤 | 全志 H3/H6/A64/D1 工具链命令速查表：串口监视与日志过滤（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-014） |
| [r02-allwinner-error-001.md](./r02-allwinner-error-001.md) | 错误码 | allwinner | 段错误/崩溃与栈溢出 | 全志 H3/H6/A64/D1 错误码速查表：段错误/崩溃与栈溢出（Allwinner H3（Orange Pi PC/Zero） · R02-001） |
| [r02-allwinner-error-002.md](./r02-allwinner-error-002.md) | 错误码 | allwinner | GPIO 输出无效/引脚占用 | 全志 H3/H6/A64/D1 错误码速查表：GPIO 输出无效/引脚占用（Allwinner H6（Orange Pi 3/One Plus） · R02-002） |
| [r02-allwinner-error-003.md](./r02-allwinner-error-003.md) | 错误码 | allwinner | 中断不进与中断风暴 | 全志 H3/H6/A64/D1 错误码速查表：中断不进与中断风暴（Allwinner A64（Pine64/Orange Pi Win） · R02-003） |
| [r02-allwinner-error-004.md](./r02-allwinner-error-004.md) | 错误码 | allwinner | 定时器/PWM 无输出 | 全志 H3/H6/A64/D1 错误码速查表：定时器/PWM 无输出（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-004） |
| [r02-allwinner-error-005.md](./r02-allwinner-error-005.md) | 错误码 | allwinner | 时钟/波特率偏差 | 全志 H3/H6/A64/D1 错误码速查表：时钟/波特率偏差（Allwinner H616（Orange Pi Zero 2/3） · R02-005） |
| [r02-allwinner-error-006.md](./r02-allwinner-error-006.md) | 错误码 | allwinner | 低功耗无法唤醒/电流偏高 | 全志 H3/H6/A64/D1 错误码速查表：低功耗无法唤醒/电流偏高（Allwinner H3（Orange Pi PC/Zero） · R02-006） |
| [r02-allwinner-error-007.md](./r02-allwinner-error-007.md) | 错误码 | allwinner | 看门狗复位循环 | 全志 H3/H6/A64/D1 错误码速查表：看门狗复位循环（Allwinner H6（Orange Pi 3/One Plus） · R02-007） |
| [r02-allwinner-error-008.md](./r02-allwinner-error-008.md) | 错误码 | allwinner | 烧录/下载连接失败 | 全志 H3/H6/A64/D1 错误码速查表：烧录/下载连接失败（Allwinner A64（Pine64/Orange Pi Win） · R02-008） |
| [r02-allwinner-error-009.md](./r02-allwinner-error-009.md) | 错误码 | allwinner | Flash/FRAM/EEPROM 读写错误 | 全志 H3/H6/A64/D1 错误码速查表：Flash/FRAM/EEPROM 读写错误（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-009） |
| [r02-allwinner-error-010.md](./r02-allwinner-error-010.md) | 错误码 | allwinner | I2C/SPI 通信 NACK/超时 | 全志 H3/H6/A64/D1 错误码速查表：I2C/SPI 通信 NACK/超时（Allwinner H616（Orange Pi Zero 2/3） · R02-010） |
| [r02-allwinner-error-011.md](./r02-allwinner-error-011.md) | 错误码 | allwinner | ADC/模拟采样异常 | 全志 H3/H6/A64/D1 错误码速查表：ADC/模拟采样异常（Allwinner H3（Orange Pi PC/Zero） · R02-011） |
| [r02-allwinner-api-001.md](./r02-allwinner-api-001.md) | API 对照 | allwinner | 低功耗进入与唤醒 API | 全志 H3/H6/A64/D1 API 对照速查表：低功耗进入与唤醒 API（Allwinner H3（Orange Pi PC/Zero） · R02-001） |
| [r02-allwinner-api-002.md](./r02-allwinner-api-002.md) | API 对照 | allwinner | 看门狗 API | 全志 H3/H6/A64/D1 API 对照速查表：看门狗 API（Allwinner H6（Orange Pi 3/One Plus） · R02-002） |
| [r02-allwinner-api-003.md](./r02-allwinner-api-003.md) | API 对照 | allwinner | RTC/低功耗定时 API | 全志 H3/H6/A64/D1 API 对照速查表：RTC/低功耗定时 API（Allwinner A64（Pine64/Orange Pi Win） · R02-003） |
| [r02-allwinner-api-004.md](./r02-allwinner-api-004.md) | API 对照 | allwinner | 外设时钟配置 API | 全志 H3/H6/A64/D1 API 对照速查表：外设时钟配置 API（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-004） |
| [r02-allwinner-api-005.md](./r02-allwinner-api-005.md) | API 对照 | allwinner | GPIO 复用/引脚配置 API | 全志 H3/H6/A64/D1 API 对照速查表：GPIO 复用/引脚配置 API（Allwinner H616（Orange Pi Zero 2/3） · R02-005） |
| [r02-allwinner-api-006.md](./r02-allwinner-api-006.md) | API 对照 | allwinner | epoll 事件循环与调度优先级 | 全志 H3/H6/A64/D1 API 对照速查表：epoll 事件循环与调度优先级（Allwinner H3（Orange Pi PC/Zero） · R02-006） |
| [r02-allwinner-api-007.md](./r02-allwinner-api-007.md) | API 对照 | allwinner | 延时/系统时基 API | 全志 H3/H6/A64/D1 API 对照速查表：延时/系统时基 API（Allwinner H6（Orange Pi 3/One Plus） · R02-007） |
| [r02-allwinner-api-008.md](./r02-allwinner-api-008.md) | API 对照 | allwinner | ADC 触发定时器 API | 全志 H3/H6/A64/D1 API 对照速查表：ADC 触发定时器 API（Allwinner A64（Pine64/Orange Pi Win） · R02-008） |
| [r02-allwinner-api-009.md](./r02-allwinner-api-009.md) | API 对照 | allwinner | DMA 与定时器联动 API | 全志 H3/H6/A64/D1 API 对照速查表：DMA 与定时器联动 API（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R02-009） |
| [r02-allwinner-api-010.md](./r02-allwinner-api-010.md) | API 对照 | allwinner | 错误处理/返回码 API | 全志 H3/H6/A64/D1 API 对照速查表：错误处理/返回码 API（Allwinner H616（Orange Pi Zero 2/3） · R02-010） |
| [r02-allwinner-api-011.md](./r02-allwinner-api-011.md) | API 对照 | allwinner | 不同 SDK 版本 API 差异 | 全志 H3/H6/A64/D1 API 对照速查表：不同 SDK 版本 API 差异（Allwinner H3（Orange Pi PC/Zero） · R02-011） |
| [r02-allwinner-api-012.md](./r02-allwinner-api-012.md) | API 对照 | allwinner | 轮询 vs 中断 vs DMA 选择 | 全志 H3/H6/A64/D1 API 对照速查表：轮询 vs 中断 vs DMA 选择（Allwinner H6（Orange Pi 3/One Plus） · R02-012） |
| [r02-allwinner-porting-001.md](./r02-allwinner-porting-001.md) | 移植/验证 | allwinner | 引脚复用与启动约束迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——引脚复用与启动约束迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-001） |
| [r02-allwinner-porting-002.md](./r02-allwinner-porting-002.md) | 移植/验证 | allwinner | RTOS/SDK 适配迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——RTOS/SDK 适配迁移（ESP32-S3 → 全志 H3/H6/A64/D1 · R02-002） |
| [r02-allwinner-porting-003.md](./r02-allwinner-porting-003.md) | 移植/验证 | allwinner | 调试引脚与烧录接口迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——调试引脚与烧录接口迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-003） |
| [r02-allwinner-porting-004.md](./r02-allwinner-porting-004.md) | 移植/验证 | allwinner | RTC/低功耗定时迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——RTC/低功耗定时迁移（ESP32-S3 → 全志 H3/H6/A64/D1 · R02-004） |
| [r02-allwinner-porting-005.md](./r02-allwinner-porting-005.md) | 移植/验证 | allwinner | ADC/比较器迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——ADC/比较器迁移（STM32F4 → 全志 H3/H6/A64/D1 · R02-005） |
| [r02-allwinner-porting-006.md](./r02-allwinner-porting-006.md) | 移植/验证 | allwinner | DMA/缓存一致性迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——DMA/缓存一致性迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R02-006） |
| [r02-allwinner-porting-007.md](./r02-allwinner-porting-007.md) | 移植/验证 | allwinner | 错误码/日志语义迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——错误码/日志语义迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-007） |
| [r02-allwinner-porting-008.md](./r02-allwinner-porting-008.md) | 移植/验证 | allwinner | 看门狗/复位源迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——看门狗/复位源迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-008） |
| [r02-allwinner-porting-009.md](./r02-allwinner-porting-009.md) | 移植/验证 | allwinner | 定时精度与分频迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——定时精度与分频迁移（STM32F4 → 全志 H3/H6/A64/D1 · R02-009） |
| [r02-linux-tools-pinout-001.md](./r02-linux-tools-pinout-001.md) | 引脚映射 | linux-tools | GPIO 输入输出与上下拉 | Linux pinmux/设备树/工具 引脚映射速查表：GPIO 输入输出与上下拉（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-001） |
| [r02-linux-tools-pinout-002.md](./r02-linux-tools-pinout-002.md) | 引脚映射 | linux-tools | 中断引脚与边沿触发映射 | Linux pinmux/设备树/工具 引脚映射速查表：中断引脚与边沿触发映射（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-002） |
| [r02-linux-tools-pinout-003.md](./r02-linux-tools-pinout-003.md) | 引脚映射 | linux-tools | 定时器通道与 PWM 输出引脚 | Linux pinmux/设备树/工具 引脚映射速查表：定时器通道与 PWM 输出引脚（Raspberry Pi pinctrl/raspi-utils · R02-003） |
| [r02-linux-tools-pinout-004.md](./r02-linux-tools-pinout-004.md) | 引脚映射 | linux-tools | pinctrl 引脚复用与调试串口 | Linux pinmux/设备树/工具 引脚映射速查表：pinctrl 引脚复用与调试串口（Device Tree Compiler（dtc 1.7.x） · R02-004） |
| [r02-linux-tools-pinout-005.md](./r02-linux-tools-pinout-005.md) | 引脚映射 | linux-tools | 低功耗唤醒引脚 | Linux pinmux/设备树/工具 引脚映射速查表：低功耗唤醒引脚（Linux pwm/pinctrl/watchdog 子系统 · R02-005） |
| [r02-linux-tools-pinout-006.md](./r02-linux-tools-pinout-006.md) | 引脚映射 | linux-tools | 启动/Strapping 与复位引脚 | Linux pinmux/设备树/工具 引脚映射速查表：启动/Strapping 与复位引脚（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-006） |
| [r02-linux-tools-pinout-007.md](./r02-linux-tools-pinout-007.md) | 引脚映射 | linux-tools | ADC/模拟输入与参考电压 | Linux pinmux/设备树/工具 引脚映射速查表：ADC/模拟输入与参考电压（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-007） |
| [r02-linux-tools-pinout-008.md](./r02-linux-tools-pinout-008.md) | 引脚映射 | linux-tools | I2C/SPI/UART 复用引脚 | Linux pinmux/设备树/工具 引脚映射速查表：I2C/SPI/UART 复用引脚（Raspberry Pi pinctrl/raspi-utils · R02-008） |
| [r02-linux-tools-pinout-009.md](./r02-linux-tools-pinout-009.md) | 引脚映射 | linux-tools | 板载 LED 与按键引脚 | Linux pinmux/设备树/工具 引脚映射速查表：板载 LED 与按键引脚（Device Tree Compiler（dtc 1.7.x） · R02-009） |
| [r02-linux-tools-pinout-010.md](./r02-linux-tools-pinout-010.md) | 引脚映射 | linux-tools | 电源、地与去耦引脚 | Linux pinmux/设备树/工具 引脚映射速查表：电源、地与去耦引脚（Linux pwm/pinctrl/watchdog 子系统 · R02-010） |
| [r02-linux-tools-pinout-011.md](./r02-linux-tools-pinout-011.md) | 引脚映射 | linux-tools | 晶振与时钟引脚 | Linux pinmux/设备树/工具 引脚映射速查表：晶振与时钟引脚（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-011） |
| [r02-linux-tools-periph-001.md](./r02-linux-tools-periph-001.md) | 外设/寄存器 | linux-tools | pwmchip sysfs 通道配置 | Linux pinmux/设备树/工具 外设/寄存器速查表：pwmchip sysfs 通道配置（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-001） |
| [r02-linux-tools-periph-002.md](./r02-linux-tools-periph-002.md) | 外设/寄存器 | linux-tools | PWM 禁用与安全极性 | Linux pinmux/设备树/工具 外设/寄存器速查表：PWM 禁用与安全极性（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-002） |
| [r02-linux-tools-periph-003.md](./r02-linux-tools-periph-003.md) | 外设/寄存器 | linux-tools | 低功耗模式与唤醒寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：低功耗模式与唤醒寄存器（Raspberry Pi pinctrl/raspi-utils · R02-003） |
| [r02-linux-tools-periph-004.md](./r02-linux-tools-periph-004.md) | 外设/寄存器 | linux-tools | /dev/watchdog 与系统守护 | Linux pinmux/设备树/工具 外设/寄存器速查表：/dev/watchdog 与系统守护（Device Tree Compiler（dtc 1.7.x） · R02-004） |
| [r02-linux-tools-periph-005.md](./r02-linux-tools-periph-005.md) | 外设/寄存器 | linux-tools | 外设时钟使能与复位 | Linux pinmux/设备树/工具 外设/寄存器速查表：外设时钟使能与复位（Linux pwm/pinctrl/watchdog 子系统 · R02-005） |
| [r02-linux-tools-periph-006.md](./r02-linux-tools-periph-006.md) | 外设/寄存器 | linux-tools | pinctrl 设备树 pinmux 配置 | Linux pinmux/设备树/工具 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-006） |
| [r02-linux-tools-periph-007.md](./r02-linux-tools-periph-007.md) | 外设/寄存器 | linux-tools | gpiod 边沿计数与正交解码 | Linux pinmux/设备树/工具 外设/寄存器速查表：gpiod 边沿计数与正交解码（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-007） |
| [r02-linux-tools-periph-008.md](./r02-linux-tools-periph-008.md) | 外设/寄存器 | linux-tools | ADC/比较器触发与采样寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Raspberry Pi pinctrl/raspi-utils · R02-008） |
| [r02-linux-tools-wiring-001.md](./r02-linux-tools-wiring-001.md) | 模块接线 | linux-tools | 光敏/LDR 与 ADC 分压 | Linux pinmux/设备树/工具 模块接线速查表：光敏/LDR 与 ADC 分压（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-001） |
| [r02-linux-tools-wiring-002.md](./r02-linux-tools-wiring-002.md) | 模块接线 | linux-tools | 1-Wire DS18B20 温度传感器 | Linux pinmux/设备树/工具 模块接线速查表：1-Wire DS18B20 温度传感器（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-002） |
| [r02-linux-tools-wiring-003.md](./r02-linux-tools-wiring-003.md) | 模块接线 | linux-tools | 电机驱动 A4988/TB6612 | Linux pinmux/设备树/工具 模块接线速查表：电机驱动 A4988/TB6612（Raspberry Pi pinctrl/raspi-utils · R02-003） |
| [r02-linux-tools-wiring-004.md](./r02-linux-tools-wiring-004.md) | 模块接线 | linux-tools | 旋转编码器 + 定时器正交解码 | Linux pinmux/设备树/工具 模块接线速查表：旋转编码器 + 定时器正交解码（Device Tree Compiler（dtc 1.7.x） · R02-004） |
| [r02-linux-tools-wiring-005.md](./r02-linux-tools-wiring-005.md) | 模块接线 | linux-tools | 中断按键与低功耗唤醒 | Linux pinmux/设备树/工具 模块接线速查表：中断按键与低功耗唤醒（Linux pwm/pinctrl/watchdog 子系统 · R02-005） |
| [r02-linux-tools-wiring-006.md](./r02-linux-tools-wiring-006.md) | 模块接线 | linux-tools | 多模块共地与电源分配 | Linux pinmux/设备树/工具 模块接线速查表：多模块共地与电源分配（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-006） |
| [r02-linux-tools-toolchain-001.md](./r02-linux-tools-toolchain-001.md) | 工具链命令 | linux-tools | CMake/Kconfig 配置 | Linux pinmux/设备树/工具 工具链命令速查表：CMake/Kconfig 配置（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-001） |
| [r02-linux-tools-toolchain-002.md](./r02-linux-tools-toolchain-002.md) | 工具链命令 | linux-tools | OpenOCD/GDB 脚本 | Linux pinmux/设备树/工具 工具链命令速查表：OpenOCD/GDB 脚本（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-002） |
| [r02-linux-tools-toolchain-003.md](./r02-linux-tools-toolchain-003.md) | 工具链命令 | linux-tools | USB/串口设备权限排查 | Linux pinmux/设备树/工具 工具链命令速查表：USB/串口设备权限排查（Raspberry Pi pinctrl/raspi-utils · R02-003） |
| [r02-linux-tools-toolchain-004.md](./r02-linux-tools-toolchain-004.md) | 工具链命令 | linux-tools | 批量编译与复现构建 | Linux pinmux/设备树/工具 工具链命令速查表：批量编译与复现构建（Device Tree Compiler（dtc 1.7.x） · R02-004） |
| [r02-linux-tools-toolchain-005.md](./r02-linux-tools-toolchain-005.md) | 工具链命令 | linux-tools | 迁移后的工具链切换 | Linux pinmux/设备树/工具 工具链命令速查表：迁移后的工具链切换（Linux pwm/pinctrl/watchdog 子系统 · R02-005） |
| [r02-linux-tools-toolchain-006.md](./r02-linux-tools-toolchain-006.md) | 工具链命令 | linux-tools | SDK 安装与版本检查 | Linux pinmux/设备树/工具 工具链命令速查表：SDK 安装与版本检查（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-006） |
| [r02-linux-tools-toolchain-007.md](./r02-linux-tools-toolchain-007.md) | 工具链命令 | linux-tools | 目标芯片/板级选择 | Linux pinmux/设备树/工具 工具链命令速查表：目标芯片/板级选择（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-007） |
| [r02-linux-tools-toolchain-008.md](./r02-linux-tools-toolchain-008.md) | 工具链命令 | linux-tools | 构建与编译命令 | Linux pinmux/设备树/工具 工具链命令速查表：构建与编译命令（Raspberry Pi pinctrl/raspi-utils · R02-008） |
| [r02-linux-tools-error-001.md](./r02-linux-tools-error-001.md) | 错误码 | linux-tools | 段错误/崩溃与栈溢出 | Linux pinmux/设备树/工具 错误码速查表：段错误/崩溃与栈溢出（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-001） |
| [r02-linux-tools-error-002.md](./r02-linux-tools-error-002.md) | 错误码 | linux-tools | GPIO 输出无效/引脚占用 | Linux pinmux/设备树/工具 错误码速查表：GPIO 输出无效/引脚占用（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-002） |
| [r02-linux-tools-error-003.md](./r02-linux-tools-error-003.md) | 错误码 | linux-tools | 中断不进与中断风暴 | Linux pinmux/设备树/工具 错误码速查表：中断不进与中断风暴（Raspberry Pi pinctrl/raspi-utils · R02-003） |
| [r02-linux-tools-error-004.md](./r02-linux-tools-error-004.md) | 错误码 | linux-tools | 定时器/PWM 无输出 | Linux pinmux/设备树/工具 错误码速查表：定时器/PWM 无输出（Device Tree Compiler（dtc 1.7.x） · R02-004） |
| [r02-linux-tools-error-005.md](./r02-linux-tools-error-005.md) | 错误码 | linux-tools | 时钟/波特率偏差 | Linux pinmux/设备树/工具 错误码速查表：时钟/波特率偏差（Linux pwm/pinctrl/watchdog 子系统 · R02-005） |
| [r02-linux-tools-error-006.md](./r02-linux-tools-error-006.md) | 错误码 | linux-tools | 低功耗无法唤醒/电流偏高 | Linux pinmux/设备树/工具 错误码速查表：低功耗无法唤醒/电流偏高（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-006） |
| [r02-linux-tools-api-001.md](./r02-linux-tools-api-001.md) | API 对照 | linux-tools | 低功耗进入与唤醒 API | Linux pinmux/设备树/工具 API 对照速查表：低功耗进入与唤醒 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-001） |
| [r02-linux-tools-api-002.md](./r02-linux-tools-api-002.md) | API 对照 | linux-tools | 看门狗 API | Linux pinmux/设备树/工具 API 对照速查表：看门狗 API（Linux 6.6 LTS（sysfs GPIO 弃用） · R02-002） |
| [r02-linux-tools-api-003.md](./r02-linux-tools-api-003.md) | API 对照 | linux-tools | RTC/低功耗定时 API | Linux pinmux/设备树/工具 API 对照速查表：RTC/低功耗定时 API（Raspberry Pi pinctrl/raspi-utils · R02-003） |
| [r02-linux-tools-api-004.md](./r02-linux-tools-api-004.md) | API 对照 | linux-tools | 外设时钟配置 API | Linux pinmux/设备树/工具 API 对照速查表：外设时钟配置 API（Device Tree Compiler（dtc 1.7.x） · R02-004） |
| [r02-linux-tools-api-005.md](./r02-linux-tools-api-005.md) | API 对照 | linux-tools | GPIO 复用/引脚配置 API | Linux pinmux/设备树/工具 API 对照速查表：GPIO 复用/引脚配置 API（Linux pwm/pinctrl/watchdog 子系统 · R02-005） |
| [r02-linux-tools-api-006.md](./r02-linux-tools-api-006.md) | API 对照 | linux-tools | epoll 事件循环与调度优先级 | Linux pinmux/设备树/工具 API 对照速查表：epoll 事件循环与调度优先级（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R02-006） |
| [r02-linux-tools-porting-001.md](./r02-linux-tools-porting-001.md) | 移植/验证 | linux-tools | 引脚复用与启动约束迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——引脚复用与启动约束迁移（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R02-001） |
| [r02-linux-tools-porting-002.md](./r02-linux-tools-porting-002.md) | 移植/验证 | linux-tools | RTOS/SDK 适配迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——RTOS/SDK 适配迁移（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 · R02-002） |
| [r02-linux-tools-porting-003.md](./r02-linux-tools-porting-003.md) | 移植/验证 | linux-tools | 调试引脚与烧录接口迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——调试引脚与烧录接口迁移（ESP32-S3 → Linux pinmux/设备树/工具 · R02-003） |
| [r02-linux-tools-porting-004.md](./r02-linux-tools-porting-004.md) | 移植/验证 | linux-tools | RTC/低功耗定时迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——RTC/低功耗定时迁移（ESP32-S3 → Linux pinmux/设备树/工具 · R02-004） |
| [r02-linux-tools-porting-005.md](./r02-linux-tools-porting-005.md) | 移植/验证 | linux-tools | ADC/比较器迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——ADC/比较器迁移（STM32F4 → Linux pinmux/设备树/工具 · R02-005） |
| [r02-other-sbc-pinout-001.md](./r02-other-sbc-pinout-001.md) | 引脚映射 | other-sbc | GPIO 输入输出与上下拉 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：GPIO 输入输出与上下拉（BeagleBone Black（AM335x） · R02-001） |
| [r02-other-sbc-pinout-002.md](./r02-other-sbc-pinout-002.md) | 引脚映射 | other-sbc | 中断引脚与边沿触发映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：中断引脚与边沿触发映射（NVIDIA Jetson Nano/Orin Nano · R02-002） |
| [r02-other-sbc-pinout-003.md](./r02-other-sbc-pinout-003.md) | 引脚映射 | other-sbc | 定时器通道与 PWM 输出引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：定时器通道与 PWM 输出引脚（Orange Pi Zero 3/Orange Pi 3B · R02-003） |
| [r02-other-sbc-pinout-004.md](./r02-other-sbc-pinout-004.md) | 引脚映射 | other-sbc | pinctrl 引脚复用与调试串口 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：pinctrl 引脚复用与调试串口（NanoPi NEO3/R6S · R02-004） |
| [r02-other-sbc-pinout-005.md](./r02-other-sbc-pinout-005.md) | 引脚映射 | other-sbc | 低功耗唤醒引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：低功耗唤醒引脚（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-005） |
| [r02-other-sbc-pinout-006.md](./r02-other-sbc-pinout-006.md) | 引脚映射 | other-sbc | 启动/Strapping 与复位引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：启动/Strapping 与复位引脚（BeagleBone Black（AM335x） · R02-006） |
| [r02-other-sbc-pinout-007.md](./r02-other-sbc-pinout-007.md) | 引脚映射 | other-sbc | ADC/模拟输入与参考电压 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：ADC/模拟输入与参考电压（NVIDIA Jetson Nano/Orin Nano · R02-007） |
| [r02-other-sbc-pinout-008.md](./r02-other-sbc-pinout-008.md) | 引脚映射 | other-sbc | I2C/SPI/UART 复用引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C/SPI/UART 复用引脚（Orange Pi Zero 3/Orange Pi 3B · R02-008） |
| [r02-other-sbc-pinout-009.md](./r02-other-sbc-pinout-009.md) | 引脚映射 | other-sbc | 板载 LED 与按键引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：板载 LED 与按键引脚（NanoPi NEO3/R6S · R02-009） |
| [r02-other-sbc-pinout-010.md](./r02-other-sbc-pinout-010.md) | 引脚映射 | other-sbc | 电源、地与去耦引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源、地与去耦引脚（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-010） |
| [r02-other-sbc-pinout-011.md](./r02-other-sbc-pinout-011.md) | 引脚映射 | other-sbc | 晶振与时钟引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：晶振与时钟引脚（BeagleBone Black（AM335x） · R02-011） |
| [r02-other-sbc-pinout-012.md](./r02-other-sbc-pinout-012.md) | 引脚映射 | other-sbc | USB/SWD/JTAG/ISP 调试接口 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（NVIDIA Jetson Nano/Orin Nano · R02-012） |
| [r02-other-sbc-pinout-013.md](./r02-other-sbc-pinout-013.md) | 引脚映射 | other-sbc | Flash/PSRAM 占用引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Flash/PSRAM 占用引脚（Orange Pi Zero 3/Orange Pi 3B · R02-013） |
| [r02-other-sbc-pinout-014.md](./r02-other-sbc-pinout-014.md) | 引脚映射 | other-sbc | 外部中断引脚优先级与分组 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：外部中断引脚优先级与分组（NanoPi NEO3/R6S · R02-014） |
| [r02-other-sbc-pinout-015.md](./r02-other-sbc-pinout-015.md) | 引脚映射 | other-sbc | 定时器输入捕获/编码器引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：定时器输入捕获/编码器引脚（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-015） |
| [r02-other-sbc-pinout-016.md](./r02-other-sbc-pinout-016.md) | 引脚映射 | other-sbc | 看门狗与低功耗定时引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：看门狗与低功耗定时引脚（BeagleBone Black（AM335x） · R02-016） |
| [r02-other-sbc-pinout-017.md](./r02-other-sbc-pinout-017.md) | 引脚映射 | other-sbc | 电机驱动/舵机 PWM 引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电机驱动/舵机 PWM 引脚（NVIDIA Jetson Nano/Orin Nano · R02-017） |
| [r02-other-sbc-pinout-018.md](./r02-other-sbc-pinout-018.md) | 引脚映射 | other-sbc | LCD/射频/高速接口占用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：LCD/射频/高速接口占用（Orange Pi Zero 3/Orange Pi 3B · R02-018） |
| [r02-other-sbc-pinout-019.md](./r02-other-sbc-pinout-019.md) | 引脚映射 | other-sbc | GPIO 驱动能力与电流预算 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：GPIO 驱动能力与电流预算（NanoPi NEO3/R6S · R02-019） |
| [r02-other-sbc-pinout-020.md](./r02-other-sbc-pinout-020.md) | 引脚映射 | other-sbc | 跨封装引脚兼容性 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：跨封装引脚兼容性（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-020） |
| [r02-other-sbc-pinout-021.md](./r02-other-sbc-pinout-021.md) | 引脚映射 | other-sbc | GPIO 输入输出与上下拉 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：GPIO 输入输出与上下拉（BeagleBone Black（AM335x） · R02-021） |
| [r02-other-sbc-pinout-022.md](./r02-other-sbc-pinout-022.md) | 引脚映射 | other-sbc | 中断引脚与边沿触发映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：中断引脚与边沿触发映射（NVIDIA Jetson Nano/Orin Nano · R02-022） |
| [r02-other-sbc-periph-001.md](./r02-other-sbc-periph-001.md) | 外设/寄存器 | other-sbc | pwmchip sysfs 通道配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：pwmchip sysfs 通道配置（BeagleBone Black（AM335x） · R02-001） |
| [r02-other-sbc-periph-002.md](./r02-other-sbc-periph-002.md) | 外设/寄存器 | other-sbc | PWM 禁用与安全极性 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：PWM 禁用与安全极性（NVIDIA Jetson Nano/Orin Nano · R02-002） |
| [r02-other-sbc-periph-003.md](./r02-other-sbc-periph-003.md) | 外设/寄存器 | other-sbc | 低功耗模式与唤醒寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：低功耗模式与唤醒寄存器（Orange Pi Zero 3/Orange Pi 3B · R02-003） |
| [r02-other-sbc-periph-004.md](./r02-other-sbc-periph-004.md) | 外设/寄存器 | other-sbc | /dev/watchdog 与系统守护 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：/dev/watchdog 与系统守护（NanoPi NEO3/R6S · R02-004） |
| [r02-other-sbc-periph-005.md](./r02-other-sbc-periph-005.md) | 外设/寄存器 | other-sbc | 外设时钟使能与复位 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：外设时钟使能与复位（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-005） |
| [r02-other-sbc-periph-006.md](./r02-other-sbc-periph-006.md) | 外设/寄存器 | other-sbc | pinctrl 设备树 pinmux 配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（BeagleBone Black（AM335x） · R02-006） |
| [r02-other-sbc-periph-007.md](./r02-other-sbc-periph-007.md) | 外设/寄存器 | other-sbc | gpiod 边沿计数与正交解码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：gpiod 边沿计数与正交解码（NVIDIA Jetson Nano/Orin Nano · R02-007） |
| [r02-other-sbc-periph-008.md](./r02-other-sbc-periph-008.md) | 外设/寄存器 | other-sbc | ADC/比较器触发与采样寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Orange Pi Zero 3/Orange Pi 3B · R02-008） |
| [r02-other-sbc-periph-009.md](./r02-other-sbc-periph-009.md) | 外设/寄存器 | other-sbc | RTC wakealarm 与 timerfd 定时 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时（NanoPi NEO3/R6S · R02-009） |
| [r02-other-sbc-periph-010.md](./r02-other-sbc-periph-010.md) | 外设/寄存器 | other-sbc | DMA/IIO 触发与 timerfd 事件 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-010） |
| [r02-other-sbc-periph-011.md](./r02-other-sbc-periph-011.md) | 外设/寄存器 | other-sbc | 中断优先级与向量表配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：中断优先级与向量表配置（BeagleBone Black（AM335x） · R02-011） |
| [r02-other-sbc-periph-012.md](./r02-other-sbc-periph-012.md) | 外设/寄存器 | other-sbc | 复位源/启动配置/BOOT 寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（NVIDIA Jetson Nano/Orin Nano · R02-012） |
| [r02-other-sbc-periph-013.md](./r02-other-sbc-periph-013.md) | 外设/寄存器 | other-sbc | 调试寄存器与断点观测 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：调试寄存器与断点观测（Orange Pi Zero 3/Orange Pi 3B · R02-013） |
| [r02-other-sbc-periph-014.md](./r02-other-sbc-periph-014.md) | 外设/寄存器 | other-sbc | GPIO 原子置位/翻转寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（NanoPi NEO3/R6S · R02-014） |
| [r02-other-sbc-periph-015.md](./r02-other-sbc-periph-015.md) | 外设/寄存器 | other-sbc | 寄存器读写宽度与保留位 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：寄存器读写宽度与保留位（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-015） |
| [r02-other-sbc-periph-016.md](./r02-other-sbc-periph-016.md) | 外设/寄存器 | other-sbc | GPIO 模式与数据寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：GPIO 模式与数据寄存器（BeagleBone Black（AM335x） · R02-016） |
| [r02-other-sbc-wiring-001.md](./r02-other-sbc-wiring-001.md) | 模块接线 | other-sbc | 光敏/LDR 与 ADC 分压 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：光敏/LDR 与 ADC 分压（BeagleBone Black（AM335x） · R02-001） |
| [r02-other-sbc-wiring-002.md](./r02-other-sbc-wiring-002.md) | 模块接线 | other-sbc | 1-Wire DS18B20 温度传感器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：1-Wire DS18B20 温度传感器（NVIDIA Jetson Nano/Orin Nano · R02-002） |
| [r02-other-sbc-wiring-003.md](./r02-other-sbc-wiring-003.md) | 模块接线 | other-sbc | 电机驱动 A4988/TB6612 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：电机驱动 A4988/TB6612（Orange Pi Zero 3/Orange Pi 3B · R02-003） |
| [r02-other-sbc-wiring-004.md](./r02-other-sbc-wiring-004.md) | 模块接线 | other-sbc | 旋转编码器 + 定时器正交解码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：旋转编码器 + 定时器正交解码（NanoPi NEO3/R6S · R02-004） |
| [r02-other-sbc-wiring-005.md](./r02-other-sbc-wiring-005.md) | 模块接线 | other-sbc | 中断按键与低功耗唤醒 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：中断按键与低功耗唤醒（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-005） |
| [r02-other-sbc-wiring-006.md](./r02-other-sbc-wiring-006.md) | 模块接线 | other-sbc | 多模块共地与电源分配 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：多模块共地与电源分配（BeagleBone Black（AM335x） · R02-006） |
| [r02-other-sbc-wiring-007.md](./r02-other-sbc-wiring-007.md) | 模块接线 | other-sbc | 电平转换 3.3V/5V 模块 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：电平转换 3.3V/5V 模块（NVIDIA Jetson Nano/Orin Nano · R02-007） |
| [r02-other-sbc-wiring-008.md](./r02-other-sbc-wiring-008.md) | 模块接线 | other-sbc | 看门狗复位与外部复位电路 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：看门狗复位与外部复位电路（Orange Pi Zero 3/Orange Pi 3B · R02-008） |
| [r02-other-sbc-wiring-009.md](./r02-other-sbc-wiring-009.md) | 模块接线 | other-sbc | 模拟传感器 I2C/SPI 读取 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：模拟传感器 I2C/SPI 读取（NanoPi NEO3/R6S · R02-009） |
| [r02-other-sbc-wiring-010.md](./r02-other-sbc-wiring-010.md) | 模块接线 | other-sbc | RTC/时钟模块与唤醒接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：RTC/时钟模块与唤醒接线（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-010） |
| [r02-other-sbc-wiring-011.md](./r02-other-sbc-wiring-011.md) | 模块接线 | other-sbc | 按键上拉与硬件去抖 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：按键上拉与硬件去抖（BeagleBone Black（AM335x） · R02-011） |
| [r02-other-sbc-toolchain-001.md](./r02-other-sbc-toolchain-001.md) | 工具链命令 | other-sbc | CMake/Kconfig 配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CMake/Kconfig 配置（BeagleBone Black（AM335x） · R02-001） |
| [r02-other-sbc-toolchain-002.md](./r02-other-sbc-toolchain-002.md) | 工具链命令 | other-sbc | OpenOCD/GDB 脚本 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：OpenOCD/GDB 脚本（NVIDIA Jetson Nano/Orin Nano · R02-002） |
| [r02-other-sbc-toolchain-003.md](./r02-other-sbc-toolchain-003.md) | 工具链命令 | other-sbc | USB/串口设备权限排查 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：USB/串口设备权限排查（Orange Pi Zero 3/Orange Pi 3B · R02-003） |
| [r02-other-sbc-toolchain-004.md](./r02-other-sbc-toolchain-004.md) | 工具链命令 | other-sbc | 批量编译与复现构建 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：批量编译与复现构建（NanoPi NEO3/R6S · R02-004） |
| [r02-other-sbc-toolchain-005.md](./r02-other-sbc-toolchain-005.md) | 工具链命令 | other-sbc | 迁移后的工具链切换 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：迁移后的工具链切换（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-005） |
| [r02-other-sbc-toolchain-006.md](./r02-other-sbc-toolchain-006.md) | 工具链命令 | other-sbc | SDK 安装与版本检查 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SDK 安装与版本检查（BeagleBone Black（AM335x） · R02-006） |
| [r02-other-sbc-toolchain-007.md](./r02-other-sbc-toolchain-007.md) | 工具链命令 | other-sbc | 目标芯片/板级选择 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：目标芯片/板级选择（NVIDIA Jetson Nano/Orin Nano · R02-007） |
| [r02-other-sbc-toolchain-008.md](./r02-other-sbc-toolchain-008.md) | 工具链命令 | other-sbc | 构建与编译命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：构建与编译命令（Orange Pi Zero 3/Orange Pi 3B · R02-008） |
| [r02-other-sbc-toolchain-009.md](./r02-other-sbc-toolchain-009.md) | 工具链命令 | other-sbc | 烧录与下载命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：烧录与下载命令（NanoPi NEO3/R6S · R02-009） |
| [r02-other-sbc-toolchain-010.md](./r02-other-sbc-toolchain-010.md) | 工具链命令 | other-sbc | 调试器连接与 GDB | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：调试器连接与 GDB（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-010） |
| [r02-other-sbc-toolchain-011.md](./r02-other-sbc-toolchain-011.md) | 工具链命令 | other-sbc | GPIO/寄存器查看命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：GPIO/寄存器查看命令（BeagleBone Black（AM335x） · R02-011） |
| [r02-other-sbc-toolchain-012.md](./r02-other-sbc-toolchain-012.md) | 工具链命令 | other-sbc | 构建产物大小分析 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：构建产物大小分析（NVIDIA Jetson Nano/Orin Nano · R02-012） |
| [r02-other-sbc-toolchain-013.md](./r02-other-sbc-toolchain-013.md) | 工具链命令 | other-sbc | 配置菜单与宏开关 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：配置菜单与宏开关（Orange Pi Zero 3/Orange Pi 3B · R02-013） |
| [r02-other-sbc-toolchain-014.md](./r02-other-sbc-toolchain-014.md) | 工具链命令 | other-sbc | 串口监视与日志过滤 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：串口监视与日志过滤（NanoPi NEO3/R6S · R02-014） |
| [r02-other-sbc-toolchain-015.md](./r02-other-sbc-toolchain-015.md) | 工具链命令 | other-sbc | 单元测试与静态检查命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：单元测试与静态检查命令（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-015） |
| [r02-other-sbc-toolchain-016.md](./r02-other-sbc-toolchain-016.md) | 工具链命令 | other-sbc | 固件签名/校验与回读 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：固件签名/校验与回读（BeagleBone Black（AM335x） · R02-016） |
| [r02-other-sbc-error-001.md](./r02-other-sbc-error-001.md) | 错误码 | other-sbc | 段错误/崩溃与栈溢出 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：段错误/崩溃与栈溢出（BeagleBone Black（AM335x） · R02-001） |
| [r02-other-sbc-error-002.md](./r02-other-sbc-error-002.md) | 错误码 | other-sbc | GPIO 输出无效/引脚占用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：GPIO 输出无效/引脚占用（NVIDIA Jetson Nano/Orin Nano · R02-002） |
| [r02-other-sbc-error-003.md](./r02-other-sbc-error-003.md) | 错误码 | other-sbc | 中断不进与中断风暴 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：中断不进与中断风暴（Orange Pi Zero 3/Orange Pi 3B · R02-003） |
| [r02-other-sbc-error-004.md](./r02-other-sbc-error-004.md) | 错误码 | other-sbc | 定时器/PWM 无输出 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：定时器/PWM 无输出（NanoPi NEO3/R6S · R02-004） |
| [r02-other-sbc-error-005.md](./r02-other-sbc-error-005.md) | 错误码 | other-sbc | 时钟/波特率偏差 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：时钟/波特率偏差（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-005） |
| [r02-other-sbc-error-006.md](./r02-other-sbc-error-006.md) | 错误码 | other-sbc | 低功耗无法唤醒/电流偏高 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：低功耗无法唤醒/电流偏高（BeagleBone Black（AM335x） · R02-006） |
| [r02-other-sbc-error-007.md](./r02-other-sbc-error-007.md) | 错误码 | other-sbc | 看门狗复位循环 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：看门狗复位循环（NVIDIA Jetson Nano/Orin Nano · R02-007） |
| [r02-other-sbc-error-008.md](./r02-other-sbc-error-008.md) | 错误码 | other-sbc | 烧录/下载连接失败 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：烧录/下载连接失败（Orange Pi Zero 3/Orange Pi 3B · R02-008） |
| [r02-other-sbc-error-009.md](./r02-other-sbc-error-009.md) | 错误码 | other-sbc | Flash/FRAM/EEPROM 读写错误 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Flash/FRAM/EEPROM 读写错误（NanoPi NEO3/R6S · R02-009） |
| [r02-other-sbc-error-010.md](./r02-other-sbc-error-010.md) | 错误码 | other-sbc | I2C/SPI 通信 NACK/超时 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C/SPI 通信 NACK/超时（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-010） |
| [r02-other-sbc-error-011.md](./r02-other-sbc-error-011.md) | 错误码 | other-sbc | ADC/模拟采样异常 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：ADC/模拟采样异常（BeagleBone Black（AM335x） · R02-011） |
| [r02-other-sbc-error-012.md](./r02-other-sbc-error-012.md) | 错误码 | other-sbc | 编译/链接错误 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：编译/链接错误（NVIDIA Jetson Nano/Orin Nano · R02-012） |
| [r02-other-sbc-api-001.md](./r02-other-sbc-api-001.md) | API 对照 | other-sbc | 低功耗进入与唤醒 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：低功耗进入与唤醒 API（BeagleBone Black（AM335x） · R02-001） |
| [r02-other-sbc-api-002.md](./r02-other-sbc-api-002.md) | API 对照 | other-sbc | 看门狗 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：看门狗 API（NVIDIA Jetson Nano/Orin Nano · R02-002） |
| [r02-other-sbc-api-003.md](./r02-other-sbc-api-003.md) | API 对照 | other-sbc | RTC/低功耗定时 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：RTC/低功耗定时 API（Orange Pi Zero 3/Orange Pi 3B · R02-003） |
| [r02-other-sbc-api-004.md](./r02-other-sbc-api-004.md) | API 对照 | other-sbc | 外设时钟配置 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：外设时钟配置 API（NanoPi NEO3/R6S · R02-004） |
| [r02-other-sbc-api-005.md](./r02-other-sbc-api-005.md) | API 对照 | other-sbc | GPIO 复用/引脚配置 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 复用/引脚配置 API（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-005） |
| [r02-other-sbc-api-006.md](./r02-other-sbc-api-006.md) | API 对照 | other-sbc | epoll 事件循环与调度优先级 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：epoll 事件循环与调度优先级（BeagleBone Black（AM335x） · R02-006） |
| [r02-other-sbc-api-007.md](./r02-other-sbc-api-007.md) | API 对照 | other-sbc | 延时/系统时基 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：延时/系统时基 API（NVIDIA Jetson Nano/Orin Nano · R02-007） |
| [r02-other-sbc-api-008.md](./r02-other-sbc-api-008.md) | API 对照 | other-sbc | ADC 触发定时器 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：ADC 触发定时器 API（Orange Pi Zero 3/Orange Pi 3B · R02-008） |
| [r02-other-sbc-api-009.md](./r02-other-sbc-api-009.md) | API 对照 | other-sbc | DMA 与定时器联动 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：DMA 与定时器联动 API（NanoPi NEO3/R6S · R02-009） |
| [r02-other-sbc-api-010.md](./r02-other-sbc-api-010.md) | API 对照 | other-sbc | 错误处理/返回码 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：错误处理/返回码 API（Lichee RV Dock / MangoPi MQ-Pro（D1） · R02-010） |
| [r02-other-sbc-api-011.md](./r02-other-sbc-api-011.md) | API 对照 | other-sbc | 不同 SDK 版本 API 差异 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：不同 SDK 版本 API 差异（BeagleBone Black（AM335x） · R02-011） |
| [r02-other-sbc-api-012.md](./r02-other-sbc-api-012.md) | API 对照 | other-sbc | 轮询 vs 中断 vs DMA 选择 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：轮询 vs 中断 vs DMA 选择（NVIDIA Jetson Nano/Orin Nano · R02-012） |
| [r02-other-sbc-api-013.md](./r02-other-sbc-api-013.md) | API 对照 | other-sbc | epoll/线程与信号安全 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：epoll/线程与信号安全（Orange Pi Zero 3/Orange Pi 3B · R02-013） |
| [r02-other-sbc-porting-001.md](./r02-other-sbc-porting-001.md) | 移植/验证 | other-sbc | 引脚复用与启动约束迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——引脚复用与启动约束迁移（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-001） |
| [r02-other-sbc-porting-002.md](./r02-other-sbc-porting-002.md) | 移植/验证 | other-sbc | RTOS/SDK 适配迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——RTOS/SDK 适配迁移（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-002） |
| [r02-other-sbc-porting-003.md](./r02-other-sbc-porting-003.md) | 移植/验证 | other-sbc | 调试引脚与烧录接口迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——调试引脚与烧录接口迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-003） |
| [r02-other-sbc-porting-004.md](./r02-other-sbc-porting-004.md) | 移植/验证 | other-sbc | RTC/低功耗定时迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——RTC/低功耗定时迁移（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-004） |
| [r02-other-sbc-porting-005.md](./r02-other-sbc-porting-005.md) | 移植/验证 | other-sbc | ADC/比较器迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——ADC/比较器迁移（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-005） |
| [r02-other-sbc-porting-006.md](./r02-other-sbc-porting-006.md) | 移植/验证 | other-sbc | DMA/缓存一致性迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——DMA/缓存一致性迁移（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-006） |
| [r02-other-sbc-porting-007.md](./r02-other-sbc-porting-007.md) | 移植/验证 | other-sbc | 错误码/日志语义迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——错误码/日志语义迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-007） |
| [r02-other-sbc-porting-008.md](./r02-other-sbc-porting-008.md) | 移植/验证 | other-sbc | 看门狗/复位源迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——看门狗/复位源迁移（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-008） |
| [r02-other-sbc-porting-009.md](./r02-other-sbc-porting-009.md) | 移植/验证 | other-sbc | 定时精度与分频迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——定时精度与分频迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-009） |
| [r02-other-sbc-porting-010.md](./r02-other-sbc-porting-010.md) | 移植/验证 | other-sbc | 量产与可制造性迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——量产与可制造性迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-010） |
| [r02-rockchip-pinout-001.md](./r02-rockchip-pinout-001.md) | 引脚映射 | rockchip | GPIO 输入输出与上下拉 | RK3568/RK3566/RK3588 引脚映射速查表：GPIO 输入输出与上下拉（RK3568（Rock 3A / 泰山派） · R02-001） |
| [r02-rockchip-pinout-002.md](./r02-rockchip-pinout-002.md) | 引脚映射 | rockchip | 中断引脚与边沿触发映射 | RK3568/RK3566/RK3588 引脚映射速查表：中断引脚与边沿触发映射（RK3566（Orange Pi 3B / Zero 3） · R02-002） |
| [r02-rockchip-pinout-003.md](./r02-rockchip-pinout-003.md) | 引脚映射 | rockchip | 定时器通道与 PWM 输出引脚 | RK3568/RK3566/RK3588 引脚映射速查表：定时器通道与 PWM 输出引脚（RK3588（Rock 5B / Orange Pi 5） · R02-003） |
| [r02-rockchip-pinout-004.md](./r02-rockchip-pinout-004.md) | 引脚映射 | rockchip | pinctrl 引脚复用与调试串口 | RK3568/RK3566/RK3588 引脚映射速查表：pinctrl 引脚复用与调试串口（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-004） |
| [r02-rockchip-pinout-005.md](./r02-rockchip-pinout-005.md) | 引脚映射 | rockchip | 低功耗唤醒引脚 | RK3568/RK3566/RK3588 引脚映射速查表：低功耗唤醒引脚（RK3568 EVB · R02-005） |
| [r02-rockchip-pinout-006.md](./r02-rockchip-pinout-006.md) | 引脚映射 | rockchip | 启动/Strapping 与复位引脚 | RK3568/RK3566/RK3588 引脚映射速查表：启动/Strapping 与复位引脚（RK3568（Rock 3A / 泰山派） · R02-006） |
| [r02-rockchip-pinout-007.md](./r02-rockchip-pinout-007.md) | 引脚映射 | rockchip | ADC/模拟输入与参考电压 | RK3568/RK3566/RK3588 引脚映射速查表：ADC/模拟输入与参考电压（RK3566（Orange Pi 3B / Zero 3） · R02-007） |
| [r02-rockchip-pinout-008.md](./r02-rockchip-pinout-008.md) | 引脚映射 | rockchip | I2C/SPI/UART 复用引脚 | RK3568/RK3566/RK3588 引脚映射速查表：I2C/SPI/UART 复用引脚（RK3588（Rock 5B / Orange Pi 5） · R02-008） |
| [r02-rockchip-pinout-009.md](./r02-rockchip-pinout-009.md) | 引脚映射 | rockchip | 板载 LED 与按键引脚 | RK3568/RK3566/RK3588 引脚映射速查表：板载 LED 与按键引脚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-009） |
| [r02-rockchip-pinout-010.md](./r02-rockchip-pinout-010.md) | 引脚映射 | rockchip | 电源、地与去耦引脚 | RK3568/RK3566/RK3588 引脚映射速查表：电源、地与去耦引脚（RK3568 EVB · R02-010） |
| [r02-rockchip-pinout-011.md](./r02-rockchip-pinout-011.md) | 引脚映射 | rockchip | 晶振与时钟引脚 | RK3568/RK3566/RK3588 引脚映射速查表：晶振与时钟引脚（RK3568（Rock 3A / 泰山派） · R02-011） |
| [r02-rockchip-pinout-012.md](./r02-rockchip-pinout-012.md) | 引脚映射 | rockchip | USB/SWD/JTAG/ISP 调试接口 | RK3568/RK3566/RK3588 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（RK3566（Orange Pi 3B / Zero 3） · R02-012） |
| [r02-rockchip-pinout-013.md](./r02-rockchip-pinout-013.md) | 引脚映射 | rockchip | Flash/PSRAM 占用引脚 | RK3568/RK3566/RK3588 引脚映射速查表：Flash/PSRAM 占用引脚（RK3588（Rock 5B / Orange Pi 5） · R02-013） |
| [r02-rockchip-pinout-014.md](./r02-rockchip-pinout-014.md) | 引脚映射 | rockchip | 外部中断引脚优先级与分组 | RK3568/RK3566/RK3588 引脚映射速查表：外部中断引脚优先级与分组（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-014） |
| [r02-rockchip-pinout-015.md](./r02-rockchip-pinout-015.md) | 引脚映射 | rockchip | 定时器输入捕获/编码器引脚 | RK3568/RK3566/RK3588 引脚映射速查表：定时器输入捕获/编码器引脚（RK3568 EVB · R02-015） |
| [r02-rockchip-pinout-016.md](./r02-rockchip-pinout-016.md) | 引脚映射 | rockchip | 看门狗与低功耗定时引脚 | RK3568/RK3566/RK3588 引脚映射速查表：看门狗与低功耗定时引脚（RK3568（Rock 3A / 泰山派） · R02-016） |
| [r02-rockchip-pinout-017.md](./r02-rockchip-pinout-017.md) | 引脚映射 | rockchip | 电机驱动/舵机 PWM 引脚 | RK3568/RK3566/RK3588 引脚映射速查表：电机驱动/舵机 PWM 引脚（RK3566（Orange Pi 3B / Zero 3） · R02-017） |
| [r02-rockchip-pinout-018.md](./r02-rockchip-pinout-018.md) | 引脚映射 | rockchip | LCD/射频/高速接口占用 | RK3568/RK3566/RK3588 引脚映射速查表：LCD/射频/高速接口占用（RK3588（Rock 5B / Orange Pi 5） · R02-018） |
| [r02-rockchip-pinout-019.md](./r02-rockchip-pinout-019.md) | 引脚映射 | rockchip | GPIO 驱动能力与电流预算 | RK3568/RK3566/RK3588 引脚映射速查表：GPIO 驱动能力与电流预算（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-019） |
| [r02-rockchip-pinout-020.md](./r02-rockchip-pinout-020.md) | 引脚映射 | rockchip | 跨封装引脚兼容性 | RK3568/RK3566/RK3588 引脚映射速查表：跨封装引脚兼容性（RK3568 EVB · R02-020） |
| [r02-rockchip-pinout-021.md](./r02-rockchip-pinout-021.md) | 引脚映射 | rockchip | GPIO 输入输出与上下拉 | RK3568/RK3566/RK3588 引脚映射速查表：GPIO 输入输出与上下拉（RK3568（Rock 3A / 泰山派） · R02-021） |
| [r02-rockchip-pinout-022.md](./r02-rockchip-pinout-022.md) | 引脚映射 | rockchip | 中断引脚与边沿触发映射 | RK3568/RK3566/RK3588 引脚映射速查表：中断引脚与边沿触发映射（RK3566（Orange Pi 3B / Zero 3） · R02-022） |
| [r02-rockchip-pinout-023.md](./r02-rockchip-pinout-023.md) | 引脚映射 | rockchip | 定时器通道与 PWM 输出引脚 | RK3568/RK3566/RK3588 引脚映射速查表：定时器通道与 PWM 输出引脚（RK3588（Rock 5B / Orange Pi 5） · R02-023） |
| [r02-rockchip-pinout-024.md](./r02-rockchip-pinout-024.md) | 引脚映射 | rockchip | pinctrl 引脚复用与调试串口 | RK3568/RK3566/RK3588 引脚映射速查表：pinctrl 引脚复用与调试串口（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-024） |
| [r02-rockchip-periph-001.md](./r02-rockchip-periph-001.md) | 外设/寄存器 | rockchip | pwmchip sysfs 通道配置 | RK3568/RK3566/RK3588 外设/寄存器速查表：pwmchip sysfs 通道配置（RK3568（Rock 3A / 泰山派） · R02-001） |
| [r02-rockchip-periph-002.md](./r02-rockchip-periph-002.md) | 外设/寄存器 | rockchip | PWM 禁用与安全极性 | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 禁用与安全极性（RK3566（Orange Pi 3B / Zero 3） · R02-002） |
| [r02-rockchip-periph-003.md](./r02-rockchip-periph-003.md) | 外设/寄存器 | rockchip | 低功耗模式与唤醒寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：低功耗模式与唤醒寄存器（RK3588（Rock 5B / Orange Pi 5） · R02-003） |
| [r02-rockchip-periph-004.md](./r02-rockchip-periph-004.md) | 外设/寄存器 | rockchip | /dev/watchdog 与系统守护 | RK3568/RK3566/RK3588 外设/寄存器速查表：/dev/watchdog 与系统守护（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-004） |
| [r02-rockchip-periph-005.md](./r02-rockchip-periph-005.md) | 外设/寄存器 | rockchip | 外设时钟使能与复位 | RK3568/RK3566/RK3588 外设/寄存器速查表：外设时钟使能与复位（RK3568 EVB · R02-005） |
| [r02-rockchip-periph-006.md](./r02-rockchip-periph-006.md) | 外设/寄存器 | rockchip | pinctrl 设备树 pinmux 配置 | RK3568/RK3566/RK3588 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（RK3568（Rock 3A / 泰山派） · R02-006） |
| [r02-rockchip-periph-007.md](./r02-rockchip-periph-007.md) | 外设/寄存器 | rockchip | gpiod 边沿计数与正交解码 | RK3568/RK3566/RK3588 外设/寄存器速查表：gpiod 边沿计数与正交解码（RK3566（Orange Pi 3B / Zero 3） · R02-007） |
| [r02-rockchip-periph-008.md](./r02-rockchip-periph-008.md) | 外设/寄存器 | rockchip | ADC/比较器触发与采样寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：ADC/比较器触发与采样寄存器（RK3588（Rock 5B / Orange Pi 5） · R02-008） |
| [r02-rockchip-periph-009.md](./r02-rockchip-periph-009.md) | 外设/寄存器 | rockchip | RTC wakealarm 与 timerfd 定时 | RK3568/RK3566/RK3588 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-009） |
| [r02-rockchip-periph-010.md](./r02-rockchip-periph-010.md) | 外设/寄存器 | rockchip | DMA/IIO 触发与 timerfd 事件 | RK3568/RK3566/RK3588 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（RK3568 EVB · R02-010） |
| [r02-rockchip-periph-011.md](./r02-rockchip-periph-011.md) | 外设/寄存器 | rockchip | 中断优先级与向量表配置 | RK3568/RK3566/RK3588 外设/寄存器速查表：中断优先级与向量表配置（RK3568（Rock 3A / 泰山派） · R02-011） |
| [r02-rockchip-periph-012.md](./r02-rockchip-periph-012.md) | 外设/寄存器 | rockchip | 复位源/启动配置/BOOT 寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（RK3566（Orange Pi 3B / Zero 3） · R02-012） |
| [r02-rockchip-periph-013.md](./r02-rockchip-periph-013.md) | 外设/寄存器 | rockchip | 调试寄存器与断点观测 | RK3568/RK3566/RK3588 外设/寄存器速查表：调试寄存器与断点观测（RK3588（Rock 5B / Orange Pi 5） · R02-013） |
| [r02-rockchip-periph-014.md](./r02-rockchip-periph-014.md) | 外设/寄存器 | rockchip | GPIO 原子置位/翻转寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-014） |
| [r02-rockchip-periph-015.md](./r02-rockchip-periph-015.md) | 外设/寄存器 | rockchip | 寄存器读写宽度与保留位 | RK3568/RK3566/RK3588 外设/寄存器速查表：寄存器读写宽度与保留位（RK3568 EVB · R02-015） |
| [r02-rockchip-periph-016.md](./r02-rockchip-periph-016.md) | 外设/寄存器 | rockchip | GPIO 模式与数据寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 模式与数据寄存器（RK3568（Rock 3A / 泰山派） · R02-016） |
| [r02-rockchip-periph-017.md](./r02-rockchip-periph-017.md) | 外设/寄存器 | rockchip | 上下拉/开漏/驱动强度配置 | RK3568/RK3566/RK3588 外设/寄存器速查表：上下拉/开漏/驱动强度配置（RK3566（Orange Pi 3B / Zero 3） · R02-017） |
| [r02-rockchip-periph-018.md](./r02-rockchip-periph-018.md) | 外设/寄存器 | rockchip | GPIO 中断使能与标志清除 | RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 中断使能与标志清除（RK3588（Rock 5B / Orange Pi 5） · R02-018） |
| [r02-rockchip-wiring-001.md](./r02-rockchip-wiring-001.md) | 模块接线 | rockchip | 光敏/LDR 与 ADC 分压 | RK3568/RK3566/RK3588 模块接线速查表：光敏/LDR 与 ADC 分压（RK3568（Rock 3A / 泰山派） · R02-001） |
| [r02-rockchip-wiring-002.md](./r02-rockchip-wiring-002.md) | 模块接线 | rockchip | 1-Wire DS18B20 温度传感器 | RK3568/RK3566/RK3588 模块接线速查表：1-Wire DS18B20 温度传感器（RK3566（Orange Pi 3B / Zero 3） · R02-002） |
| [r02-rockchip-wiring-003.md](./r02-rockchip-wiring-003.md) | 模块接线 | rockchip | 电机驱动 A4988/TB6612 | RK3568/RK3566/RK3588 模块接线速查表：电机驱动 A4988/TB6612（RK3588（Rock 5B / Orange Pi 5） · R02-003） |
| [r02-rockchip-wiring-004.md](./r02-rockchip-wiring-004.md) | 模块接线 | rockchip | 旋转编码器 + 定时器正交解码 | RK3568/RK3566/RK3588 模块接线速查表：旋转编码器 + 定时器正交解码（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-004） |
| [r02-rockchip-wiring-005.md](./r02-rockchip-wiring-005.md) | 模块接线 | rockchip | 中断按键与低功耗唤醒 | RK3568/RK3566/RK3588 模块接线速查表：中断按键与低功耗唤醒（RK3568 EVB · R02-005） |
| [r02-rockchip-wiring-006.md](./r02-rockchip-wiring-006.md) | 模块接线 | rockchip | 多模块共地与电源分配 | RK3568/RK3566/RK3588 模块接线速查表：多模块共地与电源分配（RK3568（Rock 3A / 泰山派） · R02-006） |
| [r02-rockchip-wiring-007.md](./r02-rockchip-wiring-007.md) | 模块接线 | rockchip | 电平转换 3.3V/5V 模块 | RK3568/RK3566/RK3588 模块接线速查表：电平转换 3.3V/5V 模块（RK3566（Orange Pi 3B / Zero 3） · R02-007） |
| [r02-rockchip-wiring-008.md](./r02-rockchip-wiring-008.md) | 模块接线 | rockchip | 看门狗复位与外部复位电路 | RK3568/RK3566/RK3588 模块接线速查表：看门狗复位与外部复位电路（RK3588（Rock 5B / Orange Pi 5） · R02-008） |
| [r02-rockchip-wiring-009.md](./r02-rockchip-wiring-009.md) | 模块接线 | rockchip | 模拟传感器 I2C/SPI 读取 | RK3568/RK3566/RK3588 模块接线速查表：模拟传感器 I2C/SPI 读取（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-009） |
| [r02-rockchip-wiring-010.md](./r02-rockchip-wiring-010.md) | 模块接线 | rockchip | RTC/时钟模块与唤醒接线 | RK3568/RK3566/RK3588 模块接线速查表：RTC/时钟模块与唤醒接线（RK3568 EVB · R02-010） |
| [r02-rockchip-wiring-011.md](./r02-rockchip-wiring-011.md) | 模块接线 | rockchip | 按键上拉与硬件去抖 | RK3568/RK3566/RK3588 模块接线速查表：按键上拉与硬件去抖（RK3568（Rock 3A / 泰山派） · R02-011） |
| [r02-rockchip-wiring-012.md](./r02-rockchip-wiring-012.md) | 模块接线 | rockchip | 旋转编码器 EC11 接线 | RK3568/RK3566/RK3588 模块接线速查表：旋转编码器 EC11 接线（RK3566（Orange Pi 3B / Zero 3） · R02-012） |
| [r02-rockchip-toolchain-001.md](./r02-rockchip-toolchain-001.md) | 工具链命令 | rockchip | CMake/Kconfig 配置 | RK3568/RK3566/RK3588 工具链命令速查表：CMake/Kconfig 配置（RK3568（Rock 3A / 泰山派） · R02-001） |
| [r02-rockchip-toolchain-002.md](./r02-rockchip-toolchain-002.md) | 工具链命令 | rockchip | OpenOCD/GDB 脚本 | RK3568/RK3566/RK3588 工具链命令速查表：OpenOCD/GDB 脚本（RK3566（Orange Pi 3B / Zero 3） · R02-002） |
| [r02-rockchip-toolchain-003.md](./r02-rockchip-toolchain-003.md) | 工具链命令 | rockchip | USB/串口设备权限排查 | RK3568/RK3566/RK3588 工具链命令速查表：USB/串口设备权限排查（RK3588（Rock 5B / Orange Pi 5） · R02-003） |
| [r02-rockchip-toolchain-004.md](./r02-rockchip-toolchain-004.md) | 工具链命令 | rockchip | 批量编译与复现构建 | RK3568/RK3566/RK3588 工具链命令速查表：批量编译与复现构建（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-004） |
| [r02-rockchip-toolchain-005.md](./r02-rockchip-toolchain-005.md) | 工具链命令 | rockchip | 迁移后的工具链切换 | RK3568/RK3566/RK3588 工具链命令速查表：迁移后的工具链切换（RK3568 EVB · R02-005） |
| [r02-rockchip-toolchain-006.md](./r02-rockchip-toolchain-006.md) | 工具链命令 | rockchip | SDK 安装与版本检查 | RK3568/RK3566/RK3588 工具链命令速查表：SDK 安装与版本检查（RK3568（Rock 3A / 泰山派） · R02-006） |
| [r02-rockchip-toolchain-007.md](./r02-rockchip-toolchain-007.md) | 工具链命令 | rockchip | 目标芯片/板级选择 | RK3568/RK3566/RK3588 工具链命令速查表：目标芯片/板级选择（RK3566（Orange Pi 3B / Zero 3） · R02-007） |
| [r02-rockchip-toolchain-008.md](./r02-rockchip-toolchain-008.md) | 工具链命令 | rockchip | 构建与编译命令 | RK3568/RK3566/RK3588 工具链命令速查表：构建与编译命令（RK3588（Rock 5B / Orange Pi 5） · R02-008） |
| [r02-rockchip-toolchain-009.md](./r02-rockchip-toolchain-009.md) | 工具链命令 | rockchip | 烧录与下载命令 | RK3568/RK3566/RK3588 工具链命令速查表：烧录与下载命令（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-009） |
| [r02-rockchip-toolchain-010.md](./r02-rockchip-toolchain-010.md) | 工具链命令 | rockchip | 调试器连接与 GDB | RK3568/RK3566/RK3588 工具链命令速查表：调试器连接与 GDB（RK3568 EVB · R02-010） |
| [r02-rockchip-toolchain-011.md](./r02-rockchip-toolchain-011.md) | 工具链命令 | rockchip | GPIO/寄存器查看命令 | RK3568/RK3566/RK3588 工具链命令速查表：GPIO/寄存器查看命令（RK3568（Rock 3A / 泰山派） · R02-011） |
| [r02-rockchip-toolchain-012.md](./r02-rockchip-toolchain-012.md) | 工具链命令 | rockchip | 构建产物大小分析 | RK3568/RK3566/RK3588 工具链命令速查表：构建产物大小分析（RK3566（Orange Pi 3B / Zero 3） · R02-012） |
| [r02-rockchip-toolchain-013.md](./r02-rockchip-toolchain-013.md) | 工具链命令 | rockchip | 配置菜单与宏开关 | RK3568/RK3566/RK3588 工具链命令速查表：配置菜单与宏开关（RK3588（Rock 5B / Orange Pi 5） · R02-013） |
| [r02-rockchip-toolchain-014.md](./r02-rockchip-toolchain-014.md) | 工具链命令 | rockchip | 串口监视与日志过滤 | RK3568/RK3566/RK3588 工具链命令速查表：串口监视与日志过滤（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-014） |
| [r02-rockchip-toolchain-015.md](./r02-rockchip-toolchain-015.md) | 工具链命令 | rockchip | 单元测试与静态检查命令 | RK3568/RK3566/RK3588 工具链命令速查表：单元测试与静态检查命令（RK3568 EVB · R02-015） |
| [r02-rockchip-toolchain-016.md](./r02-rockchip-toolchain-016.md) | 工具链命令 | rockchip | 固件签名/校验与回读 | RK3568/RK3566/RK3588 工具链命令速查表：固件签名/校验与回读（RK3568（Rock 3A / 泰山派） · R02-016） |
| [r02-rockchip-toolchain-017.md](./r02-rockchip-toolchain-017.md) | 工具链命令 | rockchip | 熔丝/选项字节/BOOT 配置 | RK3568/RK3566/RK3588 工具链命令速查表：熔丝/选项字节/BOOT 配置（RK3566（Orange Pi 3B / Zero 3） · R02-017） |
| [r02-rockchip-toolchain-018.md](./r02-rockchip-toolchain-018.md) | 工具链命令 | rockchip | 时钟/定时器波形观测 | RK3568/RK3566/RK3588 工具链命令速查表：时钟/定时器波形观测（RK3588（Rock 5B / Orange Pi 5） · R02-018） |
| [r02-rockchip-error-001.md](./r02-rockchip-error-001.md) | 错误码 | rockchip | 段错误/崩溃与栈溢出 | RK3568/RK3566/RK3588 错误码速查表：段错误/崩溃与栈溢出（RK3568（Rock 3A / 泰山派） · R02-001） |
| [r02-rockchip-error-002.md](./r02-rockchip-error-002.md) | 错误码 | rockchip | GPIO 输出无效/引脚占用 | RK3568/RK3566/RK3588 错误码速查表：GPIO 输出无效/引脚占用（RK3566（Orange Pi 3B / Zero 3） · R02-002） |
| [r02-rockchip-error-003.md](./r02-rockchip-error-003.md) | 错误码 | rockchip | 中断不进与中断风暴 | RK3568/RK3566/RK3588 错误码速查表：中断不进与中断风暴（RK3588（Rock 5B / Orange Pi 5） · R02-003） |
| [r02-rockchip-error-004.md](./r02-rockchip-error-004.md) | 错误码 | rockchip | 定时器/PWM 无输出 | RK3568/RK3566/RK3588 错误码速查表：定时器/PWM 无输出（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-004） |
| [r02-rockchip-error-005.md](./r02-rockchip-error-005.md) | 错误码 | rockchip | 时钟/波特率偏差 | RK3568/RK3566/RK3588 错误码速查表：时钟/波特率偏差（RK3568 EVB · R02-005） |
| [r02-rockchip-error-006.md](./r02-rockchip-error-006.md) | 错误码 | rockchip | 低功耗无法唤醒/电流偏高 | RK3568/RK3566/RK3588 错误码速查表：低功耗无法唤醒/电流偏高（RK3568（Rock 3A / 泰山派） · R02-006） |
| [r02-rockchip-error-007.md](./r02-rockchip-error-007.md) | 错误码 | rockchip | 看门狗复位循环 | RK3568/RK3566/RK3588 错误码速查表：看门狗复位循环（RK3566（Orange Pi 3B / Zero 3） · R02-007） |
| [r02-rockchip-error-008.md](./r02-rockchip-error-008.md) | 错误码 | rockchip | 烧录/下载连接失败 | RK3568/RK3566/RK3588 错误码速查表：烧录/下载连接失败（RK3588（Rock 5B / Orange Pi 5） · R02-008） |
| [r02-rockchip-error-009.md](./r02-rockchip-error-009.md) | 错误码 | rockchip | Flash/FRAM/EEPROM 读写错误 | RK3568/RK3566/RK3588 错误码速查表：Flash/FRAM/EEPROM 读写错误（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-009） |
| [r02-rockchip-error-010.md](./r02-rockchip-error-010.md) | 错误码 | rockchip | I2C/SPI 通信 NACK/超时 | RK3568/RK3566/RK3588 错误码速查表：I2C/SPI 通信 NACK/超时（RK3568 EVB · R02-010） |
| [r02-rockchip-error-011.md](./r02-rockchip-error-011.md) | 错误码 | rockchip | ADC/模拟采样异常 | RK3568/RK3566/RK3588 错误码速查表：ADC/模拟采样异常（RK3568（Rock 3A / 泰山派） · R02-011） |
| [r02-rockchip-error-012.md](./r02-rockchip-error-012.md) | 错误码 | rockchip | 编译/链接错误 | RK3568/RK3566/RK3588 错误码速查表：编译/链接错误（RK3566（Orange Pi 3B / Zero 3） · R02-012） |
| [r02-rockchip-error-013.md](./r02-rockchip-error-013.md) | 错误码 | rockchip | 版本/芯片/板级不匹配 | RK3568/RK3566/RK3588 错误码速查表：版本/芯片/板级不匹配（RK3588（Rock 5B / Orange Pi 5） · R02-013） |
| [r02-rockchip-api-001.md](./r02-rockchip-api-001.md) | API 对照 | rockchip | 低功耗进入与唤醒 API | RK3568/RK3566/RK3588 API 对照速查表：低功耗进入与唤醒 API（RK3568（Rock 3A / 泰山派） · R02-001） |
| [r02-rockchip-api-002.md](./r02-rockchip-api-002.md) | API 对照 | rockchip | 看门狗 API | RK3568/RK3566/RK3588 API 对照速查表：看门狗 API（RK3566（Orange Pi 3B / Zero 3） · R02-002） |
| [r02-rockchip-api-003.md](./r02-rockchip-api-003.md) | API 对照 | rockchip | RTC/低功耗定时 API | RK3568/RK3566/RK3588 API 对照速查表：RTC/低功耗定时 API（RK3588（Rock 5B / Orange Pi 5） · R02-003） |
| [r02-rockchip-api-004.md](./r02-rockchip-api-004.md) | API 对照 | rockchip | 外设时钟配置 API | RK3568/RK3566/RK3588 API 对照速查表：外设时钟配置 API（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-004） |
| [r02-rockchip-api-005.md](./r02-rockchip-api-005.md) | API 对照 | rockchip | GPIO 复用/引脚配置 API | RK3568/RK3566/RK3588 API 对照速查表：GPIO 复用/引脚配置 API（RK3568 EVB · R02-005） |
| [r02-rockchip-api-006.md](./r02-rockchip-api-006.md) | API 对照 | rockchip | epoll 事件循环与调度优先级 | RK3568/RK3566/RK3588 API 对照速查表：epoll 事件循环与调度优先级（RK3568（Rock 3A / 泰山派） · R02-006） |
| [r02-rockchip-api-007.md](./r02-rockchip-api-007.md) | API 对照 | rockchip | 延时/系统时基 API | RK3568/RK3566/RK3588 API 对照速查表：延时/系统时基 API（RK3566（Orange Pi 3B / Zero 3） · R02-007） |
| [r02-rockchip-api-008.md](./r02-rockchip-api-008.md) | API 对照 | rockchip | ADC 触发定时器 API | RK3568/RK3566/RK3588 API 对照速查表：ADC 触发定时器 API（RK3588（Rock 5B / Orange Pi 5） · R02-008） |
| [r02-rockchip-api-009.md](./r02-rockchip-api-009.md) | API 对照 | rockchip | DMA 与定时器联动 API | RK3568/RK3566/RK3588 API 对照速查表：DMA 与定时器联动 API（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-009） |
| [r02-rockchip-api-010.md](./r02-rockchip-api-010.md) | API 对照 | rockchip | 错误处理/返回码 API | RK3568/RK3566/RK3588 API 对照速查表：错误处理/返回码 API（RK3568 EVB · R02-010） |
| [r02-rockchip-api-011.md](./r02-rockchip-api-011.md) | API 对照 | rockchip | 不同 SDK 版本 API 差异 | RK3568/RK3566/RK3588 API 对照速查表：不同 SDK 版本 API 差异（RK3568（Rock 3A / 泰山派） · R02-011） |
| [r02-rockchip-api-012.md](./r02-rockchip-api-012.md) | API 对照 | rockchip | 轮询 vs 中断 vs DMA 选择 | RK3568/RK3566/RK3588 API 对照速查表：轮询 vs 中断 vs DMA 选择（RK3566（Orange Pi 3B / Zero 3） · R02-012） |
| [r02-rockchip-api-013.md](./r02-rockchip-api-013.md) | API 对照 | rockchip | epoll/线程与信号安全 | RK3568/RK3566/RK3588 API 对照速查表：epoll/线程与信号安全（RK3588（Rock 5B / Orange Pi 5） · R02-013） |
| [r02-rockchip-api-014.md](./r02-rockchip-api-014.md) | API 对照 | rockchip | 裸机/Arduino/MicroPython API 对照 | RK3568/RK3566/RK3588 API 对照速查表：裸机/Arduino/MicroPython API 对照（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R02-014） |
| [r02-rockchip-porting-001.md](./r02-rockchip-porting-001.md) | 移植/验证 | rockchip | 引脚复用与启动约束迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——引脚复用与启动约束迁移（STM32F4 → RK3568/RK3566/RK3588 · R02-001） |
| [r02-rockchip-porting-002.md](./r02-rockchip-porting-002.md) | 移植/验证 | rockchip | RTOS/SDK 适配迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——RTOS/SDK 适配迁移（ESP32-S3 → RK3568/RK3566/RK3588 · R02-002） |
| [r02-rockchip-porting-003.md](./r02-rockchip-porting-003.md) | 移植/验证 | rockchip | 调试引脚与烧录接口迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——调试引脚与烧录接口迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R02-003） |
| [r02-rockchip-porting-004.md](./r02-rockchip-porting-004.md) | 移植/验证 | rockchip | RTC/低功耗定时迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——RTC/低功耗定时迁移（STM32F4 → RK3568/RK3566/RK3588 · R02-004） |
| [r02-rockchip-porting-005.md](./r02-rockchip-porting-005.md) | 移植/验证 | rockchip | ADC/比较器迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 RK3568/RK3566/RK3588——ADC/比较器迁移（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 · R02-005） |
| [r02-rockchip-porting-006.md](./r02-rockchip-porting-006.md) | 移植/验证 | rockchip | DMA/缓存一致性迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——DMA/缓存一致性迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R02-006） |
| [r02-rockchip-porting-007.md](./r02-rockchip-porting-007.md) | 移植/验证 | rockchip | 错误码/日志语义迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——错误码/日志语义迁移（ESP32-S3 → RK3568/RK3566/RK3588 · R02-007） |
| [r02-rockchip-porting-008.md](./r02-rockchip-porting-008.md) | 移植/验证 | rockchip | 看门狗/复位源迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——看门狗/复位源迁移（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R02-008） |
| [r02-rockchip-porting-009.md](./r02-rockchip-porting-009.md) | 移植/验证 | rockchip | 定时精度与分频迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——定时精度与分频迁移（ESP32-S3 → RK3568/RK3566/RK3588 · R02-009） |
| [r02-rockchip-porting-010.md](./r02-rockchip-porting-010.md) | 移植/验证 | rockchip | 量产与可制造性迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——量产与可制造性迁移（ESP32-S3 → RK3568/RK3566/RK3588 · R02-010） |
| [r02-rockchip-porting-011.md](./r02-rockchip-porting-011.md) | 移植/验证 | rockchip | GPIO 与引脚映射迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——GPIO 与引脚映射迁移（STM32F4 → RK3568/RK3566/RK3588 · R02-011） |
| [r02-rpi-pinout-001.md](./r02-rpi-pinout-001.md) | 引脚映射 | rpi | GPIO 输入输出与上下拉 | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO 输入输出与上下拉（Raspberry Pi 5 (8GB) · R02-001） |
| [r02-rpi-pinout-002.md](./r02-rpi-pinout-002.md) | 引脚映射 | rpi | 中断引脚与边沿触发映射 | 树莓派 3/4/5/Zero 引脚映射速查表：中断引脚与边沿触发映射（Raspberry Pi 4B · R02-002） |
| [r02-rpi-pinout-003.md](./r02-rpi-pinout-003.md) | 引脚映射 | rpi | 定时器通道与 PWM 输出引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：定时器通道与 PWM 输出引脚（Raspberry Pi 3B+ · R02-003） |
| [r02-rpi-pinout-004.md](./r02-rpi-pinout-004.md) | 引脚映射 | rpi | pinctrl 引脚复用与调试串口 | 树莓派 3/4/5/Zero 引脚映射速查表：pinctrl 引脚复用与调试串口（Raspberry Pi Zero 2 W · R02-004） |
| [r02-rpi-pinout-005.md](./r02-rpi-pinout-005.md) | 引脚映射 | rpi | 低功耗唤醒引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：低功耗唤醒引脚（Raspberry Pi CM4 · R02-005） |
| [r02-rpi-pinout-006.md](./r02-rpi-pinout-006.md) | 引脚映射 | rpi | 启动/Strapping 与复位引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：启动/Strapping 与复位引脚（Raspberry Pi 5 (8GB) · R02-006） |
| [r02-rpi-pinout-007.md](./r02-rpi-pinout-007.md) | 引脚映射 | rpi | ADC/模拟输入与参考电压 | 树莓派 3/4/5/Zero 引脚映射速查表：ADC/模拟输入与参考电压（Raspberry Pi 4B · R02-007） |
| [r02-rpi-pinout-008.md](./r02-rpi-pinout-008.md) | 引脚映射 | rpi | I2C/SPI/UART 复用引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C/SPI/UART 复用引脚（Raspberry Pi 3B+ · R02-008） |
| [r02-rpi-pinout-009.md](./r02-rpi-pinout-009.md) | 引脚映射 | rpi | 板载 LED 与按键引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：板载 LED 与按键引脚（Raspberry Pi Zero 2 W · R02-009） |
| [r02-rpi-pinout-010.md](./r02-rpi-pinout-010.md) | 引脚映射 | rpi | 电源、地与去耦引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：电源、地与去耦引脚（Raspberry Pi CM4 · R02-010） |
| [r02-rpi-pinout-011.md](./r02-rpi-pinout-011.md) | 引脚映射 | rpi | 晶振与时钟引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：晶振与时钟引脚（Raspberry Pi 5 (8GB) · R02-011） |
| [r02-rpi-pinout-012.md](./r02-rpi-pinout-012.md) | 引脚映射 | rpi | USB/SWD/JTAG/ISP 调试接口 | 树莓派 3/4/5/Zero 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Raspberry Pi 4B · R02-012） |
| [r02-rpi-pinout-013.md](./r02-rpi-pinout-013.md) | 引脚映射 | rpi | Flash/PSRAM 占用引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM 占用引脚（Raspberry Pi 3B+ · R02-013） |
| [r02-rpi-pinout-014.md](./r02-rpi-pinout-014.md) | 引脚映射 | rpi | 外部中断引脚优先级与分组 | 树莓派 3/4/5/Zero 引脚映射速查表：外部中断引脚优先级与分组（Raspberry Pi Zero 2 W · R02-014） |
| [r02-rpi-pinout-015.md](./r02-rpi-pinout-015.md) | 引脚映射 | rpi | 定时器输入捕获/编码器引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：定时器输入捕获/编码器引脚（Raspberry Pi CM4 · R02-015） |
| [r02-rpi-pinout-016.md](./r02-rpi-pinout-016.md) | 引脚映射 | rpi | 看门狗与低功耗定时引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：看门狗与低功耗定时引脚（Raspberry Pi 5 (8GB) · R02-016） |
| [r02-rpi-pinout-017.md](./r02-rpi-pinout-017.md) | 引脚映射 | rpi | 电机驱动/舵机 PWM 引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：电机驱动/舵机 PWM 引脚（Raspberry Pi 4B · R02-017） |
| [r02-rpi-pinout-018.md](./r02-rpi-pinout-018.md) | 引脚映射 | rpi | LCD/射频/高速接口占用 | 树莓派 3/4/5/Zero 引脚映射速查表：LCD/射频/高速接口占用（Raspberry Pi 3B+ · R02-018） |
| [r02-rpi-pinout-019.md](./r02-rpi-pinout-019.md) | 引脚映射 | rpi | GPIO 驱动能力与电流预算 | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO 驱动能力与电流预算（Raspberry Pi Zero 2 W · R02-019） |
| [r02-rpi-pinout-020.md](./r02-rpi-pinout-020.md) | 引脚映射 | rpi | 跨封装引脚兼容性 | 树莓派 3/4/5/Zero 引脚映射速查表：跨封装引脚兼容性（Raspberry Pi CM4 · R02-020） |
| [r02-rpi-pinout-021.md](./r02-rpi-pinout-021.md) | 引脚映射 | rpi | GPIO 输入输出与上下拉 | 树莓派 3/4/5/Zero 引脚映射速查表：GPIO 输入输出与上下拉（Raspberry Pi 5 (8GB) · R02-021） |
| [r02-rpi-pinout-022.md](./r02-rpi-pinout-022.md) | 引脚映射 | rpi | 中断引脚与边沿触发映射 | 树莓派 3/4/5/Zero 引脚映射速查表：中断引脚与边沿触发映射（Raspberry Pi 4B · R02-022） |
| [r02-rpi-pinout-023.md](./r02-rpi-pinout-023.md) | 引脚映射 | rpi | 定时器通道与 PWM 输出引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：定时器通道与 PWM 输出引脚（Raspberry Pi 3B+ · R02-023） |
| [r02-rpi-pinout-024.md](./r02-rpi-pinout-024.md) | 引脚映射 | rpi | pinctrl 引脚复用与调试串口 | 树莓派 3/4/5/Zero 引脚映射速查表：pinctrl 引脚复用与调试串口（Raspberry Pi Zero 2 W · R02-024） |
| [r02-rpi-pinout-025.md](./r02-rpi-pinout-025.md) | 引脚映射 | rpi | 低功耗唤醒引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：低功耗唤醒引脚（Raspberry Pi CM4 · R02-025） |
| [r02-rpi-pinout-026.md](./r02-rpi-pinout-026.md) | 引脚映射 | rpi | 启动/Strapping 与复位引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：启动/Strapping 与复位引脚（Raspberry Pi 5 (8GB) · R02-026） |
| [r02-rpi-pinout-027.md](./r02-rpi-pinout-027.md) | 引脚映射 | rpi | ADC/模拟输入与参考电压 | 树莓派 3/4/5/Zero 引脚映射速查表：ADC/模拟输入与参考电压（Raspberry Pi 4B · R02-027） |
| [r02-rpi-pinout-028.md](./r02-rpi-pinout-028.md) | 引脚映射 | rpi | I2C/SPI/UART 复用引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C/SPI/UART 复用引脚（Raspberry Pi 3B+ · R02-028） |
| [r02-rpi-pinout-029.md](./r02-rpi-pinout-029.md) | 引脚映射 | rpi | 板载 LED 与按键引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：板载 LED 与按键引脚（Raspberry Pi Zero 2 W · R02-029） |
| [r02-rpi-pinout-030.md](./r02-rpi-pinout-030.md) | 引脚映射 | rpi | 电源、地与去耦引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：电源、地与去耦引脚（Raspberry Pi CM4 · R02-030） |
| [r02-rpi-pinout-031.md](./r02-rpi-pinout-031.md) | 引脚映射 | rpi | 晶振与时钟引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：晶振与时钟引脚（Raspberry Pi 5 (8GB) · R02-031） |
| [r02-rpi-pinout-032.md](./r02-rpi-pinout-032.md) | 引脚映射 | rpi | USB/SWD/JTAG/ISP 调试接口 | 树莓派 3/4/5/Zero 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Raspberry Pi 4B · R02-032） |
| [r02-rpi-pinout-033.md](./r02-rpi-pinout-033.md) | 引脚映射 | rpi | Flash/PSRAM 占用引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM 占用引脚（Raspberry Pi 3B+ · R02-033） |
| [r02-rpi-periph-001.md](./r02-rpi-periph-001.md) | 外设/寄存器 | rpi | pwmchip sysfs 通道配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：pwmchip sysfs 通道配置（Raspberry Pi 5 (8GB) · R02-001） |
| [r02-rpi-periph-002.md](./r02-rpi-periph-002.md) | 外设/寄存器 | rpi | PWM 禁用与安全极性 | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 禁用与安全极性（Raspberry Pi 4B · R02-002） |
| [r02-rpi-periph-003.md](./r02-rpi-periph-003.md) | 外设/寄存器 | rpi | 低功耗模式与唤醒寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒寄存器（Raspberry Pi 3B+ · R02-003） |
| [r02-rpi-periph-004.md](./r02-rpi-periph-004.md) | 外设/寄存器 | rpi | /dev/watchdog 与系统守护 | 树莓派 3/4/5/Zero 外设/寄存器速查表：/dev/watchdog 与系统守护（Raspberry Pi Zero 2 W · R02-004） |
| [r02-rpi-periph-005.md](./r02-rpi-periph-005.md) | 外设/寄存器 | rpi | 外设时钟使能与复位 | 树莓派 3/4/5/Zero 外设/寄存器速查表：外设时钟使能与复位（Raspberry Pi CM4 · R02-005） |
| [r02-rpi-periph-006.md](./r02-rpi-periph-006.md) | 外设/寄存器 | rpi | pinctrl 设备树 pinmux 配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（Raspberry Pi 5 (8GB) · R02-006） |
| [r02-rpi-periph-007.md](./r02-rpi-periph-007.md) | 外设/寄存器 | rpi | gpiod 边沿计数与正交解码 | 树莓派 3/4/5/Zero 外设/寄存器速查表：gpiod 边沿计数与正交解码（Raspberry Pi 4B · R02-007） |
| [r02-rpi-periph-008.md](./r02-rpi-periph-008.md) | 外设/寄存器 | rpi | ADC/比较器触发与采样寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Raspberry Pi 3B+ · R02-008） |
| [r02-rpi-periph-009.md](./r02-rpi-periph-009.md) | 外设/寄存器 | rpi | RTC wakealarm 与 timerfd 定时 | 树莓派 3/4/5/Zero 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时（Raspberry Pi Zero 2 W · R02-009） |
| [r02-rpi-periph-010.md](./r02-rpi-periph-010.md) | 外设/寄存器 | rpi | DMA/IIO 触发与 timerfd 事件 | 树莓派 3/4/5/Zero 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（Raspberry Pi CM4 · R02-010） |
| [r02-rpi-periph-011.md](./r02-rpi-periph-011.md) | 外设/寄存器 | rpi | 中断优先级与向量表配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：中断优先级与向量表配置（Raspberry Pi 5 (8GB) · R02-011） |
| [r02-rpi-periph-012.md](./r02-rpi-periph-012.md) | 外设/寄存器 | rpi | 复位源/启动配置/BOOT 寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Raspberry Pi 4B · R02-012） |
| [r02-rpi-periph-013.md](./r02-rpi-periph-013.md) | 外设/寄存器 | rpi | 调试寄存器与断点观测 | 树莓派 3/4/5/Zero 外设/寄存器速查表：调试寄存器与断点观测（Raspberry Pi 3B+ · R02-013） |
| [r02-rpi-periph-014.md](./r02-rpi-periph-014.md) | 外设/寄存器 | rpi | GPIO 原子置位/翻转寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（Raspberry Pi Zero 2 W · R02-014） |
| [r02-rpi-periph-015.md](./r02-rpi-periph-015.md) | 外设/寄存器 | rpi | 寄存器读写宽度与保留位 | 树莓派 3/4/5/Zero 外设/寄存器速查表：寄存器读写宽度与保留位（Raspberry Pi CM4 · R02-015） |
| [r02-rpi-periph-016.md](./r02-rpi-periph-016.md) | 外设/寄存器 | rpi | GPIO 模式与数据寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：GPIO 模式与数据寄存器（Raspberry Pi 5 (8GB) · R02-016） |
| [r02-rpi-periph-017.md](./r02-rpi-periph-017.md) | 外设/寄存器 | rpi | 上下拉/开漏/驱动强度配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：上下拉/开漏/驱动强度配置（Raspberry Pi 4B · R02-017） |
| [r02-rpi-periph-018.md](./r02-rpi-periph-018.md) | 外设/寄存器 | rpi | GPIO 中断使能与标志清除 | 树莓派 3/4/5/Zero 外设/寄存器速查表：GPIO 中断使能与标志清除（Raspberry Pi 3B+ · R02-018） |
| [r02-rpi-periph-019.md](./r02-rpi-periph-019.md) | 外设/寄存器 | rpi | GPIO 事件与设备树中断路由 | 树莓派 3/4/5/Zero 外设/寄存器速查表：GPIO 事件与设备树中断路由（Raspberry Pi Zero 2 W · R02-019） |
| [r02-rpi-periph-020.md](./r02-rpi-periph-020.md) | 外设/寄存器 | rpi | Linux PWM 与 timerfd 定时配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：Linux PWM 与 timerfd 定时配置（Raspberry Pi CM4 · R02-020） |
| [r02-rpi-periph-021.md](./r02-rpi-periph-021.md) | 外设/寄存器 | rpi | pwmchip sysfs 通道配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：pwmchip sysfs 通道配置（Raspberry Pi 5 (8GB) · R02-021） |
| [r02-rpi-periph-022.md](./r02-rpi-periph-022.md) | 外设/寄存器 | rpi | PWM 禁用与安全极性 | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 禁用与安全极性（Raspberry Pi 4B · R02-022） |
| [r02-rpi-periph-023.md](./r02-rpi-periph-023.md) | 外设/寄存器 | rpi | 低功耗模式与唤醒寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒寄存器（Raspberry Pi 3B+ · R02-023） |
| [r02-rpi-periph-024.md](./r02-rpi-periph-024.md) | 外设/寄存器 | rpi | /dev/watchdog 与系统守护 | 树莓派 3/4/5/Zero 外设/寄存器速查表：/dev/watchdog 与系统守护（Raspberry Pi Zero 2 W · R02-024） |
| [r02-rpi-wiring-001.md](./r02-rpi-wiring-001.md) | 模块接线 | rpi | 光敏/LDR 与 ADC 分压 | 树莓派 3/4/5/Zero 模块接线速查表：光敏/LDR 与 ADC 分压（Raspberry Pi 5 (8GB) · R02-001） |
| [r02-rpi-wiring-002.md](./r02-rpi-wiring-002.md) | 模块接线 | rpi | 1-Wire DS18B20 温度传感器 | 树莓派 3/4/5/Zero 模块接线速查表：1-Wire DS18B20 温度传感器（Raspberry Pi 4B · R02-002） |
| [r02-rpi-wiring-003.md](./r02-rpi-wiring-003.md) | 模块接线 | rpi | 电机驱动 A4988/TB6612 | 树莓派 3/4/5/Zero 模块接线速查表：电机驱动 A4988/TB6612（Raspberry Pi 3B+ · R02-003） |
| [r02-rpi-wiring-004.md](./r02-rpi-wiring-004.md) | 模块接线 | rpi | 旋转编码器 + 定时器正交解码 | 树莓派 3/4/5/Zero 模块接线速查表：旋转编码器 + 定时器正交解码（Raspberry Pi Zero 2 W · R02-004） |
| [r02-rpi-wiring-005.md](./r02-rpi-wiring-005.md) | 模块接线 | rpi | 中断按键与低功耗唤醒 | 树莓派 3/4/5/Zero 模块接线速查表：中断按键与低功耗唤醒（Raspberry Pi CM4 · R02-005） |
| [r02-rpi-wiring-006.md](./r02-rpi-wiring-006.md) | 模块接线 | rpi | 多模块共地与电源分配 | 树莓派 3/4/5/Zero 模块接线速查表：多模块共地与电源分配（Raspberry Pi 5 (8GB) · R02-006） |
| [r02-rpi-wiring-007.md](./r02-rpi-wiring-007.md) | 模块接线 | rpi | 电平转换 3.3V/5V 模块 | 树莓派 3/4/5/Zero 模块接线速查表：电平转换 3.3V/5V 模块（Raspberry Pi 4B · R02-007） |
| [r02-rpi-wiring-008.md](./r02-rpi-wiring-008.md) | 模块接线 | rpi | 看门狗复位与外部复位电路 | 树莓派 3/4/5/Zero 模块接线速查表：看门狗复位与外部复位电路（Raspberry Pi 3B+ · R02-008） |
| [r02-rpi-wiring-009.md](./r02-rpi-wiring-009.md) | 模块接线 | rpi | 模拟传感器 I2C/SPI 读取 | 树莓派 3/4/5/Zero 模块接线速查表：模拟传感器 I2C/SPI 读取（Raspberry Pi Zero 2 W · R02-009） |
| [r02-rpi-wiring-010.md](./r02-rpi-wiring-010.md) | 模块接线 | rpi | RTC/时钟模块与唤醒接线 | 树莓派 3/4/5/Zero 模块接线速查表：RTC/时钟模块与唤醒接线（Raspberry Pi CM4 · R02-010） |
| [r02-rpi-wiring-011.md](./r02-rpi-wiring-011.md) | 模块接线 | rpi | 按键上拉与硬件去抖 | 树莓派 3/4/5/Zero 模块接线速查表：按键上拉与硬件去抖（Raspberry Pi 5 (8GB) · R02-011） |
| [r02-rpi-wiring-012.md](./r02-rpi-wiring-012.md) | 模块接线 | rpi | 旋转编码器 EC11 接线 | 树莓派 3/4/5/Zero 模块接线速查表：旋转编码器 EC11 接线（Raspberry Pi 4B · R02-012） |
| [r02-rpi-wiring-013.md](./r02-rpi-wiring-013.md) | 模块接线 | rpi | PWM 调光 LED/三极管驱动 | 树莓派 3/4/5/Zero 模块接线速查表：PWM 调光 LED/三极管驱动（Raspberry Pi 3B+ · R02-013） |
| [r02-rpi-wiring-014.md](./r02-rpi-wiring-014.md) | 模块接线 | rpi | 舵机 SG90/MG996R 供电与 PWM | 树莓派 3/4/5/Zero 模块接线速查表：舵机 SG90/MG996R 供电与 PWM（Raspberry Pi Zero 2 W · R02-014） |
| [r02-rpi-wiring-015.md](./r02-rpi-wiring-015.md) | 模块接线 | rpi | 无源/有源蜂鸣器驱动 | 树莓派 3/4/5/Zero 模块接线速查表：无源/有源蜂鸣器驱动（Raspberry Pi CM4 · R02-015） |
| [r02-rpi-wiring-016.md](./r02-rpi-wiring-016.md) | 模块接线 | rpi | 继电器/电磁阀驱动与续流 | 树莓派 3/4/5/Zero 模块接线速查表：继电器/电磁阀驱动与续流（Raspberry Pi 5 (8GB) · R02-016） |
| [r02-rpi-toolchain-001.md](./r02-rpi-toolchain-001.md) | 工具链命令 | rpi | CMake/Kconfig 配置 | 树莓派 3/4/5/Zero 工具链命令速查表：CMake/Kconfig 配置（Raspberry Pi 5 (8GB) · R02-001） |
| [r02-rpi-toolchain-002.md](./r02-rpi-toolchain-002.md) | 工具链命令 | rpi | OpenOCD/GDB 脚本 | 树莓派 3/4/5/Zero 工具链命令速查表：OpenOCD/GDB 脚本（Raspberry Pi 4B · R02-002） |
| [r02-rpi-toolchain-003.md](./r02-rpi-toolchain-003.md) | 工具链命令 | rpi | USB/串口设备权限排查 | 树莓派 3/4/5/Zero 工具链命令速查表：USB/串口设备权限排查（Raspberry Pi 3B+ · R02-003） |
| [r02-rpi-toolchain-004.md](./r02-rpi-toolchain-004.md) | 工具链命令 | rpi | 批量编译与复现构建 | 树莓派 3/4/5/Zero 工具链命令速查表：批量编译与复现构建（Raspberry Pi Zero 2 W · R02-004） |
| [r02-rpi-toolchain-005.md](./r02-rpi-toolchain-005.md) | 工具链命令 | rpi | 迁移后的工具链切换 | 树莓派 3/4/5/Zero 工具链命令速查表：迁移后的工具链切换（Raspberry Pi CM4 · R02-005） |
| [r02-rpi-toolchain-006.md](./r02-rpi-toolchain-006.md) | 工具链命令 | rpi | SDK 安装与版本检查 | 树莓派 3/4/5/Zero 工具链命令速查表：SDK 安装与版本检查（Raspberry Pi 5 (8GB) · R02-006） |
| [r02-rpi-toolchain-007.md](./r02-rpi-toolchain-007.md) | 工具链命令 | rpi | 目标芯片/板级选择 | 树莓派 3/4/5/Zero 工具链命令速查表：目标芯片/板级选择（Raspberry Pi 4B · R02-007） |
| [r02-rpi-toolchain-008.md](./r02-rpi-toolchain-008.md) | 工具链命令 | rpi | 构建与编译命令 | 树莓派 3/4/5/Zero 工具链命令速查表：构建与编译命令（Raspberry Pi 3B+ · R02-008） |
| [r02-rpi-toolchain-009.md](./r02-rpi-toolchain-009.md) | 工具链命令 | rpi | 烧录与下载命令 | 树莓派 3/4/5/Zero 工具链命令速查表：烧录与下载命令（Raspberry Pi Zero 2 W · R02-009） |
| [r02-rpi-toolchain-010.md](./r02-rpi-toolchain-010.md) | 工具链命令 | rpi | 调试器连接与 GDB | 树莓派 3/4/5/Zero 工具链命令速查表：调试器连接与 GDB（Raspberry Pi CM4 · R02-010） |
| [r02-rpi-toolchain-011.md](./r02-rpi-toolchain-011.md) | 工具链命令 | rpi | GPIO/寄存器查看命令 | 树莓派 3/4/5/Zero 工具链命令速查表：GPIO/寄存器查看命令（Raspberry Pi 5 (8GB) · R02-011） |
| [r02-rpi-toolchain-012.md](./r02-rpi-toolchain-012.md) | 工具链命令 | rpi | 构建产物大小分析 | 树莓派 3/4/5/Zero 工具链命令速查表：构建产物大小分析（Raspberry Pi 4B · R02-012） |
| [r02-rpi-toolchain-013.md](./r02-rpi-toolchain-013.md) | 工具链命令 | rpi | 配置菜单与宏开关 | 树莓派 3/4/5/Zero 工具链命令速查表：配置菜单与宏开关（Raspberry Pi 3B+ · R02-013） |
| [r02-rpi-toolchain-014.md](./r02-rpi-toolchain-014.md) | 工具链命令 | rpi | 串口监视与日志过滤 | 树莓派 3/4/5/Zero 工具链命令速查表：串口监视与日志过滤（Raspberry Pi Zero 2 W · R02-014） |
| [r02-rpi-toolchain-015.md](./r02-rpi-toolchain-015.md) | 工具链命令 | rpi | 单元测试与静态检查命令 | 树莓派 3/4/5/Zero 工具链命令速查表：单元测试与静态检查命令（Raspberry Pi CM4 · R02-015） |
| [r02-rpi-toolchain-016.md](./r02-rpi-toolchain-016.md) | 工具链命令 | rpi | 固件签名/校验与回读 | 树莓派 3/4/5/Zero 工具链命令速查表：固件签名/校验与回读（Raspberry Pi 5 (8GB) · R02-016） |
| [r02-rpi-toolchain-017.md](./r02-rpi-toolchain-017.md) | 工具链命令 | rpi | 熔丝/选项字节/BOOT 配置 | 树莓派 3/4/5/Zero 工具链命令速查表：熔丝/选项字节/BOOT 配置（Raspberry Pi 4B · R02-017） |
| [r02-rpi-toolchain-018.md](./r02-rpi-toolchain-018.md) | 工具链命令 | rpi | 时钟/定时器波形观测 | 树莓派 3/4/5/Zero 工具链命令速查表：时钟/定时器波形观测（Raspberry Pi 3B+ · R02-018） |
| [r02-rpi-toolchain-019.md](./r02-rpi-toolchain-019.md) | 工具链命令 | rpi | 低功耗电流测量命令 | 树莓派 3/4/5/Zero 工具链命令速查表：低功耗电流测量命令（Raspberry Pi Zero 2 W · R02-019） |
| [r02-rpi-toolchain-020.md](./r02-rpi-toolchain-020.md) | 工具链命令 | rpi | 链接脚本/内存布局检查 | 树莓派 3/4/5/Zero 工具链命令速查表：链接脚本/内存布局检查（Raspberry Pi CM4 · R02-020） |
| [r02-rpi-toolchain-021.md](./r02-rpi-toolchain-021.md) | 工具链命令 | rpi | CMake/Kconfig 配置 | 树莓派 3/4/5/Zero 工具链命令速查表：CMake/Kconfig 配置（Raspberry Pi 5 (8GB) · R02-021） |
| [r02-rpi-toolchain-022.md](./r02-rpi-toolchain-022.md) | 工具链命令 | rpi | OpenOCD/GDB 脚本 | 树莓派 3/4/5/Zero 工具链命令速查表：OpenOCD/GDB 脚本（Raspberry Pi 4B · R02-022） |
| [r02-rpi-toolchain-023.md](./r02-rpi-toolchain-023.md) | 工具链命令 | rpi | USB/串口设备权限排查 | 树莓派 3/4/5/Zero 工具链命令速查表：USB/串口设备权限排查（Raspberry Pi 3B+ · R02-023） |
| [r02-rpi-toolchain-024.md](./r02-rpi-toolchain-024.md) | 工具链命令 | rpi | 批量编译与复现构建 | 树莓派 3/4/5/Zero 工具链命令速查表：批量编译与复现构建（Raspberry Pi Zero 2 W · R02-024） |
| [r02-rpi-error-001.md](./r02-rpi-error-001.md) | 错误码 | rpi | 段错误/崩溃与栈溢出 | 树莓派 3/4/5/Zero 错误码速查表：段错误/崩溃与栈溢出（Raspberry Pi 5 (8GB) · R02-001） |
| [r02-rpi-error-002.md](./r02-rpi-error-002.md) | 错误码 | rpi | GPIO 输出无效/引脚占用 | 树莓派 3/4/5/Zero 错误码速查表：GPIO 输出无效/引脚占用（Raspberry Pi 4B · R02-002） |
| [r02-rpi-error-003.md](./r02-rpi-error-003.md) | 错误码 | rpi | 中断不进与中断风暴 | 树莓派 3/4/5/Zero 错误码速查表：中断不进与中断风暴（Raspberry Pi 3B+ · R02-003） |
| [r02-rpi-error-004.md](./r02-rpi-error-004.md) | 错误码 | rpi | 定时器/PWM 无输出 | 树莓派 3/4/5/Zero 错误码速查表：定时器/PWM 无输出（Raspberry Pi Zero 2 W · R02-004） |
| [r02-rpi-error-005.md](./r02-rpi-error-005.md) | 错误码 | rpi | 时钟/波特率偏差 | 树莓派 3/4/5/Zero 错误码速查表：时钟/波特率偏差（Raspberry Pi CM4 · R02-005） |
| [r02-rpi-error-006.md](./r02-rpi-error-006.md) | 错误码 | rpi | 低功耗无法唤醒/电流偏高 | 树莓派 3/4/5/Zero 错误码速查表：低功耗无法唤醒/电流偏高（Raspberry Pi 5 (8GB) · R02-006） |
| [r02-rpi-error-007.md](./r02-rpi-error-007.md) | 错误码 | rpi | 看门狗复位循环 | 树莓派 3/4/5/Zero 错误码速查表：看门狗复位循环（Raspberry Pi 4B · R02-007） |
| [r02-rpi-error-008.md](./r02-rpi-error-008.md) | 错误码 | rpi | 烧录/下载连接失败 | 树莓派 3/4/5/Zero 错误码速查表：烧录/下载连接失败（Raspberry Pi 3B+ · R02-008） |
| [r02-rpi-error-009.md](./r02-rpi-error-009.md) | 错误码 | rpi | Flash/FRAM/EEPROM 读写错误 | 树莓派 3/4/5/Zero 错误码速查表：Flash/FRAM/EEPROM 读写错误（Raspberry Pi Zero 2 W · R02-009） |
| [r02-rpi-error-010.md](./r02-rpi-error-010.md) | 错误码 | rpi | I2C/SPI 通信 NACK/超时 | 树莓派 3/4/5/Zero 错误码速查表：I2C/SPI 通信 NACK/超时（Raspberry Pi CM4 · R02-010） |
| [r02-rpi-error-011.md](./r02-rpi-error-011.md) | 错误码 | rpi | ADC/模拟采样异常 | 树莓派 3/4/5/Zero 错误码速查表：ADC/模拟采样异常（Raspberry Pi 5 (8GB) · R02-011） |
| [r02-rpi-error-012.md](./r02-rpi-error-012.md) | 错误码 | rpi | 编译/链接错误 | 树莓派 3/4/5/Zero 错误码速查表：编译/链接错误（Raspberry Pi 4B · R02-012） |
| [r02-rpi-error-013.md](./r02-rpi-error-013.md) | 错误码 | rpi | 版本/芯片/板级不匹配 | 树莓派 3/4/5/Zero 错误码速查表：版本/芯片/板级不匹配（Raspberry Pi 3B+ · R02-013） |
| [r02-rpi-error-014.md](./r02-rpi-error-014.md) | 错误码 | rpi | 引脚复用/约束冲突 | 树莓派 3/4/5/Zero 错误码速查表：引脚复用/约束冲突（Raspberry Pi Zero 2 W · R02-014） |
| [r02-rpi-error-015.md](./r02-rpi-error-015.md) | 错误码 | rpi | 启动/BOOT/复位异常 | 树莓派 3/4/5/Zero 错误码速查表：启动/BOOT/复位异常（Raspberry Pi CM4 · R02-015） |
| [r02-rpi-error-016.md](./r02-rpi-error-016.md) | 错误码 | rpi | USB 枚举/下载失败 | 树莓派 3/4/5/Zero 错误码速查表：USB 枚举/下载失败（Raspberry Pi 5 (8GB) · R02-016） |
| [r02-rpi-error-017.md](./r02-rpi-error-017.md) | 错误码 | rpi | DMA/缓存一致性错误 | 树莓派 3/4/5/Zero 错误码速查表：DMA/缓存一致性错误（Raspberry Pi 4B · R02-017） |
| [r02-rpi-error-018.md](./r02-rpi-error-018.md) | 错误码 | rpi | 调试连接失败/芯片锁 | 树莓派 3/4/5/Zero 错误码速查表：调试连接失败/芯片锁（Raspberry Pi 3B+ · R02-018） |
| [r02-rpi-api-001.md](./r02-rpi-api-001.md) | API 对照 | rpi | 低功耗进入与唤醒 API | 树莓派 3/4/5/Zero API 对照速查表：低功耗进入与唤醒 API（Raspberry Pi 5 (8GB) · R02-001） |
| [r02-rpi-api-002.md](./r02-rpi-api-002.md) | API 对照 | rpi | 看门狗 API | 树莓派 3/4/5/Zero API 对照速查表：看门狗 API（Raspberry Pi 4B · R02-002） |
| [r02-rpi-api-003.md](./r02-rpi-api-003.md) | API 对照 | rpi | RTC/低功耗定时 API | 树莓派 3/4/5/Zero API 对照速查表：RTC/低功耗定时 API（Raspberry Pi 3B+ · R02-003） |
| [r02-rpi-api-004.md](./r02-rpi-api-004.md) | API 对照 | rpi | 外设时钟配置 API | 树莓派 3/4/5/Zero API 对照速查表：外设时钟配置 API（Raspberry Pi Zero 2 W · R02-004） |
| [r02-rpi-api-005.md](./r02-rpi-api-005.md) | API 对照 | rpi | GPIO 复用/引脚配置 API | 树莓派 3/4/5/Zero API 对照速查表：GPIO 复用/引脚配置 API（Raspberry Pi CM4 · R02-005） |
| [r02-rpi-api-006.md](./r02-rpi-api-006.md) | API 对照 | rpi | epoll 事件循环与调度优先级 | 树莓派 3/4/5/Zero API 对照速查表：epoll 事件循环与调度优先级（Raspberry Pi 5 (8GB) · R02-006） |
| [r02-rpi-api-007.md](./r02-rpi-api-007.md) | API 对照 | rpi | 延时/系统时基 API | 树莓派 3/4/5/Zero API 对照速查表：延时/系统时基 API（Raspberry Pi 4B · R02-007） |
| [r02-rpi-api-008.md](./r02-rpi-api-008.md) | API 对照 | rpi | ADC 触发定时器 API | 树莓派 3/4/5/Zero API 对照速查表：ADC 触发定时器 API（Raspberry Pi 3B+ · R02-008） |
| [r02-rpi-api-009.md](./r02-rpi-api-009.md) | API 对照 | rpi | DMA 与定时器联动 API | 树莓派 3/4/5/Zero API 对照速查表：DMA 与定时器联动 API（Raspberry Pi Zero 2 W · R02-009） |
| [r02-rpi-api-010.md](./r02-rpi-api-010.md) | API 对照 | rpi | 错误处理/返回码 API | 树莓派 3/4/5/Zero API 对照速查表：错误处理/返回码 API（Raspberry Pi CM4 · R02-010） |
| [r02-rpi-api-011.md](./r02-rpi-api-011.md) | API 对照 | rpi | 不同 SDK 版本 API 差异 | 树莓派 3/4/5/Zero API 对照速查表：不同 SDK 版本 API 差异（Raspberry Pi 5 (8GB) · R02-011） |
| [r02-rpi-api-012.md](./r02-rpi-api-012.md) | API 对照 | rpi | 轮询 vs 中断 vs DMA 选择 | 树莓派 3/4/5/Zero API 对照速查表：轮询 vs 中断 vs DMA 选择（Raspberry Pi 4B · R02-012） |
| [r02-rpi-api-013.md](./r02-rpi-api-013.md) | API 对照 | rpi | epoll/线程与信号安全 | 树莓派 3/4/5/Zero API 对照速查表：epoll/线程与信号安全（Raspberry Pi 3B+ · R02-013） |
| [r02-rpi-api-014.md](./r02-rpi-api-014.md) | API 对照 | rpi | 裸机/Arduino/MicroPython API 对照 | 树莓派 3/4/5/Zero API 对照速查表：裸机/Arduino/MicroPython API 对照（Raspberry Pi Zero 2 W · R02-014） |
| [r02-rpi-api-015.md](./r02-rpi-api-015.md) | API 对照 | rpi | 低功耗状态机与外设恢复 API | 树莓派 3/4/5/Zero API 对照速查表：低功耗状态机与外设恢复 API（Raspberry Pi CM4 · R02-015） |
| [r02-rpi-api-016.md](./r02-rpi-api-016.md) | API 对照 | rpi | GPIO 初始化与读写 API | 树莓派 3/4/5/Zero API 对照速查表：GPIO 初始化与读写 API（Raspberry Pi 5 (8GB) · R02-016） |
| [r02-rpi-api-017.md](./r02-rpi-api-017.md) | API 对照 | rpi | libgpiod 边沿事件与事件循环 | 树莓派 3/4/5/Zero API 对照速查表：libgpiod 边沿事件与事件循环（Raspberry Pi 4B · R02-017） |
| [r02-rpi-api-018.md](./r02-rpi-api-018.md) | API 对照 | rpi | 定时器基础定时 API | 树莓派 3/4/5/Zero API 对照速查表：定时器基础定时 API（Raspberry Pi 3B+ · R02-018） |
| [r02-rpi-api-019.md](./r02-rpi-api-019.md) | API 对照 | rpi | PWM 输出 API | 树莓派 3/4/5/Zero API 对照速查表：PWM 输出 API（Raspberry Pi Zero 2 W · R02-019） |
| [r02-rpi-api-020.md](./r02-rpi-api-020.md) | API 对照 | rpi | gpiod 边沿计数/正交解码 | 树莓派 3/4/5/Zero API 对照速查表：gpiod 边沿计数/正交解码（Raspberry Pi CM4 · R02-020） |
| [r02-rpi-porting-001.md](./r02-rpi-porting-001.md) | 移植/验证 | rpi | 引脚复用与启动约束迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——引脚复用与启动约束迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R02-001） |
| [r02-rpi-porting-002.md](./r02-rpi-porting-002.md) | 移植/验证 | rpi | RTOS/SDK 适配迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——RTOS/SDK 适配迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R02-002） |
| [r02-rpi-porting-003.md](./r02-rpi-porting-003.md) | 移植/验证 | rpi | 调试引脚与烧录接口迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——调试引脚与烧录接口迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R02-003） |
| [r02-rpi-porting-004.md](./r02-rpi-porting-004.md) | 移植/验证 | rpi | RTC/低功耗定时迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——RTC/低功耗定时迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R02-004） |
| [r02-rpi-porting-005.md](./r02-rpi-porting-005.md) | 移植/验证 | rpi | ADC/比较器迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——ADC/比较器迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R02-005） |
| [r02-rpi-porting-006.md](./r02-rpi-porting-006.md) | 移植/验证 | rpi | DMA/缓存一致性迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——DMA/缓存一致性迁移（STM32F4 → 树莓派 3/4/5/Zero · R02-006） |
| [r02-rpi-porting-007.md](./r02-rpi-porting-007.md) | 移植/验证 | rpi | 错误码/日志语义迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——错误码/日志语义迁移（STM32F4 → 树莓派 3/4/5/Zero · R02-007） |
| [r02-rpi-porting-008.md](./r02-rpi-porting-008.md) | 移植/验证 | rpi | 看门狗/复位源迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——看门狗/复位源迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-008） |
| [r02-rpi-porting-009.md](./r02-rpi-porting-009.md) | 移植/验证 | rpi | 定时精度与分频迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——定时精度与分频迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-009） |
| [r02-rpi-porting-010.md](./r02-rpi-porting-010.md) | 移植/验证 | rpi | 量产与可制造性迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——量产与可制造性迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R02-010） |
| [r02-rpi-porting-011.md](./r02-rpi-porting-011.md) | 移植/验证 | rpi | GPIO 与引脚映射迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——GPIO 与引脚映射迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R02-011） |
| [r02-rpi-porting-012.md](./r02-rpi-porting-012.md) | 移植/验证 | rpi | 中断控制器与回调迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——中断控制器与回调迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R02-012） |
| [r02-rpi-porting-013.md](./r02-rpi-porting-013.md) | 移植/验证 | rpi | 定时器与 PWM 迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——定时器与 PWM 迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R02-013） |
| [r02-rpi-porting-014.md](./r02-rpi-porting-014.md) | 移植/验证 | rpi | 低功耗模式与唤醒源迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——低功耗模式与唤醒源迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-014） |
| [r02-rpi-porting-015.md](./r02-rpi-porting-015.md) | 移植/验证 | rpi | 时钟树与延时迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——时钟树与延时迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R02-015） |

## 相关入口

- [R02 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R02-INDEX-END -->
<!-- R03-INDEX-BEGIN -->

# R03 多平台硬件速查表（I2C / SPI / UART / CAN 通信总线）

> 本组 R03 新增 500 张速查表（与 R01/R02 不重复，R01/R02 仍保留在上方）；涵盖 5 个细项、7 种表型；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R03 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rpi | 150 | 引脚映射 33、外设/寄存器 24、模块接线 16、工具链命令 24、错误码 18、API 对照 20、移植/验证 15 |
| rockchip | 110 | 引脚映射 24、外设/寄存器 18、模块接线 12、工具链命令 18、错误码 13、API 对照 14、移植/验证 11 |
| allwinner | 90 | 引脚映射 20、外设/寄存器 14、模块接线 10、工具链命令 14、错误码 11、API 对照 12、移植/验证 9 |
| other-sbc | 100 | 引脚映射 22、外设/寄存器 16、模块接线 11、工具链命令 16、错误码 12、API 对照 13、移植/验证 10 |
| linux-tools | 50 | 引脚映射 11、外设/寄存器 8、模块接线 6、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |

## 全部 R03 速查表

| 路径 | 表型 | 细分 | 总线/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r03-allwinner-pinout-001.md](./r03-allwinner-pinout-001.md) | 引脚映射 | allwinner | SPI：SPI 串联电阻与电平转换引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：SPI 串联电阻与电平转换引脚（Allwinner H3（Orange Pi PC/Zero） · R03-001） |
| [r03-allwinner-pinout-002.md](./r03-allwinner-pinout-002.md) | 引脚映射 | allwinner | SPI：SPI 菊花链与移位寄存器接线引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（Allwinner H6（Orange Pi 3/One Plus） · R03-002） |
| [r03-allwinner-pinout-003.md](./r03-allwinner-pinout-003.md) | 引脚映射 | allwinner | UART：UART TX/RX 交叉与调试串口引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（Allwinner A64（Pine64/Orange Pi Win） · R03-003） |
| [r03-allwinner-pinout-004.md](./r03-allwinner-pinout-004.md) | 引脚映射 | allwinner | UART：UART RTS/CTS 硬件流控引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004） |
| [r03-allwinner-pinout-005.md](./r03-allwinner-pinout-005.md) | 引脚映射 | allwinner | UART：UART RS232/RS485 收发器与方向引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Allwinner H616（Orange Pi Zero 2/3） · R03-005） |
| [r03-allwinner-pinout-006.md](./r03-allwinner-pinout-006.md) | 引脚映射 | allwinner | UART：UART 自动下载与 BOOT 控制引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Allwinner H3（Orange Pi PC/Zero） · R03-006） |
| [r03-allwinner-pinout-007.md](./r03-allwinner-pinout-007.md) | 引脚映射 | allwinner | UART：LPUART/低功耗串口引脚与唤醒 | 全志 H3/H6/A64/D1 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（Allwinner H6（Orange Pi 3/One Plus） · R03-007） |
| [r03-allwinner-pinout-008.md](./r03-allwinner-pinout-008.md) | 引脚映射 | allwinner | UART：UART 多实例复用与引脚重映射 | 全志 H3/H6/A64/D1 引脚映射速查表：UART 多实例复用与引脚重映射（Allwinner A64（Pine64/Orange Pi Win） · R03-008） |
| [r03-allwinner-pinout-009.md](./r03-allwinner-pinout-009.md) | 引脚映射 | allwinner | UART：UART 隔离/浪涌保护与共地引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-009） |
| [r03-allwinner-pinout-010.md](./r03-allwinner-pinout-010.md) | 引脚映射 | allwinner | UART：UART 波特率误差与晶振时钟引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Allwinner H616（Orange Pi Zero 2/3） · R03-010） |
| [r03-allwinner-pinout-011.md](./r03-allwinner-pinout-011.md) | 引脚映射 | allwinner | CAN：CAN TX/RX 收发器引脚与终端电阻 | 全志 H3/H6/A64/D1 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（Allwinner H3（Orange Pi PC/Zero） · R03-011） |
| [r03-allwinner-pinout-012.md](./r03-allwinner-pinout-012.md) | 引脚映射 | allwinner | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（Allwinner H6（Orange Pi 3/One Plus） · R03-012） |
| [r03-allwinner-pinout-013.md](./r03-allwinner-pinout-013.md) | 引脚映射 | allwinner | CAN：CAN 隔离收发器与共模电感引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Allwinner A64（Pine64/Orange Pi Win） · R03-013） |
| [r03-allwinner-pinout-014.md](./r03-allwinner-pinout-014.md) | 引脚映射 | allwinner | CAN：CAN 位定时与采样点时钟源引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：CAN 位定时与采样点时钟源引脚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-014） |
| [r03-allwinner-pinout-015.md](./r03-allwinner-pinout-015.md) | 引脚映射 | allwinner | CAN：CAN 过滤器与接收引脚复用 | 全志 H3/H6/A64/D1 引脚映射速查表：CAN 过滤器与接收引脚复用（Allwinner H616（Orange Pi Zero 2/3） · R03-015） |
| [r03-allwinner-pinout-016.md](./r03-allwinner-pinout-016.md) | 引脚映射 | allwinner | CAN：CAN 低功耗唤醒与待机控制引脚 | 全志 H3/H6/A64/D1 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Allwinner H3（Orange Pi PC/Zero） · R03-016） |
| [r03-allwinner-pinout-017.md](./r03-allwinner-pinout-017.md) | 引脚映射 | allwinner | CAN：CAN 总线拓扑、分支长度与终端测量 | 全志 H3/H6/A64/D1 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（Allwinner H6（Orange Pi 3/One Plus） · R03-017） |
| [r03-allwinner-pinout-018.md](./r03-allwinner-pinout-018.md) | 引脚映射 | allwinner | CAN：CAN 错误帧与总线故障引脚排查 | 全志 H3/H6/A64/D1 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Allwinner A64（Pine64/Orange Pi Win） · R03-018） |
| [r03-allwinner-pinout-019.md](./r03-allwinner-pinout-019.md) | 引脚映射 | allwinner | I2C：I2C SDA/SCL 引脚映射与上拉位置 | 全志 H3/H6/A64/D1 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-019） |
| [r03-allwinner-pinout-020.md](./r03-allwinner-pinout-020.md) | 引脚映射 | allwinner | I2C：I2C 多实例引脚复用与重映射 | 全志 H3/H6/A64/D1 引脚映射速查表：I2C 多实例引脚复用与重映射（Allwinner H616（Orange Pi Zero 2/3） · R03-020） |
| [r03-allwinner-periph-001.md](./r03-allwinner-periph-001.md) | 外设/寄存器 | allwinner | UART：UART RS485 方向控制寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：UART RS485 方向控制寄存器（Allwinner H3（Orange Pi PC/Zero） · R03-001） |
| [r03-allwinner-periph-002.md](./r03-allwinner-periph-002.md) | 外设/寄存器 | allwinner | UART：LPUART 低功耗时钟与唤醒寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（Allwinner H6（Orange Pi 3/One Plus） · R03-002） |
| [r03-allwinner-periph-003.md](./r03-allwinner-periph-003.md) | 外设/寄存器 | allwinner | CAN：CAN 模式寄存器与初始化/正常模式 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Allwinner A64（Pine64/Orange Pi Win） · R03-003） |
| [r03-allwinner-periph-004.md](./r03-allwinner-periph-004.md) | 外设/寄存器 | allwinner | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004） |
| [r03-allwinner-periph-005.md](./r03-allwinner-periph-005.md) | 外设/寄存器 | allwinner | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（Allwinner H616（Orange Pi Zero 2/3） · R03-005） |
| [r03-allwinner-periph-006.md](./r03-allwinner-periph-006.md) | 外设/寄存器 | allwinner | CAN：CAN 接收过滤器与 FIFO 寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（Allwinner H3（Orange Pi PC/Zero） · R03-006） |
| [r03-allwinner-periph-007.md](./r03-allwinner-periph-007.md) | 外设/寄存器 | allwinner | CAN：CAN 中断使能与错误状态寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（Allwinner H6（Orange Pi 3/One Plus） · R03-007） |
| [r03-allwinner-periph-008.md](./r03-allwinner-periph-008.md) | 外设/寄存器 | allwinner | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（Allwinner A64（Pine64/Orange Pi Win） · R03-008） |
| [r03-allwinner-periph-009.md](./r03-allwinner-periph-009.md) | 外设/寄存器 | allwinner | CAN：CAN/CAN/CAN FD 数据段位定时与帧格式 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN/CAN/CAN FD 数据段位定时与帧格式（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-009） |
| [r03-allwinner-periph-010.md](./r03-allwinner-periph-010.md) | 外设/寄存器 | allwinner | CAN：CAN 收发器待机/使能与唤醒寄存器 | 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（Allwinner H616（Orange Pi Zero 2/3） · R03-010） |
| [r03-allwinner-periph-011.md](./r03-allwinner-periph-011.md) | 外设/寄存器 | allwinner | I2C：I2C 控制寄存器与 START/STOP 命令序列 | 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（Allwinner H3（Orange Pi PC/Zero） · R03-011） |
| [r03-allwinner-periph-012.md](./r03-allwinner-periph-012.md) | 外设/寄存器 | allwinner | I2C：I2C 地址寄存器与读写位配置 | 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 地址寄存器与读写位配置（Allwinner H6（Orange Pi 3/One Plus） · R03-012） |
| [r03-allwinner-periph-013.md](./r03-allwinner-periph-013.md) | 外设/寄存器 | allwinner | I2C：I2C 时钟分频/时序寄存器计算 | 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（Allwinner A64（Pine64/Orange Pi Win） · R03-013） |
| [r03-allwinner-periph-014.md](./r03-allwinner-periph-014.md) | 外设/寄存器 | allwinner | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-014） |
| [r03-allwinner-wiring-001.md](./r03-allwinner-wiring-001.md) | 模块接线 | allwinner | CAN：CAN USB 适配器与上位机接线 | 全志 H3/H6/A64/D1 模块接线速查表：CAN USB 适配器与上位机接线（Allwinner H3（Orange Pi PC/Zero） · R03-001） |
| [r03-allwinner-wiring-002.md](./r03-allwinner-wiring-002.md) | 模块接线 | allwinner | CAN：CAN 唤醒/待机控制脚接线 | 全志 H3/H6/A64/D1 模块接线速查表：CAN 唤醒/待机控制脚接线（Allwinner H6（Orange Pi 3/One Plus） · R03-002） |
| [r03-allwinner-wiring-003.md](./r03-allwinner-wiring-003.md) | 模块接线 | allwinner | I2C：I2C OLED/传感器模块接线与上拉 | 全志 H3/H6/A64/D1 模块接线速查表：I2C OLED/传感器模块接线与上拉（Allwinner A64（Pine64/Orange Pi Win） · R03-003） |
| [r03-allwinner-wiring-004.md](./r03-allwinner-wiring-004.md) | 模块接线 | allwinner | I2C：I2C 多从机并联与地址冲突 | 全志 H3/H6/A64/D1 模块接线速查表：I2C 多从机并联与地址冲突（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004） |
| [r03-allwinner-wiring-005.md](./r03-allwinner-wiring-005.md) | 模块接线 | allwinner | I2C：I2C 电平转换模块 3.3V/5V 接线 | 全志 H3/H6/A64/D1 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（Allwinner H616（Orange Pi Zero 2/3） · R03-005） |
| [r03-allwinner-wiring-006.md](./r03-allwinner-wiring-006.md) | 模块接线 | allwinner | I2C：I2C 长线延长器/缓冲器接线 | 全志 H3/H6/A64/D1 模块接线速查表：I2C 长线延长器/缓冲器接线（Allwinner H3（Orange Pi PC/Zero） · R03-006） |
| [r03-allwinner-wiring-007.md](./r03-allwinner-wiring-007.md) | 模块接线 | allwinner | I2C：I2C 隔离器与共地处理 | 全志 H3/H6/A64/D1 模块接线速查表：I2C 隔离器与共地处理（Allwinner H6（Orange Pi 3/One Plus） · R03-007） |
| [r03-allwinner-wiring-008.md](./r03-allwinner-wiring-008.md) | 模块接线 | allwinner | I2C：I2C 时钟拉伸模块与挂死恢复 | 全志 H3/H6/A64/D1 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（Allwinner A64（Pine64/Orange Pi Win） · R03-008） |
| [r03-allwinner-wiring-009.md](./r03-allwinner-wiring-009.md) | 模块接线 | allwinner | I2C：I2C 上拉电阻选型与总线电容 | 全志 H3/H6/A64/D1 模块接线速查表：I2C 上拉电阻选型与总线电容（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-009） |
| [r03-allwinner-wiring-010.md](./r03-allwinner-wiring-010.md) | 模块接线 | allwinner | I2C：I2C 逻辑分析仪抓包接线 | 全志 H3/H6/A64/D1 模块接线速查表：I2C 逻辑分析仪抓包接线（Allwinner H616（Orange Pi Zero 2/3） · R03-010） |
| [r03-allwinner-toolchain-001.md](./r03-allwinner-toolchain-001.md) | 工具链命令 | allwinner | I2C：I2C 从机地址扫描批量脚本 | 全志 H3/H6/A64/D1 工具链命令速查表：I2C 从机地址扫描批量脚本（Allwinner H3（Orange Pi PC/Zero） · R03-001） |
| [r03-allwinner-toolchain-002.md](./r03-allwinner-toolchain-002.md) | 工具链命令 | allwinner | I2C：I2C 超时/错误码回归测试命令 | 全志 H3/H6/A64/D1 工具链命令速查表：I2C 超时/错误码回归测试命令（Allwinner H6（Orange Pi 3/One Plus） · R03-002） |
| [r03-allwinner-toolchain-003.md](./r03-allwinner-toolchain-003.md) | 工具链命令 | allwinner | SPI：SPI 回环/读写测试命令 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI 回环/读写测试命令（Allwinner A64（Pine64/Orange Pi Win） · R03-003） |
| [r03-allwinner-toolchain-004.md](./r03-allwinner-toolchain-004.md) | 工具链命令 | allwinner | SPI：SPI SDK 主机初始化与传输命令 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI SDK 主机初始化与传输命令（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004） |
| [r03-allwinner-toolchain-005.md](./r03-allwinner-toolchain-005.md) | 工具链命令 | allwinner | SPI：SPI 逻辑分析仪模式解码命令 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI 逻辑分析仪模式解码命令（Allwinner H616（Orange Pi Zero 2/3） · R03-005） |
| [r03-allwinner-toolchain-006.md](./r03-allwinner-toolchain-006.md) | 工具链命令 | allwinner | SPI：SPI Flash ID/读写擦除命令 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI Flash ID/读写擦除命令（Allwinner H3（Orange Pi PC/Zero） · R03-006） |
| [r03-allwinner-toolchain-007.md](./r03-allwinner-toolchain-007.md) | 工具链命令 | allwinner | SPI：SPI 时钟/CS 波形与示波器测量 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（Allwinner H6（Orange Pi 3/One Plus） · R03-007） |
| [r03-allwinner-toolchain-008.md](./r03-allwinner-toolchain-008.md) | 工具链命令 | allwinner | SPI：SPI DMA 吞吐测试与性能命令 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI DMA 吞吐测试与性能命令（Allwinner A64（Pine64/Orange Pi Win） · R03-008） |
| [r03-allwinner-toolchain-009.md](./r03-allwinner-toolchain-009.md) | 工具链命令 | allwinner | SPI：SPI 设备树/spidev 测试命令 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI 设备树/spidev 测试命令（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-009） |
| [r03-allwinner-toolchain-010.md](./r03-allwinner-toolchain-010.md) | 工具链命令 | allwinner | SPI：SPI 错误日志与寄存器 dump 命令 | 全志 H3/H6/A64/D1 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（Allwinner H616（Orange Pi Zero 2/3） · R03-010） |
| [r03-allwinner-toolchain-011.md](./r03-allwinner-toolchain-011.md) | 工具链命令 | allwinner | UART：UART 串口工具与波特率测试命令 | 全志 H3/H6/A64/D1 工具链命令速查表：UART 串口工具与波特率测试命令（Allwinner H3（Orange Pi PC/Zero） · R03-011） |
| [r03-allwinner-toolchain-012.md](./r03-allwinner-toolchain-012.md) | 工具链命令 | allwinner | UART：UART 日志捕获与时间戳命令 | 全志 H3/H6/A64/D1 工具链命令速查表：UART 日志捕获与时间戳命令（Allwinner H6（Orange Pi 3/One Plus） · R03-012） |
| [r03-allwinner-toolchain-013.md](./r03-allwinner-toolchain-013.md) | 工具链命令 | allwinner | UART：UART 回环/收发压力测试命令 | 全志 H3/H6/A64/D1 工具链命令速查表：UART 回环/收发压力测试命令（Allwinner A64（Pine64/Orange Pi Win） · R03-013） |
| [r03-allwinner-toolchain-014.md](./r03-allwinner-toolchain-014.md) | 工具链命令 | allwinner | UART：UART RS485 方向切换测试命令 | 全志 H3/H6/A64/D1 工具链命令速查表：UART RS485 方向切换测试命令（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-014） |
| [r03-allwinner-error-001.md](./r03-allwinner-error-001.md) | 错误码 | allwinner | SPI：SPI Flash/屏初始化失败错误 | 全志 H3/H6/A64/D1 错误码速查表：SPI Flash/屏初始化失败错误（Allwinner H3（Orange Pi PC/Zero） · R03-001） |
| [r03-allwinner-error-002.md](./r03-allwinner-error-002.md) | 错误码 | allwinner | SPI：SPI 电平转换/供电导致读回 0xFF | 全志 H3/H6/A64/D1 错误码速查表：SPI 电平转换/供电导致读回 0xFF（Allwinner H6（Orange Pi 3/One Plus） · R03-002） |
| [r03-allwinner-error-003.md](./r03-allwinner-error-003.md) | 错误码 | allwinner | UART：UART 帧错误 FE/噪声 NE 错误 | 全志 H3/H6/A64/D1 错误码速查表：UART 帧错误 FE/噪声 NE 错误（Allwinner A64（Pine64/Orange Pi Win） · R03-003） |
| [r03-allwinner-error-004.md](./r03-allwinner-error-004.md) | 错误码 | allwinner | UART：UART 溢出 ORE/接收丢失 | 全志 H3/H6/A64/D1 错误码速查表：UART 溢出 ORE/接收丢失（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004） |
| [r03-allwinner-error-005.md](./r03-allwinner-error-005.md) | 错误码 | allwinner | UART：UART 校验错误 PE 与配置不匹配 | 全志 H3/H6/A64/D1 错误码速查表：UART 校验错误 PE 与配置不匹配（Allwinner H616（Orange Pi Zero 2/3） · R03-005） |
| [r03-allwinner-error-006.md](./r03-allwinner-error-006.md) | 错误码 | allwinner | UART：UART 波特率误差/乱码错误 | 全志 H3/H6/A64/D1 错误码速查表：UART 波特率误差/乱码错误（Allwinner H3（Orange Pi PC/Zero） · R03-006） |
| [r03-allwinner-error-007.md](./r03-allwinner-error-007.md) | 错误码 | allwinner | UART：UART TX/RX 接反/未共地错误 | 全志 H3/H6/A64/D1 错误码速查表：UART TX/RX 接反/未共地错误（Allwinner H6（Orange Pi 3/One Plus） · R03-007） |
| [r03-allwinner-error-008.md](./r03-allwinner-error-008.md) | 错误码 | allwinner | UART：UART 流控 CTS 阻塞/死锁 | 全志 H3/H6/A64/D1 错误码速查表：UART 流控 CTS 阻塞/死锁（Allwinner A64（Pine64/Orange Pi Win） · R03-008） |
| [r03-allwinner-error-009.md](./r03-allwinner-error-009.md) | 错误码 | allwinner | UART：UART DMA+IDLE 丢帧/分包错误 | 全志 H3/H6/A64/D1 错误码速查表：UART DMA+IDLE 丢帧/分包错误（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-009） |
| [r03-allwinner-error-010.md](./r03-allwinner-error-010.md) | 错误码 | allwinner | UART：UART RS485 方向切换丢包错误 | 全志 H3/H6/A64/D1 错误码速查表：UART RS485 方向切换丢包错误（Allwinner H616（Orange Pi Zero 2/3） · R03-010） |
| [r03-allwinner-error-011.md](./r03-allwinner-error-011.md) | 错误码 | allwinner | CAN：CAN 无 ACK/错误帧与总线关闭 | 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（Allwinner H3（Orange Pi PC/Zero） · R03-011） |
| [r03-allwinner-api-001.md](./r03-allwinner-api-001.md) | API 对照 | allwinner | UART：UART 低功耗唤醒 API | 全志 H3/H6/A64/D1 API 对照速查表：UART 低功耗唤醒 API（Allwinner H3（Orange Pi PC/Zero） · R03-001） |
| [r03-allwinner-api-002.md](./r03-allwinner-api-002.md) | API 对照 | allwinner | UART：UART 不同 SDK 版本 API 差异 | 全志 H3/H6/A64/D1 API 对照速查表：UART 不同 SDK 版本 API 差异（Allwinner H6（Orange Pi 3/One Plus） · R03-002） |
| [r03-allwinner-api-003.md](./r03-allwinner-api-003.md) | API 对照 | allwinner | CAN：CAN 控制器初始化与位定时 API | 全志 H3/H6/A64/D1 API 对照速查表：CAN 控制器初始化与位定时 API（Allwinner A64（Pine64/Orange Pi Win） · R03-003） |
| [r03-allwinner-api-004.md](./r03-allwinner-api-004.md) | API 对照 | allwinner | CAN：CAN 报文发送 API | 全志 H3/H6/A64/D1 API 对照速查表：CAN 报文发送 API（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004） |
| [r03-allwinner-api-005.md](./r03-allwinner-api-005.md) | API 对照 | allwinner | CAN：CAN 报文接收与过滤器 API | 全志 H3/H6/A64/D1 API 对照速查表：CAN 报文接收与过滤器 API（Allwinner H616（Orange Pi Zero 2/3） · R03-005） |
| [r03-allwinner-api-006.md](./r03-allwinner-api-006.md) | API 对照 | allwinner | CAN：CAN 中断/回调与错误处理 API | 全志 H3/H6/A64/D1 API 对照速查表：CAN 中断/回调与错误处理 API（Allwinner H3（Orange Pi PC/Zero） · R03-006） |
| [r03-allwinner-api-007.md](./r03-allwinner-api-007.md) | API 对照 | allwinner | CAN：CAN 错误状态/恢复 API | 全志 H3/H6/A64/D1 API 对照速查表：CAN 错误状态/恢复 API（Allwinner H6（Orange Pi 3/One Plus） · R03-007） |
| [r03-allwinner-api-008.md](./r03-allwinner-api-008.md) | API 对照 | allwinner | CAN：CAN/CAN FD 帧格式与发送 API | 全志 H3/H6/A64/D1 API 对照速查表：CAN/CAN FD 帧格式与发送 API（Allwinner A64（Pine64/Orange Pi Win） · R03-008） |
| [r03-allwinner-api-009.md](./r03-allwinner-api-009.md) | API 对照 | allwinner | CAN：CAN 收发器控制/低功耗 API | 全志 H3/H6/A64/D1 API 对照速查表：CAN 收发器控制/低功耗 API（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-009） |
| [r03-allwinner-api-010.md](./r03-allwinner-api-010.md) | API 对照 | allwinner | CAN：CAN 不同 SDK/协议栈 API 差异 | 全志 H3/H6/A64/D1 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（Allwinner H616（Orange Pi Zero 2/3） · R03-010） |
| [r03-allwinner-api-011.md](./r03-allwinner-api-011.md) | API 对照 | allwinner | I2C：I2C 主机初始化与写寄存器 API | 全志 H3/H6/A64/D1 API 对照速查表：I2C 主机初始化与写寄存器 API（Allwinner H3（Orange Pi PC/Zero） · R03-011） |
| [r03-allwinner-api-012.md](./r03-allwinner-api-012.md) | API 对照 | allwinner | I2C：I2C 读寄存器/批量读写 API | 全志 H3/H6/A64/D1 API 对照速查表：I2C 读寄存器/批量读写 API（Allwinner H6（Orange Pi 3/One Plus） · R03-012） |
| [r03-allwinner-porting-001.md](./r03-allwinner-porting-001.md) | 移植/验证 | allwinner | CAN：CAN 收发器待机/低功耗迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——CAN 收发器待机/低功耗迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R03-001） |
| [r03-allwinner-porting-002.md](./r03-allwinner-porting-002.md) | 移植/验证 | allwinner | CAN：CAN 错误恢复/总线关闭迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——CAN 错误恢复/总线关闭迁移（ESP32-S3 → 全志 H3/H6/A64/D1 · R03-002） |
| [r03-allwinner-porting-003.md](./r03-allwinner-porting-003.md) | 移植/验证 | allwinner | I2C：I2C 主机 API/寄存器迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——I2C 主机 API/寄存器迁移（ESP32-S3 → 全志 H3/H6/A64/D1 · R03-003） |
| [r03-allwinner-porting-004.md](./r03-allwinner-porting-004.md) | 移植/验证 | allwinner | I2C：I2C 引脚/上拉/电平迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——I2C 引脚/上拉/电平迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R03-004） |
| [r03-allwinner-porting-005.md](./r03-allwinner-porting-005.md) | 移植/验证 | allwinner | I2C：I2C 时钟/时序与地址迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——I2C 时钟/时序与地址迁移（STM32F4 → 全志 H3/H6/A64/D1 · R03-005） |
| [r03-allwinner-porting-006.md](./r03-allwinner-porting-006.md) | 移植/验证 | allwinner | I2C：I2C 中断/DMA 迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——I2C 中断/DMA 迁移（STM32F4 → 全志 H3/H6/A64/D1 · R03-006） |
| [r03-allwinner-porting-007.md](./r03-allwinner-porting-007.md) | 移植/验证 | allwinner | I2C：I2C 错误码与恢复逻辑迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——I2C 错误码与恢复逻辑迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R03-007） |
| [r03-allwinner-porting-008.md](./r03-allwinner-porting-008.md) | 移植/验证 | allwinner | I2C：I2C 从机模式迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 全志 H3/H6/A64/D1——I2C 从机模式迁移（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 · R03-008） |
| [r03-allwinner-porting-009.md](./r03-allwinner-porting-009.md) | 移植/验证 | allwinner | I2C：I2C 驱动分层与测试迁移 | 全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——I2C 驱动分层与测试迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R03-009） |
| [r03-linux-tools-pinout-001.md](./r03-linux-tools-pinout-001.md) | 引脚映射 | linux-tools | SPI：SPI Flash/存储启动占用引脚避让 | Linux pinmux/设备树/工具 引脚映射速查表：SPI Flash/存储启动占用引脚避让（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001） |
| [r03-linux-tools-pinout-002.md](./r03-linux-tools-pinout-002.md) | 引脚映射 | linux-tools | SPI：SPI 串联电阻与电平转换引脚 | Linux pinmux/设备树/工具 引脚映射速查表：SPI 串联电阻与电平转换引脚（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002） |
| [r03-linux-tools-pinout-003.md](./r03-linux-tools-pinout-003.md) | 引脚映射 | linux-tools | SPI：SPI 菊花链与移位寄存器接线引脚 | Linux pinmux/设备树/工具 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（Raspberry Pi pinctrl/raspi-utils · R03-003） |
| [r03-linux-tools-pinout-004.md](./r03-linux-tools-pinout-004.md) | 引脚映射 | linux-tools | UART：UART TX/RX 交叉与调试串口引脚 | Linux pinmux/设备树/工具 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（Device Tree Compiler（dtc 1.7.x） · R03-004） |
| [r03-linux-tools-pinout-005.md](./r03-linux-tools-pinout-005.md) | 引脚映射 | linux-tools | UART：UART RTS/CTS 硬件流控引脚 | Linux pinmux/设备树/工具 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Linux pwm/pinctrl/watchdog 子系统 · R03-005） |
| [r03-linux-tools-pinout-006.md](./r03-linux-tools-pinout-006.md) | 引脚映射 | linux-tools | UART：UART RS232/RS485 收发器与方向引脚 | Linux pinmux/设备树/工具 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006） |
| [r03-linux-tools-pinout-007.md](./r03-linux-tools-pinout-007.md) | 引脚映射 | linux-tools | UART：UART 自动下载与 BOOT 控制引脚 | Linux pinmux/设备树/工具 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-007） |
| [r03-linux-tools-pinout-008.md](./r03-linux-tools-pinout-008.md) | 引脚映射 | linux-tools | UART：LPUART/低功耗串口引脚与唤醒 | Linux pinmux/设备树/工具 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（Raspberry Pi pinctrl/raspi-utils · R03-008） |
| [r03-linux-tools-pinout-009.md](./r03-linux-tools-pinout-009.md) | 引脚映射 | linux-tools | UART：UART 多实例复用与引脚重映射 | Linux pinmux/设备树/工具 引脚映射速查表：UART 多实例复用与引脚重映射（Device Tree Compiler（dtc 1.7.x） · R03-009） |
| [r03-linux-tools-pinout-010.md](./r03-linux-tools-pinout-010.md) | 引脚映射 | linux-tools | UART：UART 隔离/浪涌保护与共地引脚 | Linux pinmux/设备树/工具 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（Linux pwm/pinctrl/watchdog 子系统 · R03-010） |
| [r03-linux-tools-pinout-011.md](./r03-linux-tools-pinout-011.md) | 引脚映射 | linux-tools | UART：UART 波特率误差与晶振时钟引脚 | Linux pinmux/设备树/工具 引脚映射速查表：UART 波特率误差与晶振时钟引脚（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-011） |
| [r03-linux-tools-periph-001.md](./r03-linux-tools-periph-001.md) | 外设/寄存器 | linux-tools | UART：UART 硬件流控 RTS/CTS 寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001） |
| [r03-linux-tools-periph-002.md](./r03-linux-tools-periph-002.md) | 外设/寄存器 | linux-tools | UART：UART RS485 方向控制寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：UART RS485 方向控制寄存器（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002） |
| [r03-linux-tools-periph-003.md](./r03-linux-tools-periph-003.md) | 外设/寄存器 | linux-tools | UART：LPUART 低功耗时钟与唤醒寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（Raspberry Pi pinctrl/raspi-utils · R03-003） |
| [r03-linux-tools-periph-004.md](./r03-linux-tools-periph-004.md) | 外设/寄存器 | linux-tools | CAN：CAN 模式寄存器与初始化/正常模式 | Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Device Tree Compiler（dtc 1.7.x） · R03-004） |
| [r03-linux-tools-periph-005.md](./r03-linux-tools-periph-005.md) | 外设/寄存器 | linux-tools | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Linux pwm/pinctrl/watchdog 子系统 · R03-005） |
| [r03-linux-tools-periph-006.md](./r03-linux-tools-periph-006.md) | 外设/寄存器 | linux-tools | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006） |
| [r03-linux-tools-periph-007.md](./r03-linux-tools-periph-007.md) | 外设/寄存器 | linux-tools | CAN：CAN 接收过滤器与 FIFO 寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-007） |
| [r03-linux-tools-periph-008.md](./r03-linux-tools-periph-008.md) | 外设/寄存器 | linux-tools | CAN：CAN 中断使能与错误状态寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（Raspberry Pi pinctrl/raspi-utils · R03-008） |
| [r03-linux-tools-wiring-001.md](./r03-linux-tools-wiring-001.md) | 模块接线 | linux-tools | CAN：CAN 与 MCU 共地/浪涌保护 | Linux pinmux/设备树/工具 模块接线速查表：CAN 与 MCU 共地/浪涌保护（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001） |
| [r03-linux-tools-wiring-002.md](./r03-linux-tools-wiring-002.md) | 模块接线 | linux-tools | CAN：CAN USB 适配器与上位机接线 | Linux pinmux/设备树/工具 模块接线速查表：CAN USB 适配器与上位机接线（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002） |
| [r03-linux-tools-wiring-003.md](./r03-linux-tools-wiring-003.md) | 模块接线 | linux-tools | CAN：CAN 唤醒/待机控制脚接线 | Linux pinmux/设备树/工具 模块接线速查表：CAN 唤醒/待机控制脚接线（Raspberry Pi pinctrl/raspi-utils · R03-003） |
| [r03-linux-tools-wiring-004.md](./r03-linux-tools-wiring-004.md) | 模块接线 | linux-tools | I2C：I2C OLED/传感器模块接线与上拉 | Linux pinmux/设备树/工具 模块接线速查表：I2C OLED/传感器模块接线与上拉（Device Tree Compiler（dtc 1.7.x） · R03-004） |
| [r03-linux-tools-wiring-005.md](./r03-linux-tools-wiring-005.md) | 模块接线 | linux-tools | I2C：I2C 多从机并联与地址冲突 | Linux pinmux/设备树/工具 模块接线速查表：I2C 多从机并联与地址冲突（Linux pwm/pinctrl/watchdog 子系统 · R03-005） |
| [r03-linux-tools-wiring-006.md](./r03-linux-tools-wiring-006.md) | 模块接线 | linux-tools | I2C：I2C 电平转换模块 3.3V/5V 接线 | Linux pinmux/设备树/工具 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006） |
| [r03-linux-tools-toolchain-001.md](./r03-linux-tools-toolchain-001.md) | 工具链命令 | linux-tools | I2C：I2C 驱动编译与日志过滤命令 | Linux pinmux/设备树/工具 工具链命令速查表：I2C 驱动编译与日志过滤命令（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001） |
| [r03-linux-tools-toolchain-002.md](./r03-linux-tools-toolchain-002.md) | 工具链命令 | linux-tools | I2C：I2C 从机地址扫描批量脚本 | Linux pinmux/设备树/工具 工具链命令速查表：I2C 从机地址扫描批量脚本（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002） |
| [r03-linux-tools-toolchain-003.md](./r03-linux-tools-toolchain-003.md) | 工具链命令 | linux-tools | I2C：I2C 超时/错误码回归测试命令 | Linux pinmux/设备树/工具 工具链命令速查表：I2C 超时/错误码回归测试命令（Raspberry Pi pinctrl/raspi-utils · R03-003） |
| [r03-linux-tools-toolchain-004.md](./r03-linux-tools-toolchain-004.md) | 工具链命令 | linux-tools | SPI：SPI 回环/读写测试命令 | Linux pinmux/设备树/工具 工具链命令速查表：SPI 回环/读写测试命令（Device Tree Compiler（dtc 1.7.x） · R03-004） |
| [r03-linux-tools-toolchain-005.md](./r03-linux-tools-toolchain-005.md) | 工具链命令 | linux-tools | SPI：SPI SDK 主机初始化与传输命令 | Linux pinmux/设备树/工具 工具链命令速查表：SPI SDK 主机初始化与传输命令（Linux pwm/pinctrl/watchdog 子系统 · R03-005） |
| [r03-linux-tools-toolchain-006.md](./r03-linux-tools-toolchain-006.md) | 工具链命令 | linux-tools | SPI：SPI 逻辑分析仪模式解码命令 | Linux pinmux/设备树/工具 工具链命令速查表：SPI 逻辑分析仪模式解码命令（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006） |
| [r03-linux-tools-toolchain-007.md](./r03-linux-tools-toolchain-007.md) | 工具链命令 | linux-tools | SPI：SPI Flash ID/读写擦除命令 | Linux pinmux/设备树/工具 工具链命令速查表：SPI Flash ID/读写擦除命令（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-007） |
| [r03-linux-tools-toolchain-008.md](./r03-linux-tools-toolchain-008.md) | 工具链命令 | linux-tools | SPI：SPI 时钟/CS 波形与示波器测量 | Linux pinmux/设备树/工具 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（Raspberry Pi pinctrl/raspi-utils · R03-008） |
| [r03-linux-tools-error-001.md](./r03-linux-tools-error-001.md) | 错误码 | linux-tools | SPI：SPI 多从机冲突与 MISO 争用 | Linux pinmux/设备树/工具 错误码速查表：SPI 多从机冲突与 MISO 争用（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001） |
| [r03-linux-tools-error-002.md](./r03-linux-tools-error-002.md) | 错误码 | linux-tools | SPI：SPI Flash/屏初始化失败错误 | Linux pinmux/设备树/工具 错误码速查表：SPI Flash/屏初始化失败错误（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002） |
| [r03-linux-tools-error-003.md](./r03-linux-tools-error-003.md) | 错误码 | linux-tools | SPI：SPI 电平转换/供电导致读回 0xFF | Linux pinmux/设备树/工具 错误码速查表：SPI 电平转换/供电导致读回 0xFF（Raspberry Pi pinctrl/raspi-utils · R03-003） |
| [r03-linux-tools-error-004.md](./r03-linux-tools-error-004.md) | 错误码 | linux-tools | UART：UART 帧错误 FE/噪声 NE 错误 | Linux pinmux/设备树/工具 错误码速查表：UART 帧错误 FE/噪声 NE 错误（Device Tree Compiler（dtc 1.7.x） · R03-004） |
| [r03-linux-tools-error-005.md](./r03-linux-tools-error-005.md) | 错误码 | linux-tools | UART：UART 溢出 ORE/接收丢失 | Linux pinmux/设备树/工具 错误码速查表：UART 溢出 ORE/接收丢失（Linux pwm/pinctrl/watchdog 子系统 · R03-005） |
| [r03-linux-tools-error-006.md](./r03-linux-tools-error-006.md) | 错误码 | linux-tools | UART：UART 校验错误 PE 与配置不匹配 | Linux pinmux/设备树/工具 错误码速查表：UART 校验错误 PE 与配置不匹配（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006） |
| [r03-linux-tools-api-001.md](./r03-linux-tools-api-001.md) | API 对照 | linux-tools | UART：UART 环形缓冲/非阻塞 API | Linux pinmux/设备树/工具 API 对照速查表：UART 环形缓冲/非阻塞 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-001） |
| [r03-linux-tools-api-002.md](./r03-linux-tools-api-002.md) | API 对照 | linux-tools | UART：UART 低功耗唤醒 API | Linux pinmux/设备树/工具 API 对照速查表：UART 低功耗唤醒 API（Linux 6.6 LTS（sysfs GPIO 弃用） · R03-002） |
| [r03-linux-tools-api-003.md](./r03-linux-tools-api-003.md) | API 对照 | linux-tools | UART：UART 不同 SDK 版本 API 差异 | Linux pinmux/设备树/工具 API 对照速查表：UART 不同 SDK 版本 API 差异（Raspberry Pi pinctrl/raspi-utils · R03-003） |
| [r03-linux-tools-api-004.md](./r03-linux-tools-api-004.md) | API 对照 | linux-tools | CAN：CAN 控制器初始化与位定时 API | Linux pinmux/设备树/工具 API 对照速查表：CAN 控制器初始化与位定时 API（Device Tree Compiler（dtc 1.7.x） · R03-004） |
| [r03-linux-tools-api-005.md](./r03-linux-tools-api-005.md) | API 对照 | linux-tools | CAN：CAN 报文发送 API | Linux pinmux/设备树/工具 API 对照速查表：CAN 报文发送 API（Linux pwm/pinctrl/watchdog 子系统 · R03-005） |
| [r03-linux-tools-api-006.md](./r03-linux-tools-api-006.md) | API 对照 | linux-tools | CAN：CAN 报文接收与过滤器 API | Linux pinmux/设备树/工具 API 对照速查表：CAN 报文接收与过滤器 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006） |
| [r03-linux-tools-porting-001.md](./r03-linux-tools-porting-001.md) | 移植/验证 | linux-tools | CAN：CAN 协议栈/CANopen/UDS 迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——CAN 协议栈/CANopen/UDS 迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R03-001） |
| [r03-linux-tools-porting-002.md](./r03-linux-tools-porting-002.md) | 移植/验证 | linux-tools | CAN：CAN 收发器待机/低功耗迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——CAN 收发器待机/低功耗迁移（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 · R03-002） |
| [r03-linux-tools-porting-003.md](./r03-linux-tools-porting-003.md) | 移植/验证 | linux-tools | CAN：CAN 错误恢复/总线关闭迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——CAN 错误恢复/总线关闭迁移（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R03-003） |
| [r03-linux-tools-porting-004.md](./r03-linux-tools-porting-004.md) | 移植/验证 | linux-tools | I2C：I2C 主机 API/寄存器迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 Linux pinmux/设备树/工具——I2C 主机 API/寄存器迁移（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 · R03-004） |
| [r03-linux-tools-porting-005.md](./r03-linux-tools-porting-005.md) | 移植/验证 | linux-tools | I2C：I2C 引脚/上拉/电平迁移 | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——I2C 引脚/上拉/电平迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R03-005） |
| [r03-other-sbc-pinout-001.md](./r03-other-sbc-pinout-001.md) | 引脚映射 | other-sbc | I2C：I2C 开漏输出与 5V 电平转换引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（BeagleBone Black（AM335x） · R03-001） |
| [r03-other-sbc-pinout-002.md](./r03-other-sbc-pinout-002.md) | 引脚映射 | other-sbc | I2C：I2C 时钟拉伸与总线恢复引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（NVIDIA Jetson Nano/Orin Nano · R03-002） |
| [r03-other-sbc-pinout-003.md](./r03-other-sbc-pinout-003.md) | 引脚映射 | other-sbc | I2C：I2C 地址扫描与冲突排查引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 地址扫描与冲突排查引脚（Orange Pi Zero 3/Orange Pi 3B · R03-003） |
| [r03-other-sbc-pinout-004.md](./r03-other-sbc-pinout-004.md) | 引脚映射 | other-sbc | I2C：I2C 主机/从机引脚角色与地址脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（NanoPi NEO3/R6S · R03-004） |
| [r03-other-sbc-pinout-005.md](./r03-other-sbc-pinout-005.md) | 引脚映射 | other-sbc | I2C：I2C 总线电容与上拉电阻核算 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 总线电容与上拉电阻核算（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-005） |
| [r03-other-sbc-pinout-006.md](./r03-other-sbc-pinout-006.md) | 引脚映射 | other-sbc | I2C：I2C 400kHz/1MHz 模式引脚电气 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（BeagleBone Black（AM335x） · R03-006） |
| [r03-other-sbc-pinout-007.md](./r03-other-sbc-pinout-007.md) | 引脚映射 | other-sbc | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（NVIDIA Jetson Nano/Orin Nano · R03-007） |
| [r03-other-sbc-pinout-008.md](./r03-other-sbc-pinout-008.md) | 引脚映射 | other-sbc | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（Orange Pi Zero 3/Orange Pi 3B · R03-008） |
| [r03-other-sbc-pinout-009.md](./r03-other-sbc-pinout-009.md) | 引脚映射 | other-sbc | SPI：SPI 多从机 CS 引脚与片选扩展 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（NanoPi NEO3/R6S · R03-009） |
| [r03-other-sbc-pinout-010.md](./r03-other-sbc-pinout-010.md) | 引脚映射 | other-sbc | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010） |
| [r03-other-sbc-pinout-011.md](./r03-other-sbc-pinout-011.md) | 引脚映射 | other-sbc | SPI：SPI DMA 通道与引脚复用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI DMA 通道与引脚复用（BeagleBone Black（AM335x） · R03-011） |
| [r03-other-sbc-pinout-012.md](./r03-other-sbc-pinout-012.md) | 引脚映射 | other-sbc | SPI：SPI Flash/存储启动占用引脚避让 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI Flash/存储启动占用引脚避让（NVIDIA Jetson Nano/Orin Nano · R03-012） |
| [r03-other-sbc-pinout-013.md](./r03-other-sbc-pinout-013.md) | 引脚映射 | other-sbc | SPI：SPI 串联电阻与电平转换引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 串联电阻与电平转换引脚（Orange Pi Zero 3/Orange Pi 3B · R03-013） |
| [r03-other-sbc-pinout-014.md](./r03-other-sbc-pinout-014.md) | 引脚映射 | other-sbc | SPI：SPI 菊花链与移位寄存器接线引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（NanoPi NEO3/R6S · R03-014） |
| [r03-other-sbc-pinout-015.md](./r03-other-sbc-pinout-015.md) | 引脚映射 | other-sbc | UART：UART TX/RX 交叉与调试串口引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-015） |
| [r03-other-sbc-pinout-016.md](./r03-other-sbc-pinout-016.md) | 引脚映射 | other-sbc | UART：UART RTS/CTS 硬件流控引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART RTS/CTS 硬件流控引脚（BeagleBone Black（AM335x） · R03-016） |
| [r03-other-sbc-pinout-017.md](./r03-other-sbc-pinout-017.md) | 引脚映射 | other-sbc | UART：UART RS232/RS485 收发器与方向引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（NVIDIA Jetson Nano/Orin Nano · R03-017） |
| [r03-other-sbc-pinout-018.md](./r03-other-sbc-pinout-018.md) | 引脚映射 | other-sbc | UART：UART 自动下载与 BOOT 控制引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Orange Pi Zero 3/Orange Pi 3B · R03-018） |
| [r03-other-sbc-pinout-019.md](./r03-other-sbc-pinout-019.md) | 引脚映射 | other-sbc | UART：LPUART/低功耗串口引脚与唤醒 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（NanoPi NEO3/R6S · R03-019） |
| [r03-other-sbc-pinout-020.md](./r03-other-sbc-pinout-020.md) | 引脚映射 | other-sbc | UART：UART 多实例复用与引脚重映射 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 多实例复用与引脚重映射（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-020） |
| [r03-other-sbc-pinout-021.md](./r03-other-sbc-pinout-021.md) | 引脚映射 | other-sbc | UART：UART 隔离/浪涌保护与共地引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（BeagleBone Black（AM335x） · R03-021） |
| [r03-other-sbc-pinout-022.md](./r03-other-sbc-pinout-022.md) | 引脚映射 | other-sbc | UART：UART 波特率误差与晶振时钟引脚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：UART 波特率误差与晶振时钟引脚（NVIDIA Jetson Nano/Orin Nano · R03-022） |
| [r03-other-sbc-periph-001.md](./r03-other-sbc-periph-001.md) | 外设/寄存器 | other-sbc | SPI：SPI 波特率预分频与时钟模式 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 波特率预分频与时钟模式（BeagleBone Black（AM335x） · R03-001） |
| [r03-other-sbc-periph-002.md](./r03-other-sbc-periph-002.md) | 外设/寄存器 | other-sbc | SPI：SPI 数据寄存器与 8/16 位帧 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（NVIDIA Jetson Nano/Orin Nano · R03-002） |
| [r03-other-sbc-periph-003.md](./r03-other-sbc-periph-003.md) | 外设/寄存器 | other-sbc | SPI：SPI DMA 发送/接收与中断标志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（Orange Pi Zero 3/Orange Pi 3B · R03-003） |
| [r03-other-sbc-periph-004.md](./r03-other-sbc-periph-004.md) | 外设/寄存器 | other-sbc | SPI：SPI 片选软件/硬件管理与 MODF | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（NanoPi NEO3/R6S · R03-004） |
| [r03-other-sbc-periph-005.md](./r03-other-sbc-periph-005.md) | 外设/寄存器 | other-sbc | SPI：SPI CRC/校验与错误标志寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-005） |
| [r03-other-sbc-periph-006.md](./r03-other-sbc-periph-006.md) | 外设/寄存器 | other-sbc | SPI：SPI 四线 QSPI 控制与地址模式 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（BeagleBone Black（AM335x） · R03-006） |
| [r03-other-sbc-periph-007.md](./r03-other-sbc-periph-007.md) | 外设/寄存器 | other-sbc | UART：UART 控制寄存器与使能位配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 控制寄存器与使能位配置（NVIDIA Jetson Nano/Orin Nano · R03-007） |
| [r03-other-sbc-periph-008.md](./r03-other-sbc-periph-008.md) | 外设/寄存器 | other-sbc | UART：UART 波特率寄存器与误差计算 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 波特率寄存器与误差计算（Orange Pi Zero 3/Orange Pi 3B · R03-008） |
| [r03-other-sbc-periph-009.md](./r03-other-sbc-periph-009.md) | 外设/寄存器 | other-sbc | UART：UART 状态寄存器与 ORE/FE/PE 标志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（NanoPi NEO3/R6S · R03-009） |
| [r03-other-sbc-periph-010.md](./r03-other-sbc-periph-010.md) | 外设/寄存器 | other-sbc | UART：UART 中断使能与接收/发送中断 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 中断使能与接收/发送中断（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010） |
| [r03-other-sbc-periph-011.md](./r03-other-sbc-periph-011.md) | 外设/寄存器 | other-sbc | UART：UART DMA 与 IDLE 断帧寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（BeagleBone Black（AM335x） · R03-011） |
| [r03-other-sbc-periph-012.md](./r03-other-sbc-periph-012.md) | 外设/寄存器 | other-sbc | UART：UART 硬件流控 RTS/CTS 寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（NVIDIA Jetson Nano/Orin Nano · R03-012） |
| [r03-other-sbc-periph-013.md](./r03-other-sbc-periph-013.md) | 外设/寄存器 | other-sbc | UART：UART RS485 方向控制寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART RS485 方向控制寄存器（Orange Pi Zero 3/Orange Pi 3B · R03-013） |
| [r03-other-sbc-periph-014.md](./r03-other-sbc-periph-014.md) | 外设/寄存器 | other-sbc | UART：LPUART 低功耗时钟与唤醒寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（NanoPi NEO3/R6S · R03-014） |
| [r03-other-sbc-periph-015.md](./r03-other-sbc-periph-015.md) | 外设/寄存器 | other-sbc | CAN：CAN 模式寄存器与初始化/正常模式 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-015） |
| [r03-other-sbc-periph-016.md](./r03-other-sbc-periph-016.md) | 外设/寄存器 | other-sbc | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（BeagleBone Black（AM335x） · R03-016） |
| [r03-other-sbc-wiring-001.md](./r03-other-sbc-wiring-001.md) | 模块接线 | other-sbc | UART：UART RS232 电平转换接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART RS232 电平转换接线（BeagleBone Black（AM335x） · R03-001） |
| [r03-other-sbc-wiring-002.md](./r03-other-sbc-wiring-002.md) | 模块接线 | other-sbc | UART：UART RS485 半双工接线与终端 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART RS485 半双工接线与终端（NVIDIA Jetson Nano/Orin Nano · R03-002） |
| [r03-other-sbc-wiring-003.md](./r03-other-sbc-wiring-003.md) | 模块接线 | other-sbc | UART：UART 自动下载/一键烧录接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART 自动下载/一键烧录接线（Orange Pi Zero 3/Orange Pi 3B · R03-003） |
| [r03-other-sbc-wiring-004.md](./r03-other-sbc-wiring-004.md) | 模块接线 | other-sbc | UART：UART 隔离串口与浪涌保护 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART 隔离串口与浪涌保护（NanoPi NEO3/R6S · R03-004） |
| [r03-other-sbc-wiring-005.md](./r03-other-sbc-wiring-005.md) | 模块接线 | other-sbc | UART：UART 逻辑分析仪解码接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART 逻辑分析仪解码接线（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-005） |
| [r03-other-sbc-wiring-006.md](./r03-other-sbc-wiring-006.md) | 模块接线 | other-sbc | UART：UART 多机通信与地址接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART 多机通信与地址接线（BeagleBone Black（AM335x） · R03-006） |
| [r03-other-sbc-wiring-007.md](./r03-other-sbc-wiring-007.md) | 模块接线 | other-sbc | CAN：CAN 收发器模块与 120Ω 终端 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 收发器模块与 120Ω 终端（NVIDIA Jetson Nano/Orin Nano · R03-007） |
| [r03-other-sbc-wiring-008.md](./r03-other-sbc-wiring-008.md) | 模块接线 | other-sbc | CAN：CAN/CAN FD 收发器与分裂终端接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（Orange Pi Zero 3/Orange Pi 3B · R03-008） |
| [r03-other-sbc-wiring-009.md](./r03-other-sbc-wiring-009.md) | 模块接线 | other-sbc | CAN：CAN 隔离收发器与隔离电源接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 隔离收发器与隔离电源接线（NanoPi NEO3/R6S · R03-009） |
| [r03-other-sbc-wiring-010.md](./r03-other-sbc-wiring-010.md) | 模块接线 | other-sbc | CAN：CAN 逻辑分析仪/分析仪抓包接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010） |
| [r03-other-sbc-wiring-011.md](./r03-other-sbc-wiring-011.md) | 模块接线 | other-sbc | CAN：CAN 分支拓扑与终端电阻测量 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：CAN 分支拓扑与终端电阻测量（BeagleBone Black（AM335x） · R03-011） |
| [r03-other-sbc-toolchain-001.md](./r03-other-sbc-toolchain-001.md) | 工具链命令 | other-sbc | CAN：CAN 错误计数与状态查询命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN 错误计数与状态查询命令（BeagleBone Black（AM335x） · R03-001） |
| [r03-other-sbc-toolchain-002.md](./r03-other-sbc-toolchain-002.md) | 工具链命令 | other-sbc | CAN：CAN/CAN FD 配置与 mtu 设置命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN/CAN FD 配置与 mtu 设置命令（NVIDIA Jetson Nano/Orin Nano · R03-002） |
| [r03-other-sbc-toolchain-003.md](./r03-other-sbc-toolchain-003.md) | 工具链命令 | other-sbc | CAN：CAN 位定时/采样点计算命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN 位定时/采样点计算命令（Orange Pi Zero 3/Orange Pi 3B · R03-003） |
| [r03-other-sbc-toolchain-004.md](./r03-other-sbc-toolchain-004.md) | 工具链命令 | other-sbc | CAN：CAN 终端电阻测量与拓扑检查 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN 终端电阻测量与拓扑检查（NanoPi NEO3/R6S · R03-004） |
| [r03-other-sbc-toolchain-005.md](./r03-other-sbc-toolchain-005.md) | 工具链命令 | other-sbc | CAN：CAN 日志回放与总线负载测试 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN 日志回放与总线负载测试（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-005） |
| [r03-other-sbc-toolchain-006.md](./r03-other-sbc-toolchain-006.md) | 工具链命令 | other-sbc | CAN：CAN 固件烧录与回环测试命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN 固件烧录与回环测试命令（BeagleBone Black（AM335x） · R03-006） |
| [r03-other-sbc-toolchain-007.md](./r03-other-sbc-toolchain-007.md) | 工具链命令 | other-sbc | I2C：I2C 扫描与寄存器读写命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 扫描与寄存器读写命令（NVIDIA Jetson Nano/Orin Nano · R03-007） |
| [r03-other-sbc-toolchain-008.md](./r03-other-sbc-toolchain-008.md) | 工具链命令 | other-sbc | I2C：I2C SDK 初始化与设备探测命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C SDK 初始化与设备探测命令（Orange Pi Zero 3/Orange Pi 3B · R03-008） |
| [r03-other-sbc-toolchain-009.md](./r03-other-sbc-toolchain-009.md) | 工具链命令 | other-sbc | I2C：I2C 时钟/上拉测量与波形捕获 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（NanoPi NEO3/R6S · R03-009） |
| [r03-other-sbc-toolchain-010.md](./r03-other-sbc-toolchain-010.md) | 工具链命令 | other-sbc | I2C：I2C 总线恢复 9 时钟命令与脚本 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010） |
| [r03-other-sbc-toolchain-011.md](./r03-other-sbc-toolchain-011.md) | 工具链命令 | other-sbc | I2C：I2C 逻辑分析仪解码与导出 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 逻辑分析仪解码与导出（BeagleBone Black（AM335x） · R03-011） |
| [r03-other-sbc-toolchain-012.md](./r03-other-sbc-toolchain-012.md) | 工具链命令 | other-sbc | I2C：I2C 驱动编译与日志过滤命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 驱动编译与日志过滤命令（NVIDIA Jetson Nano/Orin Nano · R03-012） |
| [r03-other-sbc-toolchain-013.md](./r03-other-sbc-toolchain-013.md) | 工具链命令 | other-sbc | I2C：I2C 从机地址扫描批量脚本 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 从机地址扫描批量脚本（Orange Pi Zero 3/Orange Pi 3B · R03-013） |
| [r03-other-sbc-toolchain-014.md](./r03-other-sbc-toolchain-014.md) | 工具链命令 | other-sbc | I2C：I2C 超时/错误码回归测试命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：I2C 超时/错误码回归测试命令（NanoPi NEO3/R6S · R03-014） |
| [r03-other-sbc-toolchain-015.md](./r03-other-sbc-toolchain-015.md) | 工具链命令 | other-sbc | SPI：SPI 回环/读写测试命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 回环/读写测试命令（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-015） |
| [r03-other-sbc-toolchain-016.md](./r03-other-sbc-toolchain-016.md) | 工具链命令 | other-sbc | SPI：SPI SDK 主机初始化与传输命令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI SDK 主机初始化与传输命令（BeagleBone Black（AM335x） · R03-016） |
| [r03-other-sbc-error-001.md](./r03-other-sbc-error-001.md) | 错误码 | other-sbc | I2C：I2C 总线忙/SCL 被拉低超时 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C 总线忙/SCL 被拉低超时（BeagleBone Black（AM335x） · R03-001） |
| [r03-other-sbc-error-002.md](./r03-other-sbc-error-002.md) | 错误码 | other-sbc | I2C：I2C 时钟拉伸超时与恢复失败 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C 时钟拉伸超时与恢复失败（NVIDIA Jetson Nano/Orin Nano · R03-002） |
| [r03-other-sbc-error-003.md](./r03-other-sbc-error-003.md) | 错误码 | other-sbc | I2C：I2C FIFO 溢出/接收丢失 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C FIFO 溢出/接收丢失（Orange Pi Zero 3/Orange Pi 3B · R03-003） |
| [r03-other-sbc-error-004.md](./r03-other-sbc-error-004.md) | 错误码 | other-sbc | I2C：I2C 引脚复用/上拉导致的电平错误 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C 引脚复用/上拉导致的电平错误（NanoPi NEO3/R6S · R03-004） |
| [r03-other-sbc-error-005.md](./r03-other-sbc-error-005.md) | 错误码 | other-sbc | I2C：I2C DMA/中断标志未清错误 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C DMA/中断标志未清错误（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-005） |
| [r03-other-sbc-error-006.md](./r03-other-sbc-error-006.md) | 错误码 | other-sbc | I2C：I2C 电平/ESD 导致的随机错误 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C 电平/ESD 导致的随机错误（BeagleBone Black（AM335x） · R03-006） |
| [r03-other-sbc-error-007.md](./r03-other-sbc-error-007.md) | 错误码 | other-sbc | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（NVIDIA Jetson Nano/Orin Nano · R03-007） |
| [r03-other-sbc-error-008.md](./r03-other-sbc-error-008.md) | 错误码 | other-sbc | SPI：SPI 片选 CS 错误与 MODF | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 片选 CS 错误与 MODF（Orange Pi Zero 3/Orange Pi 3B · R03-008） |
| [r03-other-sbc-error-009.md](./r03-other-sbc-error-009.md) | 错误码 | other-sbc | SPI：SPI 时钟过高/走线导致的误码 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 时钟过高/走线导致的误码（NanoPi NEO3/R6S · R03-009） |
| [r03-other-sbc-error-010.md](./r03-other-sbc-error-010.md) | 错误码 | other-sbc | SPI：SPI 接收溢出 OVR 与数据丢失 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 接收溢出 OVR 与数据丢失（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010） |
| [r03-other-sbc-error-011.md](./r03-other-sbc-error-011.md) | 错误码 | other-sbc | SPI：SPI DMA 缓冲/缓存一致性错误 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI DMA 缓冲/缓存一致性错误（BeagleBone Black（AM335x） · R03-011） |
| [r03-other-sbc-error-012.md](./r03-other-sbc-error-012.md) | 错误码 | other-sbc | SPI：SPI 多从机冲突与 MISO 争用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：SPI 多从机冲突与 MISO 争用（NVIDIA Jetson Nano/Orin Nano · R03-012） |
| [r03-other-sbc-api-001.md](./r03-other-sbc-api-001.md) | API 对照 | other-sbc | SPI：SPI DMA/中断传输 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI DMA/中断传输 API（BeagleBone Black（AM335x） · R03-001） |
| [r03-other-sbc-api-002.md](./r03-other-sbc-api-002.md) | API 对照 | other-sbc | SPI：SPI 多从机设备添加/片选 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 多从机设备添加/片选 API（NVIDIA Jetson Nano/Orin Nano · R03-002） |
| [r03-other-sbc-api-003.md](./r03-other-sbc-api-003.md) | API 对照 | other-sbc | SPI：SPI 传输超时/错误处理 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 传输超时/错误处理 API（Orange Pi Zero 3/Orange Pi 3B · R03-003） |
| [r03-other-sbc-api-004.md](./r03-other-sbc-api-004.md) | API 对照 | other-sbc | SPI：SPI QSPI/四线模式 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI QSPI/四线模式 API（NanoPi NEO3/R6S · R03-004） |
| [r03-other-sbc-api-005.md](./r03-other-sbc-api-005.md) | API 对照 | other-sbc | SPI：SPI 从机模式 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 从机模式 API（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-005） |
| [r03-other-sbc-api-006.md](./r03-other-sbc-api-006.md) | API 对照 | other-sbc | SPI：SPI 不同 SDK 版本 API 差异 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：SPI 不同 SDK 版本 API 差异（BeagleBone Black（AM335x） · R03-006） |
| [r03-other-sbc-api-007.md](./r03-other-sbc-api-007.md) | API 对照 | other-sbc | UART：UART 初始化与引脚配置 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 初始化与引脚配置 API（NVIDIA Jetson Nano/Orin Nano · R03-007） |
| [r03-other-sbc-api-008.md](./r03-other-sbc-api-008.md) | API 对照 | other-sbc | UART：UART 轮询/中断收发 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 轮询/中断收发 API（Orange Pi Zero 3/Orange Pi 3B · R03-008） |
| [r03-other-sbc-api-009.md](./r03-other-sbc-api-009.md) | API 对照 | other-sbc | UART：UART DMA 收发与空闲检测 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART DMA 收发与空闲检测 API（NanoPi NEO3/R6S · R03-009） |
| [r03-other-sbc-api-010.md](./r03-other-sbc-api-010.md) | API 对照 | other-sbc | UART：UART 流控/RS485 方向 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 流控/RS485 方向 API（Lichee RV Dock / MangoPi MQ-Pro（D1） · R03-010） |
| [r03-other-sbc-api-011.md](./r03-other-sbc-api-011.md) | API 对照 | other-sbc | UART：UART 错误回调与标志清除 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 错误回调与标志清除 API（BeagleBone Black（AM335x） · R03-011） |
| [r03-other-sbc-api-012.md](./r03-other-sbc-api-012.md) | API 对照 | other-sbc | UART：UART 环形缓冲/非阻塞 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 环形缓冲/非阻塞 API（NVIDIA Jetson Nano/Orin Nano · R03-012） |
| [r03-other-sbc-api-013.md](./r03-other-sbc-api-013.md) | API 对照 | other-sbc | UART：UART 低功耗唤醒 API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART 低功耗唤醒 API（Orange Pi Zero 3/Orange Pi 3B · R03-013） |
| [r03-other-sbc-porting-001.md](./r03-other-sbc-porting-001.md) | 移植/验证 | other-sbc | UART：UART 中断/DMA/IDLE 迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 中断/DMA/IDLE 迁移（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-001） |
| [r03-other-sbc-porting-002.md](./r03-other-sbc-porting-002.md) | 移植/验证 | other-sbc | UART：UART RS485 方向控制迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART RS485 方向控制迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-002） |
| [r03-other-sbc-porting-003.md](./r03-other-sbc-porting-003.md) | 移植/验证 | other-sbc | UART：UART 错误回调迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 错误回调迁移（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-003） |
| [r03-other-sbc-porting-004.md](./r03-other-sbc-porting-004.md) | 移植/验证 | other-sbc | UART：UART 日志/协议栈迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 日志/协议栈迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-004） |
| [r03-other-sbc-porting-005.md](./r03-other-sbc-porting-005.md) | 移植/验证 | other-sbc | UART：UART 自动下载/调试口迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 自动下载/调试口迁移（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-005） |
| [r03-other-sbc-porting-006.md](./r03-other-sbc-porting-006.md) | 移植/验证 | other-sbc | UART：UART 低功耗/LPUART 迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——UART 低功耗/LPUART 迁移（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-006） |
| [r03-other-sbc-porting-007.md](./r03-other-sbc-porting-007.md) | 移植/验证 | other-sbc | CAN：CAN 控制器/BTR 位定时迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——CAN 控制器/BTR 位定时迁移（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-007） |
| [r03-other-sbc-porting-008.md](./r03-other-sbc-porting-008.md) | 移植/验证 | other-sbc | CAN：CAN 过滤器/邮箱/FIFO 迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——CAN 过滤器/邮箱/FIFO 迁移（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-008） |
| [r03-other-sbc-porting-009.md](./r03-other-sbc-porting-009.md) | 移植/验证 | other-sbc | CAN：CAN 收发器/终端/隔离迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——CAN 收发器/终端/隔离迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-009） |
| [r03-other-sbc-porting-010.md](./r03-other-sbc-porting-010.md) | 移植/验证 | other-sbc | CAN：CAN 中断/错误状态迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——CAN 中断/错误状态迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-010） |
| [r03-rockchip-pinout-001.md](./r03-rockchip-pinout-001.md) | 引脚映射 | rockchip | I2C：I2C 主机/从机引脚角色与地址脚 | RK3568/RK3566/RK3588 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（RK3568（Rock 3A / 泰山派） · R03-001） |
| [r03-rockchip-pinout-002.md](./r03-rockchip-pinout-002.md) | 引脚映射 | rockchip | I2C：I2C 总线电容与上拉电阻核算 | RK3568/RK3566/RK3588 引脚映射速查表：I2C 总线电容与上拉电阻核算（RK3566（Orange Pi 3B / Zero 3） · R03-002） |
| [r03-rockchip-pinout-003.md](./r03-rockchip-pinout-003.md) | 引脚映射 | rockchip | I2C：I2C 400kHz/1MHz 模式引脚电气 | RK3568/RK3566/RK3588 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（RK3588（Rock 5B / Orange Pi 5） · R03-003） |
| [r03-rockchip-pinout-004.md](./r03-rockchip-pinout-004.md) | 引脚映射 | rockchip | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | RK3568/RK3566/RK3588 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004） |
| [r03-rockchip-pinout-005.md](./r03-rockchip-pinout-005.md) | 引脚映射 | rockchip | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | RK3568/RK3566/RK3588 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（RK3568 EVB · R03-005） |
| [r03-rockchip-pinout-006.md](./r03-rockchip-pinout-006.md) | 引脚映射 | rockchip | SPI：SPI 多从机 CS 引脚与片选扩展 | RK3568/RK3566/RK3588 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（RK3568（Rock 3A / 泰山派） · R03-006） |
| [r03-rockchip-pinout-007.md](./r03-rockchip-pinout-007.md) | 引脚映射 | rockchip | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | RK3568/RK3566/RK3588 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（RK3566（Orange Pi 3B / Zero 3） · R03-007） |
| [r03-rockchip-pinout-008.md](./r03-rockchip-pinout-008.md) | 引脚映射 | rockchip | SPI：SPI DMA 通道与引脚复用 | RK3568/RK3566/RK3588 引脚映射速查表：SPI DMA 通道与引脚复用（RK3588（Rock 5B / Orange Pi 5） · R03-008） |
| [r03-rockchip-pinout-009.md](./r03-rockchip-pinout-009.md) | 引脚映射 | rockchip | SPI：SPI Flash/存储启动占用引脚避让 | RK3568/RK3566/RK3588 引脚映射速查表：SPI Flash/存储启动占用引脚避让（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-009） |
| [r03-rockchip-pinout-010.md](./r03-rockchip-pinout-010.md) | 引脚映射 | rockchip | SPI：SPI 串联电阻与电平转换引脚 | RK3568/RK3566/RK3588 引脚映射速查表：SPI 串联电阻与电平转换引脚（RK3568 EVB · R03-010） |
| [r03-rockchip-pinout-011.md](./r03-rockchip-pinout-011.md) | 引脚映射 | rockchip | SPI：SPI 菊花链与移位寄存器接线引脚 | RK3568/RK3566/RK3588 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（RK3568（Rock 3A / 泰山派） · R03-011） |
| [r03-rockchip-pinout-012.md](./r03-rockchip-pinout-012.md) | 引脚映射 | rockchip | UART：UART TX/RX 交叉与调试串口引脚 | RK3568/RK3566/RK3588 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（RK3566（Orange Pi 3B / Zero 3） · R03-012） |
| [r03-rockchip-pinout-013.md](./r03-rockchip-pinout-013.md) | 引脚映射 | rockchip | UART：UART RTS/CTS 硬件流控引脚 | RK3568/RK3566/RK3588 引脚映射速查表：UART RTS/CTS 硬件流控引脚（RK3588（Rock 5B / Orange Pi 5） · R03-013） |
| [r03-rockchip-pinout-014.md](./r03-rockchip-pinout-014.md) | 引脚映射 | rockchip | UART：UART RS232/RS485 收发器与方向引脚 | RK3568/RK3566/RK3588 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-014） |
| [r03-rockchip-pinout-015.md](./r03-rockchip-pinout-015.md) | 引脚映射 | rockchip | UART：UART 自动下载与 BOOT 控制引脚 | RK3568/RK3566/RK3588 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（RK3568 EVB · R03-015） |
| [r03-rockchip-pinout-016.md](./r03-rockchip-pinout-016.md) | 引脚映射 | rockchip | UART：LPUART/低功耗串口引脚与唤醒 | RK3568/RK3566/RK3588 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（RK3568（Rock 3A / 泰山派） · R03-016） |
| [r03-rockchip-pinout-017.md](./r03-rockchip-pinout-017.md) | 引脚映射 | rockchip | UART：UART 多实例复用与引脚重映射 | RK3568/RK3566/RK3588 引脚映射速查表：UART 多实例复用与引脚重映射（RK3566（Orange Pi 3B / Zero 3） · R03-017） |
| [r03-rockchip-pinout-018.md](./r03-rockchip-pinout-018.md) | 引脚映射 | rockchip | UART：UART 隔离/浪涌保护与共地引脚 | RK3568/RK3566/RK3588 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（RK3588（Rock 5B / Orange Pi 5） · R03-018） |
| [r03-rockchip-pinout-019.md](./r03-rockchip-pinout-019.md) | 引脚映射 | rockchip | UART：UART 波特率误差与晶振时钟引脚 | RK3568/RK3566/RK3588 引脚映射速查表：UART 波特率误差与晶振时钟引脚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-019） |
| [r03-rockchip-pinout-020.md](./r03-rockchip-pinout-020.md) | 引脚映射 | rockchip | CAN：CAN TX/RX 收发器引脚与终端电阻 | RK3568/RK3566/RK3588 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（RK3568 EVB · R03-020） |
| [r03-rockchip-pinout-021.md](./r03-rockchip-pinout-021.md) | 引脚映射 | rockchip | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | RK3568/RK3566/RK3588 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（RK3568（Rock 3A / 泰山派） · R03-021） |
| [r03-rockchip-pinout-022.md](./r03-rockchip-pinout-022.md) | 引脚映射 | rockchip | CAN：CAN 隔离收发器与共模电感引脚 | RK3568/RK3566/RK3588 引脚映射速查表：CAN 隔离收发器与共模电感引脚（RK3566（Orange Pi 3B / Zero 3） · R03-022） |
| [r03-rockchip-pinout-023.md](./r03-rockchip-pinout-023.md) | 引脚映射 | rockchip | CAN：CAN 位定时与采样点时钟源引脚 | RK3568/RK3566/RK3588 引脚映射速查表：CAN 位定时与采样点时钟源引脚（RK3588（Rock 5B / Orange Pi 5） · R03-023） |
| [r03-rockchip-pinout-024.md](./r03-rockchip-pinout-024.md) | 引脚映射 | rockchip | CAN：CAN 过滤器与接收引脚复用 | RK3568/RK3566/RK3588 引脚映射速查表：CAN 过滤器与接收引脚复用（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-024） |
| [r03-rockchip-periph-001.md](./r03-rockchip-periph-001.md) | 外设/寄存器 | rockchip | SPI：SPI 片选软件/硬件管理与 MODF | RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（RK3568（Rock 3A / 泰山派） · R03-001） |
| [r03-rockchip-periph-002.md](./r03-rockchip-periph-002.md) | 外设/寄存器 | rockchip | SPI：SPI CRC/校验与错误标志寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（RK3566（Orange Pi 3B / Zero 3） · R03-002） |
| [r03-rockchip-periph-003.md](./r03-rockchip-periph-003.md) | 外设/寄存器 | rockchip | SPI：SPI 四线 QSPI 控制与地址模式 | RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（RK3588（Rock 5B / Orange Pi 5） · R03-003） |
| [r03-rockchip-periph-004.md](./r03-rockchip-periph-004.md) | 外设/寄存器 | rockchip | UART：UART 控制寄存器与使能位配置 | RK3568/RK3566/RK3588 外设/寄存器速查表：UART 控制寄存器与使能位配置（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004） |
| [r03-rockchip-periph-005.md](./r03-rockchip-periph-005.md) | 外设/寄存器 | rockchip | UART：UART 波特率寄存器与误差计算 | RK3568/RK3566/RK3588 外设/寄存器速查表：UART 波特率寄存器与误差计算（RK3568 EVB · R03-005） |
| [r03-rockchip-periph-006.md](./r03-rockchip-periph-006.md) | 外设/寄存器 | rockchip | UART：UART 状态寄存器与 ORE/FE/PE 标志 | RK3568/RK3566/RK3588 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（RK3568（Rock 3A / 泰山派） · R03-006） |
| [r03-rockchip-periph-007.md](./r03-rockchip-periph-007.md) | 外设/寄存器 | rockchip | UART：UART 中断使能与接收/发送中断 | RK3568/RK3566/RK3588 外设/寄存器速查表：UART 中断使能与接收/发送中断（RK3566（Orange Pi 3B / Zero 3） · R03-007） |
| [r03-rockchip-periph-008.md](./r03-rockchip-periph-008.md) | 外设/寄存器 | rockchip | UART：UART DMA 与 IDLE 断帧寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（RK3588（Rock 5B / Orange Pi 5） · R03-008） |
| [r03-rockchip-periph-009.md](./r03-rockchip-periph-009.md) | 外设/寄存器 | rockchip | UART：UART 硬件流控 RTS/CTS 寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-009） |
| [r03-rockchip-periph-010.md](./r03-rockchip-periph-010.md) | 外设/寄存器 | rockchip | UART：UART RS485 方向控制寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：UART RS485 方向控制寄存器（RK3568 EVB · R03-010） |
| [r03-rockchip-periph-011.md](./r03-rockchip-periph-011.md) | 外设/寄存器 | rockchip | UART：LPUART 低功耗时钟与唤醒寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（RK3568（Rock 3A / 泰山派） · R03-011） |
| [r03-rockchip-periph-012.md](./r03-rockchip-periph-012.md) | 外设/寄存器 | rockchip | CAN：CAN 模式寄存器与初始化/正常模式 | RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（RK3566（Orange Pi 3B / Zero 3） · R03-012） |
| [r03-rockchip-periph-013.md](./r03-rockchip-periph-013.md) | 外设/寄存器 | rockchip | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（RK3588（Rock 5B / Orange Pi 5） · R03-013） |
| [r03-rockchip-periph-014.md](./r03-rockchip-periph-014.md) | 外设/寄存器 | rockchip | CAN：CAN 发送邮箱/FIFO 与仲裁寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-014） |
| [r03-rockchip-periph-015.md](./r03-rockchip-periph-015.md) | 外设/寄存器 | rockchip | CAN：CAN 接收过滤器与 FIFO 寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（RK3568 EVB · R03-015） |
| [r03-rockchip-periph-016.md](./r03-rockchip-periph-016.md) | 外设/寄存器 | rockchip | CAN：CAN 中断使能与错误状态寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（RK3568（Rock 3A / 泰山派） · R03-016） |
| [r03-rockchip-periph-017.md](./r03-rockchip-periph-017.md) | 外设/寄存器 | rockchip | CAN：CAN 错误计数与 BUS_OFF 恢复寄存器 | RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（RK3566（Orange Pi 3B / Zero 3） · R03-017） |
| [r03-rockchip-periph-018.md](./r03-rockchip-periph-018.md) | 外设/寄存器 | rockchip | CAN：CAN/CAN/CAN FD 数据段位定时与帧格式 | RK3568/RK3566/RK3588 外设/寄存器速查表：CAN/CAN/CAN FD 数据段位定时与帧格式（RK3588（Rock 5B / Orange Pi 5） · R03-018） |
| [r03-rockchip-wiring-001.md](./r03-rockchip-wiring-001.md) | 模块接线 | rockchip | UART：UART 隔离串口与浪涌保护 | RK3568/RK3566/RK3588 模块接线速查表：UART 隔离串口与浪涌保护（RK3568（Rock 3A / 泰山派） · R03-001） |
| [r03-rockchip-wiring-002.md](./r03-rockchip-wiring-002.md) | 模块接线 | rockchip | UART：UART 逻辑分析仪解码接线 | RK3568/RK3566/RK3588 模块接线速查表：UART 逻辑分析仪解码接线（RK3566（Orange Pi 3B / Zero 3） · R03-002） |
| [r03-rockchip-wiring-003.md](./r03-rockchip-wiring-003.md) | 模块接线 | rockchip | UART：UART 多机通信与地址接线 | RK3568/RK3566/RK3588 模块接线速查表：UART 多机通信与地址接线（RK3588（Rock 5B / Orange Pi 5） · R03-003） |
| [r03-rockchip-wiring-004.md](./r03-rockchip-wiring-004.md) | 模块接线 | rockchip | CAN：CAN 收发器模块与 120Ω 终端 | RK3568/RK3566/RK3588 模块接线速查表：CAN 收发器模块与 120Ω 终端（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004） |
| [r03-rockchip-wiring-005.md](./r03-rockchip-wiring-005.md) | 模块接线 | rockchip | CAN：CAN/CAN FD 收发器与分裂终端接线 | RK3568/RK3566/RK3588 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（RK3568 EVB · R03-005） |
| [r03-rockchip-wiring-006.md](./r03-rockchip-wiring-006.md) | 模块接线 | rockchip | CAN：CAN 隔离收发器与隔离电源接线 | RK3568/RK3566/RK3588 模块接线速查表：CAN 隔离收发器与隔离电源接线（RK3568（Rock 3A / 泰山派） · R03-006） |
| [r03-rockchip-wiring-007.md](./r03-rockchip-wiring-007.md) | 模块接线 | rockchip | CAN：CAN 逻辑分析仪/分析仪抓包接线 | RK3568/RK3566/RK3588 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（RK3566（Orange Pi 3B / Zero 3） · R03-007） |
| [r03-rockchip-wiring-008.md](./r03-rockchip-wiring-008.md) | 模块接线 | rockchip | CAN：CAN 分支拓扑与终端电阻测量 | RK3568/RK3566/RK3588 模块接线速查表：CAN 分支拓扑与终端电阻测量（RK3588（Rock 5B / Orange Pi 5） · R03-008） |
| [r03-rockchip-wiring-009.md](./r03-rockchip-wiring-009.md) | 模块接线 | rockchip | CAN：CAN 与 MCU 共地/浪涌保护 | RK3568/RK3566/RK3588 模块接线速查表：CAN 与 MCU 共地/浪涌保护（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-009） |
| [r03-rockchip-wiring-010.md](./r03-rockchip-wiring-010.md) | 模块接线 | rockchip | CAN：CAN USB 适配器与上位机接线 | RK3568/RK3566/RK3588 模块接线速查表：CAN USB 适配器与上位机接线（RK3568 EVB · R03-010） |
| [r03-rockchip-wiring-011.md](./r03-rockchip-wiring-011.md) | 模块接线 | rockchip | CAN：CAN 唤醒/待机控制脚接线 | RK3568/RK3566/RK3588 模块接线速查表：CAN 唤醒/待机控制脚接线（RK3568（Rock 3A / 泰山派） · R03-011） |
| [r03-rockchip-wiring-012.md](./r03-rockchip-wiring-012.md) | 模块接线 | rockchip | I2C：I2C OLED/传感器模块接线与上拉 | RK3568/RK3566/RK3588 模块接线速查表：I2C OLED/传感器模块接线与上拉（RK3566（Orange Pi 3B / Zero 3） · R03-012） |
| [r03-rockchip-toolchain-001.md](./r03-rockchip-toolchain-001.md) | 工具链命令 | rockchip | CAN：CAN 终端电阻测量与拓扑检查 | RK3568/RK3566/RK3588 工具链命令速查表：CAN 终端电阻测量与拓扑检查（RK3568（Rock 3A / 泰山派） · R03-001） |
| [r03-rockchip-toolchain-002.md](./r03-rockchip-toolchain-002.md) | 工具链命令 | rockchip | CAN：CAN 日志回放与总线负载测试 | RK3568/RK3566/RK3588 工具链命令速查表：CAN 日志回放与总线负载测试（RK3566（Orange Pi 3B / Zero 3） · R03-002） |
| [r03-rockchip-toolchain-003.md](./r03-rockchip-toolchain-003.md) | 工具链命令 | rockchip | CAN：CAN 固件烧录与回环测试命令 | RK3568/RK3566/RK3588 工具链命令速查表：CAN 固件烧录与回环测试命令（RK3588（Rock 5B / Orange Pi 5） · R03-003） |
| [r03-rockchip-toolchain-004.md](./r03-rockchip-toolchain-004.md) | 工具链命令 | rockchip | I2C：I2C 扫描与寄存器读写命令 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 扫描与寄存器读写命令（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004） |
| [r03-rockchip-toolchain-005.md](./r03-rockchip-toolchain-005.md) | 工具链命令 | rockchip | I2C：I2C SDK 初始化与设备探测命令 | RK3568/RK3566/RK3588 工具链命令速查表：I2C SDK 初始化与设备探测命令（RK3568 EVB · R03-005） |
| [r03-rockchip-toolchain-006.md](./r03-rockchip-toolchain-006.md) | 工具链命令 | rockchip | I2C：I2C 时钟/上拉测量与波形捕获 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（RK3568（Rock 3A / 泰山派） · R03-006） |
| [r03-rockchip-toolchain-007.md](./r03-rockchip-toolchain-007.md) | 工具链命令 | rockchip | I2C：I2C 总线恢复 9 时钟命令与脚本 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（RK3566（Orange Pi 3B / Zero 3） · R03-007） |
| [r03-rockchip-toolchain-008.md](./r03-rockchip-toolchain-008.md) | 工具链命令 | rockchip | I2C：I2C 逻辑分析仪解码与导出 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 逻辑分析仪解码与导出（RK3588（Rock 5B / Orange Pi 5） · R03-008） |
| [r03-rockchip-toolchain-009.md](./r03-rockchip-toolchain-009.md) | 工具链命令 | rockchip | I2C：I2C 驱动编译与日志过滤命令 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 驱动编译与日志过滤命令（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-009） |
| [r03-rockchip-toolchain-010.md](./r03-rockchip-toolchain-010.md) | 工具链命令 | rockchip | I2C：I2C 从机地址扫描批量脚本 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 从机地址扫描批量脚本（RK3568 EVB · R03-010） |
| [r03-rockchip-toolchain-011.md](./r03-rockchip-toolchain-011.md) | 工具链命令 | rockchip | I2C：I2C 超时/错误码回归测试命令 | RK3568/RK3566/RK3588 工具链命令速查表：I2C 超时/错误码回归测试命令（RK3568（Rock 3A / 泰山派） · R03-011） |
| [r03-rockchip-toolchain-012.md](./r03-rockchip-toolchain-012.md) | 工具链命令 | rockchip | SPI：SPI 回环/读写测试命令 | RK3568/RK3566/RK3588 工具链命令速查表：SPI 回环/读写测试命令（RK3566（Orange Pi 3B / Zero 3） · R03-012） |
| [r03-rockchip-toolchain-013.md](./r03-rockchip-toolchain-013.md) | 工具链命令 | rockchip | SPI：SPI SDK 主机初始化与传输命令 | RK3568/RK3566/RK3588 工具链命令速查表：SPI SDK 主机初始化与传输命令（RK3588（Rock 5B / Orange Pi 5） · R03-013） |
| [r03-rockchip-toolchain-014.md](./r03-rockchip-toolchain-014.md) | 工具链命令 | rockchip | SPI：SPI 逻辑分析仪模式解码命令 | RK3568/RK3566/RK3588 工具链命令速查表：SPI 逻辑分析仪模式解码命令（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-014） |
| [r03-rockchip-toolchain-015.md](./r03-rockchip-toolchain-015.md) | 工具链命令 | rockchip | SPI：SPI Flash ID/读写擦除命令 | RK3568/RK3566/RK3588 工具链命令速查表：SPI Flash ID/读写擦除命令（RK3568 EVB · R03-015） |
| [r03-rockchip-toolchain-016.md](./r03-rockchip-toolchain-016.md) | 工具链命令 | rockchip | SPI：SPI 时钟/CS 波形与示波器测量 | RK3568/RK3566/RK3588 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（RK3568（Rock 3A / 泰山派） · R03-016） |
| [r03-rockchip-toolchain-017.md](./r03-rockchip-toolchain-017.md) | 工具链命令 | rockchip | SPI：SPI DMA 吞吐测试与性能命令 | RK3568/RK3566/RK3588 工具链命令速查表：SPI DMA 吞吐测试与性能命令（RK3566（Orange Pi 3B / Zero 3） · R03-017） |
| [r03-rockchip-toolchain-018.md](./r03-rockchip-toolchain-018.md) | 工具链命令 | rockchip | SPI：SPI 设备树/spidev 测试命令 | RK3568/RK3566/RK3588 工具链命令速查表：SPI 设备树/spidev 测试命令（RK3588（Rock 5B / Orange Pi 5） · R03-018） |
| [r03-rockchip-error-001.md](./r03-rockchip-error-001.md) | 错误码 | rockchip | I2C：I2C 引脚复用/上拉导致的电平错误 | RK3568/RK3566/RK3588 错误码速查表：I2C 引脚复用/上拉导致的电平错误（RK3568（Rock 3A / 泰山派） · R03-001） |
| [r03-rockchip-error-002.md](./r03-rockchip-error-002.md) | 错误码 | rockchip | I2C：I2C DMA/中断标志未清错误 | RK3568/RK3566/RK3588 错误码速查表：I2C DMA/中断标志未清错误（RK3566（Orange Pi 3B / Zero 3） · R03-002） |
| [r03-rockchip-error-003.md](./r03-rockchip-error-003.md) | 错误码 | rockchip | I2C：I2C 电平/ESD 导致的随机错误 | RK3568/RK3566/RK3588 错误码速查表：I2C 电平/ESD 导致的随机错误（RK3588（Rock 5B / Orange Pi 5） · R03-003） |
| [r03-rockchip-error-004.md](./r03-rockchip-error-004.md) | 错误码 | rockchip | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | RK3568/RK3566/RK3588 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004） |
| [r03-rockchip-error-005.md](./r03-rockchip-error-005.md) | 错误码 | rockchip | SPI：SPI 片选 CS 错误与 MODF | RK3568/RK3566/RK3588 错误码速查表：SPI 片选 CS 错误与 MODF（RK3568 EVB · R03-005） |
| [r03-rockchip-error-006.md](./r03-rockchip-error-006.md) | 错误码 | rockchip | SPI：SPI 时钟过高/走线导致的误码 | RK3568/RK3566/RK3588 错误码速查表：SPI 时钟过高/走线导致的误码（RK3568（Rock 3A / 泰山派） · R03-006） |
| [r03-rockchip-error-007.md](./r03-rockchip-error-007.md) | 错误码 | rockchip | SPI：SPI 接收溢出 OVR 与数据丢失 | RK3568/RK3566/RK3588 错误码速查表：SPI 接收溢出 OVR 与数据丢失（RK3566（Orange Pi 3B / Zero 3） · R03-007） |
| [r03-rockchip-error-008.md](./r03-rockchip-error-008.md) | 错误码 | rockchip | SPI：SPI DMA 缓冲/缓存一致性错误 | RK3568/RK3566/RK3588 错误码速查表：SPI DMA 缓冲/缓存一致性错误（RK3588（Rock 5B / Orange Pi 5） · R03-008） |
| [r03-rockchip-error-009.md](./r03-rockchip-error-009.md) | 错误码 | rockchip | SPI：SPI 多从机冲突与 MISO 争用 | RK3568/RK3566/RK3588 错误码速查表：SPI 多从机冲突与 MISO 争用（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-009） |
| [r03-rockchip-error-010.md](./r03-rockchip-error-010.md) | 错误码 | rockchip | SPI：SPI Flash/屏初始化失败错误 | RK3568/RK3566/RK3588 错误码速查表：SPI Flash/屏初始化失败错误（RK3568 EVB · R03-010） |
| [r03-rockchip-error-011.md](./r03-rockchip-error-011.md) | 错误码 | rockchip | SPI：SPI 电平转换/供电导致读回 0xFF | RK3568/RK3566/RK3588 错误码速查表：SPI 电平转换/供电导致读回 0xFF（RK3568（Rock 3A / 泰山派） · R03-011） |
| [r03-rockchip-error-012.md](./r03-rockchip-error-012.md) | 错误码 | rockchip | UART：UART 帧错误 FE/噪声 NE 错误 | RK3568/RK3566/RK3588 错误码速查表：UART 帧错误 FE/噪声 NE 错误（RK3566（Orange Pi 3B / Zero 3） · R03-012） |
| [r03-rockchip-error-013.md](./r03-rockchip-error-013.md) | 错误码 | rockchip | UART：UART 溢出 ORE/接收丢失 | RK3568/RK3566/RK3588 错误码速查表：UART 溢出 ORE/接收丢失（RK3588（Rock 5B / Orange Pi 5） · R03-013） |
| [r03-rockchip-api-001.md](./r03-rockchip-api-001.md) | API 对照 | rockchip | SPI：SPI QSPI/四线模式 API | RK3568/RK3566/RK3588 API 对照速查表：SPI QSPI/四线模式 API（RK3568（Rock 3A / 泰山派） · R03-001） |
| [r03-rockchip-api-002.md](./r03-rockchip-api-002.md) | API 对照 | rockchip | SPI：SPI 从机模式 API | RK3568/RK3566/RK3588 API 对照速查表：SPI 从机模式 API（RK3566（Orange Pi 3B / Zero 3） · R03-002） |
| [r03-rockchip-api-003.md](./r03-rockchip-api-003.md) | API 对照 | rockchip | SPI：SPI 不同 SDK 版本 API 差异 | RK3568/RK3566/RK3588 API 对照速查表：SPI 不同 SDK 版本 API 差异（RK3588（Rock 5B / Orange Pi 5） · R03-003） |
| [r03-rockchip-api-004.md](./r03-rockchip-api-004.md) | API 对照 | rockchip | UART：UART 初始化与引脚配置 API | RK3568/RK3566/RK3588 API 对照速查表：UART 初始化与引脚配置 API（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004） |
| [r03-rockchip-api-005.md](./r03-rockchip-api-005.md) | API 对照 | rockchip | UART：UART 轮询/中断收发 API | RK3568/RK3566/RK3588 API 对照速查表：UART 轮询/中断收发 API（RK3568 EVB · R03-005） |
| [r03-rockchip-api-006.md](./r03-rockchip-api-006.md) | API 对照 | rockchip | UART：UART DMA 收发与空闲检测 API | RK3568/RK3566/RK3588 API 对照速查表：UART DMA 收发与空闲检测 API（RK3568（Rock 3A / 泰山派） · R03-006） |
| [r03-rockchip-api-007.md](./r03-rockchip-api-007.md) | API 对照 | rockchip | UART：UART 流控/RS485 方向 API | RK3568/RK3566/RK3588 API 对照速查表：UART 流控/RS485 方向 API（RK3566（Orange Pi 3B / Zero 3） · R03-007） |
| [r03-rockchip-api-008.md](./r03-rockchip-api-008.md) | API 对照 | rockchip | UART：UART 错误回调与标志清除 API | RK3568/RK3566/RK3588 API 对照速查表：UART 错误回调与标志清除 API（RK3588（Rock 5B / Orange Pi 5） · R03-008） |
| [r03-rockchip-api-009.md](./r03-rockchip-api-009.md) | API 对照 | rockchip | UART：UART 环形缓冲/非阻塞 API | RK3568/RK3566/RK3588 API 对照速查表：UART 环形缓冲/非阻塞 API（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-009） |
| [r03-rockchip-api-010.md](./r03-rockchip-api-010.md) | API 对照 | rockchip | UART：UART 低功耗唤醒 API | RK3568/RK3566/RK3588 API 对照速查表：UART 低功耗唤醒 API（RK3568 EVB · R03-010） |
| [r03-rockchip-api-011.md](./r03-rockchip-api-011.md) | API 对照 | rockchip | UART：UART 不同 SDK 版本 API 差异 | RK3568/RK3566/RK3588 API 对照速查表：UART 不同 SDK 版本 API 差异（RK3568（Rock 3A / 泰山派） · R03-011） |
| [r03-rockchip-api-012.md](./r03-rockchip-api-012.md) | API 对照 | rockchip | CAN：CAN 控制器初始化与位定时 API | RK3568/RK3566/RK3588 API 对照速查表：CAN 控制器初始化与位定时 API（RK3566（Orange Pi 3B / Zero 3） · R03-012） |
| [r03-rockchip-api-013.md](./r03-rockchip-api-013.md) | API 对照 | rockchip | CAN：CAN 报文发送 API | RK3568/RK3566/RK3588 API 对照速查表：CAN 报文发送 API（RK3588（Rock 5B / Orange Pi 5） · R03-013） |
| [r03-rockchip-api-014.md](./r03-rockchip-api-014.md) | API 对照 | rockchip | CAN：CAN 报文接收与过滤器 API | RK3568/RK3566/RK3588 API 对照速查表：CAN 报文接收与过滤器 API（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-014） |
| [r03-rockchip-porting-001.md](./r03-rockchip-porting-001.md) | 移植/验证 | rockchip | UART：UART 日志/协议栈迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——UART 日志/协议栈迁移（STM32F4 → RK3568/RK3566/RK3588 · R03-001） |
| [r03-rockchip-porting-002.md](./r03-rockchip-porting-002.md) | 移植/验证 | rockchip | UART：UART 自动下载/调试口迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——UART 自动下载/调试口迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R03-002） |
| [r03-rockchip-porting-003.md](./r03-rockchip-porting-003.md) | 移植/验证 | rockchip | UART：UART 低功耗/LPUART 迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——UART 低功耗/LPUART 迁移（ESP32-S3 → RK3568/RK3566/RK3588 · R03-003） |
| [r03-rockchip-porting-004.md](./r03-rockchip-porting-004.md) | 移植/验证 | rockchip | CAN：CAN 控制器/BTR 位定时迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——CAN 控制器/BTR 位定时迁移（ESP32-S3 → RK3568/RK3566/RK3588 · R03-004） |
| [r03-rockchip-porting-005.md](./r03-rockchip-porting-005.md) | 移植/验证 | rockchip | CAN：CAN 过滤器/邮箱/FIFO 迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 RK3568/RK3566/RK3588——CAN 过滤器/邮箱/FIFO 迁移（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 · R03-005） |
| [r03-rockchip-porting-006.md](./r03-rockchip-porting-006.md) | 移植/验证 | rockchip | CAN：CAN 收发器/终端/隔离迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——CAN 收发器/终端/隔离迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R03-006） |
| [r03-rockchip-porting-007.md](./r03-rockchip-porting-007.md) | 移植/验证 | rockchip | CAN：CAN 中断/错误状态迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——CAN 中断/错误状态迁移（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R03-007） |
| [r03-rockchip-porting-008.md](./r03-rockchip-porting-008.md) | 移植/验证 | rockchip | CAN：CAN/CAN FD 升级迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——CAN/CAN FD 升级迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R03-008） |
| [r03-rockchip-porting-009.md](./r03-rockchip-porting-009.md) | 移植/验证 | rockchip | CAN：CAN 协议栈/CANopen/UDS 迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 RK3568/RK3566/RK3588——CAN 协议栈/CANopen/UDS 迁移（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 · R03-009） |
| [r03-rockchip-porting-010.md](./r03-rockchip-porting-010.md) | 移植/验证 | rockchip | CAN：CAN 收发器待机/低功耗迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——CAN 收发器待机/低功耗迁移（STM32F4 → RK3568/RK3566/RK3588 · R03-010） |
| [r03-rockchip-porting-011.md](./r03-rockchip-porting-011.md) | 移植/验证 | rockchip | CAN：CAN 错误恢复/总线关闭迁移 | RK3568/RK3566/RK3588 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 RK3568/RK3566/RK3588——CAN 错误恢复/总线关闭迁移（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 · R03-011） |
| [r03-rpi-pinout-001.md](./r03-rpi-pinout-001.md) | 引脚映射 | rpi | CAN：CAN 隔离收发器与共模电感引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Raspberry Pi 5 (8GB) · R03-001） |
| [r03-rpi-pinout-002.md](./r03-rpi-pinout-002.md) | 引脚映射 | rpi | CAN：CAN 位定时与采样点时钟源引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN 位定时与采样点时钟源引脚（Raspberry Pi 4B · R03-002） |
| [r03-rpi-pinout-003.md](./r03-rpi-pinout-003.md) | 引脚映射 | rpi | CAN：CAN 过滤器与接收引脚复用 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN 过滤器与接收引脚复用（Raspberry Pi 3B+ · R03-003） |
| [r03-rpi-pinout-004.md](./r03-rpi-pinout-004.md) | 引脚映射 | rpi | CAN：CAN 低功耗唤醒与待机控制引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Raspberry Pi Zero 2 W · R03-004） |
| [r03-rpi-pinout-005.md](./r03-rpi-pinout-005.md) | 引脚映射 | rpi | CAN：CAN 总线拓扑、分支长度与终端测量 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（Raspberry Pi CM4 · R03-005） |
| [r03-rpi-pinout-006.md](./r03-rpi-pinout-006.md) | 引脚映射 | rpi | CAN：CAN 错误帧与总线故障引脚排查 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Raspberry Pi 5 (8GB) · R03-006） |
| [r03-rpi-pinout-007.md](./r03-rpi-pinout-007.md) | 引脚映射 | rpi | I2C：I2C SDA/SCL 引脚映射与上拉位置 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（Raspberry Pi 4B · R03-007） |
| [r03-rpi-pinout-008.md](./r03-rpi-pinout-008.md) | 引脚映射 | rpi | I2C：I2C 多实例引脚复用与重映射 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C 多实例引脚复用与重映射（Raspberry Pi 3B+ · R03-008） |
| [r03-rpi-pinout-009.md](./r03-rpi-pinout-009.md) | 引脚映射 | rpi | I2C：I2C 开漏输出与 5V 电平转换引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（Raspberry Pi Zero 2 W · R03-009） |
| [r03-rpi-pinout-010.md](./r03-rpi-pinout-010.md) | 引脚映射 | rpi | I2C：I2C 时钟拉伸与总线恢复引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（Raspberry Pi CM4 · R03-010） |
| [r03-rpi-pinout-011.md](./r03-rpi-pinout-011.md) | 引脚映射 | rpi | I2C：I2C 地址扫描与冲突排查引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C 地址扫描与冲突排查引脚（Raspberry Pi 5 (8GB) · R03-011） |
| [r03-rpi-pinout-012.md](./r03-rpi-pinout-012.md) | 引脚映射 | rpi | I2C：I2C 主机/从机引脚角色与地址脚 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（Raspberry Pi 4B · R03-012） |
| [r03-rpi-pinout-013.md](./r03-rpi-pinout-013.md) | 引脚映射 | rpi | I2C：I2C 总线电容与上拉电阻核算 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C 总线电容与上拉电阻核算（Raspberry Pi 3B+ · R03-013） |
| [r03-rpi-pinout-014.md](./r03-rpi-pinout-014.md) | 引脚映射 | rpi | I2C：I2C 400kHz/1MHz 模式引脚电气 | 树莓派 3/4/5/Zero 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（Raspberry Pi Zero 2 W · R03-014） |
| [r03-rpi-pinout-015.md](./r03-rpi-pinout-015.md) | 引脚映射 | rpi | SPI：SPI SCK/MOSI/MISO/CS 引脚映射 | 树莓派 3/4/5/Zero 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（Raspberry Pi CM4 · R03-015） |
| [r03-rpi-pinout-016.md](./r03-rpi-pinout-016.md) | 引脚映射 | rpi | SPI：SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 树莓派 3/4/5/Zero 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（Raspberry Pi 5 (8GB) · R03-016） |
| [r03-rpi-pinout-017.md](./r03-rpi-pinout-017.md) | 引脚映射 | rpi | SPI：SPI 多从机 CS 引脚与片选扩展 | 树莓派 3/4/5/Zero 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（Raspberry Pi 4B · R03-017） |
| [r03-rpi-pinout-018.md](./r03-rpi-pinout-018.md) | 引脚映射 | rpi | SPI：SPI 双线/四线 QSPI/OSPI 引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Raspberry Pi 3B+ · R03-018） |
| [r03-rpi-pinout-019.md](./r03-rpi-pinout-019.md) | 引脚映射 | rpi | SPI：SPI DMA 通道与引脚复用 | 树莓派 3/4/5/Zero 引脚映射速查表：SPI DMA 通道与引脚复用（Raspberry Pi Zero 2 W · R03-019） |
| [r03-rpi-pinout-020.md](./r03-rpi-pinout-020.md) | 引脚映射 | rpi | SPI：SPI Flash/存储启动占用引脚避让 | 树莓派 3/4/5/Zero 引脚映射速查表：SPI Flash/存储启动占用引脚避让（Raspberry Pi CM4 · R03-020） |
| [r03-rpi-pinout-021.md](./r03-rpi-pinout-021.md) | 引脚映射 | rpi | SPI：SPI 串联电阻与电平转换引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：SPI 串联电阻与电平转换引脚（Raspberry Pi 5 (8GB) · R03-021） |
| [r03-rpi-pinout-022.md](./r03-rpi-pinout-022.md) | 引脚映射 | rpi | SPI：SPI 菊花链与移位寄存器接线引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（Raspberry Pi 4B · R03-022） |
| [r03-rpi-pinout-023.md](./r03-rpi-pinout-023.md) | 引脚映射 | rpi | UART：UART TX/RX 交叉与调试串口引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（Raspberry Pi 3B+ · R03-023） |
| [r03-rpi-pinout-024.md](./r03-rpi-pinout-024.md) | 引脚映射 | rpi | UART：UART RTS/CTS 硬件流控引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：UART RTS/CTS 硬件流控引脚（Raspberry Pi Zero 2 W · R03-024） |
| [r03-rpi-pinout-025.md](./r03-rpi-pinout-025.md) | 引脚映射 | rpi | UART：UART RS232/RS485 收发器与方向引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Raspberry Pi CM4 · R03-025） |
| [r03-rpi-pinout-026.md](./r03-rpi-pinout-026.md) | 引脚映射 | rpi | UART：UART 自动下载与 BOOT 控制引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Raspberry Pi 5 (8GB) · R03-026） |
| [r03-rpi-pinout-027.md](./r03-rpi-pinout-027.md) | 引脚映射 | rpi | UART：LPUART/低功耗串口引脚与唤醒 | 树莓派 3/4/5/Zero 引脚映射速查表：LPUART/低功耗串口引脚与唤醒（Raspberry Pi 4B · R03-027） |
| [r03-rpi-pinout-028.md](./r03-rpi-pinout-028.md) | 引脚映射 | rpi | UART：UART 多实例复用与引脚重映射 | 树莓派 3/4/5/Zero 引脚映射速查表：UART 多实例复用与引脚重映射（Raspberry Pi 3B+ · R03-028） |
| [r03-rpi-pinout-029.md](./r03-rpi-pinout-029.md) | 引脚映射 | rpi | UART：UART 隔离/浪涌保护与共地引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（Raspberry Pi Zero 2 W · R03-029） |
| [r03-rpi-pinout-030.md](./r03-rpi-pinout-030.md) | 引脚映射 | rpi | UART：UART 波特率误差与晶振时钟引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：UART 波特率误差与晶振时钟引脚（Raspberry Pi CM4 · R03-030） |
| [r03-rpi-pinout-031.md](./r03-rpi-pinout-031.md) | 引脚映射 | rpi | CAN：CAN TX/RX 收发器引脚与终端电阻 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（Raspberry Pi 5 (8GB) · R03-031） |
| [r03-rpi-pinout-032.md](./r03-rpi-pinout-032.md) | 引脚映射 | rpi | CAN：CAN/CAN FD 收发器与 120Ω 终端引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（Raspberry Pi 4B · R03-032） |
| [r03-rpi-pinout-033.md](./r03-rpi-pinout-033.md) | 引脚映射 | rpi | CAN：CAN 隔离收发器与共模电感引脚 | 树莓派 3/4/5/Zero 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Raspberry Pi 3B+ · R03-033） |
| [r03-rpi-periph-001.md](./r03-rpi-periph-001.md) | 外设/寄存器 | rpi | I2C：I2C 时钟分频/时序寄存器计算 | 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（Raspberry Pi 5 (8GB) · R03-001） |
| [r03-rpi-periph-002.md](./r03-rpi-periph-002.md) | 外设/寄存器 | rpi | I2C：I2C 状态寄存器与 NACK/仲裁标志 | 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（Raspberry Pi 4B · R03-002） |
| [r03-rpi-periph-003.md](./r03-rpi-periph-003.md) | 外设/寄存器 | rpi | I2C：I2C 中断使能、标志清除与服务函数 | 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（Raspberry Pi 3B+ · R03-003） |
| [r03-rpi-periph-004.md](./r03-rpi-periph-004.md) | 外设/寄存器 | rpi | I2C：I2C DMA 请求与 FIFO 阈值寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（Raspberry Pi Zero 2 W · R03-004） |
| [r03-rpi-periph-005.md](./r03-rpi-periph-005.md) | 外设/寄存器 | rpi | I2C：I2C 时钟拉伸与超时恢复寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（Raspberry Pi CM4 · R03-005） |
| [r03-rpi-periph-006.md](./r03-rpi-periph-006.md) | 外设/寄存器 | rpi | I2C：I2C 从机地址过滤与双地址配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（Raspberry Pi 5 (8GB) · R03-006） |
| [r03-rpi-periph-007.md](./r03-rpi-periph-007.md) | 外设/寄存器 | rpi | SPI：SPI 控制寄存器 CR1/CR2 配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（Raspberry Pi 4B · R03-007） |
| [r03-rpi-periph-008.md](./r03-rpi-periph-008.md) | 外设/寄存器 | rpi | SPI：SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（Raspberry Pi 3B+ · R03-008） |
| [r03-rpi-periph-009.md](./r03-rpi-periph-009.md) | 外设/寄存器 | rpi | SPI：SPI 波特率预分频与时钟模式 | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 波特率预分频与时钟模式（Raspberry Pi Zero 2 W · R03-009） |
| [r03-rpi-periph-010.md](./r03-rpi-periph-010.md) | 外设/寄存器 | rpi | SPI：SPI 数据寄存器与 8/16 位帧 | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（Raspberry Pi CM4 · R03-010） |
| [r03-rpi-periph-011.md](./r03-rpi-periph-011.md) | 外设/寄存器 | rpi | SPI：SPI DMA 发送/接收与中断标志 | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（Raspberry Pi 5 (8GB) · R03-011） |
| [r03-rpi-periph-012.md](./r03-rpi-periph-012.md) | 外设/寄存器 | rpi | SPI：SPI 片选软件/硬件管理与 MODF | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（Raspberry Pi 4B · R03-012） |
| [r03-rpi-periph-013.md](./r03-rpi-periph-013.md) | 外设/寄存器 | rpi | SPI：SPI CRC/校验与错误标志寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（Raspberry Pi 3B+ · R03-013） |
| [r03-rpi-periph-014.md](./r03-rpi-periph-014.md) | 外设/寄存器 | rpi | SPI：SPI 四线 QSPI 控制与地址模式 | 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（Raspberry Pi Zero 2 W · R03-014） |
| [r03-rpi-periph-015.md](./r03-rpi-periph-015.md) | 外设/寄存器 | rpi | UART：UART 控制寄存器与使能位配置 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UART 控制寄存器与使能位配置（Raspberry Pi CM4 · R03-015） |
| [r03-rpi-periph-016.md](./r03-rpi-periph-016.md) | 外设/寄存器 | rpi | UART：UART 波特率寄存器与误差计算 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UART 波特率寄存器与误差计算（Raspberry Pi 5 (8GB) · R03-016） |
| [r03-rpi-periph-017.md](./r03-rpi-periph-017.md) | 外设/寄存器 | rpi | UART：UART 状态寄存器与 ORE/FE/PE 标志 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（Raspberry Pi 4B · R03-017） |
| [r03-rpi-periph-018.md](./r03-rpi-periph-018.md) | 外设/寄存器 | rpi | UART：UART 中断使能与接收/发送中断 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UART 中断使能与接收/发送中断（Raspberry Pi 3B+ · R03-018） |
| [r03-rpi-periph-019.md](./r03-rpi-periph-019.md) | 外设/寄存器 | rpi | UART：UART DMA 与 IDLE 断帧寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Raspberry Pi Zero 2 W · R03-019） |
| [r03-rpi-periph-020.md](./r03-rpi-periph-020.md) | 外设/寄存器 | rpi | UART：UART 硬件流控 RTS/CTS 寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（Raspberry Pi CM4 · R03-020） |
| [r03-rpi-periph-021.md](./r03-rpi-periph-021.md) | 外设/寄存器 | rpi | UART：UART RS485 方向控制寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UART RS485 方向控制寄存器（Raspberry Pi 5 (8GB) · R03-021） |
| [r03-rpi-periph-022.md](./r03-rpi-periph-022.md) | 外设/寄存器 | rpi | UART：LPUART 低功耗时钟与唤醒寄存器 | 树莓派 3/4/5/Zero 外设/寄存器速查表：LPUART 低功耗时钟与唤醒寄存器（Raspberry Pi 4B · R03-022） |
| [r03-rpi-periph-023.md](./r03-rpi-periph-023.md) | 外设/寄存器 | rpi | CAN：CAN 模式寄存器与初始化/正常模式 | 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（Raspberry Pi 3B+ · R03-023） |
| [r03-rpi-periph-024.md](./r03-rpi-periph-024.md) | 外设/寄存器 | rpi | CAN：CAN 位定时 BTR/NBTP 寄存器计算 | 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Raspberry Pi Zero 2 W · R03-024） |
| [r03-rpi-wiring-001.md](./r03-rpi-wiring-001.md) | 模块接线 | rpi | SPI：SPI 多从机片选与共用总线 | 树莓派 3/4/5/Zero 模块接线速查表：SPI 多从机片选与共用总线（Raspberry Pi 5 (8GB) · R03-001） |
| [r03-rpi-wiring-002.md](./r03-rpi-wiring-002.md) | 模块接线 | rpi | SPI：SPI 电平转换与串联电阻接线 | 树莓派 3/4/5/Zero 模块接线速查表：SPI 电平转换与串联电阻接线（Raspberry Pi 4B · R03-002） |
| [r03-rpi-wiring-003.md](./r03-rpi-wiring-003.md) | 模块接线 | rpi | SPI：SPI 逻辑分析仪与示波器接线 | 树莓派 3/4/5/Zero 模块接线速查表：SPI 逻辑分析仪与示波器接线（Raspberry Pi 3B+ · R03-003） |
| [r03-rpi-wiring-004.md](./r03-rpi-wiring-004.md) | 模块接线 | rpi | SPI：SPI 长线/背板与时钟完整性 | 树莓派 3/4/5/Zero 模块接线速查表：SPI 长线/背板与时钟完整性（Raspberry Pi Zero 2 W · R03-004） |
| [r03-rpi-wiring-005.md](./r03-rpi-wiring-005.md) | 模块接线 | rpi | SPI：SPI 移位寄存器/数码管扩展接线 | 树莓派 3/4/5/Zero 模块接线速查表：SPI 移位寄存器/数码管扩展接线（Raspberry Pi CM4 · R03-005） |
| [r03-rpi-wiring-006.md](./r03-rpi-wiring-006.md) | 模块接线 | rpi | SPI：SPI SD 卡模块接线与电平 | 树莓派 3/4/5/Zero 模块接线速查表：SPI SD 卡模块接线与电平（Raspberry Pi 5 (8GB) · R03-006） |
| [r03-rpi-wiring-007.md](./r03-rpi-wiring-007.md) | 模块接线 | rpi | UART：USB-TTL 串口模块接线与共地 | 树莓派 3/4/5/Zero 模块接线速查表：USB-TTL 串口模块接线与共地（Raspberry Pi 4B · R03-007） |
| [r03-rpi-wiring-008.md](./r03-rpi-wiring-008.md) | 模块接线 | rpi | UART：UART GPS/蓝牙模块接线 | 树莓派 3/4/5/Zero 模块接线速查表：UART GPS/蓝牙模块接线（Raspberry Pi 3B+ · R03-008） |
| [r03-rpi-wiring-009.md](./r03-rpi-wiring-009.md) | 模块接线 | rpi | UART：UART RS232 电平转换接线 | 树莓派 3/4/5/Zero 模块接线速查表：UART RS232 电平转换接线（Raspberry Pi Zero 2 W · R03-009） |
| [r03-rpi-wiring-010.md](./r03-rpi-wiring-010.md) | 模块接线 | rpi | UART：UART RS485 半双工接线与终端 | 树莓派 3/4/5/Zero 模块接线速查表：UART RS485 半双工接线与终端（Raspberry Pi CM4 · R03-010） |
| [r03-rpi-wiring-011.md](./r03-rpi-wiring-011.md) | 模块接线 | rpi | UART：UART 自动下载/一键烧录接线 | 树莓派 3/4/5/Zero 模块接线速查表：UART 自动下载/一键烧录接线（Raspberry Pi 5 (8GB) · R03-011） |
| [r03-rpi-wiring-012.md](./r03-rpi-wiring-012.md) | 模块接线 | rpi | UART：UART 隔离串口与浪涌保护 | 树莓派 3/4/5/Zero 模块接线速查表：UART 隔离串口与浪涌保护（Raspberry Pi 4B · R03-012） |
| [r03-rpi-wiring-013.md](./r03-rpi-wiring-013.md) | 模块接线 | rpi | UART：UART 逻辑分析仪解码接线 | 树莓派 3/4/5/Zero 模块接线速查表：UART 逻辑分析仪解码接线（Raspberry Pi 3B+ · R03-013） |
| [r03-rpi-wiring-014.md](./r03-rpi-wiring-014.md) | 模块接线 | rpi | UART：UART 多机通信与地址接线 | 树莓派 3/4/5/Zero 模块接线速查表：UART 多机通信与地址接线（Raspberry Pi Zero 2 W · R03-014） |
| [r03-rpi-wiring-015.md](./r03-rpi-wiring-015.md) | 模块接线 | rpi | CAN：CAN 收发器模块与 120Ω 终端 | 树莓派 3/4/5/Zero 模块接线速查表：CAN 收发器模块与 120Ω 终端（Raspberry Pi CM4 · R03-015） |
| [r03-rpi-wiring-016.md](./r03-rpi-wiring-016.md) | 模块接线 | rpi | CAN：CAN/CAN FD 收发器与分裂终端接线 | 树莓派 3/4/5/Zero 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（Raspberry Pi 5 (8GB) · R03-016） |
| [r03-rpi-toolchain-001.md](./r03-rpi-toolchain-001.md) | 工具链命令 | rpi | UART：UART 回环/收发压力测试命令 | 树莓派 3/4/5/Zero 工具链命令速查表：UART 回环/收发压力测试命令（Raspberry Pi 5 (8GB) · R03-001） |
| [r03-rpi-toolchain-002.md](./r03-rpi-toolchain-002.md) | 工具链命令 | rpi | UART：UART RS485 方向切换测试命令 | 树莓派 3/4/5/Zero 工具链命令速查表：UART RS485 方向切换测试命令（Raspberry Pi 4B · R03-002） |
| [r03-rpi-toolchain-003.md](./r03-rpi-toolchain-003.md) | 工具链命令 | rpi | UART：UART DMA/中断吞吐测试命令 | 树莓派 3/4/5/Zero 工具链命令速查表：UART DMA/中断吞吐测试命令（Raspberry Pi 3B+ · R03-003） |
| [r03-rpi-toolchain-004.md](./r03-rpi-toolchain-004.md) | 工具链命令 | rpi | UART：UART 固件烧录与自动下载命令 | 树莓派 3/4/5/Zero 工具链命令速查表：UART 固件烧录与自动下载命令（Raspberry Pi Zero 2 W · R03-004） |
| [r03-rpi-toolchain-005.md](./r03-rpi-toolchain-005.md) | 工具链命令 | rpi | UART：UART 线序/电平测量命令 | 树莓派 3/4/5/Zero 工具链命令速查表：UART 线序/电平测量命令（Raspberry Pi CM4 · R03-005） |
| [r03-rpi-toolchain-006.md](./r03-rpi-toolchain-006.md) | 工具链命令 | rpi | UART：UART 协议解析与校验脚本命令 | 树莓派 3/4/5/Zero 工具链命令速查表：UART 协议解析与校验脚本命令（Raspberry Pi 5 (8GB) · R03-006） |
| [r03-rpi-toolchain-007.md](./r03-rpi-toolchain-007.md) | 工具链命令 | rpi | CAN：CAN 接口配置与 bitrate 设置命令 | 树莓派 3/4/5/Zero 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（Raspberry Pi 4B · R03-007） |
| [r03-rpi-toolchain-008.md](./r03-rpi-toolchain-008.md) | 工具链命令 | rpi | CAN：CAN 报文收发 candump/cansend 命令 | 树莓派 3/4/5/Zero 工具链命令速查表：CAN 报文收发 candump/cansend 命令（Raspberry Pi 3B+ · R03-008） |
| [r03-rpi-toolchain-009.md](./r03-rpi-toolchain-009.md) | 工具链命令 | rpi | CAN：CAN 错误计数与状态查询命令 | 树莓派 3/4/5/Zero 工具链命令速查表：CAN 错误计数与状态查询命令（Raspberry Pi Zero 2 W · R03-009） |
| [r03-rpi-toolchain-010.md](./r03-rpi-toolchain-010.md) | 工具链命令 | rpi | CAN：CAN/CAN FD 配置与 mtu 设置命令 | 树莓派 3/4/5/Zero 工具链命令速查表：CAN/CAN FD 配置与 mtu 设置命令（Raspberry Pi CM4 · R03-010） |
| [r03-rpi-toolchain-011.md](./r03-rpi-toolchain-011.md) | 工具链命令 | rpi | CAN：CAN 位定时/采样点计算命令 | 树莓派 3/4/5/Zero 工具链命令速查表：CAN 位定时/采样点计算命令（Raspberry Pi 5 (8GB) · R03-011） |
| [r03-rpi-toolchain-012.md](./r03-rpi-toolchain-012.md) | 工具链命令 | rpi | CAN：CAN 终端电阻测量与拓扑检查 | 树莓派 3/4/5/Zero 工具链命令速查表：CAN 终端电阻测量与拓扑检查（Raspberry Pi 4B · R03-012） |
| [r03-rpi-toolchain-013.md](./r03-rpi-toolchain-013.md) | 工具链命令 | rpi | CAN：CAN 日志回放与总线负载测试 | 树莓派 3/4/5/Zero 工具链命令速查表：CAN 日志回放与总线负载测试（Raspberry Pi 3B+ · R03-013） |
| [r03-rpi-toolchain-014.md](./r03-rpi-toolchain-014.md) | 工具链命令 | rpi | CAN：CAN 固件烧录与回环测试命令 | 树莓派 3/4/5/Zero 工具链命令速查表：CAN 固件烧录与回环测试命令（Raspberry Pi Zero 2 W · R03-014） |
| [r03-rpi-toolchain-015.md](./r03-rpi-toolchain-015.md) | 工具链命令 | rpi | I2C：I2C 扫描与寄存器读写命令 | 树莓派 3/4/5/Zero 工具链命令速查表：I2C 扫描与寄存器读写命令（Raspberry Pi CM4 · R03-015） |
| [r03-rpi-toolchain-016.md](./r03-rpi-toolchain-016.md) | 工具链命令 | rpi | I2C：I2C SDK 初始化与设备探测命令 | 树莓派 3/4/5/Zero 工具链命令速查表：I2C SDK 初始化与设备探测命令（Raspberry Pi 5 (8GB) · R03-016） |
| [r03-rpi-toolchain-017.md](./r03-rpi-toolchain-017.md) | 工具链命令 | rpi | I2C：I2C 时钟/上拉测量与波形捕获 | 树莓派 3/4/5/Zero 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（Raspberry Pi 4B · R03-017） |
| [r03-rpi-toolchain-018.md](./r03-rpi-toolchain-018.md) | 工具链命令 | rpi | I2C：I2C 总线恢复 9 时钟命令与脚本 | 树莓派 3/4/5/Zero 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Raspberry Pi 3B+ · R03-018） |
| [r03-rpi-toolchain-019.md](./r03-rpi-toolchain-019.md) | 工具链命令 | rpi | I2C：I2C 逻辑分析仪解码与导出 | 树莓派 3/4/5/Zero 工具链命令速查表：I2C 逻辑分析仪解码与导出（Raspberry Pi Zero 2 W · R03-019） |
| [r03-rpi-toolchain-020.md](./r03-rpi-toolchain-020.md) | 工具链命令 | rpi | I2C：I2C 驱动编译与日志过滤命令 | 树莓派 3/4/5/Zero 工具链命令速查表：I2C 驱动编译与日志过滤命令（Raspberry Pi CM4 · R03-020） |
| [r03-rpi-toolchain-021.md](./r03-rpi-toolchain-021.md) | 工具链命令 | rpi | I2C：I2C 从机地址扫描批量脚本 | 树莓派 3/4/5/Zero 工具链命令速查表：I2C 从机地址扫描批量脚本（Raspberry Pi 5 (8GB) · R03-021） |
| [r03-rpi-toolchain-022.md](./r03-rpi-toolchain-022.md) | 工具链命令 | rpi | I2C：I2C 超时/错误码回归测试命令 | 树莓派 3/4/5/Zero 工具链命令速查表：I2C 超时/错误码回归测试命令（Raspberry Pi 4B · R03-022） |
| [r03-rpi-toolchain-023.md](./r03-rpi-toolchain-023.md) | 工具链命令 | rpi | SPI：SPI 回环/读写测试命令 | 树莓派 3/4/5/Zero 工具链命令速查表：SPI 回环/读写测试命令（Raspberry Pi 3B+ · R03-023） |
| [r03-rpi-toolchain-024.md](./r03-rpi-toolchain-024.md) | 工具链命令 | rpi | SPI：SPI SDK 主机初始化与传输命令 | 树莓派 3/4/5/Zero 工具链命令速查表：SPI SDK 主机初始化与传输命令（Raspberry Pi Zero 2 W · R03-024） |
| [r03-rpi-error-001.md](./r03-rpi-error-001.md) | 错误码 | rpi | CAN：CAN 位定时/采样点不匹配错误 | 树莓派 3/4/5/Zero 错误码速查表：CAN 位定时/采样点不匹配错误（Raspberry Pi 5 (8GB) · R03-001） |
| [r03-rpi-error-002.md](./r03-rpi-error-002.md) | 错误码 | rpi | CAN：CAN 波特率不匹配与错误被动 | 树莓派 3/4/5/Zero 错误码速查表：CAN 波特率不匹配与错误被动（Raspberry Pi 4B · R03-002） |
| [r03-rpi-error-003.md](./r03-rpi-error-003.md) | 错误码 | rpi | CAN：CAN 过滤器/FIFO 溢出丢帧 | 树莓派 3/4/5/Zero 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（Raspberry Pi 3B+ · R03-003） |
| [r03-rpi-error-004.md](./r03-rpi-error-004.md) | 错误码 | rpi | CAN：CAN 仲裁丢失与优先级反转 | 树莓派 3/4/5/Zero 错误码速查表：CAN 仲裁丢失与优先级反转（Raspberry Pi Zero 2 W · R03-004） |
| [r03-rpi-error-005.md](./r03-rpi-error-005.md) | 错误码 | rpi | CAN：CAN 收发器待机/电平错误 | 树莓派 3/4/5/Zero 错误码速查表：CAN 收发器待机/电平错误（Raspberry Pi CM4 · R03-005） |
| [r03-rpi-error-006.md](./r03-rpi-error-006.md) | 错误码 | rpi | CAN：CAN 隔离器/共模干扰错误 | 树莓派 3/4/5/Zero 错误码速查表：CAN 隔离器/共模干扰错误（Raspberry Pi 5 (8GB) · R03-006） |
| [r03-rpi-error-007.md](./r03-rpi-error-007.md) | 错误码 | rpi | I2C：I2C NACK/地址无应答错误 | 树莓派 3/4/5/Zero 错误码速查表：I2C NACK/地址无应答错误（Raspberry Pi 4B · R03-007） |
| [r03-rpi-error-008.md](./r03-rpi-error-008.md) | 错误码 | rpi | I2C：I2C 仲裁丢失与多主冲突 | 树莓派 3/4/5/Zero 错误码速查表：I2C 仲裁丢失与多主冲突（Raspberry Pi 3B+ · R03-008） |
| [r03-rpi-error-009.md](./r03-rpi-error-009.md) | 错误码 | rpi | I2C：I2C 总线忙/SCL 被拉低超时 | 树莓派 3/4/5/Zero 错误码速查表：I2C 总线忙/SCL 被拉低超时（Raspberry Pi Zero 2 W · R03-009） |
| [r03-rpi-error-010.md](./r03-rpi-error-010.md) | 错误码 | rpi | I2C：I2C 时钟拉伸超时与恢复失败 | 树莓派 3/4/5/Zero 错误码速查表：I2C 时钟拉伸超时与恢复失败（Raspberry Pi CM4 · R03-010） |
| [r03-rpi-error-011.md](./r03-rpi-error-011.md) | 错误码 | rpi | I2C：I2C FIFO 溢出/接收丢失 | 树莓派 3/4/5/Zero 错误码速查表：I2C FIFO 溢出/接收丢失（Raspberry Pi 5 (8GB) · R03-011） |
| [r03-rpi-error-012.md](./r03-rpi-error-012.md) | 错误码 | rpi | I2C：I2C 引脚复用/上拉导致的电平错误 | 树莓派 3/4/5/Zero 错误码速查表：I2C 引脚复用/上拉导致的电平错误（Raspberry Pi 4B · R03-012） |
| [r03-rpi-error-013.md](./r03-rpi-error-013.md) | 错误码 | rpi | I2C：I2C DMA/中断标志未清错误 | 树莓派 3/4/5/Zero 错误码速查表：I2C DMA/中断标志未清错误（Raspberry Pi 3B+ · R03-013） |
| [r03-rpi-error-014.md](./r03-rpi-error-014.md) | 错误码 | rpi | I2C：I2C 电平/ESD 导致的随机错误 | 树莓派 3/4/5/Zero 错误码速查表：I2C 电平/ESD 导致的随机错误（Raspberry Pi Zero 2 W · R03-014） |
| [r03-rpi-error-015.md](./r03-rpi-error-015.md) | 错误码 | rpi | SPI：SPI 模式/CPOL/CPHA 不匹配错误 | 树莓派 3/4/5/Zero 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（Raspberry Pi CM4 · R03-015） |
| [r03-rpi-error-016.md](./r03-rpi-error-016.md) | 错误码 | rpi | SPI：SPI 片选 CS 错误与 MODF | 树莓派 3/4/5/Zero 错误码速查表：SPI 片选 CS 错误与 MODF（Raspberry Pi 5 (8GB) · R03-016） |
| [r03-rpi-error-017.md](./r03-rpi-error-017.md) | 错误码 | rpi | SPI：SPI 时钟过高/走线导致的误码 | 树莓派 3/4/5/Zero 错误码速查表：SPI 时钟过高/走线导致的误码（Raspberry Pi 4B · R03-017） |
| [r03-rpi-error-018.md](./r03-rpi-error-018.md) | 错误码 | rpi | SPI：SPI 接收溢出 OVR 与数据丢失 | 树莓派 3/4/5/Zero 错误码速查表：SPI 接收溢出 OVR 与数据丢失（Raspberry Pi 3B+ · R03-018） |
| [r03-rpi-api-001.md](./r03-rpi-api-001.md) | API 对照 | rpi | I2C：I2C 设备探测/地址扫描 API | 树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API（Raspberry Pi 5 (8GB) · R03-001） |
| [r03-rpi-api-002.md](./r03-rpi-api-002.md) | API 对照 | rpi | I2C：I2C 中断/回调与异步传输 API | 树莓派 3/4/5/Zero API 对照速查表：I2C 中断/回调与异步传输 API（Raspberry Pi 4B · R03-002） |
| [r03-rpi-api-003.md](./r03-rpi-api-003.md) | API 对照 | rpi | I2C：I2C DMA 传输与超时 API | 树莓派 3/4/5/Zero API 对照速查表：I2C DMA 传输与超时 API（Raspberry Pi 3B+ · R03-003） |
| [r03-rpi-api-004.md](./r03-rpi-api-004.md) | API 对照 | rpi | I2C：I2C 从机模式与回调 API | 树莓派 3/4/5/Zero API 对照速查表：I2C 从机模式与回调 API（Raspberry Pi Zero 2 W · R03-004） |
| [r03-rpi-api-005.md](./r03-rpi-api-005.md) | API 对照 | rpi | I2C：I2C 总线复位/错误恢复 API | 树莓派 3/4/5/Zero API 对照速查表：I2C 总线复位/错误恢复 API（Raspberry Pi CM4 · R03-005） |
| [r03-rpi-api-006.md](./r03-rpi-api-006.md) | API 对照 | rpi | I2C：I2C 不同 SDK 版本 API 差异 | 树莓派 3/4/5/Zero API 对照速查表：I2C 不同 SDK 版本 API 差异（Raspberry Pi 5 (8GB) · R03-006） |
| [r03-rpi-api-007.md](./r03-rpi-api-007.md) | API 对照 | rpi | SPI：SPI 主机初始化与模式 API | 树莓派 3/4/5/Zero API 对照速查表：SPI 主机初始化与模式 API（Raspberry Pi 4B · R03-007） |
| [r03-rpi-api-008.md](./r03-rpi-api-008.md) | API 对照 | rpi | SPI：SPI 阻塞发送/接收/全双工 API | 树莓派 3/4/5/Zero API 对照速查表：SPI 阻塞发送/接收/全双工 API（Raspberry Pi 3B+ · R03-008） |
| [r03-rpi-api-009.md](./r03-rpi-api-009.md) | API 对照 | rpi | SPI：SPI DMA/中断传输 API | 树莓派 3/4/5/Zero API 对照速查表：SPI DMA/中断传输 API（Raspberry Pi Zero 2 W · R03-009） |
| [r03-rpi-api-010.md](./r03-rpi-api-010.md) | API 对照 | rpi | SPI：SPI 多从机设备添加/片选 API | 树莓派 3/4/5/Zero API 对照速查表：SPI 多从机设备添加/片选 API（Raspberry Pi CM4 · R03-010） |
| [r03-rpi-api-011.md](./r03-rpi-api-011.md) | API 对照 | rpi | SPI：SPI 传输超时/错误处理 API | 树莓派 3/4/5/Zero API 对照速查表：SPI 传输超时/错误处理 API（Raspberry Pi 5 (8GB) · R03-011） |
| [r03-rpi-api-012.md](./r03-rpi-api-012.md) | API 对照 | rpi | SPI：SPI QSPI/四线模式 API | 树莓派 3/4/5/Zero API 对照速查表：SPI QSPI/四线模式 API（Raspberry Pi 4B · R03-012） |
| [r03-rpi-api-013.md](./r03-rpi-api-013.md) | API 对照 | rpi | SPI：SPI 从机模式 API | 树莓派 3/4/5/Zero API 对照速查表：SPI 从机模式 API（Raspberry Pi 3B+ · R03-013） |
| [r03-rpi-api-014.md](./r03-rpi-api-014.md) | API 对照 | rpi | SPI：SPI 不同 SDK 版本 API 差异 | 树莓派 3/4/5/Zero API 对照速查表：SPI 不同 SDK 版本 API 差异（Raspberry Pi Zero 2 W · R03-014） |
| [r03-rpi-api-015.md](./r03-rpi-api-015.md) | API 对照 | rpi | UART：UART 初始化与引脚配置 API | 树莓派 3/4/5/Zero API 对照速查表：UART 初始化与引脚配置 API（Raspberry Pi CM4 · R03-015） |
| [r03-rpi-api-016.md](./r03-rpi-api-016.md) | API 对照 | rpi | UART：UART 轮询/中断收发 API | 树莓派 3/4/5/Zero API 对照速查表：UART 轮询/中断收发 API（Raspberry Pi 5 (8GB) · R03-016） |
| [r03-rpi-api-017.md](./r03-rpi-api-017.md) | API 对照 | rpi | UART：UART DMA 收发与空闲检测 API | 树莓派 3/4/5/Zero API 对照速查表：UART DMA 收发与空闲检测 API（Raspberry Pi 4B · R03-017） |
| [r03-rpi-api-018.md](./r03-rpi-api-018.md) | API 对照 | rpi | UART：UART 流控/RS485 方向 API | 树莓派 3/4/5/Zero API 对照速查表：UART 流控/RS485 方向 API（Raspberry Pi 3B+ · R03-018） |
| [r03-rpi-api-019.md](./r03-rpi-api-019.md) | API 对照 | rpi | UART：UART 错误回调与标志清除 API | 树莓派 3/4/5/Zero API 对照速查表：UART 错误回调与标志清除 API（Raspberry Pi Zero 2 W · R03-019） |
| [r03-rpi-api-020.md](./r03-rpi-api-020.md) | API 对照 | rpi | UART：UART 环形缓冲/非阻塞 API | 树莓派 3/4/5/Zero API 对照速查表：UART 环形缓冲/非阻塞 API（Raspberry Pi CM4 · R03-020） |
| [r03-rpi-porting-001.md](./r03-rpi-porting-001.md) | 移植/验证 | rpi | SPI：SPI 时钟/CPOL/CPHA 迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——SPI 时钟/CPOL/CPHA 迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R03-001） |
| [r03-rpi-porting-002.md](./r03-rpi-porting-002.md) | 移植/验证 | rpi | SPI：SPI DMA/中断迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——SPI DMA/中断迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R03-002） |
| [r03-rpi-porting-003.md](./r03-rpi-porting-003.md) | 移植/验证 | rpi | SPI：SPI 多从机/设备模型迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——SPI 多从机/设备模型迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R03-003） |
| [r03-rpi-porting-004.md](./r03-rpi-porting-004.md) | 移植/验证 | rpi | SPI：SPI Flash/屏驱动迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——SPI Flash/屏驱动迁移（STM32F4 → 树莓派 3/4/5/Zero · R03-004） |
| [r03-rpi-porting-005.md](./r03-rpi-porting-005.md) | 移植/验证 | rpi | SPI：SPI 错误处理与重试迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——SPI 错误处理与重试迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R03-005） |
| [r03-rpi-porting-006.md](./r03-rpi-porting-006.md) | 移植/验证 | rpi | SPI：SPI 四线 QSPI 迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——SPI 四线 QSPI 迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R03-006） |
| [r03-rpi-porting-007.md](./r03-rpi-porting-007.md) | 移植/验证 | rpi | UART：UART 初始化/波特率迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——UART 初始化/波特率迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R03-007） |
| [r03-rpi-porting-008.md](./r03-rpi-porting-008.md) | 移植/验证 | rpi | UART：UART 引脚/流控迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——UART 引脚/流控迁移（STM32F4 → 树莓派 3/4/5/Zero · R03-008） |
| [r03-rpi-porting-009.md](./r03-rpi-porting-009.md) | 移植/验证 | rpi | UART：UART 中断/DMA/IDLE 迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——UART 中断/DMA/IDLE 迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R03-009） |
| [r03-rpi-porting-010.md](./r03-rpi-porting-010.md) | 移植/验证 | rpi | UART：UART RS485 方向控制迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——UART RS485 方向控制迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R03-010） |
| [r03-rpi-porting-011.md](./r03-rpi-porting-011.md) | 移植/验证 | rpi | UART：UART 错误回调迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——UART 错误回调迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R03-011） |
| [r03-rpi-porting-012.md](./r03-rpi-porting-012.md) | 移植/验证 | rpi | UART：UART 日志/协议栈迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——UART 日志/协议栈迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R03-012） |
| [r03-rpi-porting-013.md](./r03-rpi-porting-013.md) | 移植/验证 | rpi | UART：UART 自动下载/调试口迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——UART 自动下载/调试口迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R03-013） |
| [r03-rpi-porting-014.md](./r03-rpi-porting-014.md) | 移植/验证 | rpi | UART：UART 低功耗/LPUART 迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——UART 低功耗/LPUART 迁移（ESP32-S3 → 树莓派 3/4/5/Zero · R03-014） |
| [r03-rpi-porting-015.md](./r03-rpi-porting-015.md) | 移植/验证 | rpi | CAN：CAN 控制器/BTR 位定时迁移 | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——CAN 控制器/BTR 位定时迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R03-015） |

## 相关入口

- [R03 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R03-INDEX-END -->
<!-- R04-INDEX-BEGIN -->

# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）

> 本组 R04 新增 500 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 5 个细项、7 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R04 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| ADC/模拟采样 | 100 |
| PWM/定时输出 | 74 |
| 电源/低功耗 | 120 |
| 电机/执行器 | 116 |
| 电池/充电管理 | 90 |

## R04 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rpi | 150 | 引脚映射 33、外设/寄存器 24、模块接线 16、工具链命令 24、错误码 18、API 对照 20、移植/验证 15 |
| rockchip | 110 | 引脚映射 24、外设/寄存器 18、模块接线 12、工具链命令 18、错误码 13、API 对照 14、移植/验证 11 |
| allwinner | 90 | 引脚映射 20、外设/寄存器 14、模块接线 10、工具链命令 14、错误码 11、API 对照 12、移植/验证 9 |
| other-sbc | 100 | 引脚映射 22、外设/寄存器 16、模块接线 11、工具链命令 16、错误码 12、API 对照 13、移植/验证 10 |
| linux-tools | 50 | 引脚映射 11、外设/寄存器 8、模块接线 6、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |

## 全部 R04 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r04-allwinner-pinout-001.md](./r04-allwinner-pinout-001.md) | 引脚映射 | allwinner | PWM/定时输出：PWM 调光与限流（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：PWM 调光与限流（引脚与电气）（Allwinner H3（Orange Pi PC/Zero） · R04-001） |
| [r04-allwinner-pinout-002.md](./r04-allwinner-pinout-002.md) | 引脚映射 | allwinner | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（Allwinner H6（Orange Pi 3/One Plus） · R04-002） |
| [r04-allwinner-pinout-003.md](./r04-allwinner-pinout-003.md) | 引脚映射 | allwinner | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（Allwinner A64（Pine64/Orange Pi Win） · R04-003） |
| [r04-allwinner-pinout-004.md](./r04-allwinner-pinout-004.md) | 引脚映射 | allwinner | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-004） |
| [r04-allwinner-pinout-005.md](./r04-allwinner-pinout-005.md) | 引脚映射 | allwinner | 电源/低功耗：主电源输入与稳压（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：主电源输入与稳压（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-005） |
| [r04-allwinner-pinout-006.md](./r04-allwinner-pinout-006.md) | 引脚映射 | allwinner | 电源/低功耗：电源去耦与地回流（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：电源去耦与地回流（引脚与电气）（Allwinner H3（Orange Pi PC/Zero） · R04-006） |
| [r04-allwinner-pinout-007.md](./r04-allwinner-pinout-007.md) | 引脚映射 | allwinner | 电源/低功耗：复位与上电时序（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：复位与上电时序（引脚与电气）（Allwinner H6（Orange Pi 3/One Plus） · R04-007） |
| [r04-allwinner-pinout-008.md](./r04-allwinner-pinout-008.md) | 引脚映射 | allwinner | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Allwinner A64（Pine64/Orange Pi Win） · R04-008） |
| [r04-allwinner-pinout-009.md](./r04-allwinner-pinout-009.md) | 引脚映射 | allwinner | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-009） |
| [r04-allwinner-pinout-010.md](./r04-allwinner-pinout-010.md) | 引脚映射 | allwinner | 电源/低功耗：核心电压与电源域（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：核心电压与电源域（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-010） |
| [r04-allwinner-pinout-011.md](./r04-allwinner-pinout-011.md) | 引脚映射 | allwinner | 电源/低功耗：电流采样与功耗测量（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：电流采样与功耗测量（引脚与电气）（Allwinner H3（Orange Pi PC/Zero） · R04-011） |
| [r04-allwinner-pinout-012.md](./r04-allwinner-pinout-012.md) | 引脚映射 | allwinner | 电源/低功耗：保险丝与反接保护（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：保险丝与反接保护（引脚与电气）（Allwinner H6（Orange Pi 3/One Plus） · R04-012） |
| [r04-allwinner-pinout-013.md](./r04-allwinner-pinout-013.md) | 引脚映射 | allwinner | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Allwinner A64（Pine64/Orange Pi Win） · R04-013） |
| [r04-allwinner-pinout-014.md](./r04-allwinner-pinout-014.md) | 引脚映射 | allwinner | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-014） |
| [r04-allwinner-pinout-015.md](./r04-allwinner-pinout-015.md) | 引脚映射 | allwinner | 电机/执行器：步进电机脉冲与方向（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-015） |
| [r04-allwinner-pinout-016.md](./r04-allwinner-pinout-016.md) | 引脚映射 | allwinner | 电机/执行器：编码器 A/B 相输入（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（Allwinner H3（Orange Pi PC/Zero） · R04-016） |
| [r04-allwinner-pinout-017.md](./r04-allwinner-pinout-017.md) | 引脚映射 | allwinner | 电机/执行器：电机电流采样（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：电机电流采样（引脚与电气）（Allwinner H6（Orange Pi 3/One Plus） · R04-017） |
| [r04-allwinner-pinout-018.md](./r04-allwinner-pinout-018.md) | 引脚映射 | allwinner | 电机/执行器：限位开关与急停输入（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：限位开关与急停输入（引脚与电气）（Allwinner A64（Pine64/Orange Pi Win） · R04-018） |
| [r04-allwinner-pinout-019.md](./r04-allwinner-pinout-019.md) | 引脚映射 | allwinner | 电机/执行器：舵机供电与 PWM（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：舵机供电与 PWM（引脚与电气）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-019） |
| [r04-allwinner-pinout-020.md](./r04-allwinner-pinout-020.md) | 引脚映射 | allwinner | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | 全志 H3/H6/A64/D1 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-020） |
| [r04-allwinner-periph-001.md](./r04-allwinner-periph-001.md) | 外设/寄存器 | allwinner | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：采样时间与输入阻抗（寄存器与配置）（Allwinner H3（Orange Pi PC/Zero） · R04-001） |
| [r04-allwinner-periph-002.md](./r04-allwinner-periph-002.md) | 外设/寄存器 | allwinner | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）（Allwinner H6（Orange Pi 3/One Plus） · R04-002） |
| [r04-allwinner-periph-003.md](./r04-allwinner-periph-003.md) | 外设/寄存器 | allwinner | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：多通道扫描与 DMA（寄存器与配置）（Allwinner A64（Pine64/Orange Pi Win） · R04-003） |
| [r04-allwinner-periph-004.md](./r04-allwinner-periph-004.md) | 外设/寄存器 | allwinner | ADC/模拟采样：外部 ADC 扩展：校准与线性化（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-004） |
| [r04-allwinner-periph-005.md](./r04-allwinner-periph-005.md) | 外设/寄存器 | allwinner | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）（Allwinner H616（Orange Pi Zero 2/3） · R04-005） |
| [r04-allwinner-periph-006.md](./r04-allwinner-periph-006.md) | 外设/寄存器 | allwinner | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：过压保护与误差预算（寄存器与配置）（Allwinner H3（Orange Pi PC/Zero） · R04-006） |
| [r04-allwinner-periph-007.md](./r04-allwinner-periph-007.md) | 外设/寄存器 | allwinner | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（Allwinner H6（Orange Pi 3/One Plus） · R04-007） |
| [r04-allwinner-periph-008.md](./r04-allwinner-periph-008.md) | 外设/寄存器 | allwinner | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（Allwinner A64（Pine64/Orange Pi Win） · R04-008） |
| [r04-allwinner-periph-009.md](./r04-allwinner-periph-009.md) | 外设/寄存器 | allwinner | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-009） |
| [r04-allwinner-periph-010.md](./r04-allwinner-periph-010.md) | 外设/寄存器 | allwinner | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（Allwinner H616（Orange Pi Zero 2/3） · R04-010） |
| [r04-allwinner-periph-011.md](./r04-allwinner-periph-011.md) | 外设/寄存器 | allwinner | PWM/定时输出：PWM 调光与限流（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（Allwinner H3（Orange Pi PC/Zero） · R04-011） |
| [r04-allwinner-periph-012.md](./r04-allwinner-periph-012.md) | 外设/寄存器 | allwinner | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（Allwinner H6（Orange Pi 3/One Plus） · R04-012） |
| [r04-allwinner-periph-013.md](./r04-allwinner-periph-013.md) | 外设/寄存器 | allwinner | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Allwinner A64（Pine64/Orange Pi Win） · R04-013） |
| [r04-allwinner-periph-014.md](./r04-allwinner-periph-014.md) | 外设/寄存器 | allwinner | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-014） |
| [r04-allwinner-wiring-001.md](./r04-allwinner-wiring-001.md) | 模块接线 | allwinner | 电池/充电管理：NTC 温度采样（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：NTC 温度采样（接线与保护）（Allwinner H3（Orange Pi PC/Zero） · R04-001） |
| [r04-allwinner-wiring-002.md](./r04-allwinner-wiring-002.md) | 模块接线 | allwinner | 电池/充电管理：欠压与过流保护（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：欠压与过流保护（接线与保护）（Allwinner H6（Orange Pi 3/One Plus） · R04-002） |
| [r04-allwinner-wiring-003.md](./r04-allwinner-wiring-003.md) | 模块接线 | allwinner | 电池/充电管理：电池保护板与均衡（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：电池保护板与均衡（接线与保护）（Allwinner A64（Pine64/Orange Pi Win） · R04-003） |
| [r04-allwinner-wiring-004.md](./r04-allwinner-wiring-004.md) | 模块接线 | allwinner | 电池/充电管理：电源路径与 USB 电池切换（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-004） |
| [r04-allwinner-wiring-005.md](./r04-allwinner-wiring-005.md) | 模块接线 | allwinner | 电池/充电管理：低功耗续航与休眠（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：低功耗续航与休眠（接线与保护）（Allwinner H616（Orange Pi Zero 2/3） · R04-005） |
| [r04-allwinner-wiring-006.md](./r04-allwinner-wiring-006.md) | 模块接线 | allwinner | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：通道分配与输入引脚（接线与保护）（Allwinner H3（Orange Pi PC/Zero） · R04-006） |
| [r04-allwinner-wiring-007.md](./r04-allwinner-wiring-007.md) | 模块接线 | allwinner | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：参考电压与去耦（接线与保护）（Allwinner H6（Orange Pi 3/One Plus） · R04-007） |
| [r04-allwinner-wiring-008.md](./r04-allwinner-wiring-008.md) | 模块接线 | allwinner | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：采样时间与输入阻抗（接线与保护）（Allwinner A64（Pine64/Orange Pi Win） · R04-008） |
| [r04-allwinner-wiring-009.md](./r04-allwinner-wiring-009.md) | 模块接线 | allwinner | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：分压采样与量程换算（接线与保护）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-009） |
| [r04-allwinner-wiring-010.md](./r04-allwinner-wiring-010.md) | 模块接线 | allwinner | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（接线与保护） | 全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：多通道扫描与 DMA（接线与保护）（Allwinner H616（Orange Pi Zero 2/3） · R04-010） |
| [r04-allwinner-toolchain-001.md](./r04-allwinner-toolchain-001.md) | 工具链命令 | allwinner | 电源/低功耗：电源去耦与地回流（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：电源去耦与地回流（命令与验证）（Allwinner H3（Orange Pi PC/Zero） · R04-001） |
| [r04-allwinner-toolchain-002.md](./r04-allwinner-toolchain-002.md) | 工具链命令 | allwinner | 电源/低功耗：复位与上电时序（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：复位与上电时序（命令与验证）（Allwinner H6（Orange Pi 3/One Plus） · R04-002） |
| [r04-allwinner-toolchain-003.md](./r04-allwinner-toolchain-003.md) | 工具链命令 | allwinner | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（Allwinner A64（Pine64/Orange Pi Win） · R04-003） |
| [r04-allwinner-toolchain-004.md](./r04-allwinner-toolchain-004.md) | 工具链命令 | allwinner | 电源/低功耗：低功耗模式与唤醒（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：低功耗模式与唤醒（命令与验证）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-004） |
| [r04-allwinner-toolchain-005.md](./r04-allwinner-toolchain-005.md) | 工具链命令 | allwinner | 电源/低功耗：核心电压与电源域（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：核心电压与电源域（命令与验证）（Allwinner H616（Orange Pi Zero 2/3） · R04-005） |
| [r04-allwinner-toolchain-006.md](./r04-allwinner-toolchain-006.md) | 工具链命令 | allwinner | 电源/低功耗：电流采样与功耗测量（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：电流采样与功耗测量（命令与验证）（Allwinner H3（Orange Pi PC/Zero） · R04-006） |
| [r04-allwinner-toolchain-007.md](./r04-allwinner-toolchain-007.md) | 工具链命令 | allwinner | 电源/低功耗：保险丝与反接保护（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：保险丝与反接保护（命令与验证）（Allwinner H6（Orange Pi 3/One Plus） · R04-007） |
| [r04-allwinner-toolchain-008.md](./r04-allwinner-toolchain-008.md) | 工具链命令 | allwinner | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（Allwinner A64（Pine64/Orange Pi Win） · R04-008） |
| [r04-allwinner-toolchain-009.md](./r04-allwinner-toolchain-009.md) | 工具链命令 | allwinner | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-009） |
| [r04-allwinner-toolchain-010.md](./r04-allwinner-toolchain-010.md) | 工具链命令 | allwinner | 电机/执行器：步进电机脉冲与方向（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：步进电机脉冲与方向（命令与验证）（Allwinner H616（Orange Pi Zero 2/3） · R04-010） |
| [r04-allwinner-toolchain-011.md](./r04-allwinner-toolchain-011.md) | 工具链命令 | allwinner | 电机/执行器：编码器 A/B 相输入（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：编码器 A/B 相输入（命令与验证）（Allwinner H3（Orange Pi PC/Zero） · R04-011） |
| [r04-allwinner-toolchain-012.md](./r04-allwinner-toolchain-012.md) | 工具链命令 | allwinner | 电机/执行器：电机电流采样（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：电机电流采样（命令与验证）（Allwinner H6（Orange Pi 3/One Plus） · R04-012） |
| [r04-allwinner-toolchain-013.md](./r04-allwinner-toolchain-013.md) | 工具链命令 | allwinner | 电机/执行器：限位开关与急停输入（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：限位开关与急停输入（命令与验证）（Allwinner A64（Pine64/Orange Pi Win） · R04-013） |
| [r04-allwinner-toolchain-014.md](./r04-allwinner-toolchain-014.md) | 工具链命令 | allwinner | 电机/执行器：舵机供电与 PWM（命令与验证） | 全志 H3/H6/A64/D1 工具链命令速查表：舵机供电与 PWM（命令与验证）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-014） |
| [r04-allwinner-error-001.md](./r04-allwinner-error-001.md) | 错误码 | allwinner | 电池/充电管理：电池保护板与均衡（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：电池保护板与均衡（定位与恢复）（Allwinner H3（Orange Pi PC/Zero） · R04-001） |
| [r04-allwinner-error-002.md](./r04-allwinner-error-002.md) | 错误码 | allwinner | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（Allwinner H6（Orange Pi 3/One Plus） · R04-002） |
| [r04-allwinner-error-003.md](./r04-allwinner-error-003.md) | 错误码 | allwinner | 电池/充电管理：低功耗续航与休眠（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：低功耗续航与休眠（定位与恢复）（Allwinner A64（Pine64/Orange Pi Win） · R04-003） |
| [r04-allwinner-error-004.md](./r04-allwinner-error-004.md) | 错误码 | allwinner | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-004） |
| [r04-allwinner-error-005.md](./r04-allwinner-error-005.md) | 错误码 | allwinner | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（Allwinner H616（Orange Pi Zero 2/3） · R04-005） |
| [r04-allwinner-error-006.md](./r04-allwinner-error-006.md) | 错误码 | allwinner | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（Allwinner H3（Orange Pi PC/Zero） · R04-006） |
| [r04-allwinner-error-007.md](./r04-allwinner-error-007.md) | 错误码 | allwinner | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：分压采样与量程换算（定位与恢复）（Allwinner H6（Orange Pi 3/One Plus） · R04-007） |
| [r04-allwinner-error-008.md](./r04-allwinner-error-008.md) | 错误码 | allwinner | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：多通道扫描与 DMA（定位与恢复）（Allwinner A64（Pine64/Orange Pi Win） · R04-008） |
| [r04-allwinner-error-009.md](./r04-allwinner-error-009.md) | 错误码 | allwinner | ADC/模拟采样：外部 ADC 扩展：校准与线性化（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：校准与线性化（定位与恢复）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-009） |
| [r04-allwinner-error-010.md](./r04-allwinner-error-010.md) | 错误码 | allwinner | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：噪声滤波与平均值（定位与恢复）（Allwinner H616（Orange Pi Zero 2/3） · R04-010） |
| [r04-allwinner-error-011.md](./r04-allwinner-error-011.md) | 错误码 | allwinner | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（定位与恢复） | 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：过压保护与误差预算（定位与恢复）（Allwinner H3（Orange Pi PC/Zero） · R04-011） |
| [r04-allwinner-api-001.md](./r04-allwinner-api-001.md) | API 对照 | allwinner | 电机/执行器：限位开关与急停输入（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：限位开关与急停输入（API 与寄存器）（Allwinner H3（Orange Pi PC/Zero） · R04-001） |
| [r04-allwinner-api-002.md](./r04-allwinner-api-002.md) | API 对照 | allwinner | 电机/执行器：舵机供电与 PWM（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：舵机供电与 PWM（API 与寄存器）（Allwinner H6（Orange Pi 3/One Plus） · R04-002） |
| [r04-allwinner-api-003.md](./r04-allwinner-api-003.md) | API 对照 | allwinner | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（Allwinner A64（Pine64/Orange Pi Win） · R04-003） |
| [r04-allwinner-api-004.md](./r04-allwinner-api-004.md) | API 对照 | allwinner | 电池/充电管理：电池电压采样与分压（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：电池电压采样与分压（API 与寄存器）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-004） |
| [r04-allwinner-api-005.md](./r04-allwinner-api-005.md) | API 对照 | allwinner | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：充电芯片使能与状态（API 与寄存器）（Allwinner H616（Orange Pi Zero 2/3） · R04-005） |
| [r04-allwinner-api-006.md](./r04-allwinner-api-006.md) | API 对照 | allwinner | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（Allwinner H3（Orange Pi PC/Zero） · R04-006） |
| [r04-allwinner-api-007.md](./r04-allwinner-api-007.md) | API 对照 | allwinner | 电池/充电管理：NTC 温度采样（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：NTC 温度采样（API 与寄存器）（Allwinner H6（Orange Pi 3/One Plus） · R04-007） |
| [r04-allwinner-api-008.md](./r04-allwinner-api-008.md) | API 对照 | allwinner | 电池/充电管理：欠压与过流保护（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：欠压与过流保护（API 与寄存器）（Allwinner A64（Pine64/Orange Pi Win） · R04-008） |
| [r04-allwinner-api-009.md](./r04-allwinner-api-009.md) | API 对照 | allwinner | 电池/充电管理：电池保护板与均衡（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：电池保护板与均衡（API 与寄存器）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-009） |
| [r04-allwinner-api-010.md](./r04-allwinner-api-010.md) | API 对照 | allwinner | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（Allwinner H616（Orange Pi Zero 2/3） · R04-010） |
| [r04-allwinner-api-011.md](./r04-allwinner-api-011.md) | API 对照 | allwinner | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：低功耗续航与休眠（API 与寄存器）（Allwinner H3（Orange Pi PC/Zero） · R04-011） |
| [r04-allwinner-api-012.md](./r04-allwinner-api-012.md) | API 对照 | allwinner | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） | 全志 H3/H6/A64/D1 API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）（Allwinner H6（Orange Pi 3/One Plus） · R04-012） |
| [r04-allwinner-porting-001.md](./r04-allwinner-porting-001.md) | 移植/验证 | allwinner | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：分压采样与量程换算（迁移与回归）（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 · R04-001） |
| [r04-allwinner-porting-002.md](./r04-allwinner-porting-002.md) | 移植/验证 | allwinner | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）（STM32F4 → 全志 H3/H6/A64/D1 · R04-002） |
| [r04-allwinner-porting-003.md](./r04-allwinner-porting-003.md) | 移植/验证 | allwinner | ADC/模拟采样：外部 ADC 扩展：校准与线性化（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：校准与线性化（迁移与回归）（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R04-003） |
| [r04-allwinner-porting-004.md](./r04-allwinner-porting-004.md) | 移植/验证 | allwinner | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：噪声滤波与平均值（迁移与回归）（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 · R04-004） |
| [r04-allwinner-porting-005.md](./r04-allwinner-porting-005.md) | 移植/验证 | allwinner | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：过压保护与误差预算（迁移与回归）（STM32F4 → 全志 H3/H6/A64/D1 · R04-005） |
| [r04-allwinner-porting-006.md](./r04-allwinner-porting-006.md) | 移植/验证 | allwinner | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——PWM 定时器与输出通道（迁移与回归）（ESP32-S3 → 全志 H3/H6/A64/D1 · R04-006） |
| [r04-allwinner-porting-007.md](./r04-allwinner-porting-007.md) | 移植/验证 | allwinner | PWM/定时输出：PWM 频率与占空比计算（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 全志 H3/H6/A64/D1——PWM 频率与占空比计算（迁移与回归）（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 · R04-007） |
| [r04-allwinner-porting-008.md](./r04-allwinner-porting-008.md) | 移植/验证 | allwinner | PWM/定时输出：PWM 互补输出与死区（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——PWM 互补输出与死区（迁移与回归）（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R04-008） |
| [r04-allwinner-porting-009.md](./r04-allwinner-porting-009.md) | 移植/验证 | allwinner | PWM/定时输出：PWM 舵机 50Hz 控制（迁移与回归） | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——PWM 舵机 50Hz 控制（迁移与回归）（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R04-009） |
| [r04-linux-tools-pinout-001.md](./r04-linux-tools-pinout-001.md) | 引脚映射 | linux-tools | 电机/执行器：编码器 A/B 相输入（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001） |
| [r04-linux-tools-pinout-002.md](./r04-linux-tools-pinout-002.md) | 引脚映射 | linux-tools | 电机/执行器：电机电流采样（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：电机电流采样（引脚与电气）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002） |
| [r04-linux-tools-pinout-003.md](./r04-linux-tools-pinout-003.md) | 引脚映射 | linux-tools | 电机/执行器：限位开关与急停输入（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：限位开关与急停输入（引脚与电气）（Raspberry Pi pinctrl/raspi-utils · R04-003） |
| [r04-linux-tools-pinout-004.md](./r04-linux-tools-pinout-004.md) | 引脚映射 | linux-tools | 电机/执行器：舵机供电与 PWM（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：舵机供电与 PWM（引脚与电气）（Device Tree Compiler（dtc 1.7.x） · R04-004） |
| [r04-linux-tools-pinout-005.md](./r04-linux-tools-pinout-005.md) | 引脚映射 | linux-tools | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（Linux pwm/pinctrl/watchdog 子系统 · R04-005） |
| [r04-linux-tools-pinout-006.md](./r04-linux-tools-pinout-006.md) | 引脚映射 | linux-tools | 电池/充电管理：电池电压采样与分压（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：电池电压采样与分压（引脚与电气）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006） |
| [r04-linux-tools-pinout-007.md](./r04-linux-tools-pinout-007.md) | 引脚映射 | linux-tools | 电池/充电管理：充电芯片使能与状态（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：充电芯片使能与状态（引脚与电气）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-007） |
| [r04-linux-tools-pinout-008.md](./r04-linux-tools-pinout-008.md) | 引脚映射 | linux-tools | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Raspberry Pi pinctrl/raspi-utils · R04-008） |
| [r04-linux-tools-pinout-009.md](./r04-linux-tools-pinout-009.md) | 引脚映射 | linux-tools | 电池/充电管理：NTC 温度采样（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：NTC 温度采样（引脚与电气）（Device Tree Compiler（dtc 1.7.x） · R04-009） |
| [r04-linux-tools-pinout-010.md](./r04-linux-tools-pinout-010.md) | 引脚映射 | linux-tools | 电池/充电管理：欠压与过流保护（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：欠压与过流保护（引脚与电气）（Linux pwm/pinctrl/watchdog 子系统 · R04-010） |
| [r04-linux-tools-pinout-011.md](./r04-linux-tools-pinout-011.md) | 引脚映射 | linux-tools | 电池/充电管理：电池保护板与均衡（引脚与电气） | Linux pinmux/设备树/工具 引脚映射速查表：电池保护板与均衡（引脚与电气）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-011） |
| [r04-linux-tools-periph-001.md](./r04-linux-tools-periph-001.md) | 外设/寄存器 | linux-tools | 电池/充电管理：欠压与过流保护（寄存器与配置） | Linux pinmux/设备树/工具 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001） |
| [r04-linux-tools-periph-002.md](./r04-linux-tools-periph-002.md) | 外设/寄存器 | linux-tools | 电池/充电管理：电池保护板与均衡（寄存器与配置） | Linux pinmux/设备树/工具 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002） |
| [r04-linux-tools-periph-003.md](./r04-linux-tools-periph-003.md) | 外设/寄存器 | linux-tools | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | Linux pinmux/设备树/工具 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（Raspberry Pi pinctrl/raspi-utils · R04-003） |
| [r04-linux-tools-periph-004.md](./r04-linux-tools-periph-004.md) | 外设/寄存器 | linux-tools | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | Linux pinmux/设备树/工具 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（Device Tree Compiler（dtc 1.7.x） · R04-004） |
| [r04-linux-tools-periph-005.md](./r04-linux-tools-periph-005.md) | 外设/寄存器 | linux-tools | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（寄存器与配置） | Linux pinmux/设备树/工具 外设/寄存器速查表：外部 ADC 扩展：通道分配与输入引脚（寄存器与配置）（Linux pwm/pinctrl/watchdog 子系统 · R04-005） |
| [r04-linux-tools-periph-006.md](./r04-linux-tools-periph-006.md) | 外设/寄存器 | linux-tools | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（寄存器与配置） | Linux pinmux/设备树/工具 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006） |
| [r04-linux-tools-periph-007.md](./r04-linux-tools-periph-007.md) | 外设/寄存器 | linux-tools | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（寄存器与配置） | Linux pinmux/设备树/工具 外设/寄存器速查表：外部 ADC 扩展：采样时间与输入阻抗（寄存器与配置）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-007） |
| [r04-linux-tools-periph-008.md](./r04-linux-tools-periph-008.md) | 外设/寄存器 | linux-tools | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（寄存器与配置） | Linux pinmux/设备树/工具 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）（Raspberry Pi pinctrl/raspi-utils · R04-008） |
| [r04-linux-tools-wiring-001.md](./r04-linux-tools-wiring-001.md) | 模块接线 | linux-tools | 电源/低功耗：电源去耦与地回流（接线与保护） | Linux pinmux/设备树/工具 模块接线速查表：电源去耦与地回流（接线与保护）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001） |
| [r04-linux-tools-wiring-002.md](./r04-linux-tools-wiring-002.md) | 模块接线 | linux-tools | 电源/低功耗：复位与上电时序（接线与保护） | Linux pinmux/设备树/工具 模块接线速查表：复位与上电时序（接线与保护）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002） |
| [r04-linux-tools-wiring-003.md](./r04-linux-tools-wiring-003.md) | 模块接线 | linux-tools | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | Linux pinmux/设备树/工具 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（Raspberry Pi pinctrl/raspi-utils · R04-003） |
| [r04-linux-tools-wiring-004.md](./r04-linux-tools-wiring-004.md) | 模块接线 | linux-tools | 电源/低功耗：低功耗模式与唤醒（接线与保护） | Linux pinmux/设备树/工具 模块接线速查表：低功耗模式与唤醒（接线与保护）（Device Tree Compiler（dtc 1.7.x） · R04-004） |
| [r04-linux-tools-wiring-005.md](./r04-linux-tools-wiring-005.md) | 模块接线 | linux-tools | 电源/低功耗：核心电压与电源域（接线与保护） | Linux pinmux/设备树/工具 模块接线速查表：核心电压与电源域（接线与保护）（Linux pwm/pinctrl/watchdog 子系统 · R04-005） |
| [r04-linux-tools-wiring-006.md](./r04-linux-tools-wiring-006.md) | 模块接线 | linux-tools | 电源/低功耗：电流采样与功耗测量（接线与保护） | Linux pinmux/设备树/工具 模块接线速查表：电流采样与功耗测量（接线与保护）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006） |
| [r04-linux-tools-toolchain-001.md](./r04-linux-tools-toolchain-001.md) | 工具链命令 | linux-tools | PWM/定时输出：PWM 刹车与急停保护（命令与验证） | Linux pinmux/设备树/工具 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001） |
| [r04-linux-tools-toolchain-002.md](./r04-linux-tools-toolchain-002.md) | 工具链命令 | linux-tools | PWM/定时输出：PWM 高频驱动与走线（命令与验证） | Linux pinmux/设备树/工具 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002） |
| [r04-linux-tools-toolchain-003.md](./r04-linux-tools-toolchain-003.md) | 工具链命令 | linux-tools | 电源/低功耗：主电源输入与稳压（命令与验证） | Linux pinmux/设备树/工具 工具链命令速查表：主电源输入与稳压（命令与验证）（Raspberry Pi pinctrl/raspi-utils · R04-003） |
| [r04-linux-tools-toolchain-004.md](./r04-linux-tools-toolchain-004.md) | 工具链命令 | linux-tools | 电源/低功耗：电源去耦与地回流（命令与验证） | Linux pinmux/设备树/工具 工具链命令速查表：电源去耦与地回流（命令与验证）（Device Tree Compiler（dtc 1.7.x） · R04-004） |
| [r04-linux-tools-toolchain-005.md](./r04-linux-tools-toolchain-005.md) | 工具链命令 | linux-tools | 电源/低功耗：复位与上电时序（命令与验证） | Linux pinmux/设备树/工具 工具链命令速查表：复位与上电时序（命令与验证）（Linux pwm/pinctrl/watchdog 子系统 · R04-005） |
| [r04-linux-tools-toolchain-006.md](./r04-linux-tools-toolchain-006.md) | 工具链命令 | linux-tools | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | Linux pinmux/设备树/工具 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006） |
| [r04-linux-tools-toolchain-007.md](./r04-linux-tools-toolchain-007.md) | 工具链命令 | linux-tools | 电源/低功耗：低功耗模式与唤醒（命令与验证） | Linux pinmux/设备树/工具 工具链命令速查表：低功耗模式与唤醒（命令与验证）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-007） |
| [r04-linux-tools-toolchain-008.md](./r04-linux-tools-toolchain-008.md) | 工具链命令 | linux-tools | 电源/低功耗：核心电压与电源域（命令与验证） | Linux pinmux/设备树/工具 工具链命令速查表：核心电压与电源域（命令与验证）（Raspberry Pi pinctrl/raspi-utils · R04-008） |
| [r04-linux-tools-error-001.md](./r04-linux-tools-error-001.md) | 错误码 | linux-tools | 电池/充电管理：电池保护板与均衡（定位与恢复） | Linux pinmux/设备树/工具 错误码速查表：电池保护板与均衡（定位与恢复）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001） |
| [r04-linux-tools-error-002.md](./r04-linux-tools-error-002.md) | 错误码 | linux-tools | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | Linux pinmux/设备树/工具 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002） |
| [r04-linux-tools-error-003.md](./r04-linux-tools-error-003.md) | 错误码 | linux-tools | 电池/充电管理：低功耗续航与休眠（定位与恢复） | Linux pinmux/设备树/工具 错误码速查表：低功耗续航与休眠（定位与恢复）（Raspberry Pi pinctrl/raspi-utils · R04-003） |
| [r04-linux-tools-error-004.md](./r04-linux-tools-error-004.md) | 错误码 | linux-tools | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（Device Tree Compiler（dtc 1.7.x） · R04-004） |
| [r04-linux-tools-error-005.md](./r04-linux-tools-error-005.md) | 错误码 | linux-tools | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（定位与恢复） | Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（Linux pwm/pinctrl/watchdog 子系统 · R04-005） |
| [r04-linux-tools-error-006.md](./r04-linux-tools-error-006.md) | 错误码 | linux-tools | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | Linux pinmux/设备树/工具 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006） |
| [r04-linux-tools-api-001.md](./r04-linux-tools-api-001.md) | API 对照 | linux-tools | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | Linux pinmux/设备树/工具 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001） |
| [r04-linux-tools-api-002.md](./r04-linux-tools-api-002.md) | API 对照 | linux-tools | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | Linux pinmux/设备树/工具 API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002） |
| [r04-linux-tools-api-003.md](./r04-linux-tools-api-003.md) | API 对照 | linux-tools | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | Linux pinmux/设备树/工具 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（Raspberry Pi pinctrl/raspi-utils · R04-003） |
| [r04-linux-tools-api-004.md](./r04-linux-tools-api-004.md) | API 对照 | linux-tools | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | Linux pinmux/设备树/工具 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Device Tree Compiler（dtc 1.7.x） · R04-004） |
| [r04-linux-tools-api-005.md](./r04-linux-tools-api-005.md) | API 对照 | linux-tools | 电机/执行器：电机电流采样（API 与寄存器） | Linux pinmux/设备树/工具 API 对照速查表：电机电流采样（API 与寄存器）（Linux pwm/pinctrl/watchdog 子系统 · R04-005） |
| [r04-linux-tools-api-006.md](./r04-linux-tools-api-006.md) | API 对照 | linux-tools | 电机/执行器：限位开关与急停输入（API 与寄存器） | Linux pinmux/设备树/工具 API 对照速查表：限位开关与急停输入（API 与寄存器）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006） |
| [r04-linux-tools-porting-001.md](./r04-linux-tools-porting-001.md) | 移植/验证 | linux-tools | 电源/低功耗：核心电压与电源域（迁移与回归） | Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 Linux pinmux/设备树/工具——核心电压与电源域（迁移与回归）（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 · R04-001） |
| [r04-linux-tools-porting-002.md](./r04-linux-tools-porting-002.md) | 移植/验证 | linux-tools | 电源/低功耗：电流采样与功耗测量（迁移与回归） | Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——电流采样与功耗测量（迁移与回归）（ESP32-S3 → Linux pinmux/设备树/工具 · R04-002） |
| [r04-linux-tools-porting-003.md](./r04-linux-tools-porting-003.md) | 移植/验证 | linux-tools | 电源/低功耗：保险丝与反接保护（迁移与回归） | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——保险丝与反接保护（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R04-003） |
| [r04-linux-tools-porting-004.md](./r04-linux-tools-porting-004.md) | 移植/验证 | linux-tools | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F4 → Linux pinmux/设备树/工具 · R04-004） |
| [r04-linux-tools-porting-005.md](./r04-linux-tools-porting-005.md) | 移植/验证 | linux-tools | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——H 桥互补 PWM 与死区（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R04-005） |
| [r04-other-sbc-pinout-001.md](./r04-other-sbc-pinout-001.md) | 引脚映射 | other-sbc | PWM/定时输出：PWM 调光与限流（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 调光与限流（引脚与电气）（BeagleBone Black（AM335x） · R04-001） |
| [r04-other-sbc-pinout-002.md](./r04-other-sbc-pinout-002.md) | 引脚映射 | other-sbc | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（NVIDIA Jetson Nano/Orin Nano · R04-002） |
| [r04-other-sbc-pinout-003.md](./r04-other-sbc-pinout-003.md) | 引脚映射 | other-sbc | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（Orange Pi Zero 3/Orange Pi 3B · R04-003） |
| [r04-other-sbc-pinout-004.md](./r04-other-sbc-pinout-004.md) | 引脚映射 | other-sbc | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（NanoPi NEO3/R6S · R04-004） |
| [r04-other-sbc-pinout-005.md](./r04-other-sbc-pinout-005.md) | 引脚映射 | other-sbc | 电源/低功耗：主电源输入与稳压（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：主电源输入与稳压（引脚与电气）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005） |
| [r04-other-sbc-pinout-006.md](./r04-other-sbc-pinout-006.md) | 引脚映射 | other-sbc | 电源/低功耗：电源去耦与地回流（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源去耦与地回流（引脚与电气）（BeagleBone Black（AM335x） · R04-006） |
| [r04-other-sbc-pinout-007.md](./r04-other-sbc-pinout-007.md) | 引脚映射 | other-sbc | 电源/低功耗：复位与上电时序（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：复位与上电时序（引脚与电气）（NVIDIA Jetson Nano/Orin Nano · R04-007） |
| [r04-other-sbc-pinout-008.md](./r04-other-sbc-pinout-008.md) | 引脚映射 | other-sbc | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Orange Pi Zero 3/Orange Pi 3B · R04-008） |
| [r04-other-sbc-pinout-009.md](./r04-other-sbc-pinout-009.md) | 引脚映射 | other-sbc | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（NanoPi NEO3/R6S · R04-009） |
| [r04-other-sbc-pinout-010.md](./r04-other-sbc-pinout-010.md) | 引脚映射 | other-sbc | 电源/低功耗：核心电压与电源域（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：核心电压与电源域（引脚与电气）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010） |
| [r04-other-sbc-pinout-011.md](./r04-other-sbc-pinout-011.md) | 引脚映射 | other-sbc | 电源/低功耗：电流采样与功耗测量（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电流采样与功耗测量（引脚与电气）（BeagleBone Black（AM335x） · R04-011） |
| [r04-other-sbc-pinout-012.md](./r04-other-sbc-pinout-012.md) | 引脚映射 | other-sbc | 电源/低功耗：保险丝与反接保护（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：保险丝与反接保护（引脚与电气）（NVIDIA Jetson Nano/Orin Nano · R04-012） |
| [r04-other-sbc-pinout-013.md](./r04-other-sbc-pinout-013.md) | 引脚映射 | other-sbc | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Orange Pi Zero 3/Orange Pi 3B · R04-013） |
| [r04-other-sbc-pinout-014.md](./r04-other-sbc-pinout-014.md) | 引脚映射 | other-sbc | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（NanoPi NEO3/R6S · R04-014） |
| [r04-other-sbc-pinout-015.md](./r04-other-sbc-pinout-015.md) | 引脚映射 | other-sbc | 电机/执行器：步进电机脉冲与方向（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-015） |
| [r04-other-sbc-pinout-016.md](./r04-other-sbc-pinout-016.md) | 引脚映射 | other-sbc | 电机/执行器：编码器 A/B 相输入（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（BeagleBone Black（AM335x） · R04-016） |
| [r04-other-sbc-pinout-017.md](./r04-other-sbc-pinout-017.md) | 引脚映射 | other-sbc | 电机/执行器：电机电流采样（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电机电流采样（引脚与电气）（NVIDIA Jetson Nano/Orin Nano · R04-017） |
| [r04-other-sbc-pinout-018.md](./r04-other-sbc-pinout-018.md) | 引脚映射 | other-sbc | 电机/执行器：限位开关与急停输入（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：限位开关与急停输入（引脚与电气）（Orange Pi Zero 3/Orange Pi 3B · R04-018） |
| [r04-other-sbc-pinout-019.md](./r04-other-sbc-pinout-019.md) | 引脚映射 | other-sbc | 电机/执行器：舵机供电与 PWM（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：舵机供电与 PWM（引脚与电气）（NanoPi NEO3/R6S · R04-019） |
| [r04-other-sbc-pinout-020.md](./r04-other-sbc-pinout-020.md) | 引脚映射 | other-sbc | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-020） |
| [r04-other-sbc-pinout-021.md](./r04-other-sbc-pinout-021.md) | 引脚映射 | other-sbc | 电池/充电管理：电池电压采样与分压（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电池电压采样与分压（引脚与电气）（BeagleBone Black（AM335x） · R04-021） |
| [r04-other-sbc-pinout-022.md](./r04-other-sbc-pinout-022.md) | 引脚映射 | other-sbc | 电池/充电管理：充电芯片使能与状态（引脚与电气） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：充电芯片使能与状态（引脚与电气）（NVIDIA Jetson Nano/Orin Nano · R04-022） |
| [r04-other-sbc-periph-001.md](./r04-other-sbc-periph-001.md) | 外设/寄存器 | other-sbc | 电源/低功耗：主电源输入与稳压（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（BeagleBone Black（AM335x） · R04-001） |
| [r04-other-sbc-periph-002.md](./r04-other-sbc-periph-002.md) | 外设/寄存器 | other-sbc | 电源/低功耗：电源去耦与地回流（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（NVIDIA Jetson Nano/Orin Nano · R04-002） |
| [r04-other-sbc-periph-003.md](./r04-other-sbc-periph-003.md) | 外设/寄存器 | other-sbc | 电源/低功耗：复位与上电时序（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：复位与上电时序（寄存器与配置）（Orange Pi Zero 3/Orange Pi 3B · R04-003） |
| [r04-other-sbc-periph-004.md](./r04-other-sbc-periph-004.md) | 外设/寄存器 | other-sbc | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（NanoPi NEO3/R6S · R04-004） |
| [r04-other-sbc-periph-005.md](./r04-other-sbc-periph-005.md) | 外设/寄存器 | other-sbc | 电源/低功耗：低功耗模式与唤醒（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005） |
| [r04-other-sbc-periph-006.md](./r04-other-sbc-periph-006.md) | 外设/寄存器 | other-sbc | 电源/低功耗：核心电压与电源域（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（BeagleBone Black（AM335x） · R04-006） |
| [r04-other-sbc-periph-007.md](./r04-other-sbc-periph-007.md) | 外设/寄存器 | other-sbc | 电源/低功耗：电流采样与功耗测量（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（NVIDIA Jetson Nano/Orin Nano · R04-007） |
| [r04-other-sbc-periph-008.md](./r04-other-sbc-periph-008.md) | 外设/寄存器 | other-sbc | 电源/低功耗：保险丝与反接保护（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（Orange Pi Zero 3/Orange Pi 3B · R04-008） |
| [r04-other-sbc-periph-009.md](./r04-other-sbc-periph-009.md) | 外设/寄存器 | other-sbc | 电机/执行器：直流电机 PWM/DIR 驱动（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（NanoPi NEO3/R6S · R04-009） |
| [r04-other-sbc-periph-010.md](./r04-other-sbc-periph-010.md) | 外设/寄存器 | other-sbc | 电机/执行器：H 桥互补 PWM 与死区（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010） |
| [r04-other-sbc-periph-011.md](./r04-other-sbc-periph-011.md) | 外设/寄存器 | other-sbc | 电机/执行器：步进电机脉冲与方向（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（BeagleBone Black（AM335x） · R04-011） |
| [r04-other-sbc-periph-012.md](./r04-other-sbc-periph-012.md) | 外设/寄存器 | other-sbc | 电机/执行器：编码器 A/B 相输入（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（NVIDIA Jetson Nano/Orin Nano · R04-012） |
| [r04-other-sbc-periph-013.md](./r04-other-sbc-periph-013.md) | 外设/寄存器 | other-sbc | 电机/执行器：电机电流采样（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电机电流采样（寄存器与配置）（Orange Pi Zero 3/Orange Pi 3B · R04-013） |
| [r04-other-sbc-periph-014.md](./r04-other-sbc-periph-014.md) | 外设/寄存器 | other-sbc | 电机/执行器：限位开关与急停输入（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（NanoPi NEO3/R6S · R04-014） |
| [r04-other-sbc-periph-015.md](./r04-other-sbc-periph-015.md) | 外设/寄存器 | other-sbc | 电机/执行器：舵机供电与 PWM（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-015） |
| [r04-other-sbc-periph-016.md](./r04-other-sbc-periph-016.md) | 外设/寄存器 | other-sbc | 电机/执行器：MOSFET 栅极驱动与续流（寄存器与配置） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（BeagleBone Black（AM335x） · R04-016） |
| [r04-other-sbc-wiring-001.md](./r04-other-sbc-wiring-001.md) | 模块接线 | other-sbc | PWM/定时输出：PWM 舵机 50Hz 控制（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（BeagleBone Black（AM335x） · R04-001） |
| [r04-other-sbc-wiring-002.md](./r04-other-sbc-wiring-002.md) | 模块接线 | other-sbc | PWM/定时输出：PWM 调光与限流（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 调光与限流（接线与保护）（NVIDIA Jetson Nano/Orin Nano · R04-002） |
| [r04-other-sbc-wiring-003.md](./r04-other-sbc-wiring-003.md) | 模块接线 | other-sbc | PWM/定时输出：PWM 输入捕获与编码器（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（Orange Pi Zero 3/Orange Pi 3B · R04-003） |
| [r04-other-sbc-wiring-004.md](./r04-other-sbc-wiring-004.md) | 模块接线 | other-sbc | PWM/定时输出：PWM 刹车与急停保护（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 刹车与急停保护（接线与保护）（NanoPi NEO3/R6S · R04-004） |
| [r04-other-sbc-wiring-005.md](./r04-other-sbc-wiring-005.md) | 模块接线 | other-sbc | PWM/定时输出：PWM 高频驱动与走线（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 高频驱动与走线（接线与保护）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005） |
| [r04-other-sbc-wiring-006.md](./r04-other-sbc-wiring-006.md) | 模块接线 | other-sbc | 电源/低功耗：主电源输入与稳压（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：主电源输入与稳压（接线与保护）（BeagleBone Black（AM335x） · R04-006） |
| [r04-other-sbc-wiring-007.md](./r04-other-sbc-wiring-007.md) | 模块接线 | other-sbc | 电源/低功耗：电源去耦与地回流（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：电源去耦与地回流（接线与保护）（NVIDIA Jetson Nano/Orin Nano · R04-007） |
| [r04-other-sbc-wiring-008.md](./r04-other-sbc-wiring-008.md) | 模块接线 | other-sbc | 电源/低功耗：复位与上电时序（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：复位与上电时序（接线与保护）（Orange Pi Zero 3/Orange Pi 3B · R04-008） |
| [r04-other-sbc-wiring-009.md](./r04-other-sbc-wiring-009.md) | 模块接线 | other-sbc | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（NanoPi NEO3/R6S · R04-009） |
| [r04-other-sbc-wiring-010.md](./r04-other-sbc-wiring-010.md) | 模块接线 | other-sbc | 电源/低功耗：低功耗模式与唤醒（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：低功耗模式与唤醒（接线与保护）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010） |
| [r04-other-sbc-wiring-011.md](./r04-other-sbc-wiring-011.md) | 模块接线 | other-sbc | 电源/低功耗：核心电压与电源域（接线与保护） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：核心电压与电源域（接线与保护）（BeagleBone Black（AM335x） · R04-011） |
| [r04-other-sbc-toolchain-001.md](./r04-other-sbc-toolchain-001.md) | 工具链命令 | other-sbc | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（BeagleBone Black（AM335x） · R04-001） |
| [r04-other-sbc-toolchain-002.md](./r04-other-sbc-toolchain-002.md) | 工具链命令 | other-sbc | 电池/充电管理：低功耗续航与休眠（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：低功耗续航与休眠（命令与验证）（NVIDIA Jetson Nano/Orin Nano · R04-002） |
| [r04-other-sbc-toolchain-003.md](./r04-other-sbc-toolchain-003.md) | 工具链命令 | other-sbc | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：通道分配与输入引脚（命令与验证）（Orange Pi Zero 3/Orange Pi 3B · R04-003） |
| [r04-other-sbc-toolchain-004.md](./r04-other-sbc-toolchain-004.md) | 工具链命令 | other-sbc | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：参考电压与去耦（命令与验证）（NanoPi NEO3/R6S · R04-004） |
| [r04-other-sbc-toolchain-005.md](./r04-other-sbc-toolchain-005.md) | 工具链命令 | other-sbc | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005） |
| [r04-other-sbc-toolchain-006.md](./r04-other-sbc-toolchain-006.md) | 工具链命令 | other-sbc | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：分压采样与量程换算（命令与验证）（BeagleBone Black（AM335x） · R04-006） |
| [r04-other-sbc-toolchain-007.md](./r04-other-sbc-toolchain-007.md) | 工具链命令 | other-sbc | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）（NVIDIA Jetson Nano/Orin Nano · R04-007） |
| [r04-other-sbc-toolchain-008.md](./r04-other-sbc-toolchain-008.md) | 工具链命令 | other-sbc | ADC/模拟采样：外部 ADC 扩展：校准与线性化（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：校准与线性化（命令与验证）（Orange Pi Zero 3/Orange Pi 3B · R04-008） |
| [r04-other-sbc-toolchain-009.md](./r04-other-sbc-toolchain-009.md) | 工具链命令 | other-sbc | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：噪声滤波与平均值（命令与验证）（NanoPi NEO3/R6S · R04-009） |
| [r04-other-sbc-toolchain-010.md](./r04-other-sbc-toolchain-010.md) | 工具链命令 | other-sbc | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：外部 ADC 扩展：过压保护与误差预算（命令与验证）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010） |
| [r04-other-sbc-toolchain-011.md](./r04-other-sbc-toolchain-011.md) | 工具链命令 | other-sbc | PWM/定时输出：PWM 定时器与输出通道（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（BeagleBone Black（AM335x） · R04-011） |
| [r04-other-sbc-toolchain-012.md](./r04-other-sbc-toolchain-012.md) | 工具链命令 | other-sbc | PWM/定时输出：PWM 频率与占空比计算（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（NVIDIA Jetson Nano/Orin Nano · R04-012） |
| [r04-other-sbc-toolchain-013.md](./r04-other-sbc-toolchain-013.md) | 工具链命令 | other-sbc | PWM/定时输出：PWM 互补输出与死区（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 互补输出与死区（命令与验证）（Orange Pi Zero 3/Orange Pi 3B · R04-013） |
| [r04-other-sbc-toolchain-014.md](./r04-other-sbc-toolchain-014.md) | 工具链命令 | other-sbc | PWM/定时输出：PWM 舵机 50Hz 控制（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（NanoPi NEO3/R6S · R04-014） |
| [r04-other-sbc-toolchain-015.md](./r04-other-sbc-toolchain-015.md) | 工具链命令 | other-sbc | PWM/定时输出：PWM 调光与限流（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 调光与限流（命令与验证）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-015） |
| [r04-other-sbc-toolchain-016.md](./r04-other-sbc-toolchain-016.md) | 工具链命令 | other-sbc | PWM/定时输出：PWM 输入捕获与编码器（命令与验证） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（BeagleBone Black（AM335x） · R04-016） |
| [r04-other-sbc-error-001.md](./r04-other-sbc-error-001.md) | 错误码 | other-sbc | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（BeagleBone Black（AM335x） · R04-001） |
| [r04-other-sbc-error-002.md](./r04-other-sbc-error-002.md) | 错误码 | other-sbc | 电源/低功耗：低功耗模式与唤醒（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：低功耗模式与唤醒（定位与恢复）（NVIDIA Jetson Nano/Orin Nano · R04-002） |
| [r04-other-sbc-error-003.md](./r04-other-sbc-error-003.md) | 错误码 | other-sbc | 电源/低功耗：核心电压与电源域（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：核心电压与电源域（定位与恢复）（Orange Pi Zero 3/Orange Pi 3B · R04-003） |
| [r04-other-sbc-error-004.md](./r04-other-sbc-error-004.md) | 错误码 | other-sbc | 电源/低功耗：电流采样与功耗测量（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：电流采样与功耗测量（定位与恢复）（NanoPi NEO3/R6S · R04-004） |
| [r04-other-sbc-error-005.md](./r04-other-sbc-error-005.md) | 错误码 | other-sbc | 电源/低功耗：保险丝与反接保护（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：保险丝与反接保护（定位与恢复）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005） |
| [r04-other-sbc-error-006.md](./r04-other-sbc-error-006.md) | 错误码 | other-sbc | 电机/执行器：直流电机 PWM/DIR 驱动（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（BeagleBone Black（AM335x） · R04-006） |
| [r04-other-sbc-error-007.md](./r04-other-sbc-error-007.md) | 错误码 | other-sbc | 电机/执行器：H 桥互补 PWM 与死区（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（NVIDIA Jetson Nano/Orin Nano · R04-007） |
| [r04-other-sbc-error-008.md](./r04-other-sbc-error-008.md) | 错误码 | other-sbc | 电机/执行器：步进电机脉冲与方向（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：步进电机脉冲与方向（定位与恢复）（Orange Pi Zero 3/Orange Pi 3B · R04-008） |
| [r04-other-sbc-error-009.md](./r04-other-sbc-error-009.md) | 错误码 | other-sbc | 电机/执行器：编码器 A/B 相输入（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：编码器 A/B 相输入（定位与恢复）（NanoPi NEO3/R6S · R04-009） |
| [r04-other-sbc-error-010.md](./r04-other-sbc-error-010.md) | 错误码 | other-sbc | 电机/执行器：电机电流采样（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：电机电流采样（定位与恢复）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010） |
| [r04-other-sbc-error-011.md](./r04-other-sbc-error-011.md) | 错误码 | other-sbc | 电机/执行器：限位开关与急停输入（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：限位开关与急停输入（定位与恢复）（BeagleBone Black（AM335x） · R04-011） |
| [r04-other-sbc-error-012.md](./r04-other-sbc-error-012.md) | 错误码 | other-sbc | 电机/执行器：舵机供电与 PWM（定位与恢复） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：舵机供电与 PWM（定位与恢复）（NVIDIA Jetson Nano/Orin Nano · R04-012） |
| [r04-other-sbc-api-001.md](./r04-other-sbc-api-001.md) | API 对照 | other-sbc | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（BeagleBone Black（AM335x） · R04-001） |
| [r04-other-sbc-api-002.md](./r04-other-sbc-api-002.md) | API 对照 | other-sbc | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：步进电机脉冲与方向（API 与寄存器）（NVIDIA Jetson Nano/Orin Nano · R04-002） |
| [r04-other-sbc-api-003.md](./r04-other-sbc-api-003.md) | API 对照 | other-sbc | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Orange Pi Zero 3/Orange Pi 3B · R04-003） |
| [r04-other-sbc-api-004.md](./r04-other-sbc-api-004.md) | API 对照 | other-sbc | 电机/执行器：电机电流采样（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：电机电流采样（API 与寄存器）（NanoPi NEO3/R6S · R04-004） |
| [r04-other-sbc-api-005.md](./r04-other-sbc-api-005.md) | API 对照 | other-sbc | 电机/执行器：限位开关与急停输入（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：限位开关与急停输入（API 与寄存器）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005） |
| [r04-other-sbc-api-006.md](./r04-other-sbc-api-006.md) | API 对照 | other-sbc | 电机/执行器：舵机供电与 PWM（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：舵机供电与 PWM（API 与寄存器）（BeagleBone Black（AM335x） · R04-006） |
| [r04-other-sbc-api-007.md](./r04-other-sbc-api-007.md) | API 对照 | other-sbc | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（NVIDIA Jetson Nano/Orin Nano · R04-007） |
| [r04-other-sbc-api-008.md](./r04-other-sbc-api-008.md) | API 对照 | other-sbc | 电池/充电管理：电池电压采样与分压（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：电池电压采样与分压（API 与寄存器）（Orange Pi Zero 3/Orange Pi 3B · R04-008） |
| [r04-other-sbc-api-009.md](./r04-other-sbc-api-009.md) | API 对照 | other-sbc | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：充电芯片使能与状态（API 与寄存器）（NanoPi NEO3/R6S · R04-009） |
| [r04-other-sbc-api-010.md](./r04-other-sbc-api-010.md) | API 对照 | other-sbc | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-010） |
| [r04-other-sbc-api-011.md](./r04-other-sbc-api-011.md) | API 对照 | other-sbc | 电池/充电管理：NTC 温度采样（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：NTC 温度采样（API 与寄存器）（BeagleBone Black（AM335x） · R04-011） |
| [r04-other-sbc-api-012.md](./r04-other-sbc-api-012.md) | API 对照 | other-sbc | 电池/充电管理：欠压与过流保护（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：欠压与过流保护（API 与寄存器）（NVIDIA Jetson Nano/Orin Nano · R04-012） |
| [r04-other-sbc-api-013.md](./r04-other-sbc-api-013.md) | API 对照 | other-sbc | 电池/充电管理：电池保护板与均衡（API 与寄存器） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：电池保护板与均衡（API 与寄存器）（Orange Pi Zero 3/Orange Pi 3B · R04-013） |
| [r04-other-sbc-porting-001.md](./r04-other-sbc-porting-001.md) | 移植/验证 | other-sbc | 电池/充电管理：电池保护板与均衡（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——电池保护板与均衡（迁移与回归）（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-001） |
| [r04-other-sbc-porting-002.md](./r04-other-sbc-porting-002.md) | 移植/验证 | other-sbc | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——电源路径与 USB 电池切换（迁移与回归）（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-002） |
| [r04-other-sbc-porting-003.md](./r04-other-sbc-porting-003.md) | 移植/验证 | other-sbc | 电池/充电管理：低功耗续航与休眠（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——低功耗续航与休眠（迁移与回归）（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-003） |
| [r04-other-sbc-porting-004.md](./r04-other-sbc-porting-004.md) | 移植/验证 | other-sbc | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 STM32F4 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：通道分配与输入引脚（迁移与回归）（STM32F4 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-004） |
| [r04-other-sbc-porting-005.md](./r04-other-sbc-porting-005.md) | 移植/验证 | other-sbc | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：参考电压与去耦（迁移与回归）（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-005） |
| [r04-other-sbc-porting-006.md](./r04-other-sbc-porting-006.md) | 移植/验证 | other-sbc | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：采样时间与输入阻抗（迁移与回归）（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-006） |
| [r04-other-sbc-porting-007.md](./r04-other-sbc-porting-007.md) | 移植/验证 | other-sbc | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：分压采样与量程换算（迁移与回归）（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-007） |
| [r04-other-sbc-porting-008.md](./r04-other-sbc-porting-008.md) | 移植/验证 | other-sbc | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-008） |
| [r04-other-sbc-porting-009.md](./r04-other-sbc-porting-009.md) | 移植/验证 | other-sbc | ADC/模拟采样：外部 ADC 扩展：校准与线性化（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 STM32F4 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：校准与线性化（迁移与回归）（STM32F4 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-009） |
| [r04-other-sbc-porting-010.md](./r04-other-sbc-porting-010.md) | 移植/验证 | other-sbc | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（迁移与回归） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：噪声滤波与平均值（迁移与回归）（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-010） |
| [r04-rockchip-pinout-001.md](./r04-rockchip-pinout-001.md) | 引脚映射 | rockchip | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）（RK3568（Rock 3A / 泰山派） · R04-001） |
| [r04-rockchip-pinout-002.md](./r04-rockchip-pinout-002.md) | 引脚映射 | rockchip | ADC/模拟采样：外部 ADC 扩展：校准与线性化（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：校准与线性化（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-002） |
| [r04-rockchip-pinout-003.md](./r04-rockchip-pinout-003.md) | 引脚映射 | rockchip | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：噪声滤波与平均值（引脚与电气）（RK3588（Rock 5B / Orange Pi 5） · R04-003） |
| [r04-rockchip-pinout-004.md](./r04-rockchip-pinout-004.md) | 引脚映射 | rockchip | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：过压保护与误差预算（引脚与电气）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-004） |
| [r04-rockchip-pinout-005.md](./r04-rockchip-pinout-005.md) | 引脚映射 | rockchip | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（RK3568 EVB · R04-005） |
| [r04-rockchip-pinout-006.md](./r04-rockchip-pinout-006.md) | 引脚映射 | rockchip | PWM/定时输出：PWM 频率与占空比计算（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（RK3568（Rock 3A / 泰山派） · R04-006） |
| [r04-rockchip-pinout-007.md](./r04-rockchip-pinout-007.md) | 引脚映射 | rockchip | PWM/定时输出：PWM 互补输出与死区（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-007） |
| [r04-rockchip-pinout-008.md](./r04-rockchip-pinout-008.md) | 引脚映射 | rockchip | PWM/定时输出：PWM 舵机 50Hz 控制（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（RK3588（Rock 5B / Orange Pi 5） · R04-008） |
| [r04-rockchip-pinout-009.md](./r04-rockchip-pinout-009.md) | 引脚映射 | rockchip | PWM/定时输出：PWM 调光与限流（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：PWM 调光与限流（引脚与电气）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-009） |
| [r04-rockchip-pinout-010.md](./r04-rockchip-pinout-010.md) | 引脚映射 | rockchip | PWM/定时输出：PWM 输入捕获与编码器（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（RK3568 EVB · R04-010） |
| [r04-rockchip-pinout-011.md](./r04-rockchip-pinout-011.md) | 引脚映射 | rockchip | PWM/定时输出：PWM 刹车与急停保护（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（RK3568（Rock 3A / 泰山派） · R04-011） |
| [r04-rockchip-pinout-012.md](./r04-rockchip-pinout-012.md) | 引脚映射 | rockchip | PWM/定时输出：PWM 高频驱动与走线（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-012） |
| [r04-rockchip-pinout-013.md](./r04-rockchip-pinout-013.md) | 引脚映射 | rockchip | 电源/低功耗：主电源输入与稳压（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：主电源输入与稳压（引脚与电气）（RK3588（Rock 5B / Orange Pi 5） · R04-013） |
| [r04-rockchip-pinout-014.md](./r04-rockchip-pinout-014.md) | 引脚映射 | rockchip | 电源/低功耗：电源去耦与地回流（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：电源去耦与地回流（引脚与电气）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-014） |
| [r04-rockchip-pinout-015.md](./r04-rockchip-pinout-015.md) | 引脚映射 | rockchip | 电源/低功耗：复位与上电时序（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：复位与上电时序（引脚与电气）（RK3568 EVB · R04-015） |
| [r04-rockchip-pinout-016.md](./r04-rockchip-pinout-016.md) | 引脚映射 | rockchip | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（RK3568（Rock 3A / 泰山派） · R04-016） |
| [r04-rockchip-pinout-017.md](./r04-rockchip-pinout-017.md) | 引脚映射 | rockchip | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-017） |
| [r04-rockchip-pinout-018.md](./r04-rockchip-pinout-018.md) | 引脚映射 | rockchip | 电源/低功耗：核心电压与电源域（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：核心电压与电源域（引脚与电气）（RK3588（Rock 5B / Orange Pi 5） · R04-018） |
| [r04-rockchip-pinout-019.md](./r04-rockchip-pinout-019.md) | 引脚映射 | rockchip | 电源/低功耗：电流采样与功耗测量（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：电流采样与功耗测量（引脚与电气）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-019） |
| [r04-rockchip-pinout-020.md](./r04-rockchip-pinout-020.md) | 引脚映射 | rockchip | 电源/低功耗：保险丝与反接保护（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：保险丝与反接保护（引脚与电气）（RK3568 EVB · R04-020） |
| [r04-rockchip-pinout-021.md](./r04-rockchip-pinout-021.md) | 引脚映射 | rockchip | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（RK3568（Rock 3A / 泰山派） · R04-021） |
| [r04-rockchip-pinout-022.md](./r04-rockchip-pinout-022.md) | 引脚映射 | rockchip | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-022） |
| [r04-rockchip-pinout-023.md](./r04-rockchip-pinout-023.md) | 引脚映射 | rockchip | 电机/执行器：步进电机脉冲与方向（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（RK3588（Rock 5B / Orange Pi 5） · R04-023） |
| [r04-rockchip-pinout-024.md](./r04-rockchip-pinout-024.md) | 引脚映射 | rockchip | 电机/执行器：编码器 A/B 相输入（引脚与电气） | RK3568/RK3566/RK3588 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-024） |
| [r04-rockchip-periph-001.md](./r04-rockchip-periph-001.md) | 外设/寄存器 | rockchip | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-001） |
| [r04-rockchip-periph-002.md](./r04-rockchip-periph-002.md) | 外设/寄存器 | rockchip | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：采样时间与输入阻抗（寄存器与配置）（RK3566（Orange Pi 3B / Zero 3） · R04-002） |
| [r04-rockchip-periph-003.md](./r04-rockchip-periph-003.md) | 外设/寄存器 | rockchip | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）（RK3588（Rock 5B / Orange Pi 5） · R04-003） |
| [r04-rockchip-periph-004.md](./r04-rockchip-periph-004.md) | 外设/寄存器 | rockchip | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：多通道扫描与 DMA（寄存器与配置）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-004） |
| [r04-rockchip-periph-005.md](./r04-rockchip-periph-005.md) | 外设/寄存器 | rockchip | ADC/模拟采样：外部 ADC 扩展：校准与线性化（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）（RK3568 EVB · R04-005） |
| [r04-rockchip-periph-006.md](./r04-rockchip-periph-006.md) | 外设/寄存器 | rockchip | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-006） |
| [r04-rockchip-periph-007.md](./r04-rockchip-periph-007.md) | 外设/寄存器 | rockchip | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：过压保护与误差预算（寄存器与配置）（RK3566（Orange Pi 3B / Zero 3） · R04-007） |
| [r04-rockchip-periph-008.md](./r04-rockchip-periph-008.md) | 外设/寄存器 | rockchip | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（RK3588（Rock 5B / Orange Pi 5） · R04-008） |
| [r04-rockchip-periph-009.md](./r04-rockchip-periph-009.md) | 外设/寄存器 | rockchip | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-009） |
| [r04-rockchip-periph-010.md](./r04-rockchip-periph-010.md) | 外设/寄存器 | rockchip | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（RK3568 EVB · R04-010） |
| [r04-rockchip-periph-011.md](./r04-rockchip-periph-011.md) | 外设/寄存器 | rockchip | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-011） |
| [r04-rockchip-periph-012.md](./r04-rockchip-periph-012.md) | 外设/寄存器 | rockchip | PWM/定时输出：PWM 调光与限流（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（RK3566（Orange Pi 3B / Zero 3） · R04-012） |
| [r04-rockchip-periph-013.md](./r04-rockchip-periph-013.md) | 外设/寄存器 | rockchip | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（RK3588（Rock 5B / Orange Pi 5） · R04-013） |
| [r04-rockchip-periph-014.md](./r04-rockchip-periph-014.md) | 外设/寄存器 | rockchip | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-014） |
| [r04-rockchip-periph-015.md](./r04-rockchip-periph-015.md) | 外设/寄存器 | rockchip | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（RK3568 EVB · R04-015） |
| [r04-rockchip-periph-016.md](./r04-rockchip-periph-016.md) | 外设/寄存器 | rockchip | 电源/低功耗：主电源输入与稳压（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-016） |
| [r04-rockchip-periph-017.md](./r04-rockchip-periph-017.md) | 外设/寄存器 | rockchip | 电源/低功耗：电源去耦与地回流（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（RK3566（Orange Pi 3B / Zero 3） · R04-017） |
| [r04-rockchip-periph-018.md](./r04-rockchip-periph-018.md) | 外设/寄存器 | rockchip | 电源/低功耗：复位与上电时序（寄存器与配置） | RK3568/RK3566/RK3588 外设/寄存器速查表：复位与上电时序（寄存器与配置）（RK3588（Rock 5B / Orange Pi 5） · R04-018） |
| [r04-rockchip-wiring-001.md](./r04-rockchip-wiring-001.md) | 模块接线 | rockchip | 电源/低功耗：电源去耦与地回流（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：电源去耦与地回流（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-001） |
| [r04-rockchip-wiring-002.md](./r04-rockchip-wiring-002.md) | 模块接线 | rockchip | 电源/低功耗：复位与上电时序（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：复位与上电时序（接线与保护）（RK3566（Orange Pi 3B / Zero 3） · R04-002） |
| [r04-rockchip-wiring-003.md](./r04-rockchip-wiring-003.md) | 模块接线 | rockchip | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（RK3588（Rock 5B / Orange Pi 5） · R04-003） |
| [r04-rockchip-wiring-004.md](./r04-rockchip-wiring-004.md) | 模块接线 | rockchip | 电源/低功耗：低功耗模式与唤醒（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：低功耗模式与唤醒（接线与保护）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-004） |
| [r04-rockchip-wiring-005.md](./r04-rockchip-wiring-005.md) | 模块接线 | rockchip | 电源/低功耗：核心电压与电源域（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：核心电压与电源域（接线与保护）（RK3568 EVB · R04-005） |
| [r04-rockchip-wiring-006.md](./r04-rockchip-wiring-006.md) | 模块接线 | rockchip | 电源/低功耗：电流采样与功耗测量（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：电流采样与功耗测量（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-006） |
| [r04-rockchip-wiring-007.md](./r04-rockchip-wiring-007.md) | 模块接线 | rockchip | 电源/低功耗：保险丝与反接保护（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：保险丝与反接保护（接线与保护）（RK3566（Orange Pi 3B / Zero 3） · R04-007） |
| [r04-rockchip-wiring-008.md](./r04-rockchip-wiring-008.md) | 模块接线 | rockchip | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（RK3588（Rock 5B / Orange Pi 5） · R04-008） |
| [r04-rockchip-wiring-009.md](./r04-rockchip-wiring-009.md) | 模块接线 | rockchip | 电机/执行器：H 桥互补 PWM 与死区（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-009） |
| [r04-rockchip-wiring-010.md](./r04-rockchip-wiring-010.md) | 模块接线 | rockchip | 电机/执行器：步进电机脉冲与方向（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：步进电机脉冲与方向（接线与保护）（RK3568 EVB · R04-010） |
| [r04-rockchip-wiring-011.md](./r04-rockchip-wiring-011.md) | 模块接线 | rockchip | 电机/执行器：编码器 A/B 相输入（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：编码器 A/B 相输入（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-011） |
| [r04-rockchip-wiring-012.md](./r04-rockchip-wiring-012.md) | 模块接线 | rockchip | 电机/执行器：电机电流采样（接线与保护） | RK3568/RK3566/RK3588 模块接线速查表：电机电流采样（接线与保护）（RK3566（Orange Pi 3B / Zero 3） · R04-012） |
| [r04-rockchip-toolchain-001.md](./r04-rockchip-toolchain-001.md) | 工具链命令 | rockchip | 电源/低功耗：电源去耦与地回流（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：电源去耦与地回流（命令与验证）（RK3568（Rock 3A / 泰山派） · R04-001） |
| [r04-rockchip-toolchain-002.md](./r04-rockchip-toolchain-002.md) | 工具链命令 | rockchip | 电源/低功耗：复位与上电时序（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：复位与上电时序（命令与验证）（RK3566（Orange Pi 3B / Zero 3） · R04-002） |
| [r04-rockchip-toolchain-003.md](./r04-rockchip-toolchain-003.md) | 工具链命令 | rockchip | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-003） |
| [r04-rockchip-toolchain-004.md](./r04-rockchip-toolchain-004.md) | 工具链命令 | rockchip | 电源/低功耗：低功耗模式与唤醒（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：低功耗模式与唤醒（命令与验证）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-004） |
| [r04-rockchip-toolchain-005.md](./r04-rockchip-toolchain-005.md) | 工具链命令 | rockchip | 电源/低功耗：核心电压与电源域（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：核心电压与电源域（命令与验证）（RK3568 EVB · R04-005） |
| [r04-rockchip-toolchain-006.md](./r04-rockchip-toolchain-006.md) | 工具链命令 | rockchip | 电源/低功耗：电流采样与功耗测量（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：电流采样与功耗测量（命令与验证）（RK3568（Rock 3A / 泰山派） · R04-006） |
| [r04-rockchip-toolchain-007.md](./r04-rockchip-toolchain-007.md) | 工具链命令 | rockchip | 电源/低功耗：保险丝与反接保护（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：保险丝与反接保护（命令与验证）（RK3566（Orange Pi 3B / Zero 3） · R04-007） |
| [r04-rockchip-toolchain-008.md](./r04-rockchip-toolchain-008.md) | 工具链命令 | rockchip | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-008） |
| [r04-rockchip-toolchain-009.md](./r04-rockchip-toolchain-009.md) | 工具链命令 | rockchip | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-009） |
| [r04-rockchip-toolchain-010.md](./r04-rockchip-toolchain-010.md) | 工具链命令 | rockchip | 电机/执行器：步进电机脉冲与方向（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：步进电机脉冲与方向（命令与验证）（RK3568 EVB · R04-010） |
| [r04-rockchip-toolchain-011.md](./r04-rockchip-toolchain-011.md) | 工具链命令 | rockchip | 电机/执行器：编码器 A/B 相输入（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：编码器 A/B 相输入（命令与验证）（RK3568（Rock 3A / 泰山派） · R04-011） |
| [r04-rockchip-toolchain-012.md](./r04-rockchip-toolchain-012.md) | 工具链命令 | rockchip | 电机/执行器：电机电流采样（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：电机电流采样（命令与验证）（RK3566（Orange Pi 3B / Zero 3） · R04-012） |
| [r04-rockchip-toolchain-013.md](./r04-rockchip-toolchain-013.md) | 工具链命令 | rockchip | 电机/执行器：限位开关与急停输入（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：限位开关与急停输入（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-013） |
| [r04-rockchip-toolchain-014.md](./r04-rockchip-toolchain-014.md) | 工具链命令 | rockchip | 电机/执行器：舵机供电与 PWM（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：舵机供电与 PWM（命令与验证）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-014） |
| [r04-rockchip-toolchain-015.md](./r04-rockchip-toolchain-015.md) | 工具链命令 | rockchip | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（RK3568 EVB · R04-015） |
| [r04-rockchip-toolchain-016.md](./r04-rockchip-toolchain-016.md) | 工具链命令 | rockchip | 电池/充电管理：电池电压采样与分压（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：电池电压采样与分压（命令与验证）（RK3568（Rock 3A / 泰山派） · R04-016） |
| [r04-rockchip-toolchain-017.md](./r04-rockchip-toolchain-017.md) | 工具链命令 | rockchip | 电池/充电管理：充电芯片使能与状态（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：充电芯片使能与状态（命令与验证）（RK3566（Orange Pi 3B / Zero 3） · R04-017） |
| [r04-rockchip-toolchain-018.md](./r04-rockchip-toolchain-018.md) | 工具链命令 | rockchip | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | RK3568/RK3566/RK3588 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-018） |
| [r04-rockchip-error-001.md](./r04-rockchip-error-001.md) | 错误码 | rockchip | 电机/执行器：舵机供电与 PWM（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：舵机供电与 PWM（定位与恢复）（RK3568（Rock 3A / 泰山派） · R04-001） |
| [r04-rockchip-error-002.md](./r04-rockchip-error-002.md) | 错误码 | rockchip | 电机/执行器：MOSFET 栅极驱动与续流（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（RK3566（Orange Pi 3B / Zero 3） · R04-002） |
| [r04-rockchip-error-003.md](./r04-rockchip-error-003.md) | 错误码 | rockchip | 电池/充电管理：电池电压采样与分压（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：电池电压采样与分压（定位与恢复）（RK3588（Rock 5B / Orange Pi 5） · R04-003） |
| [r04-rockchip-error-004.md](./r04-rockchip-error-004.md) | 错误码 | rockchip | 电池/充电管理：充电芯片使能与状态（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：充电芯片使能与状态（定位与恢复）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-004） |
| [r04-rockchip-error-005.md](./r04-rockchip-error-005.md) | 错误码 | rockchip | 电池/充电管理：电量计 I2C 与电压读取（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（RK3568 EVB · R04-005） |
| [r04-rockchip-error-006.md](./r04-rockchip-error-006.md) | 错误码 | rockchip | 电池/充电管理：NTC 温度采样（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：NTC 温度采样（定位与恢复）（RK3568（Rock 3A / 泰山派） · R04-006） |
| [r04-rockchip-error-007.md](./r04-rockchip-error-007.md) | 错误码 | rockchip | 电池/充电管理：欠压与过流保护（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：欠压与过流保护（定位与恢复）（RK3566（Orange Pi 3B / Zero 3） · R04-007） |
| [r04-rockchip-error-008.md](./r04-rockchip-error-008.md) | 错误码 | rockchip | 电池/充电管理：电池保护板与均衡（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：电池保护板与均衡（定位与恢复）（RK3588（Rock 5B / Orange Pi 5） · R04-008） |
| [r04-rockchip-error-009.md](./r04-rockchip-error-009.md) | 错误码 | rockchip | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-009） |
| [r04-rockchip-error-010.md](./r04-rockchip-error-010.md) | 错误码 | rockchip | 电池/充电管理：低功耗续航与休眠（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：低功耗续航与休眠（定位与恢复）（RK3568 EVB · R04-010） |
| [r04-rockchip-error-011.md](./r04-rockchip-error-011.md) | 错误码 | rockchip | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（RK3568（Rock 3A / 泰山派） · R04-011） |
| [r04-rockchip-error-012.md](./r04-rockchip-error-012.md) | 错误码 | rockchip | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（RK3566（Orange Pi 3B / Zero 3） · R04-012） |
| [r04-rockchip-error-013.md](./r04-rockchip-error-013.md) | 错误码 | rockchip | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（RK3588（Rock 5B / Orange Pi 5） · R04-013） |
| [r04-rockchip-api-001.md](./r04-rockchip-api-001.md) | API 对照 | rockchip | PWM/定时输出：PWM 频率与占空比计算（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：PWM 频率与占空比计算（API 与寄存器）（RK3568（Rock 3A / 泰山派） · R04-001） |
| [r04-rockchip-api-002.md](./r04-rockchip-api-002.md) | API 对照 | rockchip | PWM/定时输出：PWM 互补输出与死区（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：PWM 互补输出与死区（API 与寄存器）（RK3566（Orange Pi 3B / Zero 3） · R04-002） |
| [r04-rockchip-api-003.md](./r04-rockchip-api-003.md) | API 对照 | rockchip | PWM/定时输出：PWM 舵机 50Hz 控制（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：PWM 舵机 50Hz 控制（API 与寄存器）（RK3588（Rock 5B / Orange Pi 5） · R04-003） |
| [r04-rockchip-api-004.md](./r04-rockchip-api-004.md) | API 对照 | rockchip | PWM/定时输出：PWM 调光与限流（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：PWM 调光与限流（API 与寄存器）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-004） |
| [r04-rockchip-api-005.md](./r04-rockchip-api-005.md) | API 对照 | rockchip | PWM/定时输出：PWM 输入捕获与编码器（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：PWM 输入捕获与编码器（API 与寄存器）（RK3568 EVB · R04-005） |
| [r04-rockchip-api-006.md](./r04-rockchip-api-006.md) | API 对照 | rockchip | PWM/定时输出：PWM 刹车与急停保护（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：PWM 刹车与急停保护（API 与寄存器）（RK3568（Rock 3A / 泰山派） · R04-006） |
| [r04-rockchip-api-007.md](./r04-rockchip-api-007.md) | API 对照 | rockchip | PWM/定时输出：PWM 高频驱动与走线（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：PWM 高频驱动与走线（API 与寄存器）（RK3566（Orange Pi 3B / Zero 3） · R04-007） |
| [r04-rockchip-api-008.md](./r04-rockchip-api-008.md) | API 对照 | rockchip | 电源/低功耗：主电源输入与稳压（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：主电源输入与稳压（API 与寄存器）（RK3588（Rock 5B / Orange Pi 5） · R04-008） |
| [r04-rockchip-api-009.md](./r04-rockchip-api-009.md) | API 对照 | rockchip | 电源/低功耗：电源去耦与地回流（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：电源去耦与地回流（API 与寄存器）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-009） |
| [r04-rockchip-api-010.md](./r04-rockchip-api-010.md) | API 对照 | rockchip | 电源/低功耗：复位与上电时序（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：复位与上电时序（API 与寄存器）（RK3568 EVB · R04-010） |
| [r04-rockchip-api-011.md](./r04-rockchip-api-011.md) | API 对照 | rockchip | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（RK3568（Rock 3A / 泰山派） · R04-011） |
| [r04-rockchip-api-012.md](./r04-rockchip-api-012.md) | API 对照 | rockchip | 电源/低功耗：低功耗模式与唤醒（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（RK3566（Orange Pi 3B / Zero 3） · R04-012） |
| [r04-rockchip-api-013.md](./r04-rockchip-api-013.md) | API 对照 | rockchip | 电源/低功耗：核心电压与电源域（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：核心电压与电源域（API 与寄存器）（RK3588（Rock 5B / Orange Pi 5） · R04-013） |
| [r04-rockchip-api-014.md](./r04-rockchip-api-014.md) | API 对照 | rockchip | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | RK3568/RK3566/RK3588 API 对照速查表：电流采样与功耗测量（API 与寄存器）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-014） |
| [r04-rockchip-porting-001.md](./r04-rockchip-porting-001.md) | 移植/验证 | rockchip | 电源/低功耗：电源去耦与地回流（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——电源去耦与地回流（迁移与回归）（ESP32-S3 → RK3568/RK3566/RK3588 · R04-001） |
| [r04-rockchip-porting-002.md](./r04-rockchip-porting-002.md) | 移植/验证 | rockchip | 电源/低功耗：复位与上电时序（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——复位与上电时序（迁移与回归）（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R04-002） |
| [r04-rockchip-porting-003.md](./r04-rockchip-porting-003.md) | 移植/验证 | rockchip | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——模拟电源 AVCC/VDDA 与参考（迁移与回归）（ESP32-S3 → RK3568/RK3566/RK3588 · R04-003） |
| [r04-rockchip-porting-004.md](./r04-rockchip-porting-004.md) | 移植/验证 | rockchip | 电源/低功耗：低功耗模式与唤醒（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——低功耗模式与唤醒（迁移与回归）（STM32F4 → RK3568/RK3566/RK3588 · R04-004） |
| [r04-rockchip-porting-005.md](./r04-rockchip-porting-005.md) | 移植/验证 | rockchip | 电源/低功耗：核心电压与电源域（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——核心电压与电源域（迁移与回归）（STM32F4 → RK3568/RK3566/RK3588 · R04-005） |
| [r04-rockchip-porting-006.md](./r04-rockchip-porting-006.md) | 移植/验证 | rockchip | 电源/低功耗：电流采样与功耗测量（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——电流采样与功耗测量（迁移与回归）（ESP32-S3 → RK3568/RK3566/RK3588 · R04-006） |
| [r04-rockchip-porting-007.md](./r04-rockchip-porting-007.md) | 移植/验证 | rockchip | 电源/低功耗：保险丝与反接保护（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——保险丝与反接保护（迁移与回归）（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R04-007） |
| [r04-rockchip-porting-008.md](./r04-rockchip-porting-008.md) | 移植/验证 | rockchip | 电机/执行器：直流电机 PWM/DIR 驱动（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——直流电机 PWM/DIR 驱动（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R04-008） |
| [r04-rockchip-porting-009.md](./r04-rockchip-porting-009.md) | 移植/验证 | rockchip | 电机/执行器：H 桥互补 PWM 与死区（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——H 桥互补 PWM 与死区（迁移与回归）（STM32F4 → RK3568/RK3566/RK3588 · R04-009） |
| [r04-rockchip-porting-010.md](./r04-rockchip-porting-010.md) | 移植/验证 | rockchip | 电机/执行器：步进电机脉冲与方向（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——步进电机脉冲与方向（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R04-010） |
| [r04-rockchip-porting-011.md](./r04-rockchip-porting-011.md) | 移植/验证 | rockchip | 电机/执行器：编码器 A/B 相输入（迁移与回归） | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——编码器 A/B 相输入（迁移与回归）（ESP32-S3 → RK3568/RK3566/RK3588 · R04-011） |
| [r04-rpi-pinout-001.md](./r04-rpi-pinout-001.md) | 引脚映射 | rpi | 电源/低功耗：主电源输入与稳压（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：主电源输入与稳压（引脚与电气）（Raspberry Pi 5 (8GB) · R04-001） |
| [r04-rpi-pinout-002.md](./r04-rpi-pinout-002.md) | 引脚映射 | rpi | 电源/低功耗：电源去耦与地回流（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：电源去耦与地回流（引脚与电气）（Raspberry Pi 4B · R04-002） |
| [r04-rpi-pinout-003.md](./r04-rpi-pinout-003.md) | 引脚映射 | rpi | 电源/低功耗：复位与上电时序（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：复位与上电时序（引脚与电气）（Raspberry Pi 3B+ · R04-003） |
| [r04-rpi-pinout-004.md](./r04-rpi-pinout-004.md) | 引脚映射 | rpi | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（Raspberry Pi Zero 2 W · R04-004） |
| [r04-rpi-pinout-005.md](./r04-rpi-pinout-005.md) | 引脚映射 | rpi | 电源/低功耗：低功耗模式与唤醒（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（Raspberry Pi CM4 · R04-005） |
| [r04-rpi-pinout-006.md](./r04-rpi-pinout-006.md) | 引脚映射 | rpi | 电源/低功耗：核心电压与电源域（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：核心电压与电源域（引脚与电气）（Raspberry Pi 5 (8GB) · R04-006） |
| [r04-rpi-pinout-007.md](./r04-rpi-pinout-007.md) | 引脚映射 | rpi | 电源/低功耗：电流采样与功耗测量（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：电流采样与功耗测量（引脚与电气）（Raspberry Pi 4B · R04-007） |
| [r04-rpi-pinout-008.md](./r04-rpi-pinout-008.md) | 引脚映射 | rpi | 电源/低功耗：保险丝与反接保护（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：保险丝与反接保护（引脚与电气）（Raspberry Pi 3B+ · R04-008） |
| [r04-rpi-pinout-009.md](./r04-rpi-pinout-009.md) | 引脚映射 | rpi | 电机/执行器：直流电机 PWM/DIR 驱动（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Raspberry Pi Zero 2 W · R04-009） |
| [r04-rpi-pinout-010.md](./r04-rpi-pinout-010.md) | 引脚映射 | rpi | 电机/执行器：H 桥互补 PWM 与死区（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（Raspberry Pi CM4 · R04-010） |
| [r04-rpi-pinout-011.md](./r04-rpi-pinout-011.md) | 引脚映射 | rpi | 电机/执行器：步进电机脉冲与方向（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Raspberry Pi 5 (8GB) · R04-011） |
| [r04-rpi-pinout-012.md](./r04-rpi-pinout-012.md) | 引脚映射 | rpi | 电机/执行器：编码器 A/B 相输入（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（Raspberry Pi 4B · R04-012） |
| [r04-rpi-pinout-013.md](./r04-rpi-pinout-013.md) | 引脚映射 | rpi | 电机/执行器：电机电流采样（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：电机电流采样（引脚与电气）（Raspberry Pi 3B+ · R04-013） |
| [r04-rpi-pinout-014.md](./r04-rpi-pinout-014.md) | 引脚映射 | rpi | 电机/执行器：限位开关与急停输入（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：限位开关与急停输入（引脚与电气）（Raspberry Pi Zero 2 W · R04-014） |
| [r04-rpi-pinout-015.md](./r04-rpi-pinout-015.md) | 引脚映射 | rpi | 电机/执行器：舵机供电与 PWM（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：舵机供电与 PWM（引脚与电气）（Raspberry Pi CM4 · R04-015） |
| [r04-rpi-pinout-016.md](./r04-rpi-pinout-016.md) | 引脚映射 | rpi | 电机/执行器：MOSFET 栅极驱动与续流（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（Raspberry Pi 5 (8GB) · R04-016） |
| [r04-rpi-pinout-017.md](./r04-rpi-pinout-017.md) | 引脚映射 | rpi | 电池/充电管理：电池电压采样与分压（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：电池电压采样与分压（引脚与电气）（Raspberry Pi 4B · R04-017） |
| [r04-rpi-pinout-018.md](./r04-rpi-pinout-018.md) | 引脚映射 | rpi | 电池/充电管理：充电芯片使能与状态（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：充电芯片使能与状态（引脚与电气）（Raspberry Pi 3B+ · R04-018） |
| [r04-rpi-pinout-019.md](./r04-rpi-pinout-019.md) | 引脚映射 | rpi | 电池/充电管理：电量计 I2C 与电压读取（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Raspberry Pi Zero 2 W · R04-019） |
| [r04-rpi-pinout-020.md](./r04-rpi-pinout-020.md) | 引脚映射 | rpi | 电池/充电管理：NTC 温度采样（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：NTC 温度采样（引脚与电气）（Raspberry Pi CM4 · R04-020） |
| [r04-rpi-pinout-021.md](./r04-rpi-pinout-021.md) | 引脚映射 | rpi | 电池/充电管理：欠压与过流保护（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：欠压与过流保护（引脚与电气）（Raspberry Pi 5 (8GB) · R04-021） |
| [r04-rpi-pinout-022.md](./r04-rpi-pinout-022.md) | 引脚映射 | rpi | 电池/充电管理：电池保护板与均衡（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：电池保护板与均衡（引脚与电气）（Raspberry Pi 4B · R04-022） |
| [r04-rpi-pinout-023.md](./r04-rpi-pinout-023.md) | 引脚映射 | rpi | 电池/充电管理：电源路径与 USB 电池切换（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（Raspberry Pi 3B+ · R04-023） |
| [r04-rpi-pinout-024.md](./r04-rpi-pinout-024.md) | 引脚映射 | rpi | 电池/充电管理：低功耗续航与休眠（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：低功耗续航与休眠（引脚与电气）（Raspberry Pi Zero 2 W · R04-024） |
| [r04-rpi-pinout-025.md](./r04-rpi-pinout-025.md) | 引脚映射 | rpi | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：通道分配与输入引脚（引脚与电气）（Raspberry Pi CM4 · R04-025） |
| [r04-rpi-pinout-026.md](./r04-rpi-pinout-026.md) | 引脚映射 | rpi | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：参考电压与去耦（引脚与电气）（Raspberry Pi 5 (8GB) · R04-026） |
| [r04-rpi-pinout-027.md](./r04-rpi-pinout-027.md) | 引脚映射 | rpi | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：采样时间与输入阻抗（引脚与电气）（Raspberry Pi 4B · R04-027） |
| [r04-rpi-pinout-028.md](./r04-rpi-pinout-028.md) | 引脚映射 | rpi | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：分压采样与量程换算（引脚与电气）（Raspberry Pi 3B+ · R04-028） |
| [r04-rpi-pinout-029.md](./r04-rpi-pinout-029.md) | 引脚映射 | rpi | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）（Raspberry Pi Zero 2 W · R04-029） |
| [r04-rpi-pinout-030.md](./r04-rpi-pinout-030.md) | 引脚映射 | rpi | ADC/模拟采样：外部 ADC 扩展：校准与线性化（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：校准与线性化（引脚与电气）（Raspberry Pi CM4 · R04-030） |
| [r04-rpi-pinout-031.md](./r04-rpi-pinout-031.md) | 引脚映射 | rpi | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：噪声滤波与平均值（引脚与电气）（Raspberry Pi 5 (8GB) · R04-031） |
| [r04-rpi-pinout-032.md](./r04-rpi-pinout-032.md) | 引脚映射 | rpi | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：过压保护与误差预算（引脚与电气）（Raspberry Pi 4B · R04-032） |
| [r04-rpi-pinout-033.md](./r04-rpi-pinout-033.md) | 引脚映射 | rpi | PWM/定时输出：PWM 定时器与输出通道（引脚与电气） | 树莓派 3/4/5/Zero 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（Raspberry Pi 3B+ · R04-033） |
| [r04-rpi-periph-001.md](./r04-rpi-periph-001.md) | 外设/寄存器 | rpi | 电池/充电管理：NTC 温度采样（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（Raspberry Pi 5 (8GB) · R04-001） |
| [r04-rpi-periph-002.md](./r04-rpi-periph-002.md) | 外设/寄存器 | rpi | 电池/充电管理：欠压与过流保护（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（Raspberry Pi 4B · R04-002） |
| [r04-rpi-periph-003.md](./r04-rpi-periph-003.md) | 外设/寄存器 | rpi | 电池/充电管理：电池保护板与均衡（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Raspberry Pi 3B+ · R04-003） |
| [r04-rpi-periph-004.md](./r04-rpi-periph-004.md) | 外设/寄存器 | rpi | 电池/充电管理：电源路径与 USB 电池切换（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（Raspberry Pi Zero 2 W · R04-004） |
| [r04-rpi-periph-005.md](./r04-rpi-periph-005.md) | 外设/寄存器 | rpi | 电池/充电管理：低功耗续航与休眠（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（Raspberry Pi CM4 · R04-005） |
| [r04-rpi-periph-006.md](./r04-rpi-periph-006.md) | 外设/寄存器 | rpi | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：通道分配与输入引脚（寄存器与配置）（Raspberry Pi 5 (8GB) · R04-006） |
| [r04-rpi-periph-007.md](./r04-rpi-periph-007.md) | 外设/寄存器 | rpi | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）（Raspberry Pi 4B · R04-007） |
| [r04-rpi-periph-008.md](./r04-rpi-periph-008.md) | 外设/寄存器 | rpi | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：采样时间与输入阻抗（寄存器与配置）（Raspberry Pi 3B+ · R04-008） |
| [r04-rpi-periph-009.md](./r04-rpi-periph-009.md) | 外设/寄存器 | rpi | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）（Raspberry Pi Zero 2 W · R04-009） |
| [r04-rpi-periph-010.md](./r04-rpi-periph-010.md) | 外设/寄存器 | rpi | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：多通道扫描与 DMA（寄存器与配置）（Raspberry Pi CM4 · R04-010） |
| [r04-rpi-periph-011.md](./r04-rpi-periph-011.md) | 外设/寄存器 | rpi | ADC/模拟采样：外部 ADC 扩展：校准与线性化（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）（Raspberry Pi 5 (8GB) · R04-011） |
| [r04-rpi-periph-012.md](./r04-rpi-periph-012.md) | 外设/寄存器 | rpi | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）（Raspberry Pi 4B · R04-012） |
| [r04-rpi-periph-013.md](./r04-rpi-periph-013.md) | 外设/寄存器 | rpi | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：过压保护与误差预算（寄存器与配置）（Raspberry Pi 3B+ · R04-013） |
| [r04-rpi-periph-014.md](./r04-rpi-periph-014.md) | 外设/寄存器 | rpi | PWM/定时输出：PWM 定时器与输出通道（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（Raspberry Pi Zero 2 W · R04-014） |
| [r04-rpi-periph-015.md](./r04-rpi-periph-015.md) | 外设/寄存器 | rpi | PWM/定时输出：PWM 频率与占空比计算（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（Raspberry Pi CM4 · R04-015） |
| [r04-rpi-periph-016.md](./r04-rpi-periph-016.md) | 外设/寄存器 | rpi | PWM/定时输出：PWM 互补输出与死区（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（Raspberry Pi 5 (8GB) · R04-016） |
| [r04-rpi-periph-017.md](./r04-rpi-periph-017.md) | 外设/寄存器 | rpi | PWM/定时输出：PWM 舵机 50Hz 控制（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（Raspberry Pi 4B · R04-017） |
| [r04-rpi-periph-018.md](./r04-rpi-periph-018.md) | 外设/寄存器 | rpi | PWM/定时输出：PWM 调光与限流（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（Raspberry Pi 3B+ · R04-018） |
| [r04-rpi-periph-019.md](./r04-rpi-periph-019.md) | 外设/寄存器 | rpi | PWM/定时输出：PWM 输入捕获与编码器（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（Raspberry Pi Zero 2 W · R04-019） |
| [r04-rpi-periph-020.md](./r04-rpi-periph-020.md) | 外设/寄存器 | rpi | PWM/定时输出：PWM 刹车与急停保护（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Raspberry Pi CM4 · R04-020） |
| [r04-rpi-periph-021.md](./r04-rpi-periph-021.md) | 外设/寄存器 | rpi | PWM/定时输出：PWM 高频驱动与走线（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（Raspberry Pi 5 (8GB) · R04-021） |
| [r04-rpi-periph-022.md](./r04-rpi-periph-022.md) | 外设/寄存器 | rpi | 电源/低功耗：主电源输入与稳压（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（Raspberry Pi 4B · R04-022） |
| [r04-rpi-periph-023.md](./r04-rpi-periph-023.md) | 外设/寄存器 | rpi | 电源/低功耗：电源去耦与地回流（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（Raspberry Pi 3B+ · R04-023） |
| [r04-rpi-periph-024.md](./r04-rpi-periph-024.md) | 外设/寄存器 | rpi | 电源/低功耗：复位与上电时序（寄存器与配置） | 树莓派 3/4/5/Zero 外设/寄存器速查表：复位与上电时序（寄存器与配置）（Raspberry Pi Zero 2 W · R04-024） |
| [r04-rpi-wiring-001.md](./r04-rpi-wiring-001.md) | 模块接线 | rpi | 电源/低功耗：主电源输入与稳压（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：主电源输入与稳压（接线与保护）（Raspberry Pi 5 (8GB) · R04-001） |
| [r04-rpi-wiring-002.md](./r04-rpi-wiring-002.md) | 模块接线 | rpi | 电源/低功耗：电源去耦与地回流（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：电源去耦与地回流（接线与保护）（Raspberry Pi 4B · R04-002） |
| [r04-rpi-wiring-003.md](./r04-rpi-wiring-003.md) | 模块接线 | rpi | 电源/低功耗：复位与上电时序（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：复位与上电时序（接线与保护）（Raspberry Pi 3B+ · R04-003） |
| [r04-rpi-wiring-004.md](./r04-rpi-wiring-004.md) | 模块接线 | rpi | 电源/低功耗：模拟电源 AVCC/VDDA 与参考（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：模拟电源 AVCC/VDDA 与参考（接线与保护）（Raspberry Pi Zero 2 W · R04-004） |
| [r04-rpi-wiring-005.md](./r04-rpi-wiring-005.md) | 模块接线 | rpi | 电源/低功耗：低功耗模式与唤醒（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：低功耗模式与唤醒（接线与保护）（Raspberry Pi CM4 · R04-005） |
| [r04-rpi-wiring-006.md](./r04-rpi-wiring-006.md) | 模块接线 | rpi | 电源/低功耗：核心电压与电源域（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：核心电压与电源域（接线与保护）（Raspberry Pi 5 (8GB) · R04-006） |
| [r04-rpi-wiring-007.md](./r04-rpi-wiring-007.md) | 模块接线 | rpi | 电源/低功耗：电流采样与功耗测量（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：电流采样与功耗测量（接线与保护）（Raspberry Pi 4B · R04-007） |
| [r04-rpi-wiring-008.md](./r04-rpi-wiring-008.md) | 模块接线 | rpi | 电源/低功耗：保险丝与反接保护（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：保险丝与反接保护（接线与保护）（Raspberry Pi 3B+ · R04-008） |
| [r04-rpi-wiring-009.md](./r04-rpi-wiring-009.md) | 模块接线 | rpi | 电机/执行器：直流电机 PWM/DIR 驱动（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（Raspberry Pi Zero 2 W · R04-009） |
| [r04-rpi-wiring-010.md](./r04-rpi-wiring-010.md) | 模块接线 | rpi | 电机/执行器：H 桥互补 PWM 与死区（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（Raspberry Pi CM4 · R04-010） |
| [r04-rpi-wiring-011.md](./r04-rpi-wiring-011.md) | 模块接线 | rpi | 电机/执行器：步进电机脉冲与方向（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：步进电机脉冲与方向（接线与保护）（Raspberry Pi 5 (8GB) · R04-011） |
| [r04-rpi-wiring-012.md](./r04-rpi-wiring-012.md) | 模块接线 | rpi | 电机/执行器：编码器 A/B 相输入（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：编码器 A/B 相输入（接线与保护）（Raspberry Pi 4B · R04-012） |
| [r04-rpi-wiring-013.md](./r04-rpi-wiring-013.md) | 模块接线 | rpi | 电机/执行器：电机电流采样（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：电机电流采样（接线与保护）（Raspberry Pi 3B+ · R04-013） |
| [r04-rpi-wiring-014.md](./r04-rpi-wiring-014.md) | 模块接线 | rpi | 电机/执行器：限位开关与急停输入（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：限位开关与急停输入（接线与保护）（Raspberry Pi Zero 2 W · R04-014） |
| [r04-rpi-wiring-015.md](./r04-rpi-wiring-015.md) | 模块接线 | rpi | 电机/执行器：舵机供电与 PWM（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：舵机供电与 PWM（接线与保护）（Raspberry Pi CM4 · R04-015） |
| [r04-rpi-wiring-016.md](./r04-rpi-wiring-016.md) | 模块接线 | rpi | 电机/执行器：MOSFET 栅极驱动与续流（接线与保护） | 树莓派 3/4/5/Zero 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（Raspberry Pi 5 (8GB) · R04-016） |
| [r04-rpi-toolchain-001.md](./r04-rpi-toolchain-001.md) | 工具链命令 | rpi | 电源/低功耗：核心电压与电源域（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：核心电压与电源域（命令与验证）（Raspberry Pi 5 (8GB) · R04-001） |
| [r04-rpi-toolchain-002.md](./r04-rpi-toolchain-002.md) | 工具链命令 | rpi | 电源/低功耗：电流采样与功耗测量（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：电流采样与功耗测量（命令与验证）（Raspberry Pi 4B · R04-002） |
| [r04-rpi-toolchain-003.md](./r04-rpi-toolchain-003.md) | 工具链命令 | rpi | 电源/低功耗：保险丝与反接保护（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：保险丝与反接保护（命令与验证）（Raspberry Pi 3B+ · R04-003） |
| [r04-rpi-toolchain-004.md](./r04-rpi-toolchain-004.md) | 工具链命令 | rpi | 电机/执行器：直流电机 PWM/DIR 驱动（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（Raspberry Pi Zero 2 W · R04-004） |
| [r04-rpi-toolchain-005.md](./r04-rpi-toolchain-005.md) | 工具链命令 | rpi | 电机/执行器：H 桥互补 PWM 与死区（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（Raspberry Pi CM4 · R04-005） |
| [r04-rpi-toolchain-006.md](./r04-rpi-toolchain-006.md) | 工具链命令 | rpi | 电机/执行器：步进电机脉冲与方向（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：步进电机脉冲与方向（命令与验证）（Raspberry Pi 5 (8GB) · R04-006） |
| [r04-rpi-toolchain-007.md](./r04-rpi-toolchain-007.md) | 工具链命令 | rpi | 电机/执行器：编码器 A/B 相输入（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：编码器 A/B 相输入（命令与验证）（Raspberry Pi 4B · R04-007） |
| [r04-rpi-toolchain-008.md](./r04-rpi-toolchain-008.md) | 工具链命令 | rpi | 电机/执行器：电机电流采样（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：电机电流采样（命令与验证）（Raspberry Pi 3B+ · R04-008） |
| [r04-rpi-toolchain-009.md](./r04-rpi-toolchain-009.md) | 工具链命令 | rpi | 电机/执行器：限位开关与急停输入（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：限位开关与急停输入（命令与验证）（Raspberry Pi Zero 2 W · R04-009） |
| [r04-rpi-toolchain-010.md](./r04-rpi-toolchain-010.md) | 工具链命令 | rpi | 电机/执行器：舵机供电与 PWM（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：舵机供电与 PWM（命令与验证）（Raspberry Pi CM4 · R04-010） |
| [r04-rpi-toolchain-011.md](./r04-rpi-toolchain-011.md) | 工具链命令 | rpi | 电机/执行器：MOSFET 栅极驱动与续流（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（Raspberry Pi 5 (8GB) · R04-011） |
| [r04-rpi-toolchain-012.md](./r04-rpi-toolchain-012.md) | 工具链命令 | rpi | 电池/充电管理：电池电压采样与分压（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：电池电压采样与分压（命令与验证）（Raspberry Pi 4B · R04-012） |
| [r04-rpi-toolchain-013.md](./r04-rpi-toolchain-013.md) | 工具链命令 | rpi | 电池/充电管理：充电芯片使能与状态（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：充电芯片使能与状态（命令与验证）（Raspberry Pi 3B+ · R04-013） |
| [r04-rpi-toolchain-014.md](./r04-rpi-toolchain-014.md) | 工具链命令 | rpi | 电池/充电管理：电量计 I2C 与电压读取（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（Raspberry Pi Zero 2 W · R04-014） |
| [r04-rpi-toolchain-015.md](./r04-rpi-toolchain-015.md) | 工具链命令 | rpi | 电池/充电管理：NTC 温度采样（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：NTC 温度采样（命令与验证）（Raspberry Pi CM4 · R04-015） |
| [r04-rpi-toolchain-016.md](./r04-rpi-toolchain-016.md) | 工具链命令 | rpi | 电池/充电管理：欠压与过流保护（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：欠压与过流保护（命令与验证）（Raspberry Pi 5 (8GB) · R04-016） |
| [r04-rpi-toolchain-017.md](./r04-rpi-toolchain-017.md) | 工具链命令 | rpi | 电池/充电管理：电池保护板与均衡（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：电池保护板与均衡（命令与验证）（Raspberry Pi 4B · R04-017） |
| [r04-rpi-toolchain-018.md](./r04-rpi-toolchain-018.md) | 工具链命令 | rpi | 电池/充电管理：电源路径与 USB 电池切换（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（Raspberry Pi 3B+ · R04-018） |
| [r04-rpi-toolchain-019.md](./r04-rpi-toolchain-019.md) | 工具链命令 | rpi | 电池/充电管理：低功耗续航与休眠（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：低功耗续航与休眠（命令与验证）（Raspberry Pi Zero 2 W · R04-019） |
| [r04-rpi-toolchain-020.md](./r04-rpi-toolchain-020.md) | 工具链命令 | rpi | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：外部 ADC 扩展：通道分配与输入引脚（命令与验证）（Raspberry Pi CM4 · R04-020） |
| [r04-rpi-toolchain-021.md](./r04-rpi-toolchain-021.md) | 工具链命令 | rpi | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：外部 ADC 扩展：参考电压与去耦（命令与验证）（Raspberry Pi 5 (8GB) · R04-021） |
| [r04-rpi-toolchain-022.md](./r04-rpi-toolchain-022.md) | 工具链命令 | rpi | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：外部 ADC 扩展：采样时间与输入阻抗（命令与验证）（Raspberry Pi 4B · R04-022） |
| [r04-rpi-toolchain-023.md](./r04-rpi-toolchain-023.md) | 工具链命令 | rpi | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：外部 ADC 扩展：分压采样与量程换算（命令与验证）（Raspberry Pi 3B+ · R04-023） |
| [r04-rpi-toolchain-024.md](./r04-rpi-toolchain-024.md) | 工具链命令 | rpi | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（命令与验证） | 树莓派 3/4/5/Zero 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）（Raspberry Pi Zero 2 W · R04-024） |
| [r04-rpi-error-001.md](./r04-rpi-error-001.md) | 错误码 | rpi | 电池/充电管理：欠压与过流保护（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：欠压与过流保护（定位与恢复）（Raspberry Pi 5 (8GB) · R04-001） |
| [r04-rpi-error-002.md](./r04-rpi-error-002.md) | 错误码 | rpi | 电池/充电管理：电池保护板与均衡（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：电池保护板与均衡（定位与恢复）（Raspberry Pi 4B · R04-002） |
| [r04-rpi-error-003.md](./r04-rpi-error-003.md) | 错误码 | rpi | 电池/充电管理：电源路径与 USB 电池切换（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（Raspberry Pi 3B+ · R04-003） |
| [r04-rpi-error-004.md](./r04-rpi-error-004.md) | 错误码 | rpi | 电池/充电管理：低功耗续航与休眠（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：低功耗续航与休眠（定位与恢复）（Raspberry Pi Zero 2 W · R04-004） |
| [r04-rpi-error-005.md](./r04-rpi-error-005.md) | 错误码 | rpi | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（Raspberry Pi CM4 · R04-005） |
| [r04-rpi-error-006.md](./r04-rpi-error-006.md) | 错误码 | rpi | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（Raspberry Pi 5 (8GB) · R04-006） |
| [r04-rpi-error-007.md](./r04-rpi-error-007.md) | 错误码 | rpi | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（Raspberry Pi 4B · R04-007） |
| [r04-rpi-error-008.md](./r04-rpi-error-008.md) | 错误码 | rpi | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：分压采样与量程换算（定位与恢复）（Raspberry Pi 3B+ · R04-008） |
| [r04-rpi-error-009.md](./r04-rpi-error-009.md) | 错误码 | rpi | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：多通道扫描与 DMA（定位与恢复）（Raspberry Pi Zero 2 W · R04-009） |
| [r04-rpi-error-010.md](./r04-rpi-error-010.md) | 错误码 | rpi | ADC/模拟采样：外部 ADC 扩展：校准与线性化（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：校准与线性化（定位与恢复）（Raspberry Pi CM4 · R04-010） |
| [r04-rpi-error-011.md](./r04-rpi-error-011.md) | 错误码 | rpi | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：噪声滤波与平均值（定位与恢复）（Raspberry Pi 5 (8GB) · R04-011） |
| [r04-rpi-error-012.md](./r04-rpi-error-012.md) | 错误码 | rpi | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：过压保护与误差预算（定位与恢复）（Raspberry Pi 4B · R04-012） |
| [r04-rpi-error-013.md](./r04-rpi-error-013.md) | 错误码 | rpi | PWM/定时输出：PWM 定时器与输出通道（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：PWM 定时器与输出通道（定位与恢复）（Raspberry Pi 3B+ · R04-013） |
| [r04-rpi-error-014.md](./r04-rpi-error-014.md) | 错误码 | rpi | PWM/定时输出：PWM 频率与占空比计算（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：PWM 频率与占空比计算（定位与恢复）（Raspberry Pi Zero 2 W · R04-014） |
| [r04-rpi-error-015.md](./r04-rpi-error-015.md) | 错误码 | rpi | PWM/定时输出：PWM 互补输出与死区（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：PWM 互补输出与死区（定位与恢复）（Raspberry Pi CM4 · R04-015） |
| [r04-rpi-error-016.md](./r04-rpi-error-016.md) | 错误码 | rpi | PWM/定时输出：PWM 舵机 50Hz 控制（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（Raspberry Pi 5 (8GB) · R04-016） |
| [r04-rpi-error-017.md](./r04-rpi-error-017.md) | 错误码 | rpi | PWM/定时输出：PWM 调光与限流（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：PWM 调光与限流（定位与恢复）（Raspberry Pi 4B · R04-017） |
| [r04-rpi-error-018.md](./r04-rpi-error-018.md) | 错误码 | rpi | PWM/定时输出：PWM 输入捕获与编码器（定位与恢复） | 树莓派 3/4/5/Zero 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（Raspberry Pi 3B+ · R04-018） |
| [r04-rpi-api-001.md](./r04-rpi-api-001.md) | API 对照 | rpi | 电源/低功耗：电流采样与功耗测量（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：电流采样与功耗测量（API 与寄存器）（Raspberry Pi 5 (8GB) · R04-001） |
| [r04-rpi-api-002.md](./r04-rpi-api-002.md) | API 对照 | rpi | 电源/低功耗：保险丝与反接保护（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：保险丝与反接保护（API 与寄存器）（Raspberry Pi 4B · R04-002） |
| [r04-rpi-api-003.md](./r04-rpi-api-003.md) | API 对照 | rpi | 电机/执行器：直流电机 PWM/DIR 驱动（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（Raspberry Pi 3B+ · R04-003） |
| [r04-rpi-api-004.md](./r04-rpi-api-004.md) | API 对照 | rpi | 电机/执行器：H 桥互补 PWM 与死区（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（Raspberry Pi Zero 2 W · R04-004） |
| [r04-rpi-api-005.md](./r04-rpi-api-005.md) | API 对照 | rpi | 电机/执行器：步进电机脉冲与方向（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：步进电机脉冲与方向（API 与寄存器）（Raspberry Pi CM4 · R04-005） |
| [r04-rpi-api-006.md](./r04-rpi-api-006.md) | API 对照 | rpi | 电机/执行器：编码器 A/B 相输入（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Raspberry Pi 5 (8GB) · R04-006） |
| [r04-rpi-api-007.md](./r04-rpi-api-007.md) | API 对照 | rpi | 电机/执行器：电机电流采样（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：电机电流采样（API 与寄存器）（Raspberry Pi 4B · R04-007） |
| [r04-rpi-api-008.md](./r04-rpi-api-008.md) | API 对照 | rpi | 电机/执行器：限位开关与急停输入（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：限位开关与急停输入（API 与寄存器）（Raspberry Pi 3B+ · R04-008） |
| [r04-rpi-api-009.md](./r04-rpi-api-009.md) | API 对照 | rpi | 电机/执行器：舵机供电与 PWM（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：舵机供电与 PWM（API 与寄存器）（Raspberry Pi Zero 2 W · R04-009） |
| [r04-rpi-api-010.md](./r04-rpi-api-010.md) | API 对照 | rpi | 电机/执行器：MOSFET 栅极驱动与续流（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（Raspberry Pi CM4 · R04-010） |
| [r04-rpi-api-011.md](./r04-rpi-api-011.md) | API 对照 | rpi | 电池/充电管理：电池电压采样与分压（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：电池电压采样与分压（API 与寄存器）（Raspberry Pi 5 (8GB) · R04-011） |
| [r04-rpi-api-012.md](./r04-rpi-api-012.md) | API 对照 | rpi | 电池/充电管理：充电芯片使能与状态（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：充电芯片使能与状态（API 与寄存器）（Raspberry Pi 4B · R04-012） |
| [r04-rpi-api-013.md](./r04-rpi-api-013.md) | API 对照 | rpi | 电池/充电管理：电量计 I2C 与电压读取（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（Raspberry Pi 3B+ · R04-013） |
| [r04-rpi-api-014.md](./r04-rpi-api-014.md) | API 对照 | rpi | 电池/充电管理：NTC 温度采样（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：NTC 温度采样（API 与寄存器）（Raspberry Pi Zero 2 W · R04-014） |
| [r04-rpi-api-015.md](./r04-rpi-api-015.md) | API 对照 | rpi | 电池/充电管理：欠压与过流保护（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：欠压与过流保护（API 与寄存器）（Raspberry Pi CM4 · R04-015） |
| [r04-rpi-api-016.md](./r04-rpi-api-016.md) | API 对照 | rpi | 电池/充电管理：电池保护板与均衡（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：电池保护板与均衡（API 与寄存器）（Raspberry Pi 5 (8GB) · R04-016） |
| [r04-rpi-api-017.md](./r04-rpi-api-017.md) | API 对照 | rpi | 电池/充电管理：电源路径与 USB 电池切换（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（Raspberry Pi 4B · R04-017） |
| [r04-rpi-api-018.md](./r04-rpi-api-018.md) | API 对照 | rpi | 电池/充电管理：低功耗续航与休眠（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：低功耗续航与休眠（API 与寄存器）（Raspberry Pi 3B+ · R04-018） |
| [r04-rpi-api-019.md](./r04-rpi-api-019.md) | API 对照 | rpi | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）（Raspberry Pi Zero 2 W · R04-019） |
| [r04-rpi-api-020.md](./r04-rpi-api-020.md) | API 对照 | rpi | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（API 与寄存器） | 树莓派 3/4/5/Zero API 对照速查表：外部 ADC 扩展：参考电压与去耦（API 与寄存器）（Raspberry Pi CM4 · R04-020） |
| [r04-rpi-porting-001.md](./r04-rpi-porting-001.md) | 移植/验证 | rpi | 电池/充电管理：欠压与过流保护（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——欠压与过流保护（迁移与回归）（STM32F4 → 树莓派 3/4/5/Zero · R04-001） |
| [r04-rpi-porting-002.md](./r04-rpi-porting-002.md) | 移植/验证 | rpi | 电池/充电管理：电池保护板与均衡（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——电池保护板与均衡（迁移与回归）（ESP32-S3 → 树莓派 3/4/5/Zero · R04-002） |
| [r04-rpi-porting-003.md](./r04-rpi-porting-003.md) | 移植/验证 | rpi | 电池/充电管理：电源路径与 USB 电池切换（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——电源路径与 USB 电池切换（迁移与回归）（ESP32-S3 → 树莓派 3/4/5/Zero · R04-003） |
| [r04-rpi-porting-004.md](./r04-rpi-porting-004.md) | 移植/验证 | rpi | 电池/充电管理：低功耗续航与休眠（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——低功耗续航与休眠（迁移与回归）（ESP32-S3 → 树莓派 3/4/5/Zero · R04-004） |
| [r04-rpi-porting-005.md](./r04-rpi-porting-005.md) | 移植/验证 | rpi | ADC/模拟采样：外部 ADC 扩展：通道分配与输入引脚（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：通道分配与输入引脚（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R04-005） |
| [r04-rpi-porting-006.md](./r04-rpi-porting-006.md) | 移植/验证 | rpi | ADC/模拟采样：外部 ADC 扩展：参考电压与去耦（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：参考电压与去耦（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R04-006） |
| [r04-rpi-porting-007.md](./r04-rpi-porting-007.md) | 移植/验证 | rpi | ADC/模拟采样：外部 ADC 扩展：采样时间与输入阻抗（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：采样时间与输入阻抗（迁移与回归）（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R04-007） |
| [r04-rpi-porting-008.md](./r04-rpi-porting-008.md) | 移植/验证 | rpi | ADC/模拟采样：外部 ADC 扩展：分压采样与量程换算（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：分压采样与量程换算（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R04-008） |
| [r04-rpi-porting-009.md](./r04-rpi-porting-009.md) | 移植/验证 | rpi | ADC/模拟采样：外部 ADC 扩展：多通道扫描与 DMA（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R04-009） |
| [r04-rpi-porting-010.md](./r04-rpi-porting-010.md) | 移植/验证 | rpi | ADC/模拟采样：外部 ADC 扩展：校准与线性化（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：校准与线性化（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R04-010） |
| [r04-rpi-porting-011.md](./r04-rpi-porting-011.md) | 移植/验证 | rpi | ADC/模拟采样：外部 ADC 扩展：噪声滤波与平均值（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：噪声滤波与平均值（迁移与回归）（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R04-011） |
| [r04-rpi-porting-012.md](./r04-rpi-porting-012.md) | 移植/验证 | rpi | ADC/模拟采样：外部 ADC 扩展：过压保护与误差预算（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：过压保护与误差预算（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R04-012） |
| [r04-rpi-porting-013.md](./r04-rpi-porting-013.md) | 移植/验证 | rpi | PWM/定时输出：PWM 定时器与输出通道（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——PWM 定时器与输出通道（迁移与回归）（STM32F4 → 树莓派 3/4/5/Zero · R04-013） |
| [r04-rpi-porting-014.md](./r04-rpi-porting-014.md) | 移植/验证 | rpi | PWM/定时输出：PWM 频率与占空比计算（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——PWM 频率与占空比计算（迁移与回归）（ESP32-S3 → 树莓派 3/4/5/Zero · R04-014） |
| [r04-rpi-porting-015.md](./r04-rpi-porting-015.md) | 移植/验证 | rpi | PWM/定时输出：PWM 互补输出与死区（迁移与回归） | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——PWM 互补输出与死区（迁移与回归）（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R04-015） |

## 相关入口

- [R04 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R04-INDEX-END -->
<!-- R05-INDEX-BEGIN -->

# R05 多平台硬件速查表（无线 / 网络 / 协议）

> 本组 R05 新增 500 张速查表（全部新建，与 R01–R04 不重复，R01–R04 仍保留在上方）；涵盖 5 个细项、7 种表型、8 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R05 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Wi-Fi/802.11（`wifi`） | 62 |
| BLE/蓝牙低功耗（`ble`） | 64 |
| 以太网/LwIP（`ethernet`） | 63 |
| Thread/Zigbee/802.15.4（`thread`） | 63 |
| LoRaWAN/Sub-GHz（`lorawan`） | 62 |
| MQTT/HTTP/应用协议（`mqtt`） | 61 |
| TLS/DTLS/安全连接（`tls`） | 64 |
| TCP/UDP/IP/网络调试（`network`） | 61 |

## R05 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rpi | 150 | 引脚映射 33、外设/寄存器 24、模块接线 16、工具链命令 24、错误码 18、API 对照 20、移植/验证 15 |
| rockchip | 110 | 引脚映射 24、外设/寄存器 18、模块接线 12、工具链命令 18、错误码 13、API 对照 14、移植/验证 11 |
| allwinner | 90 | 引脚映射 20、外设/寄存器 14、模块接线 10、工具链命令 14、错误码 11、API 对照 12、移植/验证 9 |
| other-sbc | 100 | 引脚映射 22、外设/寄存器 16、模块接线 11、工具链命令 16、错误码 12、API 对照 13、移植/验证 10 |
| linux-tools | 50 | 引脚映射 11、外设/寄存器 8、模块接线 6、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |

## 全部 R05 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r05-allwinner-pinout-001.md](./r05-allwinner-pinout-001.md) | 引脚映射 | allwinner | Thread/Zigbee/802.15.4：Thread 网络参数（PAN ID/Channel/Master Key） | 全志 H3/H6/A64/D1 引脚映射速查表：Thread 网络参数（PAN ID/Channel/Master Key）（Allwinner H3（Orange Pi PC/Zero） · R05-001） |
| [r05-allwinner-pinout-002.md](./r05-allwinner-pinout-002.md) | 引脚映射 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN 发送占空比与空中时间 | 全志 H3/H6/A64/D1 引脚映射速查表：LoRaWAN 发送占空比与空中时间（Allwinner H6（Orange Pi 3/One Plus） · R05-002） |
| [r05-allwinner-pinout-003.md](./r05-allwinner-pinout-003.md) | 引脚映射 | allwinner | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | 全志 H3/H6/A64/D1 引脚映射速查表：MQTT Keep Alive 与 PINGREQ（Allwinner A64（Pine64/Orange Pi Win） · R05-003） |
| [r05-allwinner-pinout-004.md](./r05-allwinner-pinout-004.md) | 引脚映射 | allwinner | TLS/DTLS/安全连接：TLS 会话恢复与内存 | 全志 H3/H6/A64/D1 引脚映射速查表：TLS 会话恢复与内存（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-004） |
| [r05-allwinner-pinout-005.md](./r05-allwinner-pinout-005.md) | 引脚映射 | allwinner | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | 全志 H3/H6/A64/D1 引脚映射速查表：TCP Keepalive 与重连（Allwinner H616（Orange Pi Zero 2/3） · R05-005） |
| [r05-allwinner-pinout-006.md](./r05-allwinner-pinout-006.md) | 引脚映射 | allwinner | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | 全志 H3/H6/A64/D1 引脚映射速查表：Wi-Fi 低功耗 Modem-sleep/TWT（Allwinner H3（Orange Pi PC/Zero） · R05-006） |
| [r05-allwinner-pinout-007.md](./r05-allwinner-pinout-007.md) | 引脚映射 | allwinner | BLE/蓝牙低功耗：BLE Beacon/iBeacon | 全志 H3/H6/A64/D1 引脚映射速查表：BLE Beacon/iBeacon（Allwinner H6（Orange Pi 3/One Plus） · R05-007） |
| [r05-allwinner-pinout-008.md](./r05-allwinner-pinout-008.md) | 引脚映射 | allwinner | 以太网/LwIP：W5500 Socket 寄存器与中断 | 全志 H3/H6/A64/D1 引脚映射速查表：W5500 Socket 寄存器与中断（Allwinner A64（Pine64/Orange Pi Win） · R05-008） |
| [r05-allwinner-pinout-009.md](./r05-allwinner-pinout-009.md) | 引脚映射 | allwinner | Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK | 全志 H3/H6/A64/D1 引脚映射速查表：802.15.4 帧格式与 ACK（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-009） |
| [r05-allwinner-pinout-010.md](./r05-allwinner-pinout-010.md) | 引脚映射 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN Class A/B/C 选型 | 全志 H3/H6/A64/D1 引脚映射速查表：LoRaWAN Class A/B/C 选型（Allwinner H616（Orange Pi Zero 2/3） · R05-010） |
| [r05-allwinner-pinout-011.md](./r05-allwinner-pinout-011.md) | 引脚映射 | allwinner | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | 全志 H3/H6/A64/D1 引脚映射速查表：MQTT 网关桥接 BLE/Modbus（Allwinner H3（Orange Pi PC/Zero） · R05-011） |
| [r05-allwinner-pinout-012.md](./r05-allwinner-pinout-012.md) | 引脚映射 | allwinner | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | 全志 H3/H6/A64/D1 引脚映射速查表：TLS 内存/栈占用优化（Allwinner H6（Orange Pi 3/One Plus） · R05-012） |
| [r05-allwinner-pinout-013.md](./r05-allwinner-pinout-013.md) | 引脚映射 | allwinner | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | 全志 H3/H6/A64/D1 引脚映射速查表：代理 HTTP_PROXY 与 TLS（Allwinner A64（Pine64/Orange Pi Win） · R05-013） |
| [r05-allwinner-pinout-014.md](./r05-allwinner-pinout-014.md) | 引脚映射 | allwinner | Wi-Fi/802.11：Wi-Fi 企业级 802.1X（按支持） | 全志 H3/H6/A64/D1 引脚映射速查表：Wi-Fi 企业级 802.1X（按支持）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-014） |
| [r05-allwinner-pinout-015.md](./r05-allwinner-pinout-015.md) | 引脚映射 | allwinner | BLE/蓝牙低功耗：BLE 广播与扫描（GAP） | 全志 H3/H6/A64/D1 引脚映射速查表：BLE 广播与扫描（GAP）（Allwinner H616（Orange Pi Zero 2/3） · R05-015） |
| [r05-allwinner-pinout-016.md](./r05-allwinner-pinout-016.md) | 引脚映射 | allwinner | 以太网/LwIP：PHY 复位与地址（MDIO） | 全志 H3/H6/A64/D1 引脚映射速查表：PHY 复位与地址（MDIO）（Allwinner H3（Orange Pi PC/Zero） · R05-016） |
| [r05-allwinner-pinout-017.md](./r05-allwinner-pinout-017.md) | 引脚映射 | allwinner | Thread/Zigbee/802.15.4：Thread 网络参数（PAN ID/Channel/Master Key） | 全志 H3/H6/A64/D1 引脚映射速查表：Thread 网络参数（PAN ID/Channel/Master Key）（Allwinner H6（Orange Pi 3/One Plus） · R05-017） |
| [r05-allwinner-pinout-018.md](./r05-allwinner-pinout-018.md) | 引脚映射 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN 发送占空比与空中时间 | 全志 H3/H6/A64/D1 引脚映射速查表：LoRaWAN 发送占空比与空中时间（Allwinner A64（Pine64/Orange Pi Win） · R05-018） |
| [r05-allwinner-pinout-019.md](./r05-allwinner-pinout-019.md) | 引脚映射 | allwinner | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | 全志 H3/H6/A64/D1 引脚映射速查表：MQTT Keep Alive 与 PINGREQ（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-019） |
| [r05-allwinner-pinout-020.md](./r05-allwinner-pinout-020.md) | 引脚映射 | allwinner | TLS/DTLS/安全连接：TLS 会话恢复与内存 | 全志 H3/H6/A64/D1 引脚映射速查表：TLS 会话恢复与内存（Allwinner H616（Orange Pi Zero 2/3） · R05-020） |
| [r05-allwinner-periph-001.md](./r05-allwinner-periph-001.md) | 外设/寄存器 | allwinner | BLE/蓝牙低功耗：BLE 连接参数与 MTU | 全志 H3/H6/A64/D1 外设/寄存器速查表：BLE 连接参数与 MTU（Allwinner H6（Orange Pi 3/One Plus） · R05-001） |
| [r05-allwinner-periph-002.md](./r05-allwinner-periph-002.md) | 外设/寄存器 | allwinner | 以太网/LwIP：PHY 链路协商与自协商 | 全志 H3/H6/A64/D1 外设/寄存器速查表：PHY 链路协商与自协商（Allwinner A64（Pine64/Orange Pi Win） · R05-002） |
| [r05-allwinner-periph-003.md](./r05-allwinner-periph-003.md) | 外设/寄存器 | allwinner | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | 全志 H3/H6/A64/D1 外设/寄存器速查表：Thread 入网与 Commissioner（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-003） |
| [r05-allwinner-periph-004.md](./r05-allwinner-periph-004.md) | 外设/寄存器 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | 全志 H3/H6/A64/D1 外设/寄存器速查表：LoRaWAN ADR 与链路预算（Allwinner H616（Orange Pi Zero 2/3） · R05-004） |
| [r05-allwinner-periph-005.md](./r05-allwinner-periph-005.md) | 外设/寄存器 | allwinner | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | 全志 H3/H6/A64/D1 外设/寄存器速查表：MQTT 断线重连与退避（Allwinner H3（Orange Pi PC/Zero） · R05-005） |
| [r05-allwinner-periph-006.md](./r05-allwinner-periph-006.md) | 外设/寄存器 | allwinner | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | 全志 H3/H6/A64/D1 外设/寄存器速查表：DTLS 与 UDP 安全（Allwinner H6（Orange Pi 3/One Plus） · R05-006） |
| [r05-allwinner-periph-007.md](./r05-allwinner-periph-007.md) | 外设/寄存器 | allwinner | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 全志 H3/H6/A64/D1 外设/寄存器速查表：LwIP 内存与 pbuf 调优（Allwinner A64（Pine64/Orange Pi Win） · R05-007） |
| [r05-allwinner-periph-008.md](./r05-allwinner-periph-008.md) | 外设/寄存器 | allwinner | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | 全志 H3/H6/A64/D1 外设/寄存器速查表：Wi-Fi 天线匹配与净空（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-008） |
| [r05-allwinner-periph-009.md](./r05-allwinner-periph-009.md) | 外设/寄存器 | allwinner | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | 全志 H3/H6/A64/D1 外设/寄存器速查表：BLE 网关桥接 MQTT（Allwinner H616（Orange Pi Zero 2/3） · R05-009） |
| [r05-allwinner-periph-010.md](./r05-allwinner-periph-010.md) | 外设/寄存器 | allwinner | 以太网/LwIP：PoE 供电与隔离 | 全志 H3/H6/A64/D1 外设/寄存器速查表：PoE 供电与隔离（Allwinner H3（Orange Pi PC/Zero） · R05-010） |
| [r05-allwinner-periph-011.md](./r05-allwinner-periph-011.md) | 外设/寄存器 | allwinner | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 全志 H3/H6/A64/D1 外设/寄存器速查表：Matter over Thread 配网（Allwinner H6（Orange Pi 3/One Plus） · R05-011） |
| [r05-allwinner-periph-012.md](./r05-allwinner-periph-012.md) | 外设/寄存器 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 全志 H3/H6/A64/D1 外设/寄存器速查表：LoRaWAN 网关/ChirpStack 联调（Allwinner A64（Pine64/Orange Pi Win） · R05-012） |
| [r05-allwinner-periph-013.md](./r05-allwinner-periph-013.md) | 外设/寄存器 | allwinner | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 全志 H3/H6/A64/D1 外设/寄存器速查表：MQTT 主题设计与 QoS 选择（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-013） |
| [r05-allwinner-periph-014.md](./r05-allwinner-periph-014.md) | 外设/寄存器 | allwinner | TLS/DTLS/安全连接：随机数熵源与 RNG | 全志 H3/H6/A64/D1 外设/寄存器速查表：随机数熵源与 RNG（Allwinner H616（Orange Pi Zero 2/3） · R05-014） |
| [r05-allwinner-wiring-001.md](./r05-allwinner-wiring-001.md) | 模块接线 | allwinner | BLE/蓝牙低功耗：BLE 连接参数与 MTU | 全志 H3/H6/A64/D1 模块接线速查表：BLE 连接参数与 MTU（Allwinner A64（Pine64/Orange Pi Win） · R05-001） |
| [r05-allwinner-wiring-002.md](./r05-allwinner-wiring-002.md) | 模块接线 | allwinner | 以太网/LwIP：PHY 链路协商与自协商 | 全志 H3/H6/A64/D1 模块接线速查表：PHY 链路协商与自协商（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-002） |
| [r05-allwinner-wiring-003.md](./r05-allwinner-wiring-003.md) | 模块接线 | allwinner | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | 全志 H3/H6/A64/D1 模块接线速查表：Thread 入网与 Commissioner（Allwinner H616（Orange Pi Zero 2/3） · R05-003） |
| [r05-allwinner-wiring-004.md](./r05-allwinner-wiring-004.md) | 模块接线 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | 全志 H3/H6/A64/D1 模块接线速查表：LoRaWAN ADR 与链路预算（Allwinner H3（Orange Pi PC/Zero） · R05-004） |
| [r05-allwinner-wiring-005.md](./r05-allwinner-wiring-005.md) | 模块接线 | allwinner | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | 全志 H3/H6/A64/D1 模块接线速查表：MQTT 断线重连与退避（Allwinner H6（Orange Pi 3/One Plus） · R05-005） |
| [r05-allwinner-wiring-006.md](./r05-allwinner-wiring-006.md) | 模块接线 | allwinner | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | 全志 H3/H6/A64/D1 模块接线速查表：DTLS 与 UDP 安全（Allwinner A64（Pine64/Orange Pi Win） · R05-006） |
| [r05-allwinner-wiring-007.md](./r05-allwinner-wiring-007.md) | 模块接线 | allwinner | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 全志 H3/H6/A64/D1 模块接线速查表：LwIP 内存与 pbuf 调优（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-007） |
| [r05-allwinner-wiring-008.md](./r05-allwinner-wiring-008.md) | 模块接线 | allwinner | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | 全志 H3/H6/A64/D1 模块接线速查表：Wi-Fi 天线匹配与净空（Allwinner H616（Orange Pi Zero 2/3） · R05-008） |
| [r05-allwinner-wiring-009.md](./r05-allwinner-wiring-009.md) | 模块接线 | allwinner | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | 全志 H3/H6/A64/D1 模块接线速查表：BLE 网关桥接 MQTT（Allwinner H3（Orange Pi PC/Zero） · R05-009） |
| [r05-allwinner-wiring-010.md](./r05-allwinner-wiring-010.md) | 模块接线 | allwinner | 以太网/LwIP：PoE 供电与隔离 | 全志 H3/H6/A64/D1 模块接线速查表：PoE 供电与隔离（Allwinner H6（Orange Pi 3/One Plus） · R05-010） |
| [r05-allwinner-toolchain-001.md](./r05-allwinner-toolchain-001.md) | 工具链命令 | allwinner | LoRaWAN/Sub-GHz：SX1262 寄存器/命令与错误 | 全志 H3/H6/A64/D1 工具链命令速查表：SX1262 寄存器/命令与错误（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-001） |
| [r05-allwinner-toolchain-002.md](./r05-allwinner-toolchain-002.md) | 工具链命令 | allwinner | MQTT/HTTP/应用协议：WebSocket 与即时消息 | 全志 H3/H6/A64/D1 工具链命令速查表：WebSocket 与即时消息（Allwinner H616（Orange Pi Zero 2/3） · R05-002） |
| [r05-allwinner-toolchain-003.md](./r05-allwinner-toolchain-003.md) | 工具链命令 | allwinner | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | 全志 H3/H6/A64/D1 工具链命令速查表：HTTPS OTA 签名与防回滚（Allwinner H3（Orange Pi PC/Zero） · R05-003） |
| [r05-allwinner-toolchain-004.md](./r05-allwinner-toolchain-004.md) | 工具链命令 | allwinner | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | 全志 H3/H6/A64/D1 工具链命令速查表：iperf3 吞吐与丢包（Allwinner H6（Orange Pi 3/One Plus） · R05-004） |
| [r05-allwinner-toolchain-005.md](./r05-allwinner-toolchain-005.md) | 工具链命令 | allwinner | Wi-Fi/802.11：Wi-Fi 共存（BLE/802.15.4） | 全志 H3/H6/A64/D1 工具链命令速查表：Wi-Fi 共存（BLE/802.15.4）（Allwinner A64（Pine64/Orange Pi Win） · R05-005） |
| [r05-allwinner-toolchain-006.md](./r05-allwinner-toolchain-006.md) | 工具链命令 | allwinner | BLE/蓝牙低功耗：BLE Mesh/Thread 共存 | 全志 H3/H6/A64/D1 工具链命令速查表：BLE Mesh/Thread 共存（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-006） |
| [r05-allwinner-toolchain-007.md](./r05-allwinner-toolchain-007.md) | 工具链命令 | allwinner | 以太网/LwIP：以太网抓包与 ARP 排错 | 全志 H3/H6/A64/D1 工具链命令速查表：以太网抓包与 ARP 排错（Allwinner H616（Orange Pi Zero 2/3） · R05-007） |
| [r05-allwinner-toolchain-008.md](./r05-allwinner-toolchain-008.md) | 工具链命令 | allwinner | Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR） | 全志 H3/H6/A64/D1 工具链命令速查表：Thread 边界路由器（OTBR）（Allwinner H3（Orange Pi PC/Zero） · R05-008） |
| [r05-allwinner-toolchain-009.md](./r05-allwinner-toolchain-009.md) | 工具链命令 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN 频段与信道计划 | 全志 H3/H6/A64/D1 工具链命令速查表：LoRaWAN 频段与信道计划（Allwinner H6（Orange Pi 3/One Plus） · R05-009） |
| [r05-allwinner-toolchain-010.md](./r05-allwinner-toolchain-010.md) | 工具链命令 | allwinner | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | 全志 H3/H6/A64/D1 工具链命令速查表：MQTT SUBSCRIBE 与主题通配符（Allwinner A64（Pine64/Orange Pi Win） · R05-010） |
| [r05-allwinner-toolchain-011.md](./r05-allwinner-toolchain-011.md) | 工具链命令 | allwinner | TLS/DTLS/安全连接：SNI 与主机名校验 | 全志 H3/H6/A64/D1 工具链命令速查表：SNI 与主机名校验（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-011） |
| [r05-allwinner-toolchain-012.md](./r05-allwinner-toolchain-012.md) | 工具链命令 | allwinner | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | 全志 H3/H6/A64/D1 工具链命令速查表：ICMP ping 与连通性（Allwinner H616（Orange Pi Zero 2/3） · R05-012） |
| [r05-allwinner-toolchain-013.md](./r05-allwinner-toolchain-013.md) | 工具链命令 | allwinner | Wi-Fi/802.11：ESP-NOW 点对点 | 全志 H3/H6/A64/D1 工具链命令速查表：ESP-NOW 点对点（Allwinner H3（Orange Pi PC/Zero） · R05-013） |
| [r05-allwinner-toolchain-014.md](./r05-allwinner-toolchain-014.md) | 工具链命令 | allwinner | BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY | 全志 H3/H6/A64/D1 工具链命令速查表：BLE 2M PHY 与 Coded PHY（Allwinner H6（Orange Pi 3/One Plus） · R05-014） |
| [r05-allwinner-error-001.md](./r05-allwinner-error-001.md) | 错误码 | allwinner | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | 全志 H3/H6/A64/D1 错误码速查表：TLS 1.2/1.3 握手与证书链（Allwinner H616（Orange Pi Zero 2/3） · R05-001） |
| [r05-allwinner-error-002.md](./r05-allwinner-error-002.md) | 错误码 | allwinner | TCP/UDP/IP/网络调试：UDP 广播与单播 | 全志 H3/H6/A64/D1 错误码速查表：UDP 广播与单播（Allwinner H3（Orange Pi PC/Zero） · R05-002） |
| [r05-allwinner-error-003.md](./r05-allwinner-error-003.md) | 错误码 | allwinner | Wi-Fi/802.11：Wi-Fi 信道与 20/40 MHz 带宽 | 全志 H3/H6/A64/D1 错误码速查表：Wi-Fi 信道与 20/40 MHz 带宽（Allwinner H6（Orange Pi 3/One Plus） · R05-003） |
| [r05-allwinner-error-004.md](./r05-allwinner-error-004.md) | 错误码 | allwinner | BLE/蓝牙低功耗：BLE Notify/Indicate 通知 | 全志 H3/H6/A64/D1 错误码速查表：BLE Notify/Indicate 通知（Allwinner A64（Pine64/Orange Pi Win） · R05-004） |
| [r05-allwinner-error-005.md](./r05-allwinner-error-005.md) | 错误码 | allwinner | 以太网/LwIP：LwIP DHCP 客户端 | 全志 H3/H6/A64/D1 错误码速查表：LwIP DHCP 客户端（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-005） |
| [r05-allwinner-error-006.md](./r05-allwinner-error-006.md) | 错误码 | allwinner | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | 全志 H3/H6/A64/D1 错误码速查表：Thread IPv6 地址与 SRP（Allwinner H616（Orange Pi Zero 2/3） · R05-006） |
| [r05-allwinner-error-007.md](./r05-allwinner-error-007.md) | 错误码 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN 确认帧 ACK 与重传 | 全志 H3/H6/A64/D1 错误码速查表：LoRaWAN 确认帧 ACK 与重传（Allwinner H3（Orange Pi PC/Zero） · R05-007） |
| [r05-allwinner-error-008.md](./r05-allwinner-error-008.md) | 错误码 | allwinner | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | 全志 H3/H6/A64/D1 错误码速查表：MQTT 客户端 ID 冲突（Allwinner H6（Orange Pi 3/One Plus） · R05-008） |
| [r05-allwinner-error-009.md](./r05-allwinner-error-009.md) | 错误码 | allwinner | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | 全志 H3/H6/A64/D1 错误码速查表：AT 模组 SSL 配置（AT+CIPSSL）（Allwinner A64（Pine64/Orange Pi Win） · R05-009） |
| [r05-allwinner-error-010.md](./r05-allwinner-error-010.md) | 错误码 | allwinner | TCP/UDP/IP/网络调试：路由与默认网关 | 全志 H3/H6/A64/D1 错误码速查表：路由与默认网关（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-010） |
| [r05-allwinner-error-011.md](./r05-allwinner-error-011.md) | 错误码 | allwinner | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | 全志 H3/H6/A64/D1 错误码速查表：Wi-Fi WPA2/WPA3 认证（Allwinner H616（Orange Pi Zero 2/3） · R05-011） |
| [r05-allwinner-api-001.md](./r05-allwinner-api-001.md) | API 对照 | allwinner | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | 全志 H3/H6/A64/D1 API 对照速查表：双向认证 mTLS 客户端证书（Allwinner H3（Orange Pi PC/Zero） · R05-001） |
| [r05-allwinner-api-002.md](./r05-allwinner-api-002.md) | API 对照 | allwinner | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | 全志 H3/H6/A64/D1 API 对照速查表：Socket 非阻塞与超时（Allwinner H6（Orange Pi 3/One Plus） · R05-002） |
| [r05-allwinner-api-003.md](./r05-allwinner-api-003.md) | API 对照 | allwinner | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | 全志 H3/H6/A64/D1 API 对照速查表：Wi-Fi 漫游与 RSSI 门限（Allwinner A64（Pine64/Orange Pi Win） · R05-003） |
| [r05-allwinner-api-004.md](./r05-allwinner-api-004.md) | API 对照 | allwinner | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | 全志 H3/H6/A64/D1 API 对照速查表：BLE 广播数据格式（AD Structure）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-004） |
| [r05-allwinner-api-005.md](./r05-allwinner-api-005.md) | API 对照 | allwinner | 以太网/LwIP：SPI 以太网 W5500 接线 | 全志 H3/H6/A64/D1 API 对照速查表：SPI 以太网 W5500 接线（Allwinner H616（Orange Pi Zero 2/3） · R05-005） |
| [r05-allwinner-api-006.md](./r05-allwinner-api-006.md) | API 对照 | allwinner | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | 全志 H3/H6/A64/D1 API 对照速查表：802.15.4 信道与发射功率（Allwinner H3（Orange Pi PC/Zero） · R05-006） |
| [r05-allwinner-api-007.md](./r05-allwinner-api-007.md) | API 对照 | allwinner | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | 全志 H3/H6/A64/D1 API 对照速查表：LoRa 点对点/中继（Allwinner H6（Orange Pi 3/One Plus） · R05-007） |
| [r05-allwinner-api-008.md](./r05-allwinner-api-008.md) | API 对照 | allwinner | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | 全志 H3/H6/A64/D1 API 对照速查表：AT 模组 MQTT 指令（Allwinner A64（Pine64/Orange Pi Win） · R05-008） |
| [r05-allwinner-api-009.md](./r05-allwinner-api-009.md) | API 对照 | allwinner | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | 全志 H3/H6/A64/D1 API 对照速查表：TLS 抓包与密钥日志（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R05-009） |
| [r05-allwinner-api-010.md](./r05-allwinner-api-010.md) | API 对照 | allwinner | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | 全志 H3/H6/A64/D1 API 对照速查表：网络命名空间/容器网络（Allwinner H616（Orange Pi Zero 2/3） · R05-010） |
| [r05-allwinner-api-011.md](./r05-allwinner-api-011.md) | API 对照 | allwinner | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | 全志 H3/H6/A64/D1 API 对照速查表：Wi-Fi OTA 下载与校验（Allwinner H3（Orange Pi PC/Zero） · R05-011） |
| [r05-allwinner-api-012.md](./r05-allwinner-api-012.md) | API 对照 | allwinner | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | 全志 H3/H6/A64/D1 API 对照速查表：BLE 抓包（Sniffer/btmon）（Allwinner H6（Orange Pi 3/One Plus） · R05-012） |
| [r05-allwinner-porting-001.md](./r05-allwinner-porting-001.md) | 移植/验证 | allwinner | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——Thread 入网与 Commissioner（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R05-001） |
| [r05-allwinner-porting-002.md](./r05-allwinner-porting-002.md) | 移植/验证 | allwinner | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——LoRaWAN ADR 与链路预算（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R05-002） |
| [r05-allwinner-porting-003.md](./r05-allwinner-porting-003.md) | 移植/验证 | allwinner | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——MQTT 断线重连与退避（ESP32-S3 → 全志 H3/H6/A64/D1 · R05-003） |
| [r05-allwinner-porting-004.md](./r05-allwinner-porting-004.md) | 移植/验证 | allwinner | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——DTLS 与 UDP 安全（STM32F4 → 全志 H3/H6/A64/D1 · R05-004） |
| [r05-allwinner-porting-005.md](./r05-allwinner-porting-005.md) | 移植/验证 | allwinner | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——LwIP 内存与 pbuf 调优（ESP32-S3 → 全志 H3/H6/A64/D1 · R05-005） |
| [r05-allwinner-porting-006.md](./r05-allwinner-porting-006.md) | 移植/验证 | allwinner | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——Wi-Fi 天线匹配与净空（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R05-006） |
| [r05-allwinner-porting-007.md](./r05-allwinner-porting-007.md) | 移植/验证 | allwinner | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | 全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——BLE 网关桥接 MQTT（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R05-007） |
| [r05-allwinner-porting-008.md](./r05-allwinner-porting-008.md) | 移植/验证 | allwinner | 以太网/LwIP：PoE 供电与隔离 | 全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——PoE 供电与隔离（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R05-008） |
| [r05-allwinner-porting-009.md](./r05-allwinner-porting-009.md) | 移植/验证 | allwinner | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——Matter over Thread 配网（STM32F4 → 全志 H3/H6/A64/D1 · R05-009） |
| [r05-linux-tools-pinout-001.md](./r05-linux-tools-pinout-001.md) | 引脚映射 | linux-tools | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | Linux pinmux/设备树/工具 引脚映射速查表：Wi-Fi OTA 下载与校验（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-001） |
| [r05-linux-tools-pinout-002.md](./r05-linux-tools-pinout-002.md) | 引脚映射 | linux-tools | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | Linux pinmux/设备树/工具 引脚映射速查表：BLE 抓包（Sniffer/btmon）（Linux 6.6 LTS（sysfs GPIO 弃用） · R05-002） |
| [r05-linux-tools-pinout-003.md](./r05-linux-tools-pinout-003.md) | 引脚映射 | linux-tools | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | Linux pinmux/设备树/工具 引脚映射速查表：以太网 RMII/MII 引脚与时钟（Raspberry Pi pinctrl/raspi-utils · R05-003） |
| [r05-linux-tools-pinout-004.md](./r05-linux-tools-pinout-004.md) | 引脚映射 | linux-tools | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | Linux pinmux/设备树/工具 引脚映射速查表：Thread 节点角色（Leader/Router/Child）（Device Tree Compiler（dtc 1.7.x） · R05-004） |
| [r05-linux-tools-pinout-005.md](./r05-linux-tools-pinout-005.md) | 引脚映射 | linux-tools | LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率 | Linux pinmux/设备树/工具 引脚映射速查表：LoRaWAN 扩频因子 SF/带宽/编码率（Linux pwm/pinctrl/watchdog 子系统 · R05-005） |
| [r05-linux-tools-pinout-006.md](./r05-linux-tools-pinout-006.md) | 引脚映射 | linux-tools | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | Linux pinmux/设备树/工具 引脚映射速查表：MQTT 遗嘱消息与 Retain（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-006） |
| [r05-linux-tools-pinout-007.md](./r05-linux-tools-pinout-007.md) | 引脚映射 | linux-tools | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | Linux pinmux/设备树/工具 引脚映射速查表：双向认证 mTLS 客户端证书（Linux 6.6 LTS（sysfs GPIO 弃用） · R05-007） |
| [r05-linux-tools-pinout-008.md](./r05-linux-tools-pinout-008.md) | 引脚映射 | linux-tools | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | Linux pinmux/设备树/工具 引脚映射速查表：Socket 非阻塞与超时（Raspberry Pi pinctrl/raspi-utils · R05-008） |
| [r05-linux-tools-pinout-009.md](./r05-linux-tools-pinout-009.md) | 引脚映射 | linux-tools | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | Linux pinmux/设备树/工具 引脚映射速查表：Wi-Fi 漫游与 RSSI 门限（Device Tree Compiler（dtc 1.7.x） · R05-009） |
| [r05-linux-tools-pinout-010.md](./r05-linux-tools-pinout-010.md) | 引脚映射 | linux-tools | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | Linux pinmux/设备树/工具 引脚映射速查表：BLE 广播数据格式（AD Structure）（Linux pwm/pinctrl/watchdog 子系统 · R05-010） |
| [r05-linux-tools-pinout-011.md](./r05-linux-tools-pinout-011.md) | 引脚映射 | linux-tools | 以太网/LwIP：SPI 以太网 W5500 接线 | Linux pinmux/设备树/工具 引脚映射速查表：SPI 以太网 W5500 接线（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-011） |
| [r05-linux-tools-periph-001.md](./r05-linux-tools-periph-001.md) | 外设/寄存器 | linux-tools | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | Linux pinmux/设备树/工具 外设/寄存器速查表：BLE 低功耗连接间隔（Linux 6.6 LTS（sysfs GPIO 弃用） · R05-001） |
| [r05-linux-tools-periph-002.md](./r05-linux-tools-periph-002.md) | 外设/寄存器 | linux-tools | 以太网/LwIP：以太网吞吐与丢包测试 | Linux pinmux/设备树/工具 外设/寄存器速查表：以太网吞吐与丢包测试（Raspberry Pi pinctrl/raspi-utils · R05-002） |
| [r05-linux-tools-periph-003.md](./r05-linux-tools-periph-003.md) | 外设/寄存器 | linux-tools | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | Linux pinmux/设备树/工具 外设/寄存器速查表：Thread 抓包（802.15.4 Sniffer）（Device Tree Compiler（dtc 1.7.x） · R05-003） |
| [r05-linux-tools-periph-004.md](./r05-linux-tools-periph-004.md) | 外设/寄存器 | linux-tools | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | Linux pinmux/设备树/工具 外设/寄存器速查表：LoRa 干扰与信道扫描（Linux pwm/pinctrl/watchdog 子系统 · R05-004） |
| [r05-linux-tools-periph-005.md](./r05-linux-tools-periph-005.md) | 外设/寄存器 | linux-tools | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | Linux pinmux/设备树/工具 外设/寄存器速查表：MQTT 吞吐与内存预算（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-005） |
| [r05-linux-tools-periph-006.md](./r05-linux-tools-periph-006.md) | 外设/寄存器 | linux-tools | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | Linux pinmux/设备树/工具 外设/寄存器速查表：TLS 1.2/1.3 握手与证书链（Linux 6.6 LTS（sysfs GPIO 弃用） · R05-006） |
| [r05-linux-tools-periph-007.md](./r05-linux-tools-periph-007.md) | 外设/寄存器 | linux-tools | TCP/UDP/IP/网络调试：UDP 广播与单播 | Linux pinmux/设备树/工具 外设/寄存器速查表：UDP 广播与单播（Raspberry Pi pinctrl/raspi-utils · R05-007） |
| [r05-linux-tools-periph-008.md](./r05-linux-tools-periph-008.md) | 外设/寄存器 | linux-tools | Wi-Fi/802.11：Wi-Fi 信道与 20/40 MHz 带宽 | Linux pinmux/设备树/工具 外设/寄存器速查表：Wi-Fi 信道与 20/40 MHz 带宽（Device Tree Compiler（dtc 1.7.x） · R05-008） |
| [r05-linux-tools-wiring-001.md](./r05-linux-tools-wiring-001.md) | 模块接线 | linux-tools | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | Linux pinmux/设备树/工具 模块接线速查表：BLE 安全连接 LE Secure Connections（Raspberry Pi pinctrl/raspi-utils · R05-001） |
| [r05-linux-tools-wiring-002.md](./r05-linux-tools-wiring-002.md) | 模块接线 | linux-tools | 以太网/LwIP：LwIP UDP 与广播 | Linux pinmux/设备树/工具 模块接线速查表：LwIP UDP 与广播（Device Tree Compiler（dtc 1.7.x） · R05-002） |
| [r05-linux-tools-wiring-003.md](./r05-linux-tools-wiring-003.md) | 模块接线 | linux-tools | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | Linux pinmux/设备树/工具 模块接线速查表：Zigbee 协调器与路由（Linux pwm/pinctrl/watchdog 子系统 · R05-003） |
| [r05-linux-tools-wiring-004.md](./r05-linux-tools-wiring-004.md) | 模块接线 | linux-tools | LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位 | Linux pinmux/设备树/工具 模块接线速查表：SX1262 SPI 接线与复位（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-004） |
| [r05-linux-tools-wiring-005.md](./r05-linux-tools-wiring-005.md) | 模块接线 | linux-tools | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | Linux pinmux/设备树/工具 模块接线速查表：CoAP 请求/响应与 Observe（Linux 6.6 LTS（sysfs GPIO 弃用） · R05-005） |
| [r05-linux-tools-wiring-006.md](./r05-linux-tools-wiring-006.md) | 模块接线 | linux-tools | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | Linux pinmux/设备树/工具 模块接线速查表：MQTT over TLS 端口 8883（Raspberry Pi pinctrl/raspi-utils · R05-006） |
| [r05-linux-tools-toolchain-001.md](./r05-linux-tools-toolchain-001.md) | 工具链命令 | linux-tools | MQTT/HTTP/应用协议：MQTT over TLS 与 8883 | Linux pinmux/设备树/工具 工具链命令速查表：MQTT over TLS 与 8883（Device Tree Compiler（dtc 1.7.x） · R05-001） |
| [r05-linux-tools-toolchain-002.md](./r05-linux-tools-toolchain-002.md) | 工具链命令 | linux-tools | TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号） | Linux pinmux/设备树/工具 工具链命令速查表：PSA Crypto/硬件加密加速（按型号）（Linux pwm/pinctrl/watchdog 子系统 · R05-002） |
| [r05-linux-tools-toolchain-003.md](./r05-linux-tools-toolchain-003.md) | 工具链命令 | linux-tools | TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark | Linux pinmux/设备树/工具 工具链命令速查表：网络抓包 tcpdump/Wireshark（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-003） |
| [r05-linux-tools-toolchain-004.md](./r05-linux-tools-toolchain-004.md) | 工具链命令 | linux-tools | Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择 | Linux pinmux/设备树/工具 工具链命令速查表：Wi-Fi 2.4 GHz 频段选择（Linux 6.6 LTS（sysfs GPIO 弃用） · R05-004） |
| [r05-linux-tools-toolchain-005.md](./r05-linux-tools-toolchain-005.md) | 工具链命令 | linux-tools | BLE/蓝牙低功耗：BLE OTA/DFU | Linux pinmux/设备树/工具 工具链命令速查表：BLE OTA/DFU（Raspberry Pi pinctrl/raspi-utils · R05-005） |
| [r05-linux-tools-toolchain-006.md](./r05-linux-tools-toolchain-006.md) | 工具链命令 | linux-tools | 以太网/LwIP：以太网变压器与 RJ45 接线 | Linux pinmux/设备树/工具 工具链命令速查表：以太网变压器与 RJ45 接线（Device Tree Compiler（dtc 1.7.x） · R05-006） |
| [r05-linux-tools-toolchain-007.md](./r05-linux-tools-toolchain-007.md) | 工具链命令 | linux-tools | Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存 | Linux pinmux/设备树/工具 工具链命令速查表：Thread 与 Wi-Fi 共存（Linux pwm/pinctrl/watchdog 子系统 · R05-007） |
| [r05-linux-tools-toolchain-008.md](./r05-linux-tools-toolchain-008.md) | 工具链命令 | linux-tools | LoRaWAN/Sub-GHz：LoRa 低功耗测量与电池寿命 | Linux pinmux/设备树/工具 工具链命令速查表：LoRa 低功耗测量与电池寿命（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-008） |
| [r05-linux-tools-error-001.md](./r05-linux-tools-error-001.md) | 错误码 | linux-tools | Thread/Zigbee/802.15.4：Zigbee 应用层 ZCL 簇 | Linux pinmux/设备树/工具 错误码速查表：Zigbee 应用层 ZCL 簇（Linux pwm/pinctrl/watchdog 子系统 · R05-001） |
| [r05-linux-tools-error-002.md](./r05-linux-tools-error-002.md) | 错误码 | linux-tools | LoRaWAN/Sub-GHz：SX1262 寄存器/命令与错误 | Linux pinmux/设备树/工具 错误码速查表：SX1262 寄存器/命令与错误（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-002） |
| [r05-linux-tools-error-003.md](./r05-linux-tools-error-003.md) | 错误码 | linux-tools | MQTT/HTTP/应用协议：WebSocket 与即时消息 | Linux pinmux/设备树/工具 错误码速查表：WebSocket 与即时消息（Linux 6.6 LTS（sysfs GPIO 弃用） · R05-003） |
| [r05-linux-tools-error-004.md](./r05-linux-tools-error-004.md) | 错误码 | linux-tools | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | Linux pinmux/设备树/工具 错误码速查表：HTTPS OTA 签名与防回滚（Raspberry Pi pinctrl/raspi-utils · R05-004） |
| [r05-linux-tools-error-005.md](./r05-linux-tools-error-005.md) | 错误码 | linux-tools | TCP/UDP/IP/网络调试：iperf3 吞吐与丢包 | Linux pinmux/设备树/工具 错误码速查表：iperf3 吞吐与丢包（Device Tree Compiler（dtc 1.7.x） · R05-005） |
| [r05-linux-tools-error-006.md](./r05-linux-tools-error-006.md) | 错误码 | linux-tools | Wi-Fi/802.11：Wi-Fi 共存（BLE/802.15.4） | Linux pinmux/设备树/工具 错误码速查表：Wi-Fi 共存（BLE/802.15.4）（Linux pwm/pinctrl/watchdog 子系统 · R05-006） |
| [r05-linux-tools-api-001.md](./r05-linux-tools-api-001.md) | API 对照 | linux-tools | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | Linux pinmux/设备树/工具 API 对照速查表：以太网 RMII/MII 引脚与时钟（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-001） |
| [r05-linux-tools-api-002.md](./r05-linux-tools-api-002.md) | API 对照 | linux-tools | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | Linux pinmux/设备树/工具 API 对照速查表：Thread 节点角色（Leader/Router/Child）（Linux 6.6 LTS（sysfs GPIO 弃用） · R05-002） |
| [r05-linux-tools-api-003.md](./r05-linux-tools-api-003.md) | API 对照 | linux-tools | LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率 | Linux pinmux/设备树/工具 API 对照速查表：LoRaWAN 扩频因子 SF/带宽/编码率（Raspberry Pi pinctrl/raspi-utils · R05-003） |
| [r05-linux-tools-api-004.md](./r05-linux-tools-api-004.md) | API 对照 | linux-tools | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | Linux pinmux/设备树/工具 API 对照速查表：MQTT 遗嘱消息与 Retain（Device Tree Compiler（dtc 1.7.x） · R05-004） |
| [r05-linux-tools-api-005.md](./r05-linux-tools-api-005.md) | API 对照 | linux-tools | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | Linux pinmux/设备树/工具 API 对照速查表：双向认证 mTLS 客户端证书（Linux pwm/pinctrl/watchdog 子系统 · R05-005） |
| [r05-linux-tools-api-006.md](./r05-linux-tools-api-006.md) | API 对照 | linux-tools | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | Linux pinmux/设备树/工具 API 对照速查表：Socket 非阻塞与超时（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-006） |
| [r05-linux-tools-porting-001.md](./r05-linux-tools-porting-001.md) | 移植/验证 | linux-tools | TCP/UDP/IP/网络调试：DNS 解析与缓存 | Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——DNS 解析与缓存（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R05-001） |
| [r05-linux-tools-porting-002.md](./r05-linux-tools-porting-002.md) | 移植/验证 | linux-tools | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——Wi-Fi 配网（SoftAP/BLE/按键）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R05-002） |
| [r05-linux-tools-porting-003.md](./r05-linux-tools-porting-003.md) | 移植/验证 | linux-tools | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——BLE 安全连接 LE Secure Connections（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R05-003） |
| [r05-linux-tools-porting-004.md](./r05-linux-tools-porting-004.md) | 移植/验证 | linux-tools | 以太网/LwIP：LwIP UDP 与广播 | Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——LwIP UDP 与广播（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 · R05-004） |
| [r05-linux-tools-porting-005.md](./r05-linux-tools-porting-005.md) | 移植/验证 | linux-tools | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——Zigbee 协调器与路由（ESP32-S3 → Linux pinmux/设备树/工具 · R05-005） |
| [r05-other-sbc-pinout-001.md](./r05-other-sbc-pinout-001.md) | 引脚映射 | other-sbc | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：双向认证 mTLS 客户端证书（BeagleBone Black（AM335x） · R05-001） |
| [r05-other-sbc-pinout-002.md](./r05-other-sbc-pinout-002.md) | 引脚映射 | other-sbc | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Socket 非阻塞与超时（NVIDIA Jetson Nano/Orin Nano · R05-002） |
| [r05-other-sbc-pinout-003.md](./r05-other-sbc-pinout-003.md) | 引脚映射 | other-sbc | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Wi-Fi 漫游与 RSSI 门限（Orange Pi Zero 3/Orange Pi 3B · R05-003） |
| [r05-other-sbc-pinout-004.md](./r05-other-sbc-pinout-004.md) | 引脚映射 | other-sbc | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BLE 广播数据格式（AD Structure）（NanoPi NEO3/R6S · R05-004） |
| [r05-other-sbc-pinout-005.md](./r05-other-sbc-pinout-005.md) | 引脚映射 | other-sbc | 以太网/LwIP：SPI 以太网 W5500 接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 以太网 W5500 接线（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-005） |
| [r05-other-sbc-pinout-006.md](./r05-other-sbc-pinout-006.md) | 引脚映射 | other-sbc | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：802.15.4 信道与发射功率（BeagleBone Black（AM335x） · R05-006） |
| [r05-other-sbc-pinout-007.md](./r05-other-sbc-pinout-007.md) | 引脚映射 | other-sbc | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：LoRa 点对点/中继（NVIDIA Jetson Nano/Orin Nano · R05-007） |
| [r05-other-sbc-pinout-008.md](./r05-other-sbc-pinout-008.md) | 引脚映射 | other-sbc | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：AT 模组 MQTT 指令（Orange Pi Zero 3/Orange Pi 3B · R05-008） |
| [r05-other-sbc-pinout-009.md](./r05-other-sbc-pinout-009.md) | 引脚映射 | other-sbc | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：TLS 抓包与密钥日志（NanoPi NEO3/R6S · R05-009） |
| [r05-other-sbc-pinout-010.md](./r05-other-sbc-pinout-010.md) | 引脚映射 | other-sbc | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：网络命名空间/容器网络（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-010） |
| [r05-other-sbc-pinout-011.md](./r05-other-sbc-pinout-011.md) | 引脚映射 | other-sbc | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Wi-Fi OTA 下载与校验（BeagleBone Black（AM335x） · R05-011） |
| [r05-other-sbc-pinout-012.md](./r05-other-sbc-pinout-012.md) | 引脚映射 | other-sbc | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BLE 抓包（Sniffer/btmon）（NVIDIA Jetson Nano/Orin Nano · R05-012） |
| [r05-other-sbc-pinout-013.md](./r05-other-sbc-pinout-013.md) | 引脚映射 | other-sbc | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：以太网 RMII/MII 引脚与时钟（Orange Pi Zero 3/Orange Pi 3B · R05-013） |
| [r05-other-sbc-pinout-014.md](./r05-other-sbc-pinout-014.md) | 引脚映射 | other-sbc | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Thread 节点角色（Leader/Router/Child）（NanoPi NEO3/R6S · R05-014） |
| [r05-other-sbc-pinout-015.md](./r05-other-sbc-pinout-015.md) | 引脚映射 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：LoRaWAN 扩频因子 SF/带宽/编码率（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-015） |
| [r05-other-sbc-pinout-016.md](./r05-other-sbc-pinout-016.md) | 引脚映射 | other-sbc | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：MQTT 遗嘱消息与 Retain（BeagleBone Black（AM335x） · R05-016） |
| [r05-other-sbc-pinout-017.md](./r05-other-sbc-pinout-017.md) | 引脚映射 | other-sbc | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：双向认证 mTLS 客户端证书（NVIDIA Jetson Nano/Orin Nano · R05-017） |
| [r05-other-sbc-pinout-018.md](./r05-other-sbc-pinout-018.md) | 引脚映射 | other-sbc | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Socket 非阻塞与超时（Orange Pi Zero 3/Orange Pi 3B · R05-018） |
| [r05-other-sbc-pinout-019.md](./r05-other-sbc-pinout-019.md) | 引脚映射 | other-sbc | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Wi-Fi 漫游与 RSSI 门限（NanoPi NEO3/R6S · R05-019） |
| [r05-other-sbc-pinout-020.md](./r05-other-sbc-pinout-020.md) | 引脚映射 | other-sbc | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BLE 广播数据格式（AD Structure）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-020） |
| [r05-other-sbc-pinout-021.md](./r05-other-sbc-pinout-021.md) | 引脚映射 | other-sbc | 以太网/LwIP：SPI 以太网 W5500 接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：SPI 以太网 W5500 接线（BeagleBone Black（AM335x） · R05-021） |
| [r05-other-sbc-pinout-022.md](./r05-other-sbc-pinout-022.md) | 引脚映射 | other-sbc | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：802.15.4 信道与发射功率（NVIDIA Jetson Nano/Orin Nano · R05-022） |
| [r05-other-sbc-periph-001.md](./r05-other-sbc-periph-001.md) | 外设/寄存器 | other-sbc | MQTT/HTTP/应用协议：MQTT 遗嘱消息与 Retain | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：MQTT 遗嘱消息与 Retain（NVIDIA Jetson Nano/Orin Nano · R05-001） |
| [r05-other-sbc-periph-002.md](./r05-other-sbc-periph-002.md) | 外设/寄存器 | other-sbc | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：双向认证 mTLS 客户端证书（Orange Pi Zero 3/Orange Pi 3B · R05-002） |
| [r05-other-sbc-periph-003.md](./r05-other-sbc-periph-003.md) | 外设/寄存器 | other-sbc | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：Socket 非阻塞与超时（NanoPi NEO3/R6S · R05-003） |
| [r05-other-sbc-periph-004.md](./r05-other-sbc-periph-004.md) | 外设/寄存器 | other-sbc | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：Wi-Fi 漫游与 RSSI 门限（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-004） |
| [r05-other-sbc-periph-005.md](./r05-other-sbc-periph-005.md) | 外设/寄存器 | other-sbc | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：BLE 广播数据格式（AD Structure）（BeagleBone Black（AM335x） · R05-005） |
| [r05-other-sbc-periph-006.md](./r05-other-sbc-periph-006.md) | 外设/寄存器 | other-sbc | 以太网/LwIP：SPI 以太网 W5500 接线 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 以太网 W5500 接线（NVIDIA Jetson Nano/Orin Nano · R05-006） |
| [r05-other-sbc-periph-007.md](./r05-other-sbc-periph-007.md) | 外设/寄存器 | other-sbc | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：802.15.4 信道与发射功率（Orange Pi Zero 3/Orange Pi 3B · R05-007） |
| [r05-other-sbc-periph-008.md](./r05-other-sbc-periph-008.md) | 外设/寄存器 | other-sbc | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：LoRa 点对点/中继（NanoPi NEO3/R6S · R05-008） |
| [r05-other-sbc-periph-009.md](./r05-other-sbc-periph-009.md) | 外设/寄存器 | other-sbc | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：AT 模组 MQTT 指令（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-009） |
| [r05-other-sbc-periph-010.md](./r05-other-sbc-periph-010.md) | 外设/寄存器 | other-sbc | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：TLS 抓包与密钥日志（BeagleBone Black（AM335x） · R05-010） |
| [r05-other-sbc-periph-011.md](./r05-other-sbc-periph-011.md) | 外设/寄存器 | other-sbc | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：网络命名空间/容器网络（NVIDIA Jetson Nano/Orin Nano · R05-011） |
| [r05-other-sbc-periph-012.md](./r05-other-sbc-periph-012.md) | 外设/寄存器 | other-sbc | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：Wi-Fi OTA 下载与校验（Orange Pi Zero 3/Orange Pi 3B · R05-012） |
| [r05-other-sbc-periph-013.md](./r05-other-sbc-periph-013.md) | 外设/寄存器 | other-sbc | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：BLE 抓包（Sniffer/btmon）（NanoPi NEO3/R6S · R05-013） |
| [r05-other-sbc-periph-014.md](./r05-other-sbc-periph-014.md) | 外设/寄存器 | other-sbc | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：以太网 RMII/MII 引脚与时钟（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-014） |
| [r05-other-sbc-periph-015.md](./r05-other-sbc-periph-015.md) | 外设/寄存器 | other-sbc | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：Thread 节点角色（Leader/Router/Child）（BeagleBone Black（AM335x） · R05-015） |
| [r05-other-sbc-periph-016.md](./r05-other-sbc-periph-016.md) | 外设/寄存器 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：LoRaWAN 扩频因子 SF/带宽/编码率（NVIDIA Jetson Nano/Orin Nano · R05-016） |
| [r05-other-sbc-wiring-001.md](./r05-other-sbc-wiring-001.md) | 模块接线 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN 频段与信道计划 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：LoRaWAN 频段与信道计划（Orange Pi Zero 3/Orange Pi 3B · R05-001） |
| [r05-other-sbc-wiring-002.md](./r05-other-sbc-wiring-002.md) | 模块接线 | other-sbc | MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：MQTT SUBSCRIBE 与主题通配符（NanoPi NEO3/R6S · R05-002） |
| [r05-other-sbc-wiring-003.md](./r05-other-sbc-wiring-003.md) | 模块接线 | other-sbc | TLS/DTLS/安全连接：SNI 与主机名校验 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：SNI 与主机名校验（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-003） |
| [r05-other-sbc-wiring-004.md](./r05-other-sbc-wiring-004.md) | 模块接线 | other-sbc | TCP/UDP/IP/网络调试：ICMP ping 与连通性 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：ICMP ping 与连通性（BeagleBone Black（AM335x） · R05-004） |
| [r05-other-sbc-wiring-005.md](./r05-other-sbc-wiring-005.md) | 模块接线 | other-sbc | Wi-Fi/802.11：ESP-NOW 点对点 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：ESP-NOW 点对点（NVIDIA Jetson Nano/Orin Nano · R05-005） |
| [r05-other-sbc-wiring-006.md](./r05-other-sbc-wiring-006.md) | 模块接线 | other-sbc | BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：BLE 2M PHY 与 Coded PHY（Orange Pi Zero 3/Orange Pi 3B · R05-006） |
| [r05-other-sbc-wiring-007.md](./r05-other-sbc-wiring-007.md) | 模块接线 | other-sbc | 以太网/LwIP：以太网 DMA 描述符与缓冲 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：以太网 DMA 描述符与缓冲（NanoPi NEO3/R6S · R05-007） |
| [r05-other-sbc-wiring-008.md](./r05-other-sbc-wiring-008.md) | 模块接线 | other-sbc | Thread/Zigbee/802.15.4：Zigbee 应用层 ZCL 簇 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：Zigbee 应用层 ZCL 簇（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-008） |
| [r05-other-sbc-wiring-009.md](./r05-other-sbc-wiring-009.md) | 模块接线 | other-sbc | LoRaWAN/Sub-GHz：SX1262 寄存器/命令与错误 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：SX1262 寄存器/命令与错误（BeagleBone Black（AM335x） · R05-009） |
| [r05-other-sbc-wiring-010.md](./r05-other-sbc-wiring-010.md) | 模块接线 | other-sbc | MQTT/HTTP/应用协议：WebSocket 与即时消息 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：WebSocket 与即时消息（NVIDIA Jetson Nano/Orin Nano · R05-010） |
| [r05-other-sbc-wiring-011.md](./r05-other-sbc-wiring-011.md) | 模块接线 | other-sbc | TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：HTTPS OTA 签名与防回滚（Orange Pi Zero 3/Orange Pi 3B · R05-011） |
| [r05-other-sbc-toolchain-001.md](./r05-other-sbc-toolchain-001.md) | 工具链命令 | other-sbc | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：MQTT 网关桥接 BLE/Modbus（NanoPi NEO3/R6S · R05-001） |
| [r05-other-sbc-toolchain-002.md](./r05-other-sbc-toolchain-002.md) | 工具链命令 | other-sbc | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：TLS 内存/栈占用优化（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-002） |
| [r05-other-sbc-toolchain-003.md](./r05-other-sbc-toolchain-003.md) | 工具链命令 | other-sbc | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：代理 HTTP_PROXY 与 TLS（BeagleBone Black（AM335x） · R05-003） |
| [r05-other-sbc-toolchain-004.md](./r05-other-sbc-toolchain-004.md) | 工具链命令 | other-sbc | Wi-Fi/802.11：Wi-Fi 企业级 802.1X（按支持） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Wi-Fi 企业级 802.1X（按支持）（NVIDIA Jetson Nano/Orin Nano · R05-004） |
| [r05-other-sbc-toolchain-005.md](./r05-other-sbc-toolchain-005.md) | 工具链命令 | other-sbc | BLE/蓝牙低功耗：BLE 广播与扫描（GAP） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：BLE 广播与扫描（GAP）（Orange Pi Zero 3/Orange Pi 3B · R05-005） |
| [r05-other-sbc-toolchain-006.md](./r05-other-sbc-toolchain-006.md) | 工具链命令 | other-sbc | 以太网/LwIP：PHY 复位与地址（MDIO） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PHY 复位与地址（MDIO）（NanoPi NEO3/R6S · R05-006） |
| [r05-other-sbc-toolchain-007.md](./r05-other-sbc-toolchain-007.md) | 工具链命令 | other-sbc | Thread/Zigbee/802.15.4：Thread 网络参数（PAN ID/Channel/Master Key） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Thread 网络参数（PAN ID/Channel/Master Key）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-007） |
| [r05-other-sbc-toolchain-008.md](./r05-other-sbc-toolchain-008.md) | 工具链命令 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN 发送占空比与空中时间 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：LoRaWAN 发送占空比与空中时间（BeagleBone Black（AM335x） · R05-008） |
| [r05-other-sbc-toolchain-009.md](./r05-other-sbc-toolchain-009.md) | 工具链命令 | other-sbc | MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：MQTT Keep Alive 与 PINGREQ（NVIDIA Jetson Nano/Orin Nano · R05-009） |
| [r05-other-sbc-toolchain-010.md](./r05-other-sbc-toolchain-010.md) | 工具链命令 | other-sbc | TLS/DTLS/安全连接：TLS 会话恢复与内存 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：TLS 会话恢复与内存（Orange Pi Zero 3/Orange Pi 3B · R05-010） |
| [r05-other-sbc-toolchain-011.md](./r05-other-sbc-toolchain-011.md) | 工具链命令 | other-sbc | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：TCP Keepalive 与重连（NanoPi NEO3/R6S · R05-011） |
| [r05-other-sbc-toolchain-012.md](./r05-other-sbc-toolchain-012.md) | 工具链命令 | other-sbc | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Wi-Fi 低功耗 Modem-sleep/TWT（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-012） |
| [r05-other-sbc-toolchain-013.md](./r05-other-sbc-toolchain-013.md) | 工具链命令 | other-sbc | BLE/蓝牙低功耗：BLE Beacon/iBeacon | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：BLE Beacon/iBeacon（BeagleBone Black（AM335x） · R05-013） |
| [r05-other-sbc-toolchain-014.md](./r05-other-sbc-toolchain-014.md) | 工具链命令 | other-sbc | 以太网/LwIP：W5500 Socket 寄存器与中断 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：W5500 Socket 寄存器与中断（NVIDIA Jetson Nano/Orin Nano · R05-014） |
| [r05-other-sbc-toolchain-015.md](./r05-other-sbc-toolchain-015.md) | 工具链命令 | other-sbc | Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：802.15.4 帧格式与 ACK（Orange Pi Zero 3/Orange Pi 3B · R05-015） |
| [r05-other-sbc-toolchain-016.md](./r05-other-sbc-toolchain-016.md) | 工具链命令 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN Class A/B/C 选型 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：LoRaWAN Class A/B/C 选型（NanoPi NEO3/R6S · R05-016） |
| [r05-other-sbc-error-001.md](./r05-other-sbc-error-001.md) | 错误码 | other-sbc | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Wi-Fi 吞吐测试与 iperf（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-001） |
| [r05-other-sbc-error-002.md](./r05-other-sbc-error-002.md) | 错误码 | other-sbc | BLE/蓝牙低功耗：BLE 天线匹配与净空 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：BLE 天线匹配与净空（BeagleBone Black（AM335x） · R05-002） |
| [r05-other-sbc-error-003.md](./r05-other-sbc-error-003.md) | 错误码 | other-sbc | 以太网/LwIP：以太网低功耗/唤醒（按型号） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：以太网低功耗/唤醒（按型号）（NVIDIA Jetson Nano/Orin Nano · R05-003） |
| [r05-other-sbc-error-004.md](./r05-other-sbc-error-004.md) | 错误码 | other-sbc | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Thread 安全与密钥轮换（Orange Pi Zero 3/Orange Pi 3B · R05-004） |
| [r05-other-sbc-error-005.md](./r05-other-sbc-error-005.md) | 错误码 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：LoRaWAN 固件 OTA（按支持）（NanoPi NEO3/R6S · R05-005） |
| [r05-other-sbc-error-006.md](./r05-other-sbc-error-006.md) | 错误码 | other-sbc | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：MQTT CONNECT 与 Clean Session（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-006） |
| [r05-other-sbc-error-007.md](./r05-other-sbc-error-007.md) | 错误码 | other-sbc | TLS/DTLS/安全连接：mbedTLS 客户端配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：mbedTLS 客户端配置（BeagleBone Black（AM335x） · R05-007） |
| [r05-other-sbc-error-008.md](./r05-other-sbc-error-008.md) | 错误码 | other-sbc | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：DHCP 客户端与租约（NVIDIA Jetson Nano/Orin Nano · R05-008） |
| [r05-other-sbc-error-009.md](./r05-other-sbc-error-009.md) | 错误码 | other-sbc | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Wi-Fi 发射功率与射频校准（Orange Pi Zero 3/Orange Pi 3B · R05-009） |
| [r05-other-sbc-error-010.md](./r05-other-sbc-error-010.md) | 错误码 | other-sbc | BLE/蓝牙低功耗：BLE 配对与绑定 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：BLE 配对与绑定（NanoPi NEO3/R6S · R05-010） |
| [r05-other-sbc-error-011.md](./r05-other-sbc-error-011.md) | 错误码 | other-sbc | 以太网/LwIP：LwIP TCP 服务器/客户端 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：LwIP TCP 服务器/客户端（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-011） |
| [r05-other-sbc-error-012.md](./r05-other-sbc-error-012.md) | 错误码 | other-sbc | Thread/Zigbee/802.15.4：Thread 低功耗睡眠终端（SED） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Thread 低功耗睡眠终端（SED）（BeagleBone Black（AM335x） · R05-012） |
| [r05-other-sbc-api-001.md](./r05-other-sbc-api-001.md) | API 对照 | other-sbc | 以太网/LwIP：PHY 链路协商与自协商 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：PHY 链路协商与自协商（BeagleBone Black（AM335x） · R05-001） |
| [r05-other-sbc-api-002.md](./r05-other-sbc-api-002.md) | API 对照 | other-sbc | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：Thread 入网与 Commissioner（NVIDIA Jetson Nano/Orin Nano · R05-002） |
| [r05-other-sbc-api-003.md](./r05-other-sbc-api-003.md) | API 对照 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：LoRaWAN ADR 与链路预算（Orange Pi Zero 3/Orange Pi 3B · R05-003） |
| [r05-other-sbc-api-004.md](./r05-other-sbc-api-004.md) | API 对照 | other-sbc | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：MQTT 断线重连与退避（NanoPi NEO3/R6S · R05-004） |
| [r05-other-sbc-api-005.md](./r05-other-sbc-api-005.md) | API 对照 | other-sbc | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：DTLS 与 UDP 安全（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-005） |
| [r05-other-sbc-api-006.md](./r05-other-sbc-api-006.md) | API 对照 | other-sbc | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：LwIP 内存与 pbuf 调优（BeagleBone Black（AM335x） · R05-006） |
| [r05-other-sbc-api-007.md](./r05-other-sbc-api-007.md) | API 对照 | other-sbc | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：Wi-Fi 天线匹配与净空（NVIDIA Jetson Nano/Orin Nano · R05-007） |
| [r05-other-sbc-api-008.md](./r05-other-sbc-api-008.md) | API 对照 | other-sbc | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：BLE 网关桥接 MQTT（Orange Pi Zero 3/Orange Pi 3B · R05-008） |
| [r05-other-sbc-api-009.md](./r05-other-sbc-api-009.md) | API 对照 | other-sbc | 以太网/LwIP：PoE 供电与隔离 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：PoE 供电与隔离（NanoPi NEO3/R6S · R05-009） |
| [r05-other-sbc-api-010.md](./r05-other-sbc-api-010.md) | API 对照 | other-sbc | Thread/Zigbee/802.15.4：Matter over Thread 配网 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：Matter over Thread 配网（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-010） |
| [r05-other-sbc-api-011.md](./r05-other-sbc-api-011.md) | API 对照 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：LoRaWAN 网关/ChirpStack 联调（BeagleBone Black（AM335x） · R05-011） |
| [r05-other-sbc-api-012.md](./r05-other-sbc-api-012.md) | API 对照 | other-sbc | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：MQTT 主题设计与 QoS 选择（NVIDIA Jetson Nano/Orin Nano · R05-012） |
| [r05-other-sbc-api-013.md](./r05-other-sbc-api-013.md) | API 对照 | other-sbc | TLS/DTLS/安全连接：随机数熵源与 RNG | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：随机数熵源与 RNG（Orange Pi Zero 3/Orange Pi 3B · R05-013） |
| [r05-other-sbc-porting-001.md](./r05-other-sbc-porting-001.md) | 移植/验证 | other-sbc | TLS/DTLS/安全连接：TLS 会话恢复与内存 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——TLS 会话恢复与内存（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-001） |
| [r05-other-sbc-porting-002.md](./r05-other-sbc-porting-002.md) | 移植/验证 | other-sbc | TCP/UDP/IP/网络调试：TCP Keepalive 与重连 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——TCP Keepalive 与重连（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-002） |
| [r05-other-sbc-porting-003.md](./r05-other-sbc-porting-003.md) | 移植/验证 | other-sbc | Wi-Fi/802.11：Wi-Fi 低功耗 Modem-sleep/TWT | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——Wi-Fi 低功耗 Modem-sleep/TWT（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-003） |
| [r05-other-sbc-porting-004.md](./r05-other-sbc-porting-004.md) | 移植/验证 | other-sbc | BLE/蓝牙低功耗：BLE Beacon/iBeacon | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——BLE Beacon/iBeacon（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-004） |
| [r05-other-sbc-porting-005.md](./r05-other-sbc-porting-005.md) | 移植/验证 | other-sbc | 以太网/LwIP：W5500 Socket 寄存器与中断 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——W5500 Socket 寄存器与中断（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-005） |
| [r05-other-sbc-porting-006.md](./r05-other-sbc-porting-006.md) | 移植/验证 | other-sbc | Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——802.15.4 帧格式与 ACK（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-006） |
| [r05-other-sbc-porting-007.md](./r05-other-sbc-porting-007.md) | 移植/验证 | other-sbc | LoRaWAN/Sub-GHz：LoRaWAN Class A/B/C 选型 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——LoRaWAN Class A/B/C 选型（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-007） |
| [r05-other-sbc-porting-008.md](./r05-other-sbc-porting-008.md) | 移植/验证 | other-sbc | MQTT/HTTP/应用协议：MQTT 网关桥接 BLE/Modbus | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——MQTT 网关桥接 BLE/Modbus（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-008） |
| [r05-other-sbc-porting-009.md](./r05-other-sbc-porting-009.md) | 移植/验证 | other-sbc | TLS/DTLS/安全连接：TLS 内存/栈占用优化 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——TLS 内存/栈占用优化（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-009） |
| [r05-other-sbc-porting-010.md](./r05-other-sbc-porting-010.md) | 移植/验证 | other-sbc | TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——代理 HTTP_PROXY 与 TLS（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-010） |
| [r05-rockchip-pinout-001.md](./r05-rockchip-pinout-001.md) | 引脚映射 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | RK3568/RK3566/RK3588 引脚映射速查表：LoRaWAN 网关/ChirpStack 联调（RK3568（Rock 3A / 泰山派） · R05-001） |
| [r05-rockchip-pinout-002.md](./r05-rockchip-pinout-002.md) | 引脚映射 | rockchip | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | RK3568/RK3566/RK3588 引脚映射速查表：MQTT 主题设计与 QoS 选择（RK3566（Orange Pi 3B / Zero 3） · R05-002） |
| [r05-rockchip-pinout-003.md](./r05-rockchip-pinout-003.md) | 引脚映射 | rockchip | TLS/DTLS/安全连接：随机数熵源与 RNG | RK3568/RK3566/RK3588 引脚映射速查表：随机数熵源与 RNG（RK3588（Rock 5B / Orange Pi 5） · R05-003） |
| [r05-rockchip-pinout-004.md](./r05-rockchip-pinout-004.md) | 引脚映射 | rockchip | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | RK3568/RK3566/RK3588 引脚映射速查表：弱网/丢包/延迟模拟 tc netem（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-004） |
| [r05-rockchip-pinout-005.md](./r05-rockchip-pinout-005.md) | 引脚映射 | rockchip | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | RK3568/RK3566/RK3588 引脚映射速查表：Wi-Fi STA 关联与 DHCP（RK3568 EVB · R05-005） |
| [r05-rockchip-pinout-006.md](./r05-rockchip-pinout-006.md) | 引脚映射 | rockchip | BLE/蓝牙低功耗：BLE 连接参数与 MTU | RK3568/RK3566/RK3588 引脚映射速查表：BLE 连接参数与 MTU（RK3568（Rock 3A / 泰山派） · R05-006） |
| [r05-rockchip-pinout-007.md](./r05-rockchip-pinout-007.md) | 引脚映射 | rockchip | 以太网/LwIP：PHY 链路协商与自协商 | RK3568/RK3566/RK3588 引脚映射速查表：PHY 链路协商与自协商（RK3566（Orange Pi 3B / Zero 3） · R05-007） |
| [r05-rockchip-pinout-008.md](./r05-rockchip-pinout-008.md) | 引脚映射 | rockchip | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | RK3568/RK3566/RK3588 引脚映射速查表：Thread 入网与 Commissioner（RK3588（Rock 5B / Orange Pi 5） · R05-008） |
| [r05-rockchip-pinout-009.md](./r05-rockchip-pinout-009.md) | 引脚映射 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | RK3568/RK3566/RK3588 引脚映射速查表：LoRaWAN ADR 与链路预算（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-009） |
| [r05-rockchip-pinout-010.md](./r05-rockchip-pinout-010.md) | 引脚映射 | rockchip | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | RK3568/RK3566/RK3588 引脚映射速查表：MQTT 断线重连与退避（RK3568 EVB · R05-010） |
| [r05-rockchip-pinout-011.md](./r05-rockchip-pinout-011.md) | 引脚映射 | rockchip | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | RK3568/RK3566/RK3588 引脚映射速查表：DTLS 与 UDP 安全（RK3568（Rock 3A / 泰山派） · R05-011） |
| [r05-rockchip-pinout-012.md](./r05-rockchip-pinout-012.md) | 引脚映射 | rockchip | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | RK3568/RK3566/RK3588 引脚映射速查表：LwIP 内存与 pbuf 调优（RK3566（Orange Pi 3B / Zero 3） · R05-012） |
| [r05-rockchip-pinout-013.md](./r05-rockchip-pinout-013.md) | 引脚映射 | rockchip | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | RK3568/RK3566/RK3588 引脚映射速查表：Wi-Fi 天线匹配与净空（RK3588（Rock 5B / Orange Pi 5） · R05-013） |
| [r05-rockchip-pinout-014.md](./r05-rockchip-pinout-014.md) | 引脚映射 | rockchip | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | RK3568/RK3566/RK3588 引脚映射速查表：BLE 网关桥接 MQTT（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-014） |
| [r05-rockchip-pinout-015.md](./r05-rockchip-pinout-015.md) | 引脚映射 | rockchip | 以太网/LwIP：PoE 供电与隔离 | RK3568/RK3566/RK3588 引脚映射速查表：PoE 供电与隔离（RK3568 EVB · R05-015） |
| [r05-rockchip-pinout-016.md](./r05-rockchip-pinout-016.md) | 引脚映射 | rockchip | Thread/Zigbee/802.15.4：Matter over Thread 配网 | RK3568/RK3566/RK3588 引脚映射速查表：Matter over Thread 配网（RK3568（Rock 3A / 泰山派） · R05-016） |
| [r05-rockchip-pinout-017.md](./r05-rockchip-pinout-017.md) | 引脚映射 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | RK3568/RK3566/RK3588 引脚映射速查表：LoRaWAN 网关/ChirpStack 联调（RK3566（Orange Pi 3B / Zero 3） · R05-017） |
| [r05-rockchip-pinout-018.md](./r05-rockchip-pinout-018.md) | 引脚映射 | rockchip | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | RK3568/RK3566/RK3588 引脚映射速查表：MQTT 主题设计与 QoS 选择（RK3588（Rock 5B / Orange Pi 5） · R05-018） |
| [r05-rockchip-pinout-019.md](./r05-rockchip-pinout-019.md) | 引脚映射 | rockchip | TLS/DTLS/安全连接：随机数熵源与 RNG | RK3568/RK3566/RK3588 引脚映射速查表：随机数熵源与 RNG（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-019） |
| [r05-rockchip-pinout-020.md](./r05-rockchip-pinout-020.md) | 引脚映射 | rockchip | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | RK3568/RK3566/RK3588 引脚映射速查表：弱网/丢包/延迟模拟 tc netem（RK3568 EVB · R05-020） |
| [r05-rockchip-pinout-021.md](./r05-rockchip-pinout-021.md) | 引脚映射 | rockchip | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | RK3568/RK3566/RK3588 引脚映射速查表：Wi-Fi STA 关联与 DHCP（RK3568（Rock 3A / 泰山派） · R05-021） |
| [r05-rockchip-pinout-022.md](./r05-rockchip-pinout-022.md) | 引脚映射 | rockchip | BLE/蓝牙低功耗：BLE 连接参数与 MTU | RK3568/RK3566/RK3588 引脚映射速查表：BLE 连接参数与 MTU（RK3566（Orange Pi 3B / Zero 3） · R05-022） |
| [r05-rockchip-pinout-023.md](./r05-rockchip-pinout-023.md) | 引脚映射 | rockchip | 以太网/LwIP：PHY 链路协商与自协商 | RK3568/RK3566/RK3588 引脚映射速查表：PHY 链路协商与自协商（RK3588（Rock 5B / Orange Pi 5） · R05-023） |
| [r05-rockchip-pinout-024.md](./r05-rockchip-pinout-024.md) | 引脚映射 | rockchip | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | RK3568/RK3566/RK3588 引脚映射速查表：Thread 入网与 Commissioner（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-024） |
| [r05-rockchip-periph-001.md](./r05-rockchip-periph-001.md) | 外设/寄存器 | rockchip | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | RK3568/RK3566/RK3588 外设/寄存器速查表：Wi-Fi 发射功率与射频校准（RK3566（Orange Pi 3B / Zero 3） · R05-001） |
| [r05-rockchip-periph-002.md](./r05-rockchip-periph-002.md) | 外设/寄存器 | rockchip | BLE/蓝牙低功耗：BLE 配对与绑定 | RK3568/RK3566/RK3588 外设/寄存器速查表：BLE 配对与绑定（RK3588（Rock 5B / Orange Pi 5） · R05-002） |
| [r05-rockchip-periph-003.md](./r05-rockchip-periph-003.md) | 外设/寄存器 | rockchip | 以太网/LwIP：LwIP TCP 服务器/客户端 | RK3568/RK3566/RK3588 外设/寄存器速查表：LwIP TCP 服务器/客户端（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-003） |
| [r05-rockchip-periph-004.md](./r05-rockchip-periph-004.md) | 外设/寄存器 | rockchip | Thread/Zigbee/802.15.4：Thread 低功耗睡眠终端（SED） | RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 低功耗睡眠终端（SED）（RK3568 EVB · R05-004） |
| [r05-rockchip-periph-005.md](./r05-rockchip-periph-005.md) | 外设/寄存器 | rockchip | LoRaWAN/Sub-GHz：LoRa 天线匹配与净空 | RK3568/RK3566/RK3588 外设/寄存器速查表：LoRa 天线匹配与净空（RK3568（Rock 3A / 泰山派） · R05-005） |
| [r05-rockchip-periph-006.md](./r05-rockchip-periph-006.md) | 外设/寄存器 | rockchip | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | RK3568/RK3566/RK3588 外设/寄存器速查表：HTTP/HTTPS 请求与 JSON（RK3566（Orange Pi 3B / Zero 3） · R05-006） |
| [r05-rockchip-periph-007.md](./r05-rockchip-periph-007.md) | 外设/寄存器 | rockchip | TLS/DTLS/安全连接：X.509 证书解析与过期 | RK3568/RK3566/RK3588 外设/寄存器速查表：X.509 证书解析与过期（RK3588（Rock 5B / Orange Pi 5） · R05-007） |
| [r05-rockchip-periph-008.md](./r05-rockchip-periph-008.md) | 外设/寄存器 | rockchip | TCP/UDP/IP/网络调试：NAT 与端口转发 | RK3568/RK3566/RK3588 外设/寄存器速查表：NAT 与端口转发（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-008） |
| [r05-rockchip-periph-009.md](./r05-rockchip-periph-009.md) | 外设/寄存器 | rockchip | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | RK3568/RK3566/RK3588 外设/寄存器速查表：Wi-Fi 吞吐测试与 iperf（RK3568 EVB · R05-009） |
| [r05-rockchip-periph-010.md](./r05-rockchip-periph-010.md) | 外设/寄存器 | rockchip | BLE/蓝牙低功耗：BLE 天线匹配与净空 | RK3568/RK3566/RK3588 外设/寄存器速查表：BLE 天线匹配与净空（RK3568（Rock 3A / 泰山派） · R05-010） |
| [r05-rockchip-periph-011.md](./r05-rockchip-periph-011.md) | 外设/寄存器 | rockchip | 以太网/LwIP：以太网低功耗/唤醒（按型号） | RK3568/RK3566/RK3588 外设/寄存器速查表：以太网低功耗/唤醒（按型号）（RK3566（Orange Pi 3B / Zero 3） · R05-011） |
| [r05-rockchip-periph-012.md](./r05-rockchip-periph-012.md) | 外设/寄存器 | rockchip | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 安全与密钥轮换（RK3588（Rock 5B / Orange Pi 5） · R05-012） |
| [r05-rockchip-periph-013.md](./r05-rockchip-periph-013.md) | 外设/寄存器 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | RK3568/RK3566/RK3588 外设/寄存器速查表：LoRaWAN 固件 OTA（按支持）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-013） |
| [r05-rockchip-periph-014.md](./r05-rockchip-periph-014.md) | 外设/寄存器 | rockchip | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | RK3568/RK3566/RK3588 外设/寄存器速查表：MQTT CONNECT 与 Clean Session（RK3568 EVB · R05-014） |
| [r05-rockchip-periph-015.md](./r05-rockchip-periph-015.md) | 外设/寄存器 | rockchip | TLS/DTLS/安全连接：mbedTLS 客户端配置 | RK3568/RK3566/RK3588 外设/寄存器速查表：mbedTLS 客户端配置（RK3568（Rock 3A / 泰山派） · R05-015） |
| [r05-rockchip-periph-016.md](./r05-rockchip-periph-016.md) | 外设/寄存器 | rockchip | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | RK3568/RK3566/RK3588 外设/寄存器速查表：DHCP 客户端与租约（RK3566（Orange Pi 3B / Zero 3） · R05-016） |
| [r05-rockchip-periph-017.md](./r05-rockchip-periph-017.md) | 外设/寄存器 | rockchip | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | RK3568/RK3566/RK3588 外设/寄存器速查表：Wi-Fi 发射功率与射频校准（RK3588（Rock 5B / Orange Pi 5） · R05-017） |
| [r05-rockchip-periph-018.md](./r05-rockchip-periph-018.md) | 外设/寄存器 | rockchip | BLE/蓝牙低功耗：BLE 配对与绑定 | RK3568/RK3566/RK3588 外设/寄存器速查表：BLE 配对与绑定（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-018） |
| [r05-rockchip-wiring-001.md](./r05-rockchip-wiring-001.md) | 模块接线 | rockchip | BLE/蓝牙低功耗：BLE 连接参数与 MTU | RK3568/RK3566/RK3588 模块接线速查表：BLE 连接参数与 MTU（RK3588（Rock 5B / Orange Pi 5） · R05-001） |
| [r05-rockchip-wiring-002.md](./r05-rockchip-wiring-002.md) | 模块接线 | rockchip | 以太网/LwIP：PHY 链路协商与自协商 | RK3568/RK3566/RK3588 模块接线速查表：PHY 链路协商与自协商（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-002） |
| [r05-rockchip-wiring-003.md](./r05-rockchip-wiring-003.md) | 模块接线 | rockchip | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | RK3568/RK3566/RK3588 模块接线速查表：Thread 入网与 Commissioner（RK3568 EVB · R05-003） |
| [r05-rockchip-wiring-004.md](./r05-rockchip-wiring-004.md) | 模块接线 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | RK3568/RK3566/RK3588 模块接线速查表：LoRaWAN ADR 与链路预算（RK3568（Rock 3A / 泰山派） · R05-004） |
| [r05-rockchip-wiring-005.md](./r05-rockchip-wiring-005.md) | 模块接线 | rockchip | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | RK3568/RK3566/RK3588 模块接线速查表：MQTT 断线重连与退避（RK3566（Orange Pi 3B / Zero 3） · R05-005） |
| [r05-rockchip-wiring-006.md](./r05-rockchip-wiring-006.md) | 模块接线 | rockchip | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | RK3568/RK3566/RK3588 模块接线速查表：DTLS 与 UDP 安全（RK3588（Rock 5B / Orange Pi 5） · R05-006） |
| [r05-rockchip-wiring-007.md](./r05-rockchip-wiring-007.md) | 模块接线 | rockchip | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | RK3568/RK3566/RK3588 模块接线速查表：LwIP 内存与 pbuf 调优（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-007） |
| [r05-rockchip-wiring-008.md](./r05-rockchip-wiring-008.md) | 模块接线 | rockchip | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | RK3568/RK3566/RK3588 模块接线速查表：Wi-Fi 天线匹配与净空（RK3568 EVB · R05-008） |
| [r05-rockchip-wiring-009.md](./r05-rockchip-wiring-009.md) | 模块接线 | rockchip | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | RK3568/RK3566/RK3588 模块接线速查表：BLE 网关桥接 MQTT（RK3568（Rock 3A / 泰山派） · R05-009） |
| [r05-rockchip-wiring-010.md](./r05-rockchip-wiring-010.md) | 模块接线 | rockchip | 以太网/LwIP：PoE 供电与隔离 | RK3568/RK3566/RK3588 模块接线速查表：PoE 供电与隔离（RK3566（Orange Pi 3B / Zero 3） · R05-010） |
| [r05-rockchip-wiring-011.md](./r05-rockchip-wiring-011.md) | 模块接线 | rockchip | Thread/Zigbee/802.15.4：Matter over Thread 配网 | RK3568/RK3566/RK3588 模块接线速查表：Matter over Thread 配网（RK3588（Rock 5B / Orange Pi 5） · R05-011） |
| [r05-rockchip-wiring-012.md](./r05-rockchip-wiring-012.md) | 模块接线 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | RK3568/RK3566/RK3588 模块接线速查表：LoRaWAN 网关/ChirpStack 联调（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-012） |
| [r05-rockchip-toolchain-001.md](./r05-rockchip-toolchain-001.md) | 工具链命令 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 确认帧 ACK 与重传 | RK3568/RK3566/RK3588 工具链命令速查表：LoRaWAN 确认帧 ACK 与重传（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-001） |
| [r05-rockchip-toolchain-002.md](./r05-rockchip-toolchain-002.md) | 工具链命令 | rockchip | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | RK3568/RK3566/RK3588 工具链命令速查表：MQTT 客户端 ID 冲突（RK3568 EVB · R05-002） |
| [r05-rockchip-toolchain-003.md](./r05-rockchip-toolchain-003.md) | 工具链命令 | rockchip | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | RK3568/RK3566/RK3588 工具链命令速查表：AT 模组 SSL 配置（AT+CIPSSL）（RK3568（Rock 3A / 泰山派） · R05-003） |
| [r05-rockchip-toolchain-004.md](./r05-rockchip-toolchain-004.md) | 工具链命令 | rockchip | TCP/UDP/IP/网络调试：路由与默认网关 | RK3568/RK3566/RK3588 工具链命令速查表：路由与默认网关（RK3566（Orange Pi 3B / Zero 3） · R05-004） |
| [r05-rockchip-toolchain-005.md](./r05-rockchip-toolchain-005.md) | 工具链命令 | rockchip | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | RK3568/RK3566/RK3588 工具链命令速查表：Wi-Fi WPA2/WPA3 认证（RK3588（Rock 5B / Orange Pi 5） · R05-005） |
| [r05-rockchip-toolchain-006.md](./r05-rockchip-toolchain-006.md) | 工具链命令 | rockchip | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | RK3568/RK3566/RK3588 工具链命令速查表：BLE 低功耗连接间隔（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-006） |
| [r05-rockchip-toolchain-007.md](./r05-rockchip-toolchain-007.md) | 工具链命令 | rockchip | 以太网/LwIP：以太网吞吐与丢包测试 | RK3568/RK3566/RK3588 工具链命令速查表：以太网吞吐与丢包测试（RK3568 EVB · R05-007） |
| [r05-rockchip-toolchain-008.md](./r05-rockchip-toolchain-008.md) | 工具链命令 | rockchip | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | RK3568/RK3566/RK3588 工具链命令速查表：Thread 抓包（802.15.4 Sniffer）（RK3568（Rock 3A / 泰山派） · R05-008） |
| [r05-rockchip-toolchain-009.md](./r05-rockchip-toolchain-009.md) | 工具链命令 | rockchip | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | RK3568/RK3566/RK3588 工具链命令速查表：LoRa 干扰与信道扫描（RK3566（Orange Pi 3B / Zero 3） · R05-009） |
| [r05-rockchip-toolchain-010.md](./r05-rockchip-toolchain-010.md) | 工具链命令 | rockchip | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | RK3568/RK3566/RK3588 工具链命令速查表：MQTT 吞吐与内存预算（RK3588（Rock 5B / Orange Pi 5） · R05-010） |
| [r05-rockchip-toolchain-011.md](./r05-rockchip-toolchain-011.md) | 工具链命令 | rockchip | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | RK3568/RK3566/RK3588 工具链命令速查表：TLS 1.2/1.3 握手与证书链（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-011） |
| [r05-rockchip-toolchain-012.md](./r05-rockchip-toolchain-012.md) | 工具链命令 | rockchip | TCP/UDP/IP/网络调试：UDP 广播与单播 | RK3568/RK3566/RK3588 工具链命令速查表：UDP 广播与单播（RK3568 EVB · R05-012） |
| [r05-rockchip-toolchain-013.md](./r05-rockchip-toolchain-013.md) | 工具链命令 | rockchip | Wi-Fi/802.11：Wi-Fi 信道与 20/40 MHz 带宽 | RK3568/RK3566/RK3588 工具链命令速查表：Wi-Fi 信道与 20/40 MHz 带宽（RK3568（Rock 3A / 泰山派） · R05-013） |
| [r05-rockchip-toolchain-014.md](./r05-rockchip-toolchain-014.md) | 工具链命令 | rockchip | BLE/蓝牙低功耗：BLE Notify/Indicate 通知 | RK3568/RK3566/RK3588 工具链命令速查表：BLE Notify/Indicate 通知（RK3566（Orange Pi 3B / Zero 3） · R05-014） |
| [r05-rockchip-toolchain-015.md](./r05-rockchip-toolchain-015.md) | 工具链命令 | rockchip | 以太网/LwIP：LwIP DHCP 客户端 | RK3568/RK3566/RK3588 工具链命令速查表：LwIP DHCP 客户端（RK3588（Rock 5B / Orange Pi 5） · R05-015） |
| [r05-rockchip-toolchain-016.md](./r05-rockchip-toolchain-016.md) | 工具链命令 | rockchip | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | RK3568/RK3566/RK3588 工具链命令速查表：Thread IPv6 地址与 SRP（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-016） |
| [r05-rockchip-toolchain-017.md](./r05-rockchip-toolchain-017.md) | 工具链命令 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 确认帧 ACK 与重传 | RK3568/RK3566/RK3588 工具链命令速查表：LoRaWAN 确认帧 ACK 与重传（RK3568 EVB · R05-017） |
| [r05-rockchip-toolchain-018.md](./r05-rockchip-toolchain-018.md) | 工具链命令 | rockchip | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | RK3568/RK3566/RK3588 工具链命令速查表：MQTT 客户端 ID 冲突（RK3568（Rock 3A / 泰山派） · R05-018） |
| [r05-rockchip-error-001.md](./r05-rockchip-error-001.md) | 错误码 | rockchip | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | RK3568/RK3566/RK3588 错误码速查表：MQTT 断线重连与退避（RK3568 EVB · R05-001） |
| [r05-rockchip-error-002.md](./r05-rockchip-error-002.md) | 错误码 | rockchip | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | RK3568/RK3566/RK3588 错误码速查表：DTLS 与 UDP 安全（RK3568（Rock 3A / 泰山派） · R05-002） |
| [r05-rockchip-error-003.md](./r05-rockchip-error-003.md) | 错误码 | rockchip | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | RK3568/RK3566/RK3588 错误码速查表：LwIP 内存与 pbuf 调优（RK3566（Orange Pi 3B / Zero 3） · R05-003） |
| [r05-rockchip-error-004.md](./r05-rockchip-error-004.md) | 错误码 | rockchip | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | RK3568/RK3566/RK3588 错误码速查表：Wi-Fi 天线匹配与净空（RK3588（Rock 5B / Orange Pi 5） · R05-004） |
| [r05-rockchip-error-005.md](./r05-rockchip-error-005.md) | 错误码 | rockchip | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | RK3568/RK3566/RK3588 错误码速查表：BLE 网关桥接 MQTT（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-005） |
| [r05-rockchip-error-006.md](./r05-rockchip-error-006.md) | 错误码 | rockchip | 以太网/LwIP：PoE 供电与隔离 | RK3568/RK3566/RK3588 错误码速查表：PoE 供电与隔离（RK3568 EVB · R05-006） |
| [r05-rockchip-error-007.md](./r05-rockchip-error-007.md) | 错误码 | rockchip | Thread/Zigbee/802.15.4：Matter over Thread 配网 | RK3568/RK3566/RK3588 错误码速查表：Matter over Thread 配网（RK3568（Rock 3A / 泰山派） · R05-007） |
| [r05-rockchip-error-008.md](./r05-rockchip-error-008.md) | 错误码 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | RK3568/RK3566/RK3588 错误码速查表：LoRaWAN 网关/ChirpStack 联调（RK3566（Orange Pi 3B / Zero 3） · R05-008） |
| [r05-rockchip-error-009.md](./r05-rockchip-error-009.md) | 错误码 | rockchip | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | RK3568/RK3566/RK3588 错误码速查表：MQTT 主题设计与 QoS 选择（RK3588（Rock 5B / Orange Pi 5） · R05-009） |
| [r05-rockchip-error-010.md](./r05-rockchip-error-010.md) | 错误码 | rockchip | TLS/DTLS/安全连接：随机数熵源与 RNG | RK3568/RK3566/RK3588 错误码速查表：随机数熵源与 RNG（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-010） |
| [r05-rockchip-error-011.md](./r05-rockchip-error-011.md) | 错误码 | rockchip | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | RK3568/RK3566/RK3588 错误码速查表：弱网/丢包/延迟模拟 tc netem（RK3568 EVB · R05-011） |
| [r05-rockchip-error-012.md](./r05-rockchip-error-012.md) | 错误码 | rockchip | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | RK3568/RK3566/RK3588 错误码速查表：Wi-Fi STA 关联与 DHCP（RK3568（Rock 3A / 泰山派） · R05-012） |
| [r05-rockchip-error-013.md](./r05-rockchip-error-013.md) | 错误码 | rockchip | BLE/蓝牙低功耗：BLE 连接参数与 MTU | RK3568/RK3566/RK3588 错误码速查表：BLE 连接参数与 MTU（RK3566（Orange Pi 3B / Zero 3） · R05-013） |
| [r05-rockchip-api-001.md](./r05-rockchip-api-001.md) | API 对照 | rockchip | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | RK3568/RK3566/RK3588 API 对照速查表：HTTP/HTTPS 请求与 JSON（RK3568（Rock 3A / 泰山派） · R05-001） |
| [r05-rockchip-api-002.md](./r05-rockchip-api-002.md) | API 对照 | rockchip | TLS/DTLS/安全连接：X.509 证书解析与过期 | RK3568/RK3566/RK3588 API 对照速查表：X.509 证书解析与过期（RK3566（Orange Pi 3B / Zero 3） · R05-002） |
| [r05-rockchip-api-003.md](./r05-rockchip-api-003.md) | API 对照 | rockchip | TCP/UDP/IP/网络调试：NAT 与端口转发 | RK3568/RK3566/RK3588 API 对照速查表：NAT 与端口转发（RK3588（Rock 5B / Orange Pi 5） · R05-003） |
| [r05-rockchip-api-004.md](./r05-rockchip-api-004.md) | API 对照 | rockchip | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | RK3568/RK3566/RK3588 API 对照速查表：Wi-Fi 吞吐测试与 iperf（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-004） |
| [r05-rockchip-api-005.md](./r05-rockchip-api-005.md) | API 对照 | rockchip | BLE/蓝牙低功耗：BLE 天线匹配与净空 | RK3568/RK3566/RK3588 API 对照速查表：BLE 天线匹配与净空（RK3568 EVB · R05-005） |
| [r05-rockchip-api-006.md](./r05-rockchip-api-006.md) | API 对照 | rockchip | 以太网/LwIP：以太网低功耗/唤醒（按型号） | RK3568/RK3566/RK3588 API 对照速查表：以太网低功耗/唤醒（按型号）（RK3568（Rock 3A / 泰山派） · R05-006） |
| [r05-rockchip-api-007.md](./r05-rockchip-api-007.md) | API 对照 | rockchip | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | RK3568/RK3566/RK3588 API 对照速查表：Thread 安全与密钥轮换（RK3566（Orange Pi 3B / Zero 3） · R05-007） |
| [r05-rockchip-api-008.md](./r05-rockchip-api-008.md) | API 对照 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | RK3568/RK3566/RK3588 API 对照速查表：LoRaWAN 固件 OTA（按支持）（RK3588（Rock 5B / Orange Pi 5） · R05-008） |
| [r05-rockchip-api-009.md](./r05-rockchip-api-009.md) | API 对照 | rockchip | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | RK3568/RK3566/RK3588 API 对照速查表：MQTT CONNECT 与 Clean Session（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-009） |
| [r05-rockchip-api-010.md](./r05-rockchip-api-010.md) | API 对照 | rockchip | TLS/DTLS/安全连接：mbedTLS 客户端配置 | RK3568/RK3566/RK3588 API 对照速查表：mbedTLS 客户端配置（RK3568 EVB · R05-010） |
| [r05-rockchip-api-011.md](./r05-rockchip-api-011.md) | API 对照 | rockchip | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | RK3568/RK3566/RK3588 API 对照速查表：DHCP 客户端与租约（RK3568（Rock 3A / 泰山派） · R05-011） |
| [r05-rockchip-api-012.md](./r05-rockchip-api-012.md) | API 对照 | rockchip | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | RK3568/RK3566/RK3588 API 对照速查表：Wi-Fi 发射功率与射频校准（RK3566（Orange Pi 3B / Zero 3） · R05-012） |
| [r05-rockchip-api-013.md](./r05-rockchip-api-013.md) | API 对照 | rockchip | BLE/蓝牙低功耗：BLE 配对与绑定 | RK3568/RK3566/RK3588 API 对照速查表：BLE 配对与绑定（RK3588（Rock 5B / Orange Pi 5） · R05-013） |
| [r05-rockchip-api-014.md](./r05-rockchip-api-014.md) | API 对照 | rockchip | 以太网/LwIP：LwIP TCP 服务器/客户端 | RK3568/RK3566/RK3588 API 对照速查表：LwIP TCP 服务器/客户端（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R05-014） |
| [r05-rockchip-porting-001.md](./r05-rockchip-porting-001.md) | 移植/验证 | rockchip | 以太网/LwIP：LwIP DHCP 客户端 | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——LwIP DHCP 客户端（STM32F4 → RK3568/RK3566/RK3588 · R05-001） |
| [r05-rockchip-porting-002.md](./r05-rockchip-porting-002.md) | 移植/验证 | rockchip | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——Thread IPv6 地址与 SRP（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R05-002） |
| [r05-rockchip-porting-003.md](./r05-rockchip-porting-003.md) | 移植/验证 | rockchip | LoRaWAN/Sub-GHz：LoRaWAN 确认帧 ACK 与重传 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——LoRaWAN 确认帧 ACK 与重传（ESP32-S3 → RK3568/RK3566/RK3588 · R05-003） |
| [r05-rockchip-porting-004.md](./r05-rockchip-porting-004.md) | 移植/验证 | rockchip | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——MQTT 客户端 ID 冲突（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R05-004） |
| [r05-rockchip-porting-005.md](./r05-rockchip-porting-005.md) | 移植/验证 | rockchip | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——AT 模组 SSL 配置（AT+CIPSSL）（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R05-005） |
| [r05-rockchip-porting-006.md](./r05-rockchip-porting-006.md) | 移植/验证 | rockchip | TCP/UDP/IP/网络调试：路由与默认网关 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——路由与默认网关（ESP32-S3 → RK3568/RK3566/RK3588 · R05-006） |
| [r05-rockchip-porting-007.md](./r05-rockchip-porting-007.md) | 移植/验证 | rockchip | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——Wi-Fi WPA2/WPA3 认证（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R05-007） |
| [r05-rockchip-porting-008.md](./r05-rockchip-porting-008.md) | 移植/验证 | rockchip | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——BLE 低功耗连接间隔（STM32F4 → RK3568/RK3566/RK3588 · R05-008） |
| [r05-rockchip-porting-009.md](./r05-rockchip-porting-009.md) | 移植/验证 | rockchip | 以太网/LwIP：以太网吞吐与丢包测试 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——以太网吞吐与丢包测试（ESP32-S3 → RK3568/RK3566/RK3588 · R05-009） |
| [r05-rockchip-porting-010.md](./r05-rockchip-porting-010.md) | 移植/验证 | rockchip | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——Thread 抓包（802.15.4 Sniffer）（ESP32-S3 → RK3568/RK3566/RK3588 · R05-010） |
| [r05-rockchip-porting-011.md](./r05-rockchip-porting-011.md) | 移植/验证 | rockchip | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——LoRa 干扰与信道扫描（ESP32-S3 → RK3568/RK3566/RK3588 · R05-011） |
| [r05-rpi-pinout-001.md](./r05-rpi-pinout-001.md) | 引脚映射 | rpi | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | 树莓派 3/4/5/Zero 引脚映射速查表：防火墙 nftables/iptables（Raspberry Pi 5 (8GB) · R05-001） |
| [r05-rpi-pinout-002.md](./r05-rpi-pinout-002.md) | 引脚映射 | rpi | Wi-Fi/802.11：Wi-Fi 断线重连与状态机 | 树莓派 3/4/5/Zero 引脚映射速查表：Wi-Fi 断线重连与状态机（Raspberry Pi 4B · R05-002） |
| [r05-rpi-pinout-003.md](./r05-rpi-pinout-003.md) | 引脚映射 | rpi | BLE/蓝牙低功耗：BLE 多连接与连接调度 | 树莓派 3/4/5/Zero 引脚映射速查表：BLE 多连接与连接调度（Raspberry Pi 3B+ · R05-003） |
| [r05-rpi-pinout-004.md](./r05-rpi-pinout-004.md) | 引脚映射 | rpi | 以太网/LwIP：MAC 地址与协议栈配置 | 树莓派 3/4/5/Zero 引脚映射速查表：MAC 地址与协议栈配置（Raspberry Pi Zero 2 W · R05-004） |
| [r05-rpi-pinout-005.md](./r05-rpi-pinout-005.md) | 引脚映射 | rpi | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | 树莓派 3/4/5/Zero 引脚映射速查表：Thread 边界路由器防火墙/前缀（Raspberry Pi CM4 · R05-005） |
| [r05-rpi-pinout-006.md](./r05-rpi-pinout-006.md) | 引脚映射 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP | 树莓派 3/4/5/Zero 引脚映射速查表：LoRaWAN 入网 OTAA/ABP（Raspberry Pi 5 (8GB) · R05-006） |
| [r05-rpi-pinout-007.md](./r05-rpi-pinout-007.md) | 引脚映射 | rpi | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | 树莓派 3/4/5/Zero 引脚映射速查表：MQTT PUBLISH QoS0/1/2（Raspberry Pi 4B · R05-007） |
| [r05-rpi-pinout-008.md](./r05-rpi-pinout-008.md) | 引脚映射 | rpi | TLS/DTLS/安全连接：CA 证书与时间校验 | 树莓派 3/4/5/Zero 引脚映射速查表：CA 证书与时间校验（Raspberry Pi 3B+ · R05-008） |
| [r05-rpi-pinout-009.md](./r05-rpi-pinout-009.md) | 引脚映射 | rpi | TCP/UDP/IP/网络调试：DNS 解析与缓存 | 树莓派 3/4/5/Zero 引脚映射速查表：DNS 解析与缓存（Raspberry Pi Zero 2 W · R05-009） |
| [r05-rpi-pinout-010.md](./r05-rpi-pinout-010.md) | 引脚映射 | rpi | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | 树莓派 3/4/5/Zero 引脚映射速查表：Wi-Fi 配网（SoftAP/BLE/按键）（Raspberry Pi CM4 · R05-010） |
| [r05-rpi-pinout-011.md](./r05-rpi-pinout-011.md) | 引脚映射 | rpi | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | 树莓派 3/4/5/Zero 引脚映射速查表：BLE 安全连接 LE Secure Connections（Raspberry Pi 5 (8GB) · R05-011） |
| [r05-rpi-pinout-012.md](./r05-rpi-pinout-012.md) | 引脚映射 | rpi | 以太网/LwIP：LwIP UDP 与广播 | 树莓派 3/4/5/Zero 引脚映射速查表：LwIP UDP 与广播（Raspberry Pi 4B · R05-012） |
| [r05-rpi-pinout-013.md](./r05-rpi-pinout-013.md) | 引脚映射 | rpi | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | 树莓派 3/4/5/Zero 引脚映射速查表：Zigbee 协调器与路由（Raspberry Pi 3B+ · R05-013） |
| [r05-rpi-pinout-014.md](./r05-rpi-pinout-014.md) | 引脚映射 | rpi | LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位 | 树莓派 3/4/5/Zero 引脚映射速查表：SX1262 SPI 接线与复位（Raspberry Pi Zero 2 W · R05-014） |
| [r05-rpi-pinout-015.md](./r05-rpi-pinout-015.md) | 引脚映射 | rpi | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | 树莓派 3/4/5/Zero 引脚映射速查表：CoAP 请求/响应与 Observe（Raspberry Pi CM4 · R05-015） |
| [r05-rpi-pinout-016.md](./r05-rpi-pinout-016.md) | 引脚映射 | rpi | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | 树莓派 3/4/5/Zero 引脚映射速查表：MQTT over TLS 端口 8883（Raspberry Pi 5 (8GB) · R05-016） |
| [r05-rpi-pinout-017.md](./r05-rpi-pinout-017.md) | 引脚映射 | rpi | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | 树莓派 3/4/5/Zero 引脚映射速查表：防火墙 nftables/iptables（Raspberry Pi 4B · R05-017） |
| [r05-rpi-pinout-018.md](./r05-rpi-pinout-018.md) | 引脚映射 | rpi | Wi-Fi/802.11：Wi-Fi 断线重连与状态机 | 树莓派 3/4/5/Zero 引脚映射速查表：Wi-Fi 断线重连与状态机（Raspberry Pi 3B+ · R05-018） |
| [r05-rpi-pinout-019.md](./r05-rpi-pinout-019.md) | 引脚映射 | rpi | BLE/蓝牙低功耗：BLE 多连接与连接调度 | 树莓派 3/4/5/Zero 引脚映射速查表：BLE 多连接与连接调度（Raspberry Pi Zero 2 W · R05-019） |
| [r05-rpi-pinout-020.md](./r05-rpi-pinout-020.md) | 引脚映射 | rpi | 以太网/LwIP：MAC 地址与协议栈配置 | 树莓派 3/4/5/Zero 引脚映射速查表：MAC 地址与协议栈配置（Raspberry Pi CM4 · R05-020） |
| [r05-rpi-pinout-021.md](./r05-rpi-pinout-021.md) | 引脚映射 | rpi | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | 树莓派 3/4/5/Zero 引脚映射速查表：Thread 边界路由器防火墙/前缀（Raspberry Pi 5 (8GB) · R05-021） |
| [r05-rpi-pinout-022.md](./r05-rpi-pinout-022.md) | 引脚映射 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP | 树莓派 3/4/5/Zero 引脚映射速查表：LoRaWAN 入网 OTAA/ABP（Raspberry Pi 4B · R05-022） |
| [r05-rpi-pinout-023.md](./r05-rpi-pinout-023.md) | 引脚映射 | rpi | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | 树莓派 3/4/5/Zero 引脚映射速查表：MQTT PUBLISH QoS0/1/2（Raspberry Pi 3B+ · R05-023） |
| [r05-rpi-pinout-024.md](./r05-rpi-pinout-024.md) | 引脚映射 | rpi | TLS/DTLS/安全连接：CA 证书与时间校验 | 树莓派 3/4/5/Zero 引脚映射速查表：CA 证书与时间校验（Raspberry Pi Zero 2 W · R05-024） |
| [r05-rpi-pinout-025.md](./r05-rpi-pinout-025.md) | 引脚映射 | rpi | TCP/UDP/IP/网络调试：DNS 解析与缓存 | 树莓派 3/4/5/Zero 引脚映射速查表：DNS 解析与缓存（Raspberry Pi CM4 · R05-025） |
| [r05-rpi-pinout-026.md](./r05-rpi-pinout-026.md) | 引脚映射 | rpi | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | 树莓派 3/4/5/Zero 引脚映射速查表：Wi-Fi 配网（SoftAP/BLE/按键）（Raspberry Pi 5 (8GB) · R05-026） |
| [r05-rpi-pinout-027.md](./r05-rpi-pinout-027.md) | 引脚映射 | rpi | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | 树莓派 3/4/5/Zero 引脚映射速查表：BLE 安全连接 LE Secure Connections（Raspberry Pi 4B · R05-027） |
| [r05-rpi-pinout-028.md](./r05-rpi-pinout-028.md) | 引脚映射 | rpi | 以太网/LwIP：LwIP UDP 与广播 | 树莓派 3/4/5/Zero 引脚映射速查表：LwIP UDP 与广播（Raspberry Pi 3B+ · R05-028） |
| [r05-rpi-pinout-029.md](./r05-rpi-pinout-029.md) | 引脚映射 | rpi | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | 树莓派 3/4/5/Zero 引脚映射速查表：Zigbee 协调器与路由（Raspberry Pi Zero 2 W · R05-029） |
| [r05-rpi-pinout-030.md](./r05-rpi-pinout-030.md) | 引脚映射 | rpi | LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位 | 树莓派 3/4/5/Zero 引脚映射速查表：SX1262 SPI 接线与复位（Raspberry Pi CM4 · R05-030） |
| [r05-rpi-pinout-031.md](./r05-rpi-pinout-031.md) | 引脚映射 | rpi | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | 树莓派 3/4/5/Zero 引脚映射速查表：CoAP 请求/响应与 Observe（Raspberry Pi 5 (8GB) · R05-031） |
| [r05-rpi-pinout-032.md](./r05-rpi-pinout-032.md) | 引脚映射 | rpi | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | 树莓派 3/4/5/Zero 引脚映射速查表：MQTT over TLS 端口 8883（Raspberry Pi 4B · R05-032） |
| [r05-rpi-pinout-033.md](./r05-rpi-pinout-033.md) | 引脚映射 | rpi | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | 树莓派 3/4/5/Zero 引脚映射速查表：防火墙 nftables/iptables（Raspberry Pi 3B+ · R05-033） |
| [r05-rpi-periph-001.md](./r05-rpi-periph-001.md) | 外设/寄存器 | rpi | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | 树莓派 3/4/5/Zero 外设/寄存器速查表：LoRa 干扰与信道扫描（Raspberry Pi 4B · R05-001） |
| [r05-rpi-periph-002.md](./r05-rpi-periph-002.md) | 外设/寄存器 | rpi | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | 树莓派 3/4/5/Zero 外设/寄存器速查表：MQTT 吞吐与内存预算（Raspberry Pi 3B+ · R05-002） |
| [r05-rpi-periph-003.md](./r05-rpi-periph-003.md) | 外设/寄存器 | rpi | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | 树莓派 3/4/5/Zero 外设/寄存器速查表：TLS 1.2/1.3 握手与证书链（Raspberry Pi Zero 2 W · R05-003） |
| [r05-rpi-periph-004.md](./r05-rpi-periph-004.md) | 外设/寄存器 | rpi | TCP/UDP/IP/网络调试：UDP 广播与单播 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UDP 广播与单播（Raspberry Pi CM4 · R05-004） |
| [r05-rpi-periph-005.md](./r05-rpi-periph-005.md) | 外设/寄存器 | rpi | Wi-Fi/802.11：Wi-Fi 信道与 20/40 MHz 带宽 | 树莓派 3/4/5/Zero 外设/寄存器速查表：Wi-Fi 信道与 20/40 MHz 带宽（Raspberry Pi 5 (8GB) · R05-005） |
| [r05-rpi-periph-006.md](./r05-rpi-periph-006.md) | 外设/寄存器 | rpi | BLE/蓝牙低功耗：BLE Notify/Indicate 通知 | 树莓派 3/4/5/Zero 外设/寄存器速查表：BLE Notify/Indicate 通知（Raspberry Pi 4B · R05-006） |
| [r05-rpi-periph-007.md](./r05-rpi-periph-007.md) | 外设/寄存器 | rpi | 以太网/LwIP：LwIP DHCP 客户端 | 树莓派 3/4/5/Zero 外设/寄存器速查表：LwIP DHCP 客户端（Raspberry Pi 3B+ · R05-007） |
| [r05-rpi-periph-008.md](./r05-rpi-periph-008.md) | 外设/寄存器 | rpi | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | 树莓派 3/4/5/Zero 外设/寄存器速查表：Thread IPv6 地址与 SRP（Raspberry Pi Zero 2 W · R05-008） |
| [r05-rpi-periph-009.md](./r05-rpi-periph-009.md) | 外设/寄存器 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 确认帧 ACK 与重传 | 树莓派 3/4/5/Zero 外设/寄存器速查表：LoRaWAN 确认帧 ACK 与重传（Raspberry Pi CM4 · R05-009） |
| [r05-rpi-periph-010.md](./r05-rpi-periph-010.md) | 外设/寄存器 | rpi | MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突 | 树莓派 3/4/5/Zero 外设/寄存器速查表：MQTT 客户端 ID 冲突（Raspberry Pi 5 (8GB) · R05-010） |
| [r05-rpi-periph-011.md](./r05-rpi-periph-011.md) | 外设/寄存器 | rpi | TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL） | 树莓派 3/4/5/Zero 外设/寄存器速查表：AT 模组 SSL 配置（AT+CIPSSL）（Raspberry Pi 4B · R05-011） |
| [r05-rpi-periph-012.md](./r05-rpi-periph-012.md) | 外设/寄存器 | rpi | TCP/UDP/IP/网络调试：路由与默认网关 | 树莓派 3/4/5/Zero 外设/寄存器速查表：路由与默认网关（Raspberry Pi 3B+ · R05-012） |
| [r05-rpi-periph-013.md](./r05-rpi-periph-013.md) | 外设/寄存器 | rpi | Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证 | 树莓派 3/4/5/Zero 外设/寄存器速查表：Wi-Fi WPA2/WPA3 认证（Raspberry Pi Zero 2 W · R05-013） |
| [r05-rpi-periph-014.md](./r05-rpi-periph-014.md) | 外设/寄存器 | rpi | BLE/蓝牙低功耗：BLE 低功耗连接间隔 | 树莓派 3/4/5/Zero 外设/寄存器速查表：BLE 低功耗连接间隔（Raspberry Pi CM4 · R05-014） |
| [r05-rpi-periph-015.md](./r05-rpi-periph-015.md) | 外设/寄存器 | rpi | 以太网/LwIP：以太网吞吐与丢包测试 | 树莓派 3/4/5/Zero 外设/寄存器速查表：以太网吞吐与丢包测试（Raspberry Pi 5 (8GB) · R05-015） |
| [r05-rpi-periph-016.md](./r05-rpi-periph-016.md) | 外设/寄存器 | rpi | Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer） | 树莓派 3/4/5/Zero 外设/寄存器速查表：Thread 抓包（802.15.4 Sniffer）（Raspberry Pi 4B · R05-016） |
| [r05-rpi-periph-017.md](./r05-rpi-periph-017.md) | 外设/寄存器 | rpi | LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描 | 树莓派 3/4/5/Zero 外设/寄存器速查表：LoRa 干扰与信道扫描（Raspberry Pi 3B+ · R05-017） |
| [r05-rpi-periph-018.md](./r05-rpi-periph-018.md) | 外设/寄存器 | rpi | MQTT/HTTP/应用协议：MQTT 吞吐与内存预算 | 树莓派 3/4/5/Zero 外设/寄存器速查表：MQTT 吞吐与内存预算（Raspberry Pi Zero 2 W · R05-018） |
| [r05-rpi-periph-019.md](./r05-rpi-periph-019.md) | 外设/寄存器 | rpi | TLS/DTLS/安全连接：TLS 1.2/1.3 握手与证书链 | 树莓派 3/4/5/Zero 外设/寄存器速查表：TLS 1.2/1.3 握手与证书链（Raspberry Pi CM4 · R05-019） |
| [r05-rpi-periph-020.md](./r05-rpi-periph-020.md) | 外设/寄存器 | rpi | TCP/UDP/IP/网络调试：UDP 广播与单播 | 树莓派 3/4/5/Zero 外设/寄存器速查表：UDP 广播与单播（Raspberry Pi 5 (8GB) · R05-020） |
| [r05-rpi-periph-021.md](./r05-rpi-periph-021.md) | 外设/寄存器 | rpi | Wi-Fi/802.11：Wi-Fi 信道与 20/40 MHz 带宽 | 树莓派 3/4/5/Zero 外设/寄存器速查表：Wi-Fi 信道与 20/40 MHz 带宽（Raspberry Pi 4B · R05-021） |
| [r05-rpi-periph-022.md](./r05-rpi-periph-022.md) | 外设/寄存器 | rpi | BLE/蓝牙低功耗：BLE Notify/Indicate 通知 | 树莓派 3/4/5/Zero 外设/寄存器速查表：BLE Notify/Indicate 通知（Raspberry Pi 3B+ · R05-022） |
| [r05-rpi-periph-023.md](./r05-rpi-periph-023.md) | 外设/寄存器 | rpi | 以太网/LwIP：LwIP DHCP 客户端 | 树莓派 3/4/5/Zero 外设/寄存器速查表：LwIP DHCP 客户端（Raspberry Pi Zero 2 W · R05-023） |
| [r05-rpi-periph-024.md](./r05-rpi-periph-024.md) | 外设/寄存器 | rpi | Thread/Zigbee/802.15.4：Thread IPv6 地址与 SRP | 树莓派 3/4/5/Zero 外设/寄存器速查表：Thread IPv6 地址与 SRP（Raspberry Pi CM4 · R05-024） |
| [r05-rpi-wiring-001.md](./r05-rpi-wiring-001.md) | 模块接线 | rpi | 以太网/LwIP：MAC 地址与协议栈配置 | 树莓派 3/4/5/Zero 模块接线速查表：MAC 地址与协议栈配置（Raspberry Pi 3B+ · R05-001） |
| [r05-rpi-wiring-002.md](./r05-rpi-wiring-002.md) | 模块接线 | rpi | Thread/Zigbee/802.15.4：Thread 边界路由器防火墙/前缀 | 树莓派 3/4/5/Zero 模块接线速查表：Thread 边界路由器防火墙/前缀（Raspberry Pi Zero 2 W · R05-002） |
| [r05-rpi-wiring-003.md](./r05-rpi-wiring-003.md) | 模块接线 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP | 树莓派 3/4/5/Zero 模块接线速查表：LoRaWAN 入网 OTAA/ABP（Raspberry Pi CM4 · R05-003） |
| [r05-rpi-wiring-004.md](./r05-rpi-wiring-004.md) | 模块接线 | rpi | MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2 | 树莓派 3/4/5/Zero 模块接线速查表：MQTT PUBLISH QoS0/1/2（Raspberry Pi 5 (8GB) · R05-004） |
| [r05-rpi-wiring-005.md](./r05-rpi-wiring-005.md) | 模块接线 | rpi | TLS/DTLS/安全连接：CA 证书与时间校验 | 树莓派 3/4/5/Zero 模块接线速查表：CA 证书与时间校验（Raspberry Pi 4B · R05-005） |
| [r05-rpi-wiring-006.md](./r05-rpi-wiring-006.md) | 模块接线 | rpi | TCP/UDP/IP/网络调试：DNS 解析与缓存 | 树莓派 3/4/5/Zero 模块接线速查表：DNS 解析与缓存（Raspberry Pi 3B+ · R05-006） |
| [r05-rpi-wiring-007.md](./r05-rpi-wiring-007.md) | 模块接线 | rpi | Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键） | 树莓派 3/4/5/Zero 模块接线速查表：Wi-Fi 配网（SoftAP/BLE/按键）（Raspberry Pi Zero 2 W · R05-007） |
| [r05-rpi-wiring-008.md](./r05-rpi-wiring-008.md) | 模块接线 | rpi | BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections | 树莓派 3/4/5/Zero 模块接线速查表：BLE 安全连接 LE Secure Connections（Raspberry Pi CM4 · R05-008） |
| [r05-rpi-wiring-009.md](./r05-rpi-wiring-009.md) | 模块接线 | rpi | 以太网/LwIP：LwIP UDP 与广播 | 树莓派 3/4/5/Zero 模块接线速查表：LwIP UDP 与广播（Raspberry Pi 5 (8GB) · R05-009） |
| [r05-rpi-wiring-010.md](./r05-rpi-wiring-010.md) | 模块接线 | rpi | Thread/Zigbee/802.15.4：Zigbee 协调器与路由 | 树莓派 3/4/5/Zero 模块接线速查表：Zigbee 协调器与路由（Raspberry Pi 4B · R05-010） |
| [r05-rpi-wiring-011.md](./r05-rpi-wiring-011.md) | 模块接线 | rpi | LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位 | 树莓派 3/4/5/Zero 模块接线速查表：SX1262 SPI 接线与复位（Raspberry Pi 3B+ · R05-011） |
| [r05-rpi-wiring-012.md](./r05-rpi-wiring-012.md) | 模块接线 | rpi | MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe | 树莓派 3/4/5/Zero 模块接线速查表：CoAP 请求/响应与 Observe（Raspberry Pi Zero 2 W · R05-012） |
| [r05-rpi-wiring-013.md](./r05-rpi-wiring-013.md) | 模块接线 | rpi | TLS/DTLS/安全连接：MQTT over TLS 端口 8883 | 树莓派 3/4/5/Zero 模块接线速查表：MQTT over TLS 端口 8883（Raspberry Pi CM4 · R05-013） |
| [r05-rpi-wiring-014.md](./r05-rpi-wiring-014.md) | 模块接线 | rpi | TCP/UDP/IP/网络调试：防火墙 nftables/iptables | 树莓派 3/4/5/Zero 模块接线速查表：防火墙 nftables/iptables（Raspberry Pi 5 (8GB) · R05-014） |
| [r05-rpi-wiring-015.md](./r05-rpi-wiring-015.md) | 模块接线 | rpi | Wi-Fi/802.11：Wi-Fi 断线重连与状态机 | 树莓派 3/4/5/Zero 模块接线速查表：Wi-Fi 断线重连与状态机（Raspberry Pi 4B · R05-015） |
| [r05-rpi-wiring-016.md](./r05-rpi-wiring-016.md) | 模块接线 | rpi | BLE/蓝牙低功耗：BLE 多连接与连接调度 | 树莓派 3/4/5/Zero 模块接线速查表：BLE 多连接与连接调度（Raspberry Pi 3B+ · R05-016） |
| [r05-rpi-toolchain-001.md](./r05-rpi-toolchain-001.md) | 工具链命令 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 树莓派 3/4/5/Zero 工具链命令速查表：LoRaWAN 网关/ChirpStack 联调（Raspberry Pi Zero 2 W · R05-001） |
| [r05-rpi-toolchain-002.md](./r05-rpi-toolchain-002.md) | 工具链命令 | rpi | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 树莓派 3/4/5/Zero 工具链命令速查表：MQTT 主题设计与 QoS 选择（Raspberry Pi CM4 · R05-002） |
| [r05-rpi-toolchain-003.md](./r05-rpi-toolchain-003.md) | 工具链命令 | rpi | TLS/DTLS/安全连接：随机数熵源与 RNG | 树莓派 3/4/5/Zero 工具链命令速查表：随机数熵源与 RNG（Raspberry Pi 5 (8GB) · R05-003） |
| [r05-rpi-toolchain-004.md](./r05-rpi-toolchain-004.md) | 工具链命令 | rpi | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | 树莓派 3/4/5/Zero 工具链命令速查表：弱网/丢包/延迟模拟 tc netem（Raspberry Pi 4B · R05-004） |
| [r05-rpi-toolchain-005.md](./r05-rpi-toolchain-005.md) | 工具链命令 | rpi | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | 树莓派 3/4/5/Zero 工具链命令速查表：Wi-Fi STA 关联与 DHCP（Raspberry Pi 3B+ · R05-005） |
| [r05-rpi-toolchain-006.md](./r05-rpi-toolchain-006.md) | 工具链命令 | rpi | BLE/蓝牙低功耗：BLE 连接参数与 MTU | 树莓派 3/4/5/Zero 工具链命令速查表：BLE 连接参数与 MTU（Raspberry Pi Zero 2 W · R05-006） |
| [r05-rpi-toolchain-007.md](./r05-rpi-toolchain-007.md) | 工具链命令 | rpi | 以太网/LwIP：PHY 链路协商与自协商 | 树莓派 3/4/5/Zero 工具链命令速查表：PHY 链路协商与自协商（Raspberry Pi CM4 · R05-007） |
| [r05-rpi-toolchain-008.md](./r05-rpi-toolchain-008.md) | 工具链命令 | rpi | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | 树莓派 3/4/5/Zero 工具链命令速查表：Thread 入网与 Commissioner（Raspberry Pi 5 (8GB) · R05-008） |
| [r05-rpi-toolchain-009.md](./r05-rpi-toolchain-009.md) | 工具链命令 | rpi | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | 树莓派 3/4/5/Zero 工具链命令速查表：LoRaWAN ADR 与链路预算（Raspberry Pi 4B · R05-009） |
| [r05-rpi-toolchain-010.md](./r05-rpi-toolchain-010.md) | 工具链命令 | rpi | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | 树莓派 3/4/5/Zero 工具链命令速查表：MQTT 断线重连与退避（Raspberry Pi 3B+ · R05-010） |
| [r05-rpi-toolchain-011.md](./r05-rpi-toolchain-011.md) | 工具链命令 | rpi | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | 树莓派 3/4/5/Zero 工具链命令速查表：DTLS 与 UDP 安全（Raspberry Pi Zero 2 W · R05-011） |
| [r05-rpi-toolchain-012.md](./r05-rpi-toolchain-012.md) | 工具链命令 | rpi | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 树莓派 3/4/5/Zero 工具链命令速查表：LwIP 内存与 pbuf 调优（Raspberry Pi CM4 · R05-012） |
| [r05-rpi-toolchain-013.md](./r05-rpi-toolchain-013.md) | 工具链命令 | rpi | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | 树莓派 3/4/5/Zero 工具链命令速查表：Wi-Fi 天线匹配与净空（Raspberry Pi 5 (8GB) · R05-013） |
| [r05-rpi-toolchain-014.md](./r05-rpi-toolchain-014.md) | 工具链命令 | rpi | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | 树莓派 3/4/5/Zero 工具链命令速查表：BLE 网关桥接 MQTT（Raspberry Pi 4B · R05-014） |
| [r05-rpi-toolchain-015.md](./r05-rpi-toolchain-015.md) | 工具链命令 | rpi | 以太网/LwIP：PoE 供电与隔离 | 树莓派 3/4/5/Zero 工具链命令速查表：PoE 供电与隔离（Raspberry Pi 3B+ · R05-015） |
| [r05-rpi-toolchain-016.md](./r05-rpi-toolchain-016.md) | 工具链命令 | rpi | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 树莓派 3/4/5/Zero 工具链命令速查表：Matter over Thread 配网（Raspberry Pi Zero 2 W · R05-016） |
| [r05-rpi-toolchain-017.md](./r05-rpi-toolchain-017.md) | 工具链命令 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 树莓派 3/4/5/Zero 工具链命令速查表：LoRaWAN 网关/ChirpStack 联调（Raspberry Pi CM4 · R05-017） |
| [r05-rpi-toolchain-018.md](./r05-rpi-toolchain-018.md) | 工具链命令 | rpi | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 树莓派 3/4/5/Zero 工具链命令速查表：MQTT 主题设计与 QoS 选择（Raspberry Pi 5 (8GB) · R05-018） |
| [r05-rpi-toolchain-019.md](./r05-rpi-toolchain-019.md) | 工具链命令 | rpi | TLS/DTLS/安全连接：随机数熵源与 RNG | 树莓派 3/4/5/Zero 工具链命令速查表：随机数熵源与 RNG（Raspberry Pi 4B · R05-019） |
| [r05-rpi-toolchain-020.md](./r05-rpi-toolchain-020.md) | 工具链命令 | rpi | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | 树莓派 3/4/5/Zero 工具链命令速查表：弱网/丢包/延迟模拟 tc netem（Raspberry Pi 3B+ · R05-020） |
| [r05-rpi-toolchain-021.md](./r05-rpi-toolchain-021.md) | 工具链命令 | rpi | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | 树莓派 3/4/5/Zero 工具链命令速查表：Wi-Fi STA 关联与 DHCP（Raspberry Pi Zero 2 W · R05-021） |
| [r05-rpi-toolchain-022.md](./r05-rpi-toolchain-022.md) | 工具链命令 | rpi | BLE/蓝牙低功耗：BLE 连接参数与 MTU | 树莓派 3/4/5/Zero 工具链命令速查表：BLE 连接参数与 MTU（Raspberry Pi CM4 · R05-022） |
| [r05-rpi-toolchain-023.md](./r05-rpi-toolchain-023.md) | 工具链命令 | rpi | 以太网/LwIP：PHY 链路协商与自协商 | 树莓派 3/4/5/Zero 工具链命令速查表：PHY 链路协商与自协商（Raspberry Pi 5 (8GB) · R05-023） |
| [r05-rpi-toolchain-024.md](./r05-rpi-toolchain-024.md) | 工具链命令 | rpi | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | 树莓派 3/4/5/Zero 工具链命令速查表：Thread 入网与 Commissioner（Raspberry Pi 4B · R05-024） |
| [r05-rpi-error-001.md](./r05-rpi-error-001.md) | 错误码 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 树莓派 3/4/5/Zero 错误码速查表：LoRaWAN 网关/ChirpStack 联调（Raspberry Pi CM4 · R05-001） |
| [r05-rpi-error-002.md](./r05-rpi-error-002.md) | 错误码 | rpi | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 树莓派 3/4/5/Zero 错误码速查表：MQTT 主题设计与 QoS 选择（Raspberry Pi 5 (8GB) · R05-002） |
| [r05-rpi-error-003.md](./r05-rpi-error-003.md) | 错误码 | rpi | TLS/DTLS/安全连接：随机数熵源与 RNG | 树莓派 3/4/5/Zero 错误码速查表：随机数熵源与 RNG（Raspberry Pi 4B · R05-003） |
| [r05-rpi-error-004.md](./r05-rpi-error-004.md) | 错误码 | rpi | TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem | 树莓派 3/4/5/Zero 错误码速查表：弱网/丢包/延迟模拟 tc netem（Raspberry Pi 3B+ · R05-004） |
| [r05-rpi-error-005.md](./r05-rpi-error-005.md) | 错误码 | rpi | Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP | 树莓派 3/4/5/Zero 错误码速查表：Wi-Fi STA 关联与 DHCP（Raspberry Pi Zero 2 W · R05-005） |
| [r05-rpi-error-006.md](./r05-rpi-error-006.md) | 错误码 | rpi | BLE/蓝牙低功耗：BLE 连接参数与 MTU | 树莓派 3/4/5/Zero 错误码速查表：BLE 连接参数与 MTU（Raspberry Pi CM4 · R05-006） |
| [r05-rpi-error-007.md](./r05-rpi-error-007.md) | 错误码 | rpi | 以太网/LwIP：PHY 链路协商与自协商 | 树莓派 3/4/5/Zero 错误码速查表：PHY 链路协商与自协商（Raspberry Pi 5 (8GB) · R05-007） |
| [r05-rpi-error-008.md](./r05-rpi-error-008.md) | 错误码 | rpi | Thread/Zigbee/802.15.4：Thread 入网与 Commissioner | 树莓派 3/4/5/Zero 错误码速查表：Thread 入网与 Commissioner（Raspberry Pi 4B · R05-008） |
| [r05-rpi-error-009.md](./r05-rpi-error-009.md) | 错误码 | rpi | LoRaWAN/Sub-GHz：LoRaWAN ADR 与链路预算 | 树莓派 3/4/5/Zero 错误码速查表：LoRaWAN ADR 与链路预算（Raspberry Pi 3B+ · R05-009） |
| [r05-rpi-error-010.md](./r05-rpi-error-010.md) | 错误码 | rpi | MQTT/HTTP/应用协议：MQTT 断线重连与退避 | 树莓派 3/4/5/Zero 错误码速查表：MQTT 断线重连与退避（Raspberry Pi Zero 2 W · R05-010） |
| [r05-rpi-error-011.md](./r05-rpi-error-011.md) | 错误码 | rpi | TLS/DTLS/安全连接：DTLS 与 UDP 安全 | 树莓派 3/4/5/Zero 错误码速查表：DTLS 与 UDP 安全（Raspberry Pi CM4 · R05-011） |
| [r05-rpi-error-012.md](./r05-rpi-error-012.md) | 错误码 | rpi | TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优 | 树莓派 3/4/5/Zero 错误码速查表：LwIP 内存与 pbuf 调优（Raspberry Pi 5 (8GB) · R05-012） |
| [r05-rpi-error-013.md](./r05-rpi-error-013.md) | 错误码 | rpi | Wi-Fi/802.11：Wi-Fi 天线匹配与净空 | 树莓派 3/4/5/Zero 错误码速查表：Wi-Fi 天线匹配与净空（Raspberry Pi 4B · R05-013） |
| [r05-rpi-error-014.md](./r05-rpi-error-014.md) | 错误码 | rpi | BLE/蓝牙低功耗：BLE 网关桥接 MQTT | 树莓派 3/4/5/Zero 错误码速查表：BLE 网关桥接 MQTT（Raspberry Pi 3B+ · R05-014） |
| [r05-rpi-error-015.md](./r05-rpi-error-015.md) | 错误码 | rpi | 以太网/LwIP：PoE 供电与隔离 | 树莓派 3/4/5/Zero 错误码速查表：PoE 供电与隔离（Raspberry Pi Zero 2 W · R05-015） |
| [r05-rpi-error-016.md](./r05-rpi-error-016.md) | 错误码 | rpi | Thread/Zigbee/802.15.4：Matter over Thread 配网 | 树莓派 3/4/5/Zero 错误码速查表：Matter over Thread 配网（Raspberry Pi CM4 · R05-016） |
| [r05-rpi-error-017.md](./r05-rpi-error-017.md) | 错误码 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调 | 树莓派 3/4/5/Zero 错误码速查表：LoRaWAN 网关/ChirpStack 联调（Raspberry Pi 5 (8GB) · R05-017） |
| [r05-rpi-error-018.md](./r05-rpi-error-018.md) | 错误码 | rpi | MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择 | 树莓派 3/4/5/Zero 错误码速查表：MQTT 主题设计与 QoS 选择（Raspberry Pi 4B · R05-018） |
| [r05-rpi-api-001.md](./r05-rpi-api-001.md) | API 对照 | rpi | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | 树莓派 3/4/5/Zero API 对照速查表：Wi-Fi 发射功率与射频校准（Raspberry Pi 5 (8GB) · R05-001） |
| [r05-rpi-api-002.md](./r05-rpi-api-002.md) | API 对照 | rpi | BLE/蓝牙低功耗：BLE 配对与绑定 | 树莓派 3/4/5/Zero API 对照速查表：BLE 配对与绑定（Raspberry Pi 4B · R05-002） |
| [r05-rpi-api-003.md](./r05-rpi-api-003.md) | API 对照 | rpi | 以太网/LwIP：LwIP TCP 服务器/客户端 | 树莓派 3/4/5/Zero API 对照速查表：LwIP TCP 服务器/客户端（Raspberry Pi 3B+ · R05-003） |
| [r05-rpi-api-004.md](./r05-rpi-api-004.md) | API 对照 | rpi | Thread/Zigbee/802.15.4：Thread 低功耗睡眠终端（SED） | 树莓派 3/4/5/Zero API 对照速查表：Thread 低功耗睡眠终端（SED）（Raspberry Pi Zero 2 W · R05-004） |
| [r05-rpi-api-005.md](./r05-rpi-api-005.md) | API 对照 | rpi | LoRaWAN/Sub-GHz：LoRa 天线匹配与净空 | 树莓派 3/4/5/Zero API 对照速查表：LoRa 天线匹配与净空（Raspberry Pi CM4 · R05-005） |
| [r05-rpi-api-006.md](./r05-rpi-api-006.md) | API 对照 | rpi | MQTT/HTTP/应用协议：HTTP/HTTPS 请求与 JSON | 树莓派 3/4/5/Zero API 对照速查表：HTTP/HTTPS 请求与 JSON（Raspberry Pi 5 (8GB) · R05-006） |
| [r05-rpi-api-007.md](./r05-rpi-api-007.md) | API 对照 | rpi | TLS/DTLS/安全连接：X.509 证书解析与过期 | 树莓派 3/4/5/Zero API 对照速查表：X.509 证书解析与过期（Raspberry Pi 4B · R05-007） |
| [r05-rpi-api-008.md](./r05-rpi-api-008.md) | API 对照 | rpi | TCP/UDP/IP/网络调试：NAT 与端口转发 | 树莓派 3/4/5/Zero API 对照速查表：NAT 与端口转发（Raspberry Pi 3B+ · R05-008） |
| [r05-rpi-api-009.md](./r05-rpi-api-009.md) | API 对照 | rpi | Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf | 树莓派 3/4/5/Zero API 对照速查表：Wi-Fi 吞吐测试与 iperf（Raspberry Pi Zero 2 W · R05-009） |
| [r05-rpi-api-010.md](./r05-rpi-api-010.md) | API 对照 | rpi | BLE/蓝牙低功耗：BLE 天线匹配与净空 | 树莓派 3/4/5/Zero API 对照速查表：BLE 天线匹配与净空（Raspberry Pi CM4 · R05-010） |
| [r05-rpi-api-011.md](./r05-rpi-api-011.md) | API 对照 | rpi | 以太网/LwIP：以太网低功耗/唤醒（按型号） | 树莓派 3/4/5/Zero API 对照速查表：以太网低功耗/唤醒（按型号）（Raspberry Pi 5 (8GB) · R05-011） |
| [r05-rpi-api-012.md](./r05-rpi-api-012.md) | API 对照 | rpi | Thread/Zigbee/802.15.4：Thread 安全与密钥轮换 | 树莓派 3/4/5/Zero API 对照速查表：Thread 安全与密钥轮换（Raspberry Pi 4B · R05-012） |
| [r05-rpi-api-013.md](./r05-rpi-api-013.md) | API 对照 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持） | 树莓派 3/4/5/Zero API 对照速查表：LoRaWAN 固件 OTA（按支持）（Raspberry Pi 3B+ · R05-013） |
| [r05-rpi-api-014.md](./r05-rpi-api-014.md) | API 对照 | rpi | MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session | 树莓派 3/4/5/Zero API 对照速查表：MQTT CONNECT 与 Clean Session（Raspberry Pi Zero 2 W · R05-014） |
| [r05-rpi-api-015.md](./r05-rpi-api-015.md) | API 对照 | rpi | TLS/DTLS/安全连接：mbedTLS 客户端配置 | 树莓派 3/4/5/Zero API 对照速查表：mbedTLS 客户端配置（Raspberry Pi CM4 · R05-015） |
| [r05-rpi-api-016.md](./r05-rpi-api-016.md) | API 对照 | rpi | TCP/UDP/IP/网络调试：DHCP 客户端与租约 | 树莓派 3/4/5/Zero API 对照速查表：DHCP 客户端与租约（Raspberry Pi 5 (8GB) · R05-016） |
| [r05-rpi-api-017.md](./r05-rpi-api-017.md) | API 对照 | rpi | Wi-Fi/802.11：Wi-Fi 发射功率与射频校准 | 树莓派 3/4/5/Zero API 对照速查表：Wi-Fi 发射功率与射频校准（Raspberry Pi 4B · R05-017） |
| [r05-rpi-api-018.md](./r05-rpi-api-018.md) | API 对照 | rpi | BLE/蓝牙低功耗：BLE 配对与绑定 | 树莓派 3/4/5/Zero API 对照速查表：BLE 配对与绑定（Raspberry Pi 3B+ · R05-018） |
| [r05-rpi-api-019.md](./r05-rpi-api-019.md) | API 对照 | rpi | 以太网/LwIP：LwIP TCP 服务器/客户端 | 树莓派 3/4/5/Zero API 对照速查表：LwIP TCP 服务器/客户端（Raspberry Pi Zero 2 W · R05-019） |
| [r05-rpi-api-020.md](./r05-rpi-api-020.md) | API 对照 | rpi | Thread/Zigbee/802.15.4：Thread 低功耗睡眠终端（SED） | 树莓派 3/4/5/Zero API 对照速查表：Thread 低功耗睡眠终端（SED）（Raspberry Pi CM4 · R05-020） |
| [r05-rpi-porting-001.md](./r05-rpi-porting-001.md) | 移植/验证 | rpi | TLS/DTLS/安全连接：双向认证 mTLS 客户端证书 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——双向认证 mTLS 客户端证书（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-001） |
| [r05-rpi-porting-002.md](./r05-rpi-porting-002.md) | 移植/验证 | rpi | TCP/UDP/IP/网络调试：Socket 非阻塞与超时 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——Socket 非阻塞与超时（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-002） |
| [r05-rpi-porting-003.md](./r05-rpi-porting-003.md) | 移植/验证 | rpi | Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——Wi-Fi 漫游与 RSSI 门限（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-003） |
| [r05-rpi-porting-004.md](./r05-rpi-porting-004.md) | 移植/验证 | rpi | BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure） | 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——BLE 广播数据格式（AD Structure）（ESP32-S3 → 树莓派 3/4/5/Zero · R05-004） |
| [r05-rpi-porting-005.md](./r05-rpi-porting-005.md) | 移植/验证 | rpi | 以太网/LwIP：SPI 以太网 W5500 接线 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——SPI 以太网 W5500 接线（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-005） |
| [r05-rpi-porting-006.md](./r05-rpi-porting-006.md) | 移植/验证 | rpi | Thread/Zigbee/802.15.4：802.15.4 信道与发射功率 | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——802.15.4 信道与发射功率（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R05-006） |
| [r05-rpi-porting-007.md](./r05-rpi-porting-007.md) | 移植/验证 | rpi | LoRaWAN/Sub-GHz：LoRa 点对点/中继 | 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——LoRa 点对点/中继（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R05-007） |
| [r05-rpi-porting-008.md](./r05-rpi-porting-008.md) | 移植/验证 | rpi | MQTT/HTTP/应用协议：AT 模组 MQTT 指令 | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——AT 模组 MQTT 指令（STM32F4 → 树莓派 3/4/5/Zero · R05-008） |
| [r05-rpi-porting-009.md](./r05-rpi-porting-009.md) | 移植/验证 | rpi | TLS/DTLS/安全连接：TLS 抓包与密钥日志 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——TLS 抓包与密钥日志（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-009） |
| [r05-rpi-porting-010.md](./r05-rpi-porting-010.md) | 移植/验证 | rpi | TCP/UDP/IP/网络调试：网络命名空间/容器网络 | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——网络命名空间/容器网络（STM32F4 → 树莓派 3/4/5/Zero · R05-010） |
| [r05-rpi-porting-011.md](./r05-rpi-porting-011.md) | 移植/验证 | rpi | Wi-Fi/802.11：Wi-Fi OTA 下载与校验 | 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——Wi-Fi OTA 下载与校验（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R05-011） |
| [r05-rpi-porting-012.md](./r05-rpi-porting-012.md) | 移植/验证 | rpi | BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon） | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——BLE 抓包（Sniffer/btmon）（STM32F4 → 树莓派 3/4/5/Zero · R05-012） |
| [r05-rpi-porting-013.md](./r05-rpi-porting-013.md) | 移植/验证 | rpi | 以太网/LwIP：以太网 RMII/MII 引脚与时钟 | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——以太网 RMII/MII 引脚与时钟（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-013） |
| [r05-rpi-porting-014.md](./r05-rpi-porting-014.md) | 移植/验证 | rpi | Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child） | 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——Thread 节点角色（Leader/Router/Child）（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-014） |
| [r05-rpi-porting-015.md](./r05-rpi-porting-015.md) | 移植/验证 | rpi | LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率 | 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——LoRaWAN 扩频因子 SF/带宽/编码率（STM32F4 → 树莓派 3/4/5/Zero · R05-015） |

## 相关入口

- [R05 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R05-INDEX-END -->
<!-- R06-INDEX-BEGIN -->

# R06 多平台硬件速查表（RTOS / 中断优先级 / 时钟 / 看门狗 / 调度）

> 本组 R06 新增 500 张速查表（全部新建，与 R01–R05 不重复，R01–R05 仍保留在上方）；涵盖 5 个细项、7 种表型、5 个实时主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R06 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| RTOS 内核与并发（`rtos`） | 101 |
| 中断优先级与响应（`interrupt`） | 101 |
| 时钟树与定时源（`clock`） | 97 |
| 看门狗与复位安全（`watchdog`） | 103 |
| 调度与实时性（`scheduling`） | 98 |

## R06 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rpi | 150 | 引脚映射 33、外设/寄存器 24、模块接线 16、工具链命令 24、错误码 18、API 对照 20、移植/验证 15 |
| rockchip | 110 | 引脚映射 24、外设/寄存器 18、模块接线 12、工具链命令 18、错误码 13、API 对照 14、移植/验证 11 |
| allwinner | 90 | 引脚映射 20、外设/寄存器 14、模块接线 10、工具链命令 14、错误码 11、API 对照 12、移植/验证 9 |
| other-sbc | 100 | 引脚映射 22、外设/寄存器 16、模块接线 11、工具链命令 16、错误码 12、API 对照 13、移植/验证 10 |
| linux-tools | 50 | 引脚映射 11、外设/寄存器 8、模块接线 6、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |

## 全部 R06 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r06-allwinner-pinout-001.md](./r06-allwinner-pinout-001.md) | 引脚映射 | allwinner | 时钟树与定时源：多核 DVFS 与时钟域 | 全志 H3 引脚映射速查表：多核 DVFS 与时钟域（Allwinner H3（Orange Pi PC/Zero） · R06-001） |
| [r06-allwinner-pinout-002.md](./r06-allwinner-pinout-002.md) | 引脚映射 | allwinner | 看门狗与复位安全：wdctl 与 watchdog 状态 | 全志 H6 引脚映射速查表：wdctl 与 watchdog 状态（Allwinner H6（Orange Pi 3/One Plus） · R06-002） |
| [r06-allwinner-pinout-003.md](./r06-allwinner-pinout-003.md) | 引脚映射 | allwinner | 调度与实时性：isolcpus 与 nohz_full | 全志 A64 引脚映射速查表：isolcpus 与 nohz_full（Allwinner A64（Pine64/Orange Pi Win） · R06-003） |
| [r06-allwinner-pinout-004.md](./r06-allwinner-pinout-004.md) | 引脚映射 | allwinner | RTOS 内核与并发：POSIX 线程与互斥量/条件变量 | 全志 D1 引脚映射速查表：POSIX 线程与互斥量/条件变量（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-004） |
| [r06-allwinner-pinout-005.md](./r06-allwinner-pinout-005.md) | 引脚映射 | allwinner | 中断优先级与响应：中断优先级反转与屏蔽 | 全志 H616 引脚映射速查表：中断优先级反转与屏蔽（Allwinner H616（Orange Pi Zero 2/3） · R06-005） |
| [r06-allwinner-pinout-006.md](./r06-allwinner-pinout-006.md) | 引脚映射 | allwinner | 时钟树与定时源：RTC 日历与闹钟唤醒 | 全志 H3 引脚映射速查表：RTC 日历与闹钟唤醒（Allwinner H3（Orange Pi PC/Zero） · R06-006） |
| [r06-allwinner-pinout-007.md](./r06-allwinner-pinout-007.md) | 引脚映射 | allwinner | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | 全志 H6 引脚映射速查表：RP2040 WATCHDOG 寄存器（Allwinner H6（Orange Pi 3/One Plus） · R06-007） |
| [r06-allwinner-pinout-008.md](./r06-allwinner-pinout-008.md) | 引脚映射 | allwinner | 调度与实时性：线程栈水位与内存锁定 | 全志 A64 引脚映射速查表：线程栈水位与内存锁定（Allwinner A64（Pine64/Orange Pi Win） · R06-008） |
| [r06-allwinner-pinout-009.md](./r06-allwinner-pinout-009.md) | 引脚映射 | allwinner | RTOS 内核与并发：实时线程健康监控与看门狗 | 全志 D1 引脚映射速查表：实时线程健康监控与看门狗（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-009） |
| [r06-allwinner-pinout-010.md](./r06-allwinner-pinout-010.md) | 引脚映射 | allwinner | 中断优先级与响应：按键中断与任务通知 | 全志 H616 引脚映射速查表：按键中断与任务通知（Allwinner H616（Orange Pi Zero 2/3） · R06-010） |
| [r06-allwinner-pinout-011.md](./r06-allwinner-pinout-011.md) | 引脚映射 | allwinner | 时钟树与定时源：时钟故障与内核日志定位 | 全志 H3 引脚映射速查表：时钟故障与内核日志定位（Allwinner H3（Orange Pi PC/Zero） · R06-011） |
| [r06-allwinner-pinout-012.md](./r06-allwinner-pinout-012.md) | 引脚映射 | allwinner | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | 全志 H6 引脚映射速查表：独立看门狗 IWDG 超时计算（Allwinner H6（Orange Pi 3/One Plus） · R06-012） |
| [r06-allwinner-pinout-013.md](./r06-allwinner-pinout-013.md) | 引脚映射 | allwinner | 调度与实时性：实时优先级与就绪队列 | 全志 A64 引脚映射速查表：实时优先级与就绪队列（Allwinner A64（Pine64/Orange Pi Win） · R06-013） |
| [r06-allwinner-pinout-014.md](./r06-allwinner-pinout-014.md) | 引脚映射 | allwinner | RTOS 内核与并发：实时线程栈与内存水位监控 | 全志 D1 引脚映射速查表：实时线程栈与内存水位监控（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-014） |
| [r06-allwinner-pinout-015.md](./r06-allwinner-pinout-015.md) | 引脚映射 | allwinner | 中断优先级与响应：中断屏蔽与线程优先级屏蔽 | 全志 H616 引脚映射速查表：中断屏蔽与线程优先级屏蔽（Allwinner H616（Orange Pi Zero 2/3） · R06-015） |
| [r06-allwinner-pinout-016.md](./r06-allwinner-pinout-016.md) | 引脚映射 | allwinner | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | 全志 H3 引脚映射速查表：RTC 时钟源 LSE 与 LSI 校准（Allwinner H3（Orange Pi PC/Zero） · R06-016） |
| [r06-allwinner-pinout-017.md](./r06-allwinner-pinout-017.md) | 引脚映射 | allwinner | 看门狗与复位安全：看门狗复位标志与原因 | 全志 H6 引脚映射速查表：看门狗复位标志与原因（Allwinner H6（Orange Pi 3/One Plus） · R06-017） |
| [r06-allwinner-pinout-018.md](./r06-allwinner-pinout-018.md) | 引脚映射 | allwinner | 调度与实时性：CPU 负载与 cpuidle 统计 | 全志 A64 引脚映射速查表：CPU 负载与 cpuidle 统计（Allwinner A64（Pine64/Orange Pi Win） · R06-018） |
| [r06-allwinner-pinout-019.md](./r06-allwinner-pinout-019.md) | 引脚映射 | allwinner | RTOS 内核与并发：eventfd 与多线程事件同步 | 全志 D1 引脚映射速查表：eventfd 与多线程事件同步（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-019） |
| [r06-allwinner-pinout-020.md](./r06-allwinner-pinout-020.md) | 引脚映射 | allwinner | 中断优先级与响应：定时器更新与比较中断 | 全志 H616 引脚映射速查表：定时器更新与比较中断（Allwinner H616（Orange Pi Zero 2/3） · R06-020） |
| [r06-allwinner-periph-001.md](./r06-allwinner-periph-001.md) | 外设/寄存器 | allwinner | 看门狗与复位安全：看门狗启动与关闭顺序 | 全志 H6 外设/寄存器速查表：看门狗启动与关闭顺序（Allwinner H6（Orange Pi 3/One Plus） · R06-001） |
| [r06-allwinner-periph-002.md](./r06-allwinner-periph-002.md) | 外设/寄存器 | allwinner | 调度与实时性：死锁与锁顺序 | 全志 A64 外设/寄存器速查表：死锁与锁顺序（Allwinner A64（Pine64/Orange Pi Win） · R06-002） |
| [r06-allwinner-periph-003.md](./r06-allwinner-periph-003.md) | 外设/寄存器 | allwinner | RTOS 内核与并发：perf/ftrace 调度追踪 | 全志 D1 外设/寄存器速查表：perf/ftrace 调度追踪（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-003） |
| [r06-allwinner-periph-004.md](./r06-allwinner-periph-004.md) | 外设/寄存器 | allwinner | 中断优先级与响应：中断向量命名与启动文件 | 全志 H616 外设/寄存器速查表：中断向量命名与启动文件（Allwinner H616（Orange Pi Zero 2/3） · R06-004） |
| [r06-allwinner-periph-005.md](./r06-allwinner-periph-005.md) | 外设/寄存器 | allwinner | 时钟树与定时源：HSE 与 HSI 起振及切换 | 全志 H3 外设/寄存器速查表：HSE 与 HSI 起振及切换（Allwinner H3（Orange Pi PC/Zero） · R06-005） |
| [r06-allwinner-periph-006.md](./r06-allwinner-periph-006.md) | 外设/寄存器 | allwinner | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | 全志 H6 外设/寄存器速查表：窗口看门狗 WWDG 窗口（Allwinner H6（Orange Pi 3/One Plus） · R06-006） |
| [r06-allwinner-periph-007.md](./r06-allwinner-periph-007.md) | 外设/寄存器 | allwinner | 调度与实时性：速率单调调度与实时任务模型 | 全志 A64 外设/寄存器速查表：速率单调调度与实时任务模型（Allwinner A64（Pine64/Orange Pi Win） · R06-007） |
| [r06-allwinner-periph-008.md](./r06-allwinner-periph-008.md) | 外设/寄存器 | allwinner | RTOS 内核与并发：POSIX 消息队列与阻塞超时 | 全志 D1 外设/寄存器速查表：POSIX 消息队列与阻塞超时（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-008） |
| [r06-allwinner-periph-009.md](./r06-allwinner-periph-009.md) | 外设/寄存器 | allwinner | 中断优先级与响应：本地中断屏蔽与临界区保护 | 全志 H616 外设/寄存器速查表：本地中断屏蔽与临界区保护（Allwinner H616（Orange Pi Zero 2/3） · R06-009） |
| [r06-allwinner-periph-010.md](./r06-allwinner-periph-010.md) | 外设/寄存器 | allwinner | 时钟树与定时源：MSI 多速内部时钟 | 全志 H3 外设/寄存器速查表：MSI 多速内部时钟（Allwinner H3（Orange Pi PC/Zero） · R06-010） |
| [r06-allwinner-periph-011.md](./r06-allwinner-periph-011.md) | 外设/寄存器 | allwinner | 看门狗与复位安全：早期唤醒中断 EWI | 全志 H6 外设/寄存器速查表：早期唤醒中断 EWI（Allwinner H6（Orange Pi 3/One Plus） · R06-011） |
| [r06-allwinner-periph-012.md](./r06-allwinner-periph-012.md) | 外设/寄存器 | allwinner | 调度与实时性：线程周期与截止时间 | 全志 A64 外设/寄存器速查表：线程周期与截止时间（Allwinner A64（Pine64/Orange Pi Win） · R06-012） |
| [r06-allwinner-periph-013.md](./r06-allwinner-periph-013.md) | 外设/寄存器 | allwinner | RTOS 内核与并发：条件变量与直接线程唤醒 | 全志 D1 外设/寄存器速查表：条件变量与直接线程唤醒（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-013） |
| [r06-allwinner-periph-014.md](./r06-allwinner-periph-014.md) | 外设/寄存器 | allwinner | 中断优先级与响应：中断标志/状态清除与重复触发 | 全志 H616 外设/寄存器速查表：中断标志/状态清除与重复触发（Allwinner H616（Orange Pi Zero 2/3） · R06-014） |
| [r06-allwinner-wiring-001.md](./r06-allwinner-wiring-001.md) | 模块接线 | allwinner | 看门狗与复位安全：早期唤醒中断 EWI | 全志 A64 模块接线速查表：早期唤醒中断 EWI（Allwinner A64（Pine64/Orange Pi Win） · R06-001） |
| [r06-allwinner-wiring-002.md](./r06-allwinner-wiring-002.md) | 模块接线 | allwinner | 调度与实时性：线程周期与截止时间 | 全志 D1 模块接线速查表：线程周期与截止时间（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-002） |
| [r06-allwinner-wiring-003.md](./r06-allwinner-wiring-003.md) | 模块接线 | allwinner | RTOS 内核与并发：条件变量与直接线程唤醒 | 全志 H616 模块接线速查表：条件变量与直接线程唤醒（Allwinner H616（Orange Pi Zero 2/3） · R06-003） |
| [r06-allwinner-wiring-004.md](./r06-allwinner-wiring-004.md) | 模块接线 | allwinner | 中断优先级与响应：中断标志/状态清除与重复触发 | 全志 H3 模块接线速查表：中断标志/状态清除与重复触发（Allwinner H3（Orange Pi PC/Zero） · R06-004） |
| [r06-allwinner-wiring-005.md](./r06-allwinner-wiring-005.md) | 模块接线 | allwinner | 时钟树与定时源：定时器预分频与计数周期 | 全志 H6 模块接线速查表：定时器预分频与计数周期（Allwinner H6（Orange Pi 3/One Plus） · R06-005） |
| [r06-allwinner-wiring-006.md](./r06-allwinner-wiring-006.md) | 模块接线 | allwinner | 看门狗与复位安全：看门狗在 Tickless 下的处理 | 全志 A64 模块接线速查表：看门狗在 Tickless 下的处理（Allwinner A64（Pine64/Orange Pi Win） · R06-006） |
| [r06-allwinner-wiring-007.md](./r06-allwinner-wiring-007.md) | 模块接线 | allwinner | 调度与实时性：多核负载均衡与 CPU 亲和 | 全志 D1 模块接线速查表：多核负载均衡与 CPU 亲和（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-007） |
| [r06-allwinner-wiring-008.md](./r06-allwinner-wiring-008.md) | 模块接线 | allwinner | RTOS 内核与并发：用户态/内核内存分配与锁页 | 全志 H616 模块接线速查表：用户态/内核内存分配与锁页（Allwinner H616（Orange Pi Zero 2/3） · R06-008） |
| [r06-allwinner-wiring-009.md](./r06-allwinner-wiring-009.md) | 模块接线 | allwinner | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | 全志 H3 模块接线速查表：PLIC 与 CLIC 中断控制器（Allwinner H3（Orange Pi PC/Zero） · R06-009） |
| [r06-allwinner-wiring-010.md](./r06-allwinner-wiring-010.md) | 模块接线 | allwinner | 时钟树与定时源：Linux clocksource 与 arch_timer | 全志 H6 模块接线速查表：Linux clocksource 与 arch_timer（Allwinner H6（Orange Pi 3/One Plus） · R06-010） |
| [r06-allwinner-toolchain-001.md](./r06-allwinner-toolchain-001.md) | 工具链命令 | allwinner | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | 全志 D1 工具链命令速查表：PLIC 与 CLIC 中断控制器（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-001） |
| [r06-allwinner-toolchain-002.md](./r06-allwinner-toolchain-002.md) | 工具链命令 | allwinner | 时钟树与定时源：Linux clocksource 与 arch_timer | 全志 H616 工具链命令速查表：Linux clocksource 与 arch_timer（Allwinner H616（Orange Pi Zero 2/3） · R06-002） |
| [r06-allwinner-toolchain-003.md](./r06-allwinner-toolchain-003.md) | 工具链命令 | allwinner | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | 全志 H3 工具链命令速查表：MSP430 WDT_A 间隔模式（Allwinner H3（Orange Pi PC/Zero） · R06-003） |
| [r06-allwinner-toolchain-004.md](./r06-allwinner-toolchain-004.md) | 工具链命令 | allwinner | 调度与实时性：cyclictest 延迟测量 | 全志 H6 工具链命令速查表：cyclictest 延迟测量（Allwinner H6（Orange Pi 3/One Plus） · R06-004） |
| [r06-allwinner-toolchain-005.md](./r06-allwinner-toolchain-005.md) | 工具链命令 | allwinner | RTOS 内核与并发：Linux IPC（共享内存/消息队列/socket） | 全志 A64 工具链命令速查表：Linux IPC（共享内存/消息队列/socket）（Allwinner A64（Pine64/Orange Pi Win） · R06-005） |
| [r06-allwinner-toolchain-006.md](./r06-allwinner-toolchain-006.md) | 工具链命令 | allwinner | 中断优先级与响应：内核 Oops/panic 与故障日志定位 | 全志 D1 工具链命令速查表：内核 Oops/panic 与故障日志定位（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-006） |
| [r06-allwinner-toolchain-007.md](./r06-allwinner-toolchain-007.md) | 工具链命令 | allwinner | 时钟树与定时源：外部 32.768 kHz 晶振 | 全志 H616 工具链命令速查表：外部 32.768 kHz 晶振（Allwinner H616（Orange Pi Zero 2/3） · R06-007） |
| [r06-allwinner-toolchain-008.md](./r06-allwinner-toolchain-008.md) | 工具链命令 | allwinner | 看门狗与复位安全：看门狗与 Bootloader 交接 | 全志 H3 工具链命令速查表：看门狗与 Bootloader 交接（Allwinner H3（Orange Pi PC/Zero） · R06-008） |
| [r06-allwinner-toolchain-009.md](./r06-allwinner-toolchain-009.md) | 工具链命令 | allwinner | 调度与实时性：优先级天花板协议 | 全志 H6 工具链命令速查表：优先级天花板协议（Allwinner H6（Orange Pi 3/One Plus） · R06-009） |
| [r06-allwinner-toolchain-010.md](./r06-allwinner-toolchain-010.md) | 工具链命令 | allwinner | RTOS 内核与并发：线程优先级与中断亲和规则 | 全志 A64 工具链命令速查表：线程优先级与中断亲和规则（Allwinner A64（Pine64/Orange Pi Win） · R06-010） |
| [r06-allwinner-toolchain-011.md](./r06-allwinner-toolchain-011.md) | 工具链命令 | allwinner | 中断优先级与响应：GIC 中断优先级与抢占 | 全志 D1 工具链命令速查表：GIC 中断优先级与抢占（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-011） |
| [r06-allwinner-toolchain-012.md](./r06-allwinner-toolchain-012.md) | 工具链命令 | allwinner | 时钟树与定时源：PLL 倍频与分频配置 | 全志 H616 工具链命令速查表：PLL 倍频与分频配置（Allwinner H616（Orange Pi Zero 2/3） · R06-012） |
| [r06-allwinner-toolchain-013.md](./r06-allwinner-toolchain-013.md) | 工具链命令 | allwinner | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | 全志 H3 工具链命令速查表：任务看门狗 TWDT 与喂狗（Allwinner H3（Orange Pi PC/Zero） · R06-013） |
| [r06-allwinner-toolchain-014.md](./r06-allwinner-toolchain-014.md) | 工具链命令 | allwinner | 调度与实时性：最早截止优先与 SCHED_DEADLINE | 全志 H6 工具链命令速查表：最早截止优先与 SCHED_DEADLINE（Allwinner H6（Orange Pi 3/One Plus） · R06-014） |
| [r06-allwinner-error-001.md](./r06-allwinner-error-001.md) | 错误码 | allwinner | 看门狗与复位安全：看门狗启动与关闭顺序 | 全志 H616 错误码速查表：看门狗启动与关闭顺序（Allwinner H616（Orange Pi Zero 2/3） · R06-001） |
| [r06-allwinner-error-002.md](./r06-allwinner-error-002.md) | 错误码 | allwinner | 调度与实时性：死锁与锁顺序 | 全志 H3 错误码速查表：死锁与锁顺序（Allwinner H3（Orange Pi PC/Zero） · R06-002） |
| [r06-allwinner-error-003.md](./r06-allwinner-error-003.md) | 错误码 | allwinner | RTOS 内核与并发：perf/ftrace 调度追踪 | 全志 H6 错误码速查表：perf/ftrace 调度追踪（Allwinner H6（Orange Pi 3/One Plus） · R06-003） |
| [r06-allwinner-error-004.md](./r06-allwinner-error-004.md) | 错误码 | allwinner | 中断优先级与响应：中断向量命名与启动文件 | 全志 A64 错误码速查表：中断向量命名与启动文件（Allwinner A64（Pine64/Orange Pi Win） · R06-004） |
| [r06-allwinner-error-005.md](./r06-allwinner-error-005.md) | 错误码 | allwinner | 时钟树与定时源：HSE 与 HSI 起振及切换 | 全志 D1 错误码速查表：HSE 与 HSI 起振及切换（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-005） |
| [r06-allwinner-error-006.md](./r06-allwinner-error-006.md) | 错误码 | allwinner | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | 全志 H616 错误码速查表：窗口看门狗 WWDG 窗口（Allwinner H616（Orange Pi Zero 2/3） · R06-006） |
| [r06-allwinner-error-007.md](./r06-allwinner-error-007.md) | 错误码 | allwinner | 调度与实时性：速率单调调度与实时任务模型 | 全志 H3 错误码速查表：速率单调调度与实时任务模型（Allwinner H3（Orange Pi PC/Zero） · R06-007） |
| [r06-allwinner-error-008.md](./r06-allwinner-error-008.md) | 错误码 | allwinner | RTOS 内核与并发：POSIX 消息队列与阻塞超时 | 全志 H6 错误码速查表：POSIX 消息队列与阻塞超时（Allwinner H6（Orange Pi 3/One Plus） · R06-008） |
| [r06-allwinner-error-009.md](./r06-allwinner-error-009.md) | 错误码 | allwinner | 中断优先级与响应：本地中断屏蔽与临界区保护 | 全志 A64 错误码速查表：本地中断屏蔽与临界区保护（Allwinner A64（Pine64/Orange Pi Win） · R06-009） |
| [r06-allwinner-error-010.md](./r06-allwinner-error-010.md) | 错误码 | allwinner | 时钟树与定时源：MSI 多速内部时钟 | 全志 D1 错误码速查表：MSI 多速内部时钟（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-010） |
| [r06-allwinner-error-011.md](./r06-allwinner-error-011.md) | 错误码 | allwinner | 看门狗与复位安全：早期唤醒中断 EWI | 全志 H616 错误码速查表：早期唤醒中断 EWI（Allwinner H616（Orange Pi Zero 2/3） · R06-011） |
| [r06-allwinner-api-001.md](./r06-allwinner-api-001.md) | API 对照 | allwinner | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | 全志 H3 API 对照速查表：窗口看门狗 WWDG 窗口（Allwinner H3（Orange Pi PC/Zero） · R06-001） |
| [r06-allwinner-api-002.md](./r06-allwinner-api-002.md) | API 对照 | allwinner | 调度与实时性：速率单调调度与实时任务模型 | 全志 H6 API 对照速查表：速率单调调度与实时任务模型（Allwinner H6（Orange Pi 3/One Plus） · R06-002） |
| [r06-allwinner-api-003.md](./r06-allwinner-api-003.md) | API 对照 | allwinner | RTOS 内核与并发：POSIX 消息队列与阻塞超时 | 全志 A64 API 对照速查表：POSIX 消息队列与阻塞超时（Allwinner A64（Pine64/Orange Pi Win） · R06-003） |
| [r06-allwinner-api-004.md](./r06-allwinner-api-004.md) | API 对照 | allwinner | 中断优先级与响应：本地中断屏蔽与临界区保护 | 全志 D1 API 对照速查表：本地中断屏蔽与临界区保护（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-004） |
| [r06-allwinner-api-005.md](./r06-allwinner-api-005.md) | API 对照 | allwinner | 时钟树与定时源：MSI 多速内部时钟 | 全志 H616 API 对照速查表：MSI 多速内部时钟（Allwinner H616（Orange Pi Zero 2/3） · R06-005） |
| [r06-allwinner-api-006.md](./r06-allwinner-api-006.md) | API 对照 | allwinner | 看门狗与复位安全：早期唤醒中断 EWI | 全志 H3 API 对照速查表：早期唤醒中断 EWI（Allwinner H3（Orange Pi PC/Zero） · R06-006） |
| [r06-allwinner-api-007.md](./r06-allwinner-api-007.md) | API 对照 | allwinner | 调度与实时性：线程周期与截止时间 | 全志 H6 API 对照速查表：线程周期与截止时间（Allwinner H6（Orange Pi 3/One Plus） · R06-007） |
| [r06-allwinner-api-008.md](./r06-allwinner-api-008.md) | API 对照 | allwinner | RTOS 内核与并发：条件变量与直接线程唤醒 | 全志 A64 API 对照速查表：条件变量与直接线程唤醒（Allwinner A64（Pine64/Orange Pi Win） · R06-008） |
| [r06-allwinner-api-009.md](./r06-allwinner-api-009.md) | API 对照 | allwinner | 中断优先级与响应：中断标志/状态清除与重复触发 | 全志 D1 API 对照速查表：中断标志/状态清除与重复触发（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-009） |
| [r06-allwinner-api-010.md](./r06-allwinner-api-010.md) | API 对照 | allwinner | 时钟树与定时源：定时器预分频与计数周期 | 全志 H616 API 对照速查表：定时器预分频与计数周期（Allwinner H616（Orange Pi Zero 2/3） · R06-010） |
| [r06-allwinner-api-011.md](./r06-allwinner-api-011.md) | API 对照 | allwinner | 看门狗与复位安全：看门狗在 Tickless 下的处理 | 全志 H3 API 对照速查表：看门狗在 Tickless 下的处理（Allwinner H3（Orange Pi PC/Zero） · R06-011） |
| [r06-allwinner-api-012.md](./r06-allwinner-api-012.md) | API 对照 | allwinner | 调度与实时性：多核负载均衡与 CPU 亲和 | 全志 H6 API 对照速查表：多核负载均衡与 CPU 亲和（Allwinner H6（Orange Pi 3/One Plus） · R06-012） |
| [r06-allwinner-porting-001.md](./r06-allwinner-porting-001.md) | 移植/验证 | allwinner | RTOS 内核与并发：实时线程健康监控与看门狗 | 全志 H6 移植/验证速查表：从 STM32F4 迁到 全志 H6——实时线程健康监控与看门狗（STM32F4 → 全志 H6 · R06-001） |
| [r06-allwinner-porting-002.md](./r06-allwinner-porting-002.md) | 移植/验证 | allwinner | 中断优先级与响应：按键中断与任务通知 | 全志 A64 移植/验证速查表：从 BeagleBone Black 迁到 全志 A64——按键中断与任务通知（BeagleBone Black → 全志 A64 · R06-002） |
| [r06-allwinner-porting-003.md](./r06-allwinner-porting-003.md) | 移植/验证 | allwinner | 时钟树与定时源：时钟故障与内核日志定位 | 全志 D1 移植/验证速查表：从 ESP32-S3 迁到 全志 D1——时钟故障与内核日志定位（ESP32-S3 → 全志 D1 · R06-003） |
| [r06-allwinner-porting-004.md](./r06-allwinner-porting-004.md) | 移植/验证 | allwinner | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | 全志 H616 移植/验证速查表：从 STM32F4 迁到 全志 H616——独立看门狗 IWDG 超时计算（STM32F4 → 全志 H616 · R06-004） |
| [r06-allwinner-porting-005.md](./r06-allwinner-porting-005.md) | 移植/验证 | allwinner | 调度与实时性：实时优先级与就绪队列 | 全志 H3 移植/验证速查表：从 ESP32-S3 迁到 全志 H3——实时优先级与就绪队列（ESP32-S3 → 全志 H3 · R06-005） |
| [r06-allwinner-porting-006.md](./r06-allwinner-porting-006.md) | 移植/验证 | allwinner | RTOS 内核与并发：实时线程栈与内存水位监控 | 全志 H6 移植/验证速查表：从 树莓派 5 迁到 全志 H6——实时线程栈与内存水位监控（树莓派 5 → 全志 H6 · R06-006） |
| [r06-allwinner-porting-007.md](./r06-allwinner-porting-007.md) | 移植/验证 | allwinner | 中断优先级与响应：中断屏蔽与线程优先级屏蔽 | 全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——中断屏蔽与线程优先级屏蔽（STM32F4 → 全志 A64 · R06-007） |
| [r06-allwinner-porting-008.md](./r06-allwinner-porting-008.md) | 移植/验证 | allwinner | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | 全志 D1 移植/验证速查表：从 树莓派 5 迁到 全志 D1——RTC 时钟源 LSE 与 LSI 校准（树莓派 5 → 全志 D1 · R06-008） |
| [r06-allwinner-porting-009.md](./r06-allwinner-porting-009.md) | 移植/验证 | allwinner | 看门狗与复位安全：看门狗复位标志与原因 | 全志 H616 移植/验证速查表：从 树莓派 5 迁到 全志 H616——看门狗复位标志与原因（树莓派 5 → 全志 H616 · R06-009） |
| [r06-linux-tools-pinout-001.md](./r06-linux-tools-pinout-001.md) | 引脚映射 | linux-tools | RTOS 内核与并发：Linux IPC（共享内存/消息队列/socket） | Linux pinmux/设备树/工具 引脚映射速查表：Linux IPC（共享内存/消息队列/socket）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-001） |
| [r06-linux-tools-pinout-002.md](./r06-linux-tools-pinout-002.md) | 引脚映射 | linux-tools | 中断优先级与响应：内核 Oops/panic 与故障日志定位 | Linux pinmux/设备树/工具 引脚映射速查表：内核 Oops/panic 与故障日志定位（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-002） |
| [r06-linux-tools-pinout-003.md](./r06-linux-tools-pinout-003.md) | 引脚映射 | linux-tools | 时钟树与定时源：外部 32.768 kHz 晶振 | Linux pinmux/设备树/工具 引脚映射速查表：外部 32.768 kHz 晶振（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-003） |
| [r06-linux-tools-pinout-004.md](./r06-linux-tools-pinout-004.md) | 引脚映射 | linux-tools | 看门狗与复位安全：看门狗与 Bootloader 交接 | Linux pinmux/设备树/工具 引脚映射速查表：看门狗与 Bootloader 交接（Device Tree Compiler（dtc 1.7.x） · R06-004） |
| [r06-linux-tools-pinout-005.md](./r06-linux-tools-pinout-005.md) | 引脚映射 | linux-tools | 调度与实时性：优先级天花板协议 | Linux pinmux/设备树/工具 引脚映射速查表：优先级天花板协议（Linux pwm/pinctrl/watchdog 子系统 · R06-005） |
| [r06-linux-tools-pinout-006.md](./r06-linux-tools-pinout-006.md) | 引脚映射 | linux-tools | RTOS 内核与并发：线程优先级与中断亲和规则 | Linux pinmux/设备树/工具 引脚映射速查表：线程优先级与中断亲和规则（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-006） |
| [r06-linux-tools-pinout-007.md](./r06-linux-tools-pinout-007.md) | 引脚映射 | linux-tools | 中断优先级与响应：GIC 中断优先级与抢占 | Linux pinmux/设备树/工具 引脚映射速查表：GIC 中断优先级与抢占（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-007） |
| [r06-linux-tools-pinout-008.md](./r06-linux-tools-pinout-008.md) | 引脚映射 | linux-tools | 时钟树与定时源：PLL 倍频与分频配置 | Linux pinmux/设备树/工具 引脚映射速查表：PLL 倍频与分频配置（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-008） |
| [r06-linux-tools-pinout-009.md](./r06-linux-tools-pinout-009.md) | 引脚映射 | linux-tools | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | Linux pinmux/设备树/工具 引脚映射速查表：任务看门狗 TWDT 与喂狗（Device Tree Compiler（dtc 1.7.x） · R06-009） |
| [r06-linux-tools-pinout-010.md](./r06-linux-tools-pinout-010.md) | 引脚映射 | linux-tools | 调度与实时性：最早截止优先与 SCHED_DEADLINE | Linux pinmux/设备树/工具 引脚映射速查表：最早截止优先与 SCHED_DEADLINE（Linux pwm/pinctrl/watchdog 子系统 · R06-010） |
| [r06-linux-tools-pinout-011.md](./r06-linux-tools-pinout-011.md) | 引脚映射 | linux-tools | RTOS 内核与并发：POSIX 信号量与 futex 等待 | Linux pinmux/设备树/工具 引脚映射速查表：POSIX 信号量与 futex 等待（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-011） |
| [r06-linux-tools-periph-001.md](./r06-linux-tools-periph-001.md) | 外设/寄存器 | linux-tools | 看门狗与复位安全：看门狗复位标志与原因 | Linux pinmux/设备树/工具 外设/寄存器速查表：看门狗复位标志与原因（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-001） |
| [r06-linux-tools-periph-002.md](./r06-linux-tools-periph-002.md) | 外设/寄存器 | linux-tools | 调度与实时性：CPU 负载与 cpuidle 统计 | Linux pinmux/设备树/工具 外设/寄存器速查表：CPU 负载与 cpuidle 统计（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-002） |
| [r06-linux-tools-periph-003.md](./r06-linux-tools-periph-003.md) | 外设/寄存器 | linux-tools | RTOS 内核与并发：eventfd 与多线程事件同步 | Linux pinmux/设备树/工具 外设/寄存器速查表：eventfd 与多线程事件同步（Device Tree Compiler（dtc 1.7.x） · R06-003） |
| [r06-linux-tools-periph-004.md](./r06-linux-tools-periph-004.md) | 外设/寄存器 | linux-tools | 中断优先级与响应：定时器更新与比较中断 | Linux pinmux/设备树/工具 外设/寄存器速查表：定时器更新与比较中断（Linux pwm/pinctrl/watchdog 子系统 · R06-004） |
| [r06-linux-tools-periph-005.md](./r06-linux-tools-periph-005.md) | 外设/寄存器 | linux-tools | 时钟树与定时源：看门狗时钟 LSI 偏差 | Linux pinmux/设备树/工具 外设/寄存器速查表：看门狗时钟 LSI 偏差（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-005） |
| [r06-linux-tools-periph-006.md](./r06-linux-tools-periph-006.md) | 外设/寄存器 | linux-tools | 看门狗与复位安全：看门狗超时与 LSI 公差 | Linux pinmux/设备树/工具 外设/寄存器速查表：看门狗超时与 LSI 公差（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-006） |
| [r06-linux-tools-periph-007.md](./r06-linux-tools-periph-007.md) | 外设/寄存器 | linux-tools | 调度与实时性：看门狗与调度健康监控 | Linux pinmux/设备树/工具 外设/寄存器速查表：看门狗与调度健康监控（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-007） |
| [r06-linux-tools-periph-008.md](./r06-linux-tools-periph-008.md) | 外设/寄存器 | linux-tools | RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍 | Linux pinmux/设备树/工具 外设/寄存器速查表：NO_HZ_IDLE 与 tickless 节拍（Device Tree Compiler（dtc 1.7.x） · R06-008） |
| [r06-linux-tools-wiring-001.md](./r06-linux-tools-wiring-001.md) | 模块接线 | linux-tools | 中断优先级与响应：中断标志/状态清除与重复触发 | Linux pinmux/设备树/工具 模块接线速查表：中断标志/状态清除与重复触发（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-001） |
| [r06-linux-tools-wiring-002.md](./r06-linux-tools-wiring-002.md) | 模块接线 | linux-tools | 时钟树与定时源：定时器预分频与计数周期 | Linux pinmux/设备树/工具 模块接线速查表：定时器预分频与计数周期（Device Tree Compiler（dtc 1.7.x） · R06-002） |
| [r06-linux-tools-wiring-003.md](./r06-linux-tools-wiring-003.md) | 模块接线 | linux-tools | 看门狗与复位安全：看门狗在 Tickless 下的处理 | Linux pinmux/设备树/工具 模块接线速查表：看门狗在 Tickless 下的处理（Linux pwm/pinctrl/watchdog 子系统 · R06-003） |
| [r06-linux-tools-wiring-004.md](./r06-linux-tools-wiring-004.md) | 模块接线 | linux-tools | 调度与实时性：多核负载均衡与 CPU 亲和 | Linux pinmux/设备树/工具 模块接线速查表：多核负载均衡与 CPU 亲和（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-004） |
| [r06-linux-tools-wiring-005.md](./r06-linux-tools-wiring-005.md) | 模块接线 | linux-tools | RTOS 内核与并发：用户态/内核内存分配与锁页 | Linux pinmux/设备树/工具 模块接线速查表：用户态/内核内存分配与锁页（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-005） |
| [r06-linux-tools-wiring-006.md](./r06-linux-tools-wiring-006.md) | 模块接线 | linux-tools | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | Linux pinmux/设备树/工具 模块接线速查表：PLIC 与 CLIC 中断控制器（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-006） |
| [r06-linux-tools-toolchain-001.md](./r06-linux-tools-toolchain-001.md) | 工具链命令 | linux-tools | 中断优先级与响应：中断向量命名与启动文件 | Linux pinmux/设备树/工具 工具链命令速查表：中断向量命名与启动文件（Device Tree Compiler（dtc 1.7.x） · R06-001） |
| [r06-linux-tools-toolchain-002.md](./r06-linux-tools-toolchain-002.md) | 工具链命令 | linux-tools | 时钟树与定时源：HSE 与 HSI 起振及切换 | Linux pinmux/设备树/工具 工具链命令速查表：HSE 与 HSI 起振及切换（Linux pwm/pinctrl/watchdog 子系统 · R06-002） |
| [r06-linux-tools-toolchain-003.md](./r06-linux-tools-toolchain-003.md) | 工具链命令 | linux-tools | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | Linux pinmux/设备树/工具 工具链命令速查表：窗口看门狗 WWDG 窗口（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-003） |
| [r06-linux-tools-toolchain-004.md](./r06-linux-tools-toolchain-004.md) | 工具链命令 | linux-tools | 调度与实时性：速率单调调度与实时任务模型 | Linux pinmux/设备树/工具 工具链命令速查表：速率单调调度与实时任务模型（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-004） |
| [r06-linux-tools-toolchain-005.md](./r06-linux-tools-toolchain-005.md) | 工具链命令 | linux-tools | RTOS 内核与并发：POSIX 消息队列与阻塞超时 | Linux pinmux/设备树/工具 工具链命令速查表：POSIX 消息队列与阻塞超时（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-005） |
| [r06-linux-tools-toolchain-006.md](./r06-linux-tools-toolchain-006.md) | 工具链命令 | linux-tools | 中断优先级与响应：本地中断屏蔽与临界区保护 | Linux pinmux/设备树/工具 工具链命令速查表：本地中断屏蔽与临界区保护（Device Tree Compiler（dtc 1.7.x） · R06-006） |
| [r06-linux-tools-toolchain-007.md](./r06-linux-tools-toolchain-007.md) | 工具链命令 | linux-tools | 时钟树与定时源：MSI 多速内部时钟 | Linux pinmux/设备树/工具 工具链命令速查表：MSI 多速内部时钟（Linux pwm/pinctrl/watchdog 子系统 · R06-007） |
| [r06-linux-tools-toolchain-008.md](./r06-linux-tools-toolchain-008.md) | 工具链命令 | linux-tools | 看门狗与复位安全：早期唤醒中断 EWI | Linux pinmux/设备树/工具 工具链命令速查表：早期唤醒中断 EWI（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-008） |
| [r06-linux-tools-error-001.md](./r06-linux-tools-error-001.md) | 错误码 | linux-tools | RTOS 内核与并发：实时线程启动顺序与优先级设置 | Linux pinmux/设备树/工具 错误码速查表：实时线程启动顺序与优先级设置（Linux pwm/pinctrl/watchdog 子系统 · R06-001） |
| [r06-linux-tools-error-002.md](./r06-linux-tools-error-002.md) | 错误码 | linux-tools | 中断优先级与响应：串口接收中断与环形缓冲 | Linux pinmux/设备树/工具 错误码速查表：串口接收中断与环形缓冲（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-002） |
| [r06-linux-tools-error-003.md](./r06-linux-tools-error-003.md) | 错误码 | linux-tools | 时钟树与定时源：RTC/定时器漂移校准 | Linux pinmux/设备树/工具 错误码速查表：RTC/定时器漂移校准（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-003） |
| [r06-linux-tools-error-004.md](./r06-linux-tools-error-004.md) | 错误码 | linux-tools | 看门狗与复位安全：看门狗复位后的状态恢复 | Linux pinmux/设备树/工具 错误码速查表：看门狗复位后的状态恢复（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-004） |
| [r06-linux-tools-error-005.md](./r06-linux-tools-error-005.md) | 错误码 | linux-tools | 调度与实时性：perf/ftrace 调度追踪与统计 | Linux pinmux/设备树/工具 错误码速查表：perf/ftrace 调度追踪与统计（Device Tree Compiler（dtc 1.7.x） · R06-005） |
| [r06-linux-tools-error-006.md](./r06-linux-tools-error-006.md) | 错误码 | linux-tools | RTOS 内核与并发：Linux 实时线程创建与优先级 | Linux pinmux/设备树/工具 错误码速查表：Linux 实时线程创建与优先级（Linux pwm/pinctrl/watchdog 子系统 · R06-006） |
| [r06-linux-tools-api-001.md](./r06-linux-tools-api-001.md) | API 对照 | linux-tools | RTOS 内核与并发：eventfd 与多线程事件同步 | Linux pinmux/设备树/工具 API 对照速查表：eventfd 与多线程事件同步（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-001） |
| [r06-linux-tools-api-002.md](./r06-linux-tools-api-002.md) | API 对照 | linux-tools | 中断优先级与响应：定时器更新与比较中断 | Linux pinmux/设备树/工具 API 对照速查表：定时器更新与比较中断（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-002） |
| [r06-linux-tools-api-003.md](./r06-linux-tools-api-003.md) | API 对照 | linux-tools | 时钟树与定时源：看门狗时钟 LSI 偏差 | Linux pinmux/设备树/工具 API 对照速查表：看门狗时钟 LSI 偏差（Linux pinctrl/设备树工具（pinctrl/dtc） · R06-003） |
| [r06-linux-tools-api-004.md](./r06-linux-tools-api-004.md) | API 对照 | linux-tools | 看门狗与复位安全：看门狗超时与 LSI 公差 | Linux pinmux/设备树/工具 API 对照速查表：看门狗超时与 LSI 公差（Device Tree Compiler（dtc 1.7.x） · R06-004） |
| [r06-linux-tools-api-005.md](./r06-linux-tools-api-005.md) | API 对照 | linux-tools | 调度与实时性：看门狗与调度健康监控 | Linux pinmux/设备树/工具 API 对照速查表：看门狗与调度健康监控（Linux pwm/pinctrl/watchdog 子系统 · R06-005） |
| [r06-linux-tools-api-006.md](./r06-linux-tools-api-006.md) | API 对照 | linux-tools | RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍 | Linux pinmux/设备树/工具 API 对照速查表：NO_HZ_IDLE 与 tickless 节拍（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R06-006） |
| [r06-linux-tools-porting-001.md](./r06-linux-tools-porting-001.md) | 移植/验证 | linux-tools | 调度与实时性：chrt 与 taskset 调度调试 | Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——chrt 与 taskset 调度调试（STM32F4 → Linux pinmux/设备树/工具 · R06-001） |
| [r06-linux-tools-porting-002.md](./r06-linux-tools-porting-002.md) | 移植/验证 | linux-tools | RTOS 内核与并发：用户态实时框架与协程模型 | Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone Black 迁到 Linux pinmux/设备树/工具——用户态实时框架与协程模型（BeagleBone Black → Linux pinmux/设备树/工具 · R06-002） |
| [r06-linux-tools-porting-003.md](./r06-linux-tools-porting-003.md) | 移植/验证 | linux-tools | 中断优先级与响应：共享中断与中断风暴 | Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——共享中断与中断风暴（全志 H3 → Linux pinmux/设备树/工具 · R06-003） |
| [r06-linux-tools-porting-004.md](./r06-linux-tools-porting-004.md) | 移植/验证 | linux-tools | 时钟树与定时源：时钟树初始化顺序与回读 | Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——时钟树初始化顺序与回读（ESP32-S3 → Linux pinmux/设备树/工具 · R06-004） |
| [r06-linux-tools-porting-005.md](./r06-linux-tools-porting-005.md) | 移植/验证 | linux-tools | 看门狗与复位安全：看门狗启动与关闭顺序 | Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——看门狗启动与关闭顺序（全志 H3 → Linux pinmux/设备树/工具 · R06-005） |
| [r06-other-sbc-pinout-001.md](./r06-other-sbc-pinout-001.md) | 引脚映射 | other-sbc | 中断优先级与响应：内核 Oops/panic 与故障日志定位 | BeagleBone Black 引脚映射速查表：内核 Oops/panic 与故障日志定位（BeagleBone Black（AM335x） · R06-001） |
| [r06-other-sbc-pinout-002.md](./r06-other-sbc-pinout-002.md) | 引脚映射 | other-sbc | 时钟树与定时源：外部 32.768 kHz 晶振 | NVIDIA Jetson 引脚映射速查表：外部 32.768 kHz 晶振（NVIDIA Jetson Nano/Orin Nano · R06-002） |
| [r06-other-sbc-pinout-003.md](./r06-other-sbc-pinout-003.md) | 引脚映射 | other-sbc | 看门狗与复位安全：看门狗与 Bootloader 交接 | Orange Pi/NanoPi 引脚映射速查表：看门狗与 Bootloader 交接（Orange Pi Zero 3/Orange Pi 3B · R06-003） |
| [r06-other-sbc-pinout-004.md](./r06-other-sbc-pinout-004.md) | 引脚映射 | other-sbc | 调度与实时性：优先级天花板协议 | Orange Pi/NanoPi 引脚映射速查表：优先级天花板协议（NanoPi NEO3/R6S · R06-004） |
| [r06-other-sbc-pinout-005.md](./r06-other-sbc-pinout-005.md) | 引脚映射 | other-sbc | RTOS 内核与并发：线程优先级与中断亲和规则 | Lichee RV（D1） 引脚映射速查表：线程优先级与中断亲和规则（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-005） |
| [r06-other-sbc-pinout-006.md](./r06-other-sbc-pinout-006.md) | 引脚映射 | other-sbc | 中断优先级与响应：GIC 中断优先级与抢占 | BeagleBone Black 引脚映射速查表：GIC 中断优先级与抢占（BeagleBone Black（AM335x） · R06-006） |
| [r06-other-sbc-pinout-007.md](./r06-other-sbc-pinout-007.md) | 引脚映射 | other-sbc | 时钟树与定时源：PLL 倍频与分频配置 | NVIDIA Jetson 引脚映射速查表：PLL 倍频与分频配置（NVIDIA Jetson Nano/Orin Nano · R06-007） |
| [r06-other-sbc-pinout-008.md](./r06-other-sbc-pinout-008.md) | 引脚映射 | other-sbc | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | Orange Pi/NanoPi 引脚映射速查表：任务看门狗 TWDT 与喂狗（Orange Pi Zero 3/Orange Pi 3B · R06-008） |
| [r06-other-sbc-pinout-009.md](./r06-other-sbc-pinout-009.md) | 引脚映射 | other-sbc | 调度与实时性：最早截止优先与 SCHED_DEADLINE | Orange Pi/NanoPi 引脚映射速查表：最早截止优先与 SCHED_DEADLINE（NanoPi NEO3/R6S · R06-009） |
| [r06-other-sbc-pinout-010.md](./r06-other-sbc-pinout-010.md) | 引脚映射 | other-sbc | RTOS 内核与并发：POSIX 信号量与 futex 等待 | Lichee RV（D1） 引脚映射速查表：POSIX 信号量与 futex 等待（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-010） |
| [r06-other-sbc-pinout-011.md](./r06-other-sbc-pinout-011.md) | 引脚映射 | other-sbc | 中断优先级与响应：向量表重定位与 Bootloader | BeagleBone Black 引脚映射速查表：向量表重定位与 Bootloader（BeagleBone Black（AM335x） · R06-011） |
| [r06-other-sbc-pinout-012.md](./r06-other-sbc-pinout-012.md) | 引脚映射 | other-sbc | 时钟树与定时源：时钟安全系统 CSS | NVIDIA Jetson 引脚映射速查表：时钟安全系统 CSS（NVIDIA Jetson Nano/Orin Nano · R06-012） |
| [r06-other-sbc-pinout-013.md](./r06-other-sbc-pinout-013.md) | 引脚映射 | other-sbc | 看门狗与复位安全：看门狗与调试冻结 | Orange Pi/NanoPi 引脚映射速查表：看门狗与调试冻结（Orange Pi Zero 3/Orange Pi 3B · R06-013） |
| [r06-other-sbc-pinout-014.md](./r06-other-sbc-pinout-014.md) | 引脚映射 | other-sbc | 调度与实时性：抖动测量与周期抖动 | Orange Pi/NanoPi 引脚映射速查表：抖动测量与周期抖动（NanoPi NEO3/R6S · R06-014） |
| [r06-other-sbc-pinout-015.md](./r06-other-sbc-pinout-015.md) | 引脚映射 | other-sbc | RTOS 内核与并发：pipe/socket 缓冲与 ring buffer | Lichee RV（D1） 引脚映射速查表：pipe/socket 缓冲与 ring buffer（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-015） |
| [r06-other-sbc-pinout-016.md](./r06-other-sbc-pinout-016.md) | 引脚映射 | other-sbc | 中断优先级与响应：中断上半部/下半部与线程化处理 | BeagleBone Black 引脚映射速查表：中断上半部/下半部与线程化处理（BeagleBone Black（AM335x） · R06-016） |
| [r06-other-sbc-pinout-017.md](./r06-other-sbc-pinout-017.md) | 引脚映射 | other-sbc | 时钟树与定时源：晶振频偏与负载电容 | NVIDIA Jetson 引脚映射速查表：晶振频偏与负载电容（NVIDIA Jetson Nano/Orin Nano · R06-017） |
| [r06-other-sbc-pinout-018.md](./r06-other-sbc-pinout-018.md) | 引脚映射 | other-sbc | 看门狗与复位安全：Linux /dev/watchdog 使用 | Orange Pi/NanoPi 引脚映射速查表：Linux /dev/watchdog 使用（Orange Pi Zero 3/Orange Pi 3B · R06-018） |
| [r06-other-sbc-pinout-019.md](./r06-other-sbc-pinout-019.md) | 引脚映射 | other-sbc | 调度与实时性：Linux SCHED_FIFO 与 SCHED_RR | Orange Pi/NanoPi 引脚映射速查表：Linux SCHED_FIFO 与 SCHED_RR（NanoPi NEO3/R6S · R06-019） |
| [r06-other-sbc-pinout-020.md](./r06-other-sbc-pinout-020.md) | 引脚映射 | other-sbc | RTOS 内核与并发：多核 CPU 亲和与 isolcpus | Lichee RV（D1） 引脚映射速查表：多核 CPU 亲和与 isolcpus（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-020） |
| [r06-other-sbc-pinout-021.md](./r06-other-sbc-pinout-021.md) | 引脚映射 | other-sbc | 中断优先级与响应：GIC 中断分发与亲和 | BeagleBone Black 引脚映射速查表：GIC 中断分发与亲和（BeagleBone Black（AM335x） · R06-021） |
| [r06-other-sbc-pinout-022.md](./r06-other-sbc-pinout-022.md) | 引脚映射 | other-sbc | 时钟树与定时源：Linux CPUfreq 与 cpuidle | NVIDIA Jetson 引脚映射速查表：Linux CPUfreq 与 cpuidle（NVIDIA Jetson Nano/Orin Nano · R06-022） |
| [r06-other-sbc-periph-001.md](./r06-other-sbc-periph-001.md) | 外设/寄存器 | other-sbc | RTOS 内核与并发：eventfd 与多线程事件同步 | NVIDIA Jetson 外设/寄存器速查表：eventfd 与多线程事件同步（NVIDIA Jetson Nano/Orin Nano · R06-001） |
| [r06-other-sbc-periph-002.md](./r06-other-sbc-periph-002.md) | 外设/寄存器 | other-sbc | 中断优先级与响应：定时器更新与比较中断 | Orange Pi/NanoPi 外设/寄存器速查表：定时器更新与比较中断（Orange Pi Zero 3/Orange Pi 3B · R06-002） |
| [r06-other-sbc-periph-003.md](./r06-other-sbc-periph-003.md) | 外设/寄存器 | other-sbc | 时钟树与定时源：看门狗时钟 LSI 偏差 | Orange Pi/NanoPi 外设/寄存器速查表：看门狗时钟 LSI 偏差（NanoPi NEO3/R6S · R06-003） |
| [r06-other-sbc-periph-004.md](./r06-other-sbc-periph-004.md) | 外设/寄存器 | other-sbc | 看门狗与复位安全：看门狗超时与 LSI 公差 | Lichee RV（D1） 外设/寄存器速查表：看门狗超时与 LSI 公差（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-004） |
| [r06-other-sbc-periph-005.md](./r06-other-sbc-periph-005.md) | 外设/寄存器 | other-sbc | 调度与实时性：看门狗与调度健康监控 | BeagleBone Black 外设/寄存器速查表：看门狗与调度健康监控（BeagleBone Black（AM335x） · R06-005） |
| [r06-other-sbc-periph-006.md](./r06-other-sbc-periph-006.md) | 外设/寄存器 | other-sbc | RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍 | NVIDIA Jetson 外设/寄存器速查表：NO_HZ_IDLE 与 tickless 节拍（NVIDIA Jetson Nano/Orin Nano · R06-006） |
| [r06-other-sbc-periph-007.md](./r06-other-sbc-periph-007.md) | 外设/寄存器 | other-sbc | 中断优先级与响应：中断亲和性与多核分发 | Orange Pi/NanoPi 外设/寄存器速查表：中断亲和性与多核分发（Orange Pi Zero 3/Orange Pi 3B · R06-007） |
| [r06-other-sbc-periph-008.md](./r06-other-sbc-periph-008.md) | 外设/寄存器 | other-sbc | 时钟树与定时源：设备时钟/电源域门控 | Orange Pi/NanoPi 外设/寄存器速查表：设备时钟/电源域门控（NanoPi NEO3/R6S · R06-008） |
| [r06-other-sbc-periph-009.md](./r06-other-sbc-periph-009.md) | 外设/寄存器 | other-sbc | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | Lichee RV（D1） 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-009） |
| [r06-other-sbc-periph-010.md](./r06-other-sbc-periph-010.md) | 外设/寄存器 | other-sbc | 调度与实时性：chrt 与 taskset 调度调试 | BeagleBone Black 外设/寄存器速查表：chrt 与 taskset 调度调试（BeagleBone Black（AM335x） · R06-010） |
| [r06-other-sbc-periph-011.md](./r06-other-sbc-periph-011.md) | 外设/寄存器 | other-sbc | RTOS 内核与并发：用户态实时框架与协程模型 | NVIDIA Jetson 外设/寄存器速查表：用户态实时框架与协程模型（NVIDIA Jetson Nano/Orin Nano · R06-011） |
| [r06-other-sbc-periph-012.md](./r06-other-sbc-periph-012.md) | 外设/寄存器 | other-sbc | 中断优先级与响应：共享中断与中断风暴 | Orange Pi/NanoPi 外设/寄存器速查表：共享中断与中断风暴（Orange Pi Zero 3/Orange Pi 3B · R06-012） |
| [r06-other-sbc-periph-013.md](./r06-other-sbc-periph-013.md) | 外设/寄存器 | other-sbc | 时钟树与定时源：时钟树初始化顺序与回读 | Orange Pi/NanoPi 外设/寄存器速查表：时钟树初始化顺序与回读（NanoPi NEO3/R6S · R06-013） |
| [r06-other-sbc-periph-014.md](./r06-other-sbc-periph-014.md) | 外设/寄存器 | other-sbc | 看门狗与复位安全：看门狗启动与关闭顺序 | Lichee RV（D1） 外设/寄存器速查表：看门狗启动与关闭顺序（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-014） |
| [r06-other-sbc-periph-015.md](./r06-other-sbc-periph-015.md) | 外设/寄存器 | other-sbc | 调度与实时性：死锁与锁顺序 | BeagleBone Black 外设/寄存器速查表：死锁与锁顺序（BeagleBone Black（AM335x） · R06-015） |
| [r06-other-sbc-periph-016.md](./r06-other-sbc-periph-016.md) | 外设/寄存器 | other-sbc | RTOS 内核与并发：perf/ftrace 调度追踪 | NVIDIA Jetson 外设/寄存器速查表：perf/ftrace 调度追踪（NVIDIA Jetson Nano/Orin Nano · R06-016） |
| [r06-other-sbc-wiring-001.md](./r06-other-sbc-wiring-001.md) | 模块接线 | other-sbc | 中断优先级与响应：中断屏蔽与线程优先级屏蔽 | Orange Pi/NanoPi 模块接线速查表：中断屏蔽与线程优先级屏蔽（Orange Pi Zero 3/Orange Pi 3B · R06-001） |
| [r06-other-sbc-wiring-002.md](./r06-other-sbc-wiring-002.md) | 模块接线 | other-sbc | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | Orange Pi/NanoPi 模块接线速查表：RTC 时钟源 LSE 与 LSI 校准（NanoPi NEO3/R6S · R06-002） |
| [r06-other-sbc-wiring-003.md](./r06-other-sbc-wiring-003.md) | 模块接线 | other-sbc | 看门狗与复位安全：看门狗复位标志与原因 | Lichee RV（D1） 模块接线速查表：看门狗复位标志与原因（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-003） |
| [r06-other-sbc-wiring-004.md](./r06-other-sbc-wiring-004.md) | 模块接线 | other-sbc | 调度与实时性：CPU 负载与 cpuidle 统计 | BeagleBone Black 模块接线速查表：CPU 负载与 cpuidle 统计（BeagleBone Black（AM335x） · R06-004） |
| [r06-other-sbc-wiring-005.md](./r06-other-sbc-wiring-005.md) | 模块接线 | other-sbc | RTOS 内核与并发：eventfd 与多线程事件同步 | NVIDIA Jetson 模块接线速查表：eventfd 与多线程事件同步（NVIDIA Jetson Nano/Orin Nano · R06-005） |
| [r06-other-sbc-wiring-006.md](./r06-other-sbc-wiring-006.md) | 模块接线 | other-sbc | 中断优先级与响应：定时器更新与比较中断 | Orange Pi/NanoPi 模块接线速查表：定时器更新与比较中断（Orange Pi Zero 3/Orange Pi 3B · R06-006） |
| [r06-other-sbc-wiring-007.md](./r06-other-sbc-wiring-007.md) | 模块接线 | other-sbc | 时钟树与定时源：看门狗时钟 LSI 偏差 | Orange Pi/NanoPi 模块接线速查表：看门狗时钟 LSI 偏差（NanoPi NEO3/R6S · R06-007） |
| [r06-other-sbc-wiring-008.md](./r06-other-sbc-wiring-008.md) | 模块接线 | other-sbc | 看门狗与复位安全：看门狗超时与 LSI 公差 | Lichee RV（D1） 模块接线速查表：看门狗超时与 LSI 公差（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-008） |
| [r06-other-sbc-wiring-009.md](./r06-other-sbc-wiring-009.md) | 模块接线 | other-sbc | 调度与实时性：看门狗与调度健康监控 | BeagleBone Black 模块接线速查表：看门狗与调度健康监控（BeagleBone Black（AM335x） · R06-009） |
| [r06-other-sbc-wiring-010.md](./r06-other-sbc-wiring-010.md) | 模块接线 | other-sbc | RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍 | NVIDIA Jetson 模块接线速查表：NO_HZ_IDLE 与 tickless 节拍（NVIDIA Jetson Nano/Orin Nano · R06-010） |
| [r06-other-sbc-wiring-011.md](./r06-other-sbc-wiring-011.md) | 模块接线 | other-sbc | 中断优先级与响应：中断亲和性与多核分发 | Orange Pi/NanoPi 模块接线速查表：中断亲和性与多核分发（Orange Pi Zero 3/Orange Pi 3B · R06-011） |
| [r06-other-sbc-toolchain-001.md](./r06-other-sbc-toolchain-001.md) | 工具链命令 | other-sbc | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | Orange Pi/NanoPi 工具链命令速查表：独立看门狗 IWDG 超时计算（NanoPi NEO3/R6S · R06-001） |
| [r06-other-sbc-toolchain-002.md](./r06-other-sbc-toolchain-002.md) | 工具链命令 | other-sbc | 调度与实时性：实时优先级与就绪队列 | Lichee RV（D1） 工具链命令速查表：实时优先级与就绪队列（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-002） |
| [r06-other-sbc-toolchain-003.md](./r06-other-sbc-toolchain-003.md) | 工具链命令 | other-sbc | RTOS 内核与并发：实时线程栈与内存水位监控 | BeagleBone Black 工具链命令速查表：实时线程栈与内存水位监控（BeagleBone Black（AM335x） · R06-003） |
| [r06-other-sbc-toolchain-004.md](./r06-other-sbc-toolchain-004.md) | 工具链命令 | other-sbc | 中断优先级与响应：中断屏蔽与线程优先级屏蔽 | NVIDIA Jetson 工具链命令速查表：中断屏蔽与线程优先级屏蔽（NVIDIA Jetson Nano/Orin Nano · R06-004） |
| [r06-other-sbc-toolchain-005.md](./r06-other-sbc-toolchain-005.md) | 工具链命令 | other-sbc | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | Orange Pi/NanoPi 工具链命令速查表：RTC 时钟源 LSE 与 LSI 校准（Orange Pi Zero 3/Orange Pi 3B · R06-005） |
| [r06-other-sbc-toolchain-006.md](./r06-other-sbc-toolchain-006.md) | 工具链命令 | other-sbc | 看门狗与复位安全：看门狗复位标志与原因 | Orange Pi/NanoPi 工具链命令速查表：看门狗复位标志与原因（NanoPi NEO3/R6S · R06-006） |
| [r06-other-sbc-toolchain-007.md](./r06-other-sbc-toolchain-007.md) | 工具链命令 | other-sbc | 调度与实时性：CPU 负载与 cpuidle 统计 | Lichee RV（D1） 工具链命令速查表：CPU 负载与 cpuidle 统计（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-007） |
| [r06-other-sbc-toolchain-008.md](./r06-other-sbc-toolchain-008.md) | 工具链命令 | other-sbc | RTOS 内核与并发：eventfd 与多线程事件同步 | BeagleBone Black 工具链命令速查表：eventfd 与多线程事件同步（BeagleBone Black（AM335x） · R06-008） |
| [r06-other-sbc-toolchain-009.md](./r06-other-sbc-toolchain-009.md) | 工具链命令 | other-sbc | 中断优先级与响应：定时器更新与比较中断 | NVIDIA Jetson 工具链命令速查表：定时器更新与比较中断（NVIDIA Jetson Nano/Orin Nano · R06-009） |
| [r06-other-sbc-toolchain-010.md](./r06-other-sbc-toolchain-010.md) | 工具链命令 | other-sbc | 时钟树与定时源：看门狗时钟 LSI 偏差 | Orange Pi/NanoPi 工具链命令速查表：看门狗时钟 LSI 偏差（Orange Pi Zero 3/Orange Pi 3B · R06-010） |
| [r06-other-sbc-toolchain-011.md](./r06-other-sbc-toolchain-011.md) | 工具链命令 | other-sbc | 看门狗与复位安全：看门狗超时与 LSI 公差 | Orange Pi/NanoPi 工具链命令速查表：看门狗超时与 LSI 公差（NanoPi NEO3/R6S · R06-011） |
| [r06-other-sbc-toolchain-012.md](./r06-other-sbc-toolchain-012.md) | 工具链命令 | other-sbc | 调度与实时性：看门狗与调度健康监控 | Lichee RV（D1） 工具链命令速查表：看门狗与调度健康监控（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-012） |
| [r06-other-sbc-toolchain-013.md](./r06-other-sbc-toolchain-013.md) | 工具链命令 | other-sbc | RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍 | BeagleBone Black 工具链命令速查表：NO_HZ_IDLE 与 tickless 节拍（BeagleBone Black（AM335x） · R06-013） |
| [r06-other-sbc-toolchain-014.md](./r06-other-sbc-toolchain-014.md) | 工具链命令 | other-sbc | 中断优先级与响应：中断亲和性与多核分发 | NVIDIA Jetson 工具链命令速查表：中断亲和性与多核分发（NVIDIA Jetson Nano/Orin Nano · R06-014） |
| [r06-other-sbc-toolchain-015.md](./r06-other-sbc-toolchain-015.md) | 工具链命令 | other-sbc | 时钟树与定时源：设备时钟/电源域门控 | Orange Pi/NanoPi 工具链命令速查表：设备时钟/电源域门控（Orange Pi Zero 3/Orange Pi 3B · R06-015） |
| [r06-other-sbc-toolchain-016.md](./r06-other-sbc-toolchain-016.md) | 工具链命令 | other-sbc | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | Orange Pi/NanoPi 工具链命令速查表：AVR WDT 超时与睡眠唤醒（NanoPi NEO3/R6S · R06-016） |
| [r06-other-sbc-error-001.md](./r06-other-sbc-error-001.md) | 错误码 | other-sbc | 调度与实时性：线程栈水位与内存锁定 | Lichee RV（D1） 错误码速查表：线程栈水位与内存锁定（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-001） |
| [r06-other-sbc-error-002.md](./r06-other-sbc-error-002.md) | 错误码 | other-sbc | RTOS 内核与并发：实时线程健康监控与看门狗 | BeagleBone Black 错误码速查表：实时线程健康监控与看门狗（BeagleBone Black（AM335x） · R06-002） |
| [r06-other-sbc-error-003.md](./r06-other-sbc-error-003.md) | 错误码 | other-sbc | 中断优先级与响应：按键中断与任务通知 | NVIDIA Jetson 错误码速查表：按键中断与任务通知（NVIDIA Jetson Nano/Orin Nano · R06-003） |
| [r06-other-sbc-error-004.md](./r06-other-sbc-error-004.md) | 错误码 | other-sbc | 时钟树与定时源：时钟故障与内核日志定位 | Orange Pi/NanoPi 错误码速查表：时钟故障与内核日志定位（Orange Pi Zero 3/Orange Pi 3B · R06-004） |
| [r06-other-sbc-error-005.md](./r06-other-sbc-error-005.md) | 错误码 | other-sbc | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | Orange Pi/NanoPi 错误码速查表：独立看门狗 IWDG 超时计算（NanoPi NEO3/R6S · R06-005） |
| [r06-other-sbc-error-006.md](./r06-other-sbc-error-006.md) | 错误码 | other-sbc | 调度与实时性：实时优先级与就绪队列 | Lichee RV（D1） 错误码速查表：实时优先级与就绪队列（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-006） |
| [r06-other-sbc-error-007.md](./r06-other-sbc-error-007.md) | 错误码 | other-sbc | RTOS 内核与并发：实时线程栈与内存水位监控 | BeagleBone Black 错误码速查表：实时线程栈与内存水位监控（BeagleBone Black（AM335x） · R06-007） |
| [r06-other-sbc-error-008.md](./r06-other-sbc-error-008.md) | 错误码 | other-sbc | 中断优先级与响应：中断屏蔽与线程优先级屏蔽 | NVIDIA Jetson 错误码速查表：中断屏蔽与线程优先级屏蔽（NVIDIA Jetson Nano/Orin Nano · R06-008） |
| [r06-other-sbc-error-009.md](./r06-other-sbc-error-009.md) | 错误码 | other-sbc | 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准 | Orange Pi/NanoPi 错误码速查表：RTC 时钟源 LSE 与 LSI 校准（Orange Pi Zero 3/Orange Pi 3B · R06-009） |
| [r06-other-sbc-error-010.md](./r06-other-sbc-error-010.md) | 错误码 | other-sbc | 看门狗与复位安全：看门狗复位标志与原因 | Orange Pi/NanoPi 错误码速查表：看门狗复位标志与原因（NanoPi NEO3/R6S · R06-010） |
| [r06-other-sbc-error-011.md](./r06-other-sbc-error-011.md) | 错误码 | other-sbc | 调度与实时性：CPU 负载与 cpuidle 统计 | Lichee RV（D1） 错误码速查表：CPU 负载与 cpuidle 统计（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-011） |
| [r06-other-sbc-error-012.md](./r06-other-sbc-error-012.md) | 错误码 | other-sbc | RTOS 内核与并发：eventfd 与多线程事件同步 | BeagleBone Black 错误码速查表：eventfd 与多线程事件同步（BeagleBone Black（AM335x） · R06-012） |
| [r06-other-sbc-api-001.md](./r06-other-sbc-api-001.md) | API 对照 | other-sbc | 时钟树与定时源：定时器预分频与计数周期 | BeagleBone Black API 对照速查表：定时器预分频与计数周期（BeagleBone Black（AM335x） · R06-001） |
| [r06-other-sbc-api-002.md](./r06-other-sbc-api-002.md) | API 对照 | other-sbc | 看门狗与复位安全：看门狗在 Tickless 下的处理 | NVIDIA Jetson API 对照速查表：看门狗在 Tickless 下的处理（NVIDIA Jetson Nano/Orin Nano · R06-002） |
| [r06-other-sbc-api-003.md](./r06-other-sbc-api-003.md) | API 对照 | other-sbc | 调度与实时性：多核负载均衡与 CPU 亲和 | Orange Pi/NanoPi API 对照速查表：多核负载均衡与 CPU 亲和（Orange Pi Zero 3/Orange Pi 3B · R06-003） |
| [r06-other-sbc-api-004.md](./r06-other-sbc-api-004.md) | API 对照 | other-sbc | RTOS 内核与并发：用户态/内核内存分配与锁页 | Orange Pi/NanoPi API 对照速查表：用户态/内核内存分配与锁页（NanoPi NEO3/R6S · R06-004） |
| [r06-other-sbc-api-005.md](./r06-other-sbc-api-005.md) | API 对照 | other-sbc | 中断优先级与响应：PLIC 与 CLIC 中断控制器 | Lichee RV（D1） API 对照速查表：PLIC 与 CLIC 中断控制器（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-005） |
| [r06-other-sbc-api-006.md](./r06-other-sbc-api-006.md) | API 对照 | other-sbc | 时钟树与定时源：Linux clocksource 与 arch_timer | BeagleBone Black API 对照速查表：Linux clocksource 与 arch_timer（BeagleBone Black（AM335x） · R06-006） |
| [r06-other-sbc-api-007.md](./r06-other-sbc-api-007.md) | API 对照 | other-sbc | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | NVIDIA Jetson API 对照速查表：MSP430 WDT_A 间隔模式（NVIDIA Jetson Nano/Orin Nano · R06-007） |
| [r06-other-sbc-api-008.md](./r06-other-sbc-api-008.md) | API 对照 | other-sbc | 调度与实时性：cyclictest 延迟测量 | Orange Pi/NanoPi API 对照速查表：cyclictest 延迟测量（Orange Pi Zero 3/Orange Pi 3B · R06-008） |
| [r06-other-sbc-api-009.md](./r06-other-sbc-api-009.md) | API 对照 | other-sbc | RTOS 内核与并发：Linux IPC（共享内存/消息队列/socket） | Orange Pi/NanoPi API 对照速查表：Linux IPC（共享内存/消息队列/socket）（NanoPi NEO3/R6S · R06-009） |
| [r06-other-sbc-api-010.md](./r06-other-sbc-api-010.md) | API 对照 | other-sbc | 中断优先级与响应：内核 Oops/panic 与故障日志定位 | Lichee RV（D1） API 对照速查表：内核 Oops/panic 与故障日志定位（Lichee RV Dock / MangoPi MQ-Pro（D1） · R06-010） |
| [r06-other-sbc-api-011.md](./r06-other-sbc-api-011.md) | API 对照 | other-sbc | 时钟树与定时源：外部 32.768 kHz 晶振 | BeagleBone Black API 对照速查表：外部 32.768 kHz 晶振（BeagleBone Black（AM335x） · R06-011） |
| [r06-other-sbc-api-012.md](./r06-other-sbc-api-012.md) | API 对照 | other-sbc | 看门狗与复位安全：看门狗与 Bootloader 交接 | NVIDIA Jetson API 对照速查表：看门狗与 Bootloader 交接（NVIDIA Jetson Nano/Orin Nano · R06-012） |
| [r06-other-sbc-api-013.md](./r06-other-sbc-api-013.md) | API 对照 | other-sbc | 调度与实时性：优先级天花板协议 | Orange Pi/NanoPi API 对照速查表：优先级天花板协议（Orange Pi Zero 3/Orange Pi 3B · R06-013） |
| [r06-other-sbc-porting-001.md](./r06-other-sbc-porting-001.md) | 移植/验证 | other-sbc | 看门狗与复位安全：看门狗启动与关闭顺序 | NVIDIA Jetson 移植/验证速查表：从 STM32F4 迁到 NVIDIA Jetson——看门狗启动与关闭顺序（STM32F4 → NVIDIA Jetson · R06-001） |
| [r06-other-sbc-porting-002.md](./r06-other-sbc-porting-002.md) | 移植/验证 | other-sbc | 调度与实时性：死锁与锁顺序 | Orange Pi/NanoPi 移植/验证速查表：从 ESP32-S3 迁到 Orange Pi/NanoPi——死锁与锁顺序（ESP32-S3 → Orange Pi/NanoPi · R06-002） |
| [r06-other-sbc-porting-003.md](./r06-other-sbc-porting-003.md) | 移植/验证 | other-sbc | RTOS 内核与并发：perf/ftrace 调度追踪 | Orange Pi/NanoPi 移植/验证速查表：从 RK3568 迁到 Orange Pi/NanoPi——perf/ftrace 调度追踪（RK3568 → Orange Pi/NanoPi · R06-003） |
| [r06-other-sbc-porting-004.md](./r06-other-sbc-porting-004.md) | 移植/验证 | other-sbc | 中断优先级与响应：中断向量命名与启动文件 | Lichee RV（D1） 移植/验证速查表：从 树莓派 5 迁到 Lichee RV（D1）——中断向量命名与启动文件（树莓派 5 → Lichee RV（D1） · R06-004） |
| [r06-other-sbc-porting-005.md](./r06-other-sbc-porting-005.md) | 移植/验证 | other-sbc | 时钟树与定时源：HSE 与 HSI 起振及切换 | BeagleBone Black 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone Black——HSE 与 HSI 起振及切换（ESP32-S3 → BeagleBone Black · R06-005） |
| [r06-other-sbc-porting-006.md](./r06-other-sbc-porting-006.md) | 移植/验证 | other-sbc | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | NVIDIA Jetson 移植/验证速查表：从 ESP32-S3 迁到 NVIDIA Jetson——窗口看门狗 WWDG 窗口（ESP32-S3 → NVIDIA Jetson · R06-006） |
| [r06-other-sbc-porting-007.md](./r06-other-sbc-porting-007.md) | 移植/验证 | other-sbc | 调度与实时性：速率单调调度与实时任务模型 | Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——速率单调调度与实时任务模型（全志 H3 → Orange Pi/NanoPi · R06-007） |
| [r06-other-sbc-porting-008.md](./r06-other-sbc-porting-008.md) | 移植/验证 | other-sbc | RTOS 内核与并发：POSIX 消息队列与阻塞超时 | Orange Pi/NanoPi 移植/验证速查表：从 RK3568 迁到 Orange Pi/NanoPi——POSIX 消息队列与阻塞超时（RK3568 → Orange Pi/NanoPi · R06-008） |
| [r06-other-sbc-porting-009.md](./r06-other-sbc-porting-009.md) | 移植/验证 | other-sbc | 中断优先级与响应：本地中断屏蔽与临界区保护 | Lichee RV（D1） 移植/验证速查表：从 ESP32-S3 迁到 Lichee RV（D1）——本地中断屏蔽与临界区保护（ESP32-S3 → Lichee RV（D1） · R06-009） |
| [r06-other-sbc-porting-010.md](./r06-other-sbc-porting-010.md) | 移植/验证 | other-sbc | 时钟树与定时源：MSI 多速内部时钟 | BeagleBone Black 移植/验证速查表：从 全志 H3 迁到 BeagleBone Black——MSI 多速内部时钟（全志 H3 → BeagleBone Black · R06-010） |
| [r06-rockchip-pinout-001.md](./r06-rockchip-pinout-001.md) | 引脚映射 | rockchip | 看门狗与复位安全：nRF WDT 重载与配置 | RK3568 引脚映射速查表：nRF WDT 重载与配置（RK3568（Rock 3A / 泰山派） · R06-001） |
| [r06-rockchip-pinout-002.md](./r06-rockchip-pinout-002.md) | 引脚映射 | rockchip | 调度与实时性：PREEMPT_RT 抢占配置 | RK3566 引脚映射速查表：PREEMPT_RT 抢占配置（RK3566（Orange Pi 3B / Zero 3） · R06-002） |
| [r06-rockchip-pinout-003.md](./r06-rockchip-pinout-003.md) | 引脚映射 | rockchip | RTOS 内核与并发：Linux 调度策略与 RT 组配置 | RK3588/RK3588S 引脚映射速查表：Linux 调度策略与 RT 组配置（RK3588（Rock 5B / Orange Pi 5） · R06-003） |
| [r06-rockchip-pinout-004.md](./r06-rockchip-pinout-004.md) | 引脚映射 | rockchip | 中断优先级与响应：DMA 完成中断与半传输 | RK3588/RK3588S 引脚映射速查表：DMA 完成中断与半传输（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-004） |
| [r06-rockchip-pinout-005.md](./r06-rockchip-pinout-005.md) | 引脚映射 | rockchip | 时钟树与定时源：定时器时钟与 PWM 频率 | RK3568 引脚映射速查表：定时器时钟与 PWM 频率（RK3568 EVB · R06-005） |
| [r06-rockchip-pinout-006.md](./r06-rockchip-pinout-006.md) | 引脚映射 | rockchip | 看门狗与复位安全：看门狗熔丝与选项字节 | RK3568 引脚映射速查表：看门狗熔丝与选项字节（RK3568（Rock 3A / 泰山派） · R06-006） |
| [r06-rockchip-pinout-007.md](./r06-rockchip-pinout-007.md) | 引脚映射 | rockchip | 调度与实时性：CFS 抢占与时间片 | RK3566 引脚映射速查表：CFS 抢占与时间片（RK3566（Orange Pi 3B / Zero 3） · R06-007） |
| [r06-rockchip-pinout-008.md](./r06-rockchip-pinout-008.md) | 引脚映射 | rockchip | RTOS 内核与并发：实时线程栈与 mlockall 内存锁定 | RK3588/RK3588S 引脚映射速查表：实时线程栈与 mlockall 内存锁定（RK3588（Rock 5B / Orange Pi 5） · R06-008） |
| [r06-rockchip-pinout-009.md](./r06-rockchip-pinout-009.md) | 引脚映射 | rockchip | 中断优先级与响应：中断延迟测量与抖动 | RK3588/RK3588S 引脚映射速查表：中断延迟测量与抖动（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-009） |
| [r06-rockchip-pinout-010.md](./r06-rockchip-pinout-010.md) | 引脚映射 | rockchip | 时钟树与定时源：SysTick 时钟源与重载值 | RK3568 引脚映射速查表：SysTick 时钟源与重载值（RK3568 EVB · R06-010） |
| [r06-rockchip-pinout-011.md](./r06-rockchip-pinout-011.md) | 引脚映射 | rockchip | 看门狗与复位安全：RTC 看门狗与深睡 | RK3568 引脚映射速查表：RTC 看门狗与深睡（RK3568（Rock 3A / 泰山派） · R06-011） |
| [r06-rockchip-pinout-012.md](./r06-rockchip-pinout-012.md) | 引脚映射 | rockchip | 调度与实时性：上下文切换与调度延迟测量 | RK3566 引脚映射速查表：上下文切换与调度延迟测量（RK3566（Orange Pi 3B / Zero 3） · R06-012） |
| [r06-rockchip-pinout-013.md](./r06-rockchip-pinout-013.md) | 引脚映射 | rockchip | RTOS 内核与并发：递归互斥量与线程临界区 | RK3588/RK3588S 引脚映射速查表：递归互斥量与线程临界区（RK3588（Rock 5B / Orange Pi 5） · R06-013） |
| [r06-rockchip-pinout-014.md](./r06-rockchip-pinout-014.md) | 引脚映射 | rockchip | 中断优先级与响应：GPIO 中断去抖与清除 | RK3588/RK3588S 引脚映射速查表：GPIO 中断去抖与清除（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-014） |
| [r06-rockchip-pinout-015.md](./r06-rockchip-pinout-015.md) | 引脚映射 | rockchip | 时钟树与定时源：LPTIM 低功耗定时器时钟 | RK3568 引脚映射速查表：LPTIM 低功耗定时器时钟（RK3568 EVB · R06-015） |
| [r06-rockchip-pinout-016.md](./r06-rockchip-pinout-016.md) | 引脚映射 | rockchip | 看门狗与复位安全：外部看门狗监控芯片 | RK3568 引脚映射速查表：外部看门狗监控芯片（RK3568（Rock 3A / 泰山派） · R06-016） |
| [r06-rockchip-pinout-017.md](./r06-rockchip-pinout-017.md) | 引脚映射 | rockchip | 调度与实时性：事件驱动任务拆分 | RK3566 引脚映射速查表：事件驱动任务拆分（RK3566（Orange Pi 3B / Zero 3） · R06-017） |
| [r06-rockchip-pinout-018.md](./r06-rockchip-pinout-018.md) | 引脚映射 | rockchip | RTOS 内核与并发：idle 线程与 cpuidle 状态 | RK3588/RK3588S 引脚映射速查表：idle 线程与 cpuidle 状态（RK3588（Rock 5B / Orange Pi 5） · R06-018） |
| [r06-rockchip-pinout-019.md](./r06-rockchip-pinout-019.md) | 引脚映射 | rockchip | 中断优先级与响应：软中断/工作队列与上下文切换 | RK3588/RK3588S 引脚映射速查表：软中断/工作队列与上下文切换（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-019） |
| [r06-rockchip-pinout-020.md](./r06-rockchip-pinout-020.md) | 引脚映射 | rockchip | 时钟树与定时源：多核 DVFS 与时钟域 | RK3568 引脚映射速查表：多核 DVFS 与时钟域（RK3568 EVB · R06-020） |
| [r06-rockchip-pinout-021.md](./r06-rockchip-pinout-021.md) | 引脚映射 | rockchip | 看门狗与复位安全：wdctl 与 watchdog 状态 | RK3568 引脚映射速查表：wdctl 与 watchdog 状态（RK3568（Rock 3A / 泰山派） · R06-021） |
| [r06-rockchip-pinout-022.md](./r06-rockchip-pinout-022.md) | 引脚映射 | rockchip | 调度与实时性：isolcpus 与 nohz_full | RK3566 引脚映射速查表：isolcpus 与 nohz_full（RK3566（Orange Pi 3B / Zero 3） · R06-022） |
| [r06-rockchip-pinout-023.md](./r06-rockchip-pinout-023.md) | 引脚映射 | rockchip | RTOS 内核与并发：POSIX 线程与互斥量/条件变量 | RK3588/RK3588S 引脚映射速查表：POSIX 线程与互斥量/条件变量（RK3588（Rock 5B / Orange Pi 5） · R06-023） |
| [r06-rockchip-pinout-024.md](./r06-rockchip-pinout-024.md) | 引脚映射 | rockchip | 中断优先级与响应：中断优先级反转与屏蔽 | RK3588/RK3588S 引脚映射速查表：中断优先级反转与屏蔽（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-024） |
| [r06-rockchip-periph-001.md](./r06-rockchip-periph-001.md) | 外设/寄存器 | rockchip | 看门狗与复位安全：Linux /dev/watchdog 使用 | RK3566 外设/寄存器速查表：Linux /dev/watchdog 使用（RK3566（Orange Pi 3B / Zero 3） · R06-001） |
| [r06-rockchip-periph-002.md](./r06-rockchip-periph-002.md) | 外设/寄存器 | rockchip | 调度与实时性：Linux SCHED_FIFO 与 SCHED_RR | RK3588/RK3588S 外设/寄存器速查表：Linux SCHED_FIFO 与 SCHED_RR（RK3588（Rock 5B / Orange Pi 5） · R06-002） |
| [r06-rockchip-periph-003.md](./r06-rockchip-periph-003.md) | 外设/寄存器 | rockchip | RTOS 内核与并发：多核 CPU 亲和与 isolcpus | RK3588/RK3588S 外设/寄存器速查表：多核 CPU 亲和与 isolcpus（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-003） |
| [r06-rockchip-periph-004.md](./r06-rockchip-periph-004.md) | 外设/寄存器 | rockchip | 中断优先级与响应：GIC 中断分发与亲和 | RK3568 外设/寄存器速查表：GIC 中断分发与亲和（RK3568 EVB · R06-004） |
| [r06-rockchip-periph-005.md](./r06-rockchip-periph-005.md) | 外设/寄存器 | rockchip | 时钟树与定时源：Linux CPUfreq 与 cpuidle | RK3568 外设/寄存器速查表：Linux CPUfreq 与 cpuidle（RK3568（Rock 3A / 泰山派） · R06-005） |
| [r06-rockchip-periph-006.md](./r06-rockchip-periph-006.md) | 外设/寄存器 | rockchip | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | RK3566 外设/寄存器速查表：8051 WDT_CONTR 喂狗（RK3566（Orange Pi 3B / Zero 3） · R06-006） |
| [r06-rockchip-periph-007.md](./r06-rockchip-periph-007.md) | 外设/寄存器 | rockchip | 调度与实时性：irq affinity 与负载隔离 | RK3588/RK3588S 外设/寄存器速查表：irq affinity 与负载隔离（RK3588（Rock 5B / Orange Pi 5） · R06-007） |
| [r06-rockchip-periph-008.md](./r06-rockchip-periph-008.md) | 外设/寄存器 | rockchip | RTOS 内核与并发：实时线程启动顺序与优先级设置 | RK3588/RK3588S 外设/寄存器速查表：实时线程启动顺序与优先级设置（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-008） |
| [r06-rockchip-periph-009.md](./r06-rockchip-periph-009.md) | 外设/寄存器 | rockchip | 中断优先级与响应：串口接收中断与环形缓冲 | RK3568 外设/寄存器速查表：串口接收中断与环形缓冲（RK3568 EVB · R06-009） |
| [r06-rockchip-periph-010.md](./r06-rockchip-periph-010.md) | 外设/寄存器 | rockchip | 时钟树与定时源：RTC/定时器漂移校准 | RK3568 外设/寄存器速查表：RTC/定时器漂移校准（RK3568（Rock 3A / 泰山派） · R06-010） |
| [r06-rockchip-periph-011.md](./r06-rockchip-periph-011.md) | 外设/寄存器 | rockchip | 看门狗与复位安全：看门狗复位后的状态恢复 | RK3566 外设/寄存器速查表：看门狗复位后的状态恢复（RK3566（Orange Pi 3B / Zero 3） · R06-011） |
| [r06-rockchip-periph-012.md](./r06-rockchip-periph-012.md) | 外设/寄存器 | rockchip | 调度与实时性：perf/ftrace 调度追踪与统计 | RK3588/RK3588S 外设/寄存器速查表：perf/ftrace 调度追踪与统计（RK3588（Rock 5B / Orange Pi 5） · R06-012） |
| [r06-rockchip-periph-013.md](./r06-rockchip-periph-013.md) | 外设/寄存器 | rockchip | RTOS 内核与并发：Linux 实时线程创建与优先级 | RK3588/RK3588S 外设/寄存器速查表：Linux 实时线程创建与优先级（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-013） |
| [r06-rockchip-periph-014.md](./r06-rockchip-periph-014.md) | 外设/寄存器 | rockchip | 中断优先级与响应：中断优先级与线程实时优先级 | RK3568 外设/寄存器速查表：中断优先级与线程实时优先级（RK3568 EVB · R06-014） |
| [r06-rockchip-periph-015.md](./r06-rockchip-periph-015.md) | 外设/寄存器 | rockchip | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | RK3568 外设/寄存器速查表：AHB 与 APB 分频及定时器时钟（RK3568（Rock 3A / 泰山派） · R06-015） |
| [r06-rockchip-periph-016.md](./r06-rockchip-periph-016.md) | 外设/寄存器 | rockchip | 看门狗与复位安全：中断看门狗 IWDT | RK3566 外设/寄存器速查表：中断看门狗 IWDT（RK3566（Orange Pi 3B / Zero 3） · R06-016） |
| [r06-rockchip-periph-017.md](./r06-rockchip-periph-017.md) | 外设/寄存器 | rockchip | 调度与实时性：优先级反转与继承 | RK3588/RK3588S 外设/寄存器速查表：优先级反转与继承（RK3588（Rock 5B / Orange Pi 5） · R06-017） |
| [r06-rockchip-periph-018.md](./r06-rockchip-periph-018.md) | 外设/寄存器 | rockchip | RTOS 内核与并发：pthread 互斥量与优先级继承 | RK3588/RK3588S 外设/寄存器速查表：pthread 互斥量与优先级继承（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-018） |
| [r06-rockchip-wiring-001.md](./r06-rockchip-wiring-001.md) | 模块接线 | rockchip | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | RK3588/RK3588S 模块接线速查表：AVR WDT 超时与睡眠唤醒（RK3588（Rock 5B / Orange Pi 5） · R06-001） |
| [r06-rockchip-wiring-002.md](./r06-rockchip-wiring-002.md) | 模块接线 | rockchip | 调度与实时性：chrt 与 taskset 调度调试 | RK3588/RK3588S 模块接线速查表：chrt 与 taskset 调度调试（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-002） |
| [r06-rockchip-wiring-003.md](./r06-rockchip-wiring-003.md) | 模块接线 | rockchip | RTOS 内核与并发：用户态实时框架与协程模型 | RK3568 模块接线速查表：用户态实时框架与协程模型（RK3568 EVB · R06-003） |
| [r06-rockchip-wiring-004.md](./r06-rockchip-wiring-004.md) | 模块接线 | rockchip | 中断优先级与响应：共享中断与中断风暴 | RK3568 模块接线速查表：共享中断与中断风暴（RK3568（Rock 3A / 泰山派） · R06-004） |
| [r06-rockchip-wiring-005.md](./r06-rockchip-wiring-005.md) | 模块接线 | rockchip | 时钟树与定时源：时钟树初始化顺序与回读 | RK3566 模块接线速查表：时钟树初始化顺序与回读（RK3566（Orange Pi 3B / Zero 3） · R06-005） |
| [r06-rockchip-wiring-006.md](./r06-rockchip-wiring-006.md) | 模块接线 | rockchip | 看门狗与复位安全：看门狗启动与关闭顺序 | RK3588/RK3588S 模块接线速查表：看门狗启动与关闭顺序（RK3588（Rock 5B / Orange Pi 5） · R06-006） |
| [r06-rockchip-wiring-007.md](./r06-rockchip-wiring-007.md) | 模块接线 | rockchip | 调度与实时性：死锁与锁顺序 | RK3588/RK3588S 模块接线速查表：死锁与锁顺序（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-007） |
| [r06-rockchip-wiring-008.md](./r06-rockchip-wiring-008.md) | 模块接线 | rockchip | RTOS 内核与并发：perf/ftrace 调度追踪 | RK3568 模块接线速查表：perf/ftrace 调度追踪（RK3568 EVB · R06-008） |
| [r06-rockchip-wiring-009.md](./r06-rockchip-wiring-009.md) | 模块接线 | rockchip | 中断优先级与响应：中断向量命名与启动文件 | RK3568 模块接线速查表：中断向量命名与启动文件（RK3568（Rock 3A / 泰山派） · R06-009） |
| [r06-rockchip-wiring-010.md](./r06-rockchip-wiring-010.md) | 模块接线 | rockchip | 时钟树与定时源：HSE 与 HSI 起振及切换 | RK3566 模块接线速查表：HSE 与 HSI 起振及切换（RK3566（Orange Pi 3B / Zero 3） · R06-010） |
| [r06-rockchip-wiring-011.md](./r06-rockchip-wiring-011.md) | 模块接线 | rockchip | 看门狗与复位安全：窗口看门狗 WWDG 窗口 | RK3588/RK3588S 模块接线速查表：窗口看门狗 WWDG 窗口（RK3588（Rock 5B / Orange Pi 5） · R06-011） |
| [r06-rockchip-wiring-012.md](./r06-rockchip-wiring-012.md) | 模块接线 | rockchip | 调度与实时性：速率单调调度与实时任务模型 | RK3588/RK3588S 模块接线速查表：速率单调调度与实时任务模型（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-012） |
| [r06-rockchip-toolchain-001.md](./r06-rockchip-toolchain-001.md) | 工具链命令 | rockchip | 调度与实时性：CPU 负载与 cpuidle 统计 | RK3588/RK3588S 工具链命令速查表：CPU 负载与 cpuidle 统计（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-001） |
| [r06-rockchip-toolchain-002.md](./r06-rockchip-toolchain-002.md) | 工具链命令 | rockchip | RTOS 内核与并发：eventfd 与多线程事件同步 | RK3568 工具链命令速查表：eventfd 与多线程事件同步（RK3568 EVB · R06-002） |
| [r06-rockchip-toolchain-003.md](./r06-rockchip-toolchain-003.md) | 工具链命令 | rockchip | 中断优先级与响应：定时器更新与比较中断 | RK3568 工具链命令速查表：定时器更新与比较中断（RK3568（Rock 3A / 泰山派） · R06-003） |
| [r06-rockchip-toolchain-004.md](./r06-rockchip-toolchain-004.md) | 工具链命令 | rockchip | 时钟树与定时源：看门狗时钟 LSI 偏差 | RK3566 工具链命令速查表：看门狗时钟 LSI 偏差（RK3566（Orange Pi 3B / Zero 3） · R06-004） |
| [r06-rockchip-toolchain-005.md](./r06-rockchip-toolchain-005.md) | 工具链命令 | rockchip | 看门狗与复位安全：看门狗超时与 LSI 公差 | RK3588/RK3588S 工具链命令速查表：看门狗超时与 LSI 公差（RK3588（Rock 5B / Orange Pi 5） · R06-005） |
| [r06-rockchip-toolchain-006.md](./r06-rockchip-toolchain-006.md) | 工具链命令 | rockchip | 调度与实时性：看门狗与调度健康监控 | RK3588/RK3588S 工具链命令速查表：看门狗与调度健康监控（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-006） |
| [r06-rockchip-toolchain-007.md](./r06-rockchip-toolchain-007.md) | 工具链命令 | rockchip | RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍 | RK3568 工具链命令速查表：NO_HZ_IDLE 与 tickless 节拍（RK3568 EVB · R06-007） |
| [r06-rockchip-toolchain-008.md](./r06-rockchip-toolchain-008.md) | 工具链命令 | rockchip | 中断优先级与响应：中断亲和性与多核分发 | RK3568 工具链命令速查表：中断亲和性与多核分发（RK3568（Rock 3A / 泰山派） · R06-008） |
| [r06-rockchip-toolchain-009.md](./r06-rockchip-toolchain-009.md) | 工具链命令 | rockchip | 时钟树与定时源：设备时钟/电源域门控 | RK3566 工具链命令速查表：设备时钟/电源域门控（RK3566（Orange Pi 3B / Zero 3） · R06-009） |
| [r06-rockchip-toolchain-010.md](./r06-rockchip-toolchain-010.md) | 工具链命令 | rockchip | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | RK3588/RK3588S 工具链命令速查表：AVR WDT 超时与睡眠唤醒（RK3588（Rock 5B / Orange Pi 5） · R06-010） |
| [r06-rockchip-toolchain-011.md](./r06-rockchip-toolchain-011.md) | 工具链命令 | rockchip | 调度与实时性：chrt 与 taskset 调度调试 | RK3588/RK3588S 工具链命令速查表：chrt 与 taskset 调度调试（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-011） |
| [r06-rockchip-toolchain-012.md](./r06-rockchip-toolchain-012.md) | 工具链命令 | rockchip | RTOS 内核与并发：用户态实时框架与协程模型 | RK3568 工具链命令速查表：用户态实时框架与协程模型（RK3568 EVB · R06-012） |
| [r06-rockchip-toolchain-013.md](./r06-rockchip-toolchain-013.md) | 工具链命令 | rockchip | 中断优先级与响应：共享中断与中断风暴 | RK3568 工具链命令速查表：共享中断与中断风暴（RK3568（Rock 3A / 泰山派） · R06-013） |
| [r06-rockchip-toolchain-014.md](./r06-rockchip-toolchain-014.md) | 工具链命令 | rockchip | 时钟树与定时源：时钟树初始化顺序与回读 | RK3566 工具链命令速查表：时钟树初始化顺序与回读（RK3566（Orange Pi 3B / Zero 3） · R06-014） |
| [r06-rockchip-toolchain-015.md](./r06-rockchip-toolchain-015.md) | 工具链命令 | rockchip | 看门狗与复位安全：看门狗启动与关闭顺序 | RK3588/RK3588S 工具链命令速查表：看门狗启动与关闭顺序（RK3588（Rock 5B / Orange Pi 5） · R06-015） |
| [r06-rockchip-toolchain-016.md](./r06-rockchip-toolchain-016.md) | 工具链命令 | rockchip | 调度与实时性：死锁与锁顺序 | RK3588/RK3588S 工具链命令速查表：死锁与锁顺序（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-016） |
| [r06-rockchip-toolchain-017.md](./r06-rockchip-toolchain-017.md) | 工具链命令 | rockchip | RTOS 内核与并发：perf/ftrace 调度追踪 | RK3568 工具链命令速查表：perf/ftrace 调度追踪（RK3568 EVB · R06-017） |
| [r06-rockchip-toolchain-018.md](./r06-rockchip-toolchain-018.md) | 工具链命令 | rockchip | 中断优先级与响应：中断向量命名与启动文件 | RK3568 工具链命令速查表：中断向量命名与启动文件（RK3568（Rock 3A / 泰山派） · R06-018） |
| [r06-rockchip-error-001.md](./r06-rockchip-error-001.md) | 错误码 | rockchip | RTOS 内核与并发：实时线程启动顺序与优先级设置 | RK3568 错误码速查表：实时线程启动顺序与优先级设置（RK3568 EVB · R06-001） |
| [r06-rockchip-error-002.md](./r06-rockchip-error-002.md) | 错误码 | rockchip | 中断优先级与响应：串口接收中断与环形缓冲 | RK3568 错误码速查表：串口接收中断与环形缓冲（RK3568（Rock 3A / 泰山派） · R06-002） |
| [r06-rockchip-error-003.md](./r06-rockchip-error-003.md) | 错误码 | rockchip | 时钟树与定时源：RTC/定时器漂移校准 | RK3566 错误码速查表：RTC/定时器漂移校准（RK3566（Orange Pi 3B / Zero 3） · R06-003） |
| [r06-rockchip-error-004.md](./r06-rockchip-error-004.md) | 错误码 | rockchip | 看门狗与复位安全：看门狗复位后的状态恢复 | RK3588/RK3588S 错误码速查表：看门狗复位后的状态恢复（RK3588（Rock 5B / Orange Pi 5） · R06-004） |
| [r06-rockchip-error-005.md](./r06-rockchip-error-005.md) | 错误码 | rockchip | 调度与实时性：perf/ftrace 调度追踪与统计 | RK3588/RK3588S 错误码速查表：perf/ftrace 调度追踪与统计（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-005） |
| [r06-rockchip-error-006.md](./r06-rockchip-error-006.md) | 错误码 | rockchip | RTOS 内核与并发：Linux 实时线程创建与优先级 | RK3568 错误码速查表：Linux 实时线程创建与优先级（RK3568 EVB · R06-006） |
| [r06-rockchip-error-007.md](./r06-rockchip-error-007.md) | 错误码 | rockchip | 中断优先级与响应：中断优先级与线程实时优先级 | RK3568 错误码速查表：中断优先级与线程实时优先级（RK3568（Rock 3A / 泰山派） · R06-007） |
| [r06-rockchip-error-008.md](./r06-rockchip-error-008.md) | 错误码 | rockchip | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | RK3566 错误码速查表：AHB 与 APB 分频及定时器时钟（RK3566（Orange Pi 3B / Zero 3） · R06-008） |
| [r06-rockchip-error-009.md](./r06-rockchip-error-009.md) | 错误码 | rockchip | 看门狗与复位安全：中断看门狗 IWDT | RK3588/RK3588S 错误码速查表：中断看门狗 IWDT（RK3588（Rock 5B / Orange Pi 5） · R06-009） |
| [r06-rockchip-error-010.md](./r06-rockchip-error-010.md) | 错误码 | rockchip | 调度与实时性：优先级反转与继承 | RK3588/RK3588S 错误码速查表：优先级反转与继承（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-010） |
| [r06-rockchip-error-011.md](./r06-rockchip-error-011.md) | 错误码 | rockchip | RTOS 内核与并发：pthread 互斥量与优先级继承 | RK3568 错误码速查表：pthread 互斥量与优先级继承（RK3568 EVB · R06-011） |
| [r06-rockchip-error-012.md](./r06-rockchip-error-012.md) | 错误码 | rockchip | 中断优先级与响应：设备树中断映射与触发沿 | RK3568 错误码速查表：设备树中断映射与触发沿（RK3568（Rock 3A / 泰山派） · R06-012） |
| [r06-rockchip-error-013.md](./r06-rockchip-error-013.md) | 错误码 | rockchip | 时钟树与定时源：MCO 时钟输出与测量 | RK3566 错误码速查表：MCO 时钟输出与测量（RK3566（Orange Pi 3B / Zero 3） · R06-013） |
| [r06-rockchip-api-001.md](./r06-rockchip-api-001.md) | API 对照 | rockchip | RTOS 内核与并发：eventfd 与多线程事件同步 | RK3568 API 对照速查表：eventfd 与多线程事件同步（RK3568（Rock 3A / 泰山派） · R06-001） |
| [r06-rockchip-api-002.md](./r06-rockchip-api-002.md) | API 对照 | rockchip | 中断优先级与响应：定时器更新与比较中断 | RK3566 API 对照速查表：定时器更新与比较中断（RK3566（Orange Pi 3B / Zero 3） · R06-002） |
| [r06-rockchip-api-003.md](./r06-rockchip-api-003.md) | API 对照 | rockchip | 时钟树与定时源：看门狗时钟 LSI 偏差 | RK3588/RK3588S API 对照速查表：看门狗时钟 LSI 偏差（RK3588（Rock 5B / Orange Pi 5） · R06-003） |
| [r06-rockchip-api-004.md](./r06-rockchip-api-004.md) | API 对照 | rockchip | 看门狗与复位安全：看门狗超时与 LSI 公差 | RK3588/RK3588S API 对照速查表：看门狗超时与 LSI 公差（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-004） |
| [r06-rockchip-api-005.md](./r06-rockchip-api-005.md) | API 对照 | rockchip | 调度与实时性：看门狗与调度健康监控 | RK3568 API 对照速查表：看门狗与调度健康监控（RK3568 EVB · R06-005） |
| [r06-rockchip-api-006.md](./r06-rockchip-api-006.md) | API 对照 | rockchip | RTOS 内核与并发：NO_HZ_IDLE 与 tickless 节拍 | RK3568 API 对照速查表：NO_HZ_IDLE 与 tickless 节拍（RK3568（Rock 3A / 泰山派） · R06-006） |
| [r06-rockchip-api-007.md](./r06-rockchip-api-007.md) | API 对照 | rockchip | 中断优先级与响应：中断亲和性与多核分发 | RK3566 API 对照速查表：中断亲和性与多核分发（RK3566（Orange Pi 3B / Zero 3） · R06-007） |
| [r06-rockchip-api-008.md](./r06-rockchip-api-008.md) | API 对照 | rockchip | 时钟树与定时源：设备时钟/电源域门控 | RK3588/RK3588S API 对照速查表：设备时钟/电源域门控（RK3588（Rock 5B / Orange Pi 5） · R06-008） |
| [r06-rockchip-api-009.md](./r06-rockchip-api-009.md) | API 对照 | rockchip | 看门狗与复位安全：AVR WDT 超时与睡眠唤醒 | RK3588/RK3588S API 对照速查表：AVR WDT 超时与睡眠唤醒（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-009） |
| [r06-rockchip-api-010.md](./r06-rockchip-api-010.md) | API 对照 | rockchip | 调度与实时性：chrt 与 taskset 调度调试 | RK3568 API 对照速查表：chrt 与 taskset 调度调试（RK3568 EVB · R06-010） |
| [r06-rockchip-api-011.md](./r06-rockchip-api-011.md) | API 对照 | rockchip | RTOS 内核与并发：用户态实时框架与协程模型 | RK3568 API 对照速查表：用户态实时框架与协程模型（RK3568（Rock 3A / 泰山派） · R06-011） |
| [r06-rockchip-api-012.md](./r06-rockchip-api-012.md) | API 对照 | rockchip | 中断优先级与响应：共享中断与中断风暴 | RK3566 API 对照速查表：共享中断与中断风暴（RK3566（Orange Pi 3B / Zero 3） · R06-012） |
| [r06-rockchip-api-013.md](./r06-rockchip-api-013.md) | API 对照 | rockchip | 时钟树与定时源：时钟树初始化顺序与回读 | RK3588/RK3588S API 对照速查表：时钟树初始化顺序与回读（RK3588（Rock 5B / Orange Pi 5） · R06-013） |
| [r06-rockchip-api-014.md](./r06-rockchip-api-014.md) | API 对照 | rockchip | 看门狗与复位安全：看门狗启动与关闭顺序 | RK3588/RK3588S API 对照速查表：看门狗启动与关闭顺序（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-014） |
| [r06-rockchip-porting-001.md](./r06-rockchip-porting-001.md) | 移植/验证 | rockchip | 调度与实时性：事件循环与协作式调度 | RK3566 移植/验证速查表：从 STM32F4 迁到 RK3566——事件循环与协作式调度（STM32F4 → RK3566 · R06-001） |
| [r06-rockchip-porting-002.md](./r06-rockchip-porting-002.md) | 移植/验证 | rockchip | RTOS 内核与并发：timerfd 与 POSIX 定时器 | RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——timerfd 与 POSIX 定时器（全志 H3 → RK3588/RK3588S · R06-002） |
| [r06-rockchip-porting-003.md](./r06-rockchip-porting-003.md) | 移植/验证 | rockchip | 中断优先级与响应：实时线程优先级上限与 RT throttling | RK3588/RK3588S 移植/验证速查表：从 ESP32-S3 迁到 RK3588/RK3588S——实时线程优先级上限与 RT throttling（ESP32-S3 → RK3588/RK3588S · R06-003） |
| [r06-rockchip-porting-004.md](./r06-rockchip-porting-004.md) | 移植/验证 | rockchip | 时钟树与定时源：低功耗模式时钟切换 | RK3568 移植/验证速查表：从 全志 H3 迁到 RK3568——低功耗模式时钟切换（全志 H3 → RK3568 · R06-004） |
| [r06-rockchip-porting-005.md](./r06-rockchip-porting-005.md) | 移植/验证 | rockchip | 看门狗与复位安全：systemd 运行时看门狗 | RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——systemd 运行时看门狗（树莓派 5 → RK3568 · R06-005） |
| [r06-rockchip-porting-006.md](./r06-rockchip-porting-006.md) | 移植/验证 | rockchip | 调度与实时性：Linux SCHED_DEADLINE | RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——Linux SCHED_DEADLINE（树莓派 5 → RK3566 · R06-006） |
| [r06-rockchip-porting-007.md](./r06-rockchip-porting-007.md) | 移植/验证 | rockchip | RTOS 内核与并发：中断到线程的延迟处理（threaded IRQ） | RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——中断到线程的延迟处理（threaded IRQ）（树莓派 5 → RK3588/RK3588S · R06-007） |
| [r06-rockchip-porting-008.md](./r06-rockchip-porting-008.md) | 移植/验证 | rockchip | 中断优先级与响应：看门狗与唤醒中断 | RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——看门狗与唤醒中断（全志 H3 → RK3588/RK3588S · R06-008） |
| [r06-rockchip-porting-009.md](./r06-rockchip-porting-009.md) | 移植/验证 | rockchip | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——时钟精度与 RTOS tick 漂移（STM32F4 → RK3568 · R06-009） |
| [r06-rockchip-porting-010.md](./r06-rockchip-porting-010.md) | 移植/验证 | rockchip | 看门狗与复位安全：nRF WDT 重载与配置 | RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——nRF WDT 重载与配置（树莓派 5 → RK3568 · R06-010） |
| [r06-rockchip-porting-011.md](./r06-rockchip-porting-011.md) | 移植/验证 | rockchip | 调度与实时性：PREEMPT_RT 抢占配置 | RK3566 移植/验证速查表：从 BeagleBone Black 迁到 RK3566——PREEMPT_RT 抢占配置（BeagleBone Black → RK3566 · R06-011） |
| [r06-rpi-pinout-001.md](./r06-rpi-pinout-001.md) | 引脚映射 | rpi | 中断优先级与响应：看门狗与唤醒中断 | 树莓派 5 引脚映射速查表：看门狗与唤醒中断（Raspberry Pi 5 (8GB) · R06-001） |
| [r06-rpi-pinout-002.md](./r06-rpi-pinout-002.md) | 引脚映射 | rpi | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | 树莓派 4B/CM4 引脚映射速查表：时钟精度与 RTOS tick 漂移（Raspberry Pi 4B · R06-002） |
| [r06-rpi-pinout-003.md](./r06-rpi-pinout-003.md) | 引脚映射 | rpi | 看门狗与复位安全：nRF WDT 重载与配置 | 树莓派 3B+ 引脚映射速查表：nRF WDT 重载与配置（Raspberry Pi 3B+ · R06-003） |
| [r06-rpi-pinout-004.md](./r06-rpi-pinout-004.md) | 引脚映射 | rpi | 调度与实时性：PREEMPT_RT 抢占配置 | 树莓派 Zero 2 W 引脚映射速查表：PREEMPT_RT 抢占配置（Raspberry Pi Zero 2 W · R06-004） |
| [r06-rpi-pinout-005.md](./r06-rpi-pinout-005.md) | 引脚映射 | rpi | RTOS 内核与并发：Linux 调度策略与 RT 组配置 | 树莓派 4B/CM4 引脚映射速查表：Linux 调度策略与 RT 组配置（Raspberry Pi CM4 · R06-005） |
| [r06-rpi-pinout-006.md](./r06-rpi-pinout-006.md) | 引脚映射 | rpi | 中断优先级与响应：DMA 完成中断与半传输 | 树莓派 5 引脚映射速查表：DMA 完成中断与半传输（Raspberry Pi 5 (8GB) · R06-006） |
| [r06-rpi-pinout-007.md](./r06-rpi-pinout-007.md) | 引脚映射 | rpi | 时钟树与定时源：定时器时钟与 PWM 频率 | 树莓派 4B/CM4 引脚映射速查表：定时器时钟与 PWM 频率（Raspberry Pi 4B · R06-007） |
| [r06-rpi-pinout-008.md](./r06-rpi-pinout-008.md) | 引脚映射 | rpi | 看门狗与复位安全：看门狗熔丝与选项字节 | 树莓派 3B+ 引脚映射速查表：看门狗熔丝与选项字节（Raspberry Pi 3B+ · R06-008） |
| [r06-rpi-pinout-009.md](./r06-rpi-pinout-009.md) | 引脚映射 | rpi | 调度与实时性：CFS 抢占与时间片 | 树莓派 Zero 2 W 引脚映射速查表：CFS 抢占与时间片（Raspberry Pi Zero 2 W · R06-009） |
| [r06-rpi-pinout-010.md](./r06-rpi-pinout-010.md) | 引脚映射 | rpi | RTOS 内核与并发：实时线程栈与 mlockall 内存锁定 | 树莓派 4B/CM4 引脚映射速查表：实时线程栈与 mlockall 内存锁定（Raspberry Pi CM4 · R06-010） |
| [r06-rpi-pinout-011.md](./r06-rpi-pinout-011.md) | 引脚映射 | rpi | 中断优先级与响应：中断延迟测量与抖动 | 树莓派 5 引脚映射速查表：中断延迟测量与抖动（Raspberry Pi 5 (8GB) · R06-011） |
| [r06-rpi-pinout-012.md](./r06-rpi-pinout-012.md) | 引脚映射 | rpi | 时钟树与定时源：SysTick 时钟源与重载值 | 树莓派 4B/CM4 引脚映射速查表：SysTick 时钟源与重载值（Raspberry Pi 4B · R06-012） |
| [r06-rpi-pinout-013.md](./r06-rpi-pinout-013.md) | 引脚映射 | rpi | 看门狗与复位安全：RTC 看门狗与深睡 | 树莓派 3B+ 引脚映射速查表：RTC 看门狗与深睡（Raspberry Pi 3B+ · R06-013） |
| [r06-rpi-pinout-014.md](./r06-rpi-pinout-014.md) | 引脚映射 | rpi | 调度与实时性：上下文切换与调度延迟测量 | 树莓派 Zero 2 W 引脚映射速查表：上下文切换与调度延迟测量（Raspberry Pi Zero 2 W · R06-014） |
| [r06-rpi-pinout-015.md](./r06-rpi-pinout-015.md) | 引脚映射 | rpi | RTOS 内核与并发：递归互斥量与线程临界区 | 树莓派 4B/CM4 引脚映射速查表：递归互斥量与线程临界区（Raspberry Pi CM4 · R06-015） |
| [r06-rpi-pinout-016.md](./r06-rpi-pinout-016.md) | 引脚映射 | rpi | 中断优先级与响应：GPIO 中断去抖与清除 | 树莓派 5 引脚映射速查表：GPIO 中断去抖与清除（Raspberry Pi 5 (8GB) · R06-016） |
| [r06-rpi-pinout-017.md](./r06-rpi-pinout-017.md) | 引脚映射 | rpi | 时钟树与定时源：LPTIM 低功耗定时器时钟 | 树莓派 4B/CM4 引脚映射速查表：LPTIM 低功耗定时器时钟（Raspberry Pi 4B · R06-017） |
| [r06-rpi-pinout-018.md](./r06-rpi-pinout-018.md) | 引脚映射 | rpi | 看门狗与复位安全：外部看门狗监控芯片 | 树莓派 3B+ 引脚映射速查表：外部看门狗监控芯片（Raspberry Pi 3B+ · R06-018） |
| [r06-rpi-pinout-019.md](./r06-rpi-pinout-019.md) | 引脚映射 | rpi | 调度与实时性：事件驱动任务拆分 | 树莓派 Zero 2 W 引脚映射速查表：事件驱动任务拆分（Raspberry Pi Zero 2 W · R06-019） |
| [r06-rpi-pinout-020.md](./r06-rpi-pinout-020.md) | 引脚映射 | rpi | RTOS 内核与并发：idle 线程与 cpuidle 状态 | 树莓派 4B/CM4 引脚映射速查表：idle 线程与 cpuidle 状态（Raspberry Pi CM4 · R06-020） |
| [r06-rpi-pinout-021.md](./r06-rpi-pinout-021.md) | 引脚映射 | rpi | 中断优先级与响应：软中断/工作队列与上下文切换 | 树莓派 5 引脚映射速查表：软中断/工作队列与上下文切换（Raspberry Pi 5 (8GB) · R06-021） |
| [r06-rpi-pinout-022.md](./r06-rpi-pinout-022.md) | 引脚映射 | rpi | 时钟树与定时源：多核 DVFS 与时钟域 | 树莓派 4B/CM4 引脚映射速查表：多核 DVFS 与时钟域（Raspberry Pi 4B · R06-022） |
| [r06-rpi-pinout-023.md](./r06-rpi-pinout-023.md) | 引脚映射 | rpi | 看门狗与复位安全：wdctl 与 watchdog 状态 | 树莓派 3B+ 引脚映射速查表：wdctl 与 watchdog 状态（Raspberry Pi 3B+ · R06-023） |
| [r06-rpi-pinout-024.md](./r06-rpi-pinout-024.md) | 引脚映射 | rpi | 调度与实时性：isolcpus 与 nohz_full | 树莓派 Zero 2 W 引脚映射速查表：isolcpus 与 nohz_full（Raspberry Pi Zero 2 W · R06-024） |
| [r06-rpi-pinout-025.md](./r06-rpi-pinout-025.md) | 引脚映射 | rpi | RTOS 内核与并发：POSIX 线程与互斥量/条件变量 | 树莓派 4B/CM4 引脚映射速查表：POSIX 线程与互斥量/条件变量（Raspberry Pi CM4 · R06-025） |
| [r06-rpi-pinout-026.md](./r06-rpi-pinout-026.md) | 引脚映射 | rpi | 中断优先级与响应：中断优先级反转与屏蔽 | 树莓派 5 引脚映射速查表：中断优先级反转与屏蔽（Raspberry Pi 5 (8GB) · R06-026） |
| [r06-rpi-pinout-027.md](./r06-rpi-pinout-027.md) | 引脚映射 | rpi | 时钟树与定时源：RTC 日历与闹钟唤醒 | 树莓派 4B/CM4 引脚映射速查表：RTC 日历与闹钟唤醒（Raspberry Pi 4B · R06-027） |
| [r06-rpi-pinout-028.md](./r06-rpi-pinout-028.md) | 引脚映射 | rpi | 看门狗与复位安全：RP2040 WATCHDOG 寄存器 | 树莓派 3B+ 引脚映射速查表：RP2040 WATCHDOG 寄存器（Raspberry Pi 3B+ · R06-028） |
| [r06-rpi-pinout-029.md](./r06-rpi-pinout-029.md) | 引脚映射 | rpi | 调度与实时性：线程栈水位与内存锁定 | 树莓派 Zero 2 W 引脚映射速查表：线程栈水位与内存锁定（Raspberry Pi Zero 2 W · R06-029） |
| [r06-rpi-pinout-030.md](./r06-rpi-pinout-030.md) | 引脚映射 | rpi | RTOS 内核与并发：实时线程健康监控与看门狗 | 树莓派 4B/CM4 引脚映射速查表：实时线程健康监控与看门狗（Raspberry Pi CM4 · R06-030） |
| [r06-rpi-pinout-031.md](./r06-rpi-pinout-031.md) | 引脚映射 | rpi | 中断优先级与响应：按键中断与任务通知 | 树莓派 5 引脚映射速查表：按键中断与任务通知（Raspberry Pi 5 (8GB) · R06-031） |
| [r06-rpi-pinout-032.md](./r06-rpi-pinout-032.md) | 引脚映射 | rpi | 时钟树与定时源：时钟故障与内核日志定位 | 树莓派 4B/CM4 引脚映射速查表：时钟故障与内核日志定位（Raspberry Pi 4B · R06-032） |
| [r06-rpi-pinout-033.md](./r06-rpi-pinout-033.md) | 引脚映射 | rpi | 看门狗与复位安全：独立看门狗 IWDG 超时计算 | 树莓派 3B+ 引脚映射速查表：独立看门狗 IWDG 超时计算（Raspberry Pi 3B+ · R06-033） |
| [r06-rpi-periph-001.md](./r06-rpi-periph-001.md) | 外设/寄存器 | rpi | RTOS 内核与并发：多核 CPU 亲和与 isolcpus | 树莓派 4B/CM4 外设/寄存器速查表：多核 CPU 亲和与 isolcpus（Raspberry Pi 4B · R06-001） |
| [r06-rpi-periph-002.md](./r06-rpi-periph-002.md) | 外设/寄存器 | rpi | 中断优先级与响应：GIC 中断分发与亲和 | 树莓派 3B+ 外设/寄存器速查表：GIC 中断分发与亲和（Raspberry Pi 3B+ · R06-002） |
| [r06-rpi-periph-003.md](./r06-rpi-periph-003.md) | 外设/寄存器 | rpi | 时钟树与定时源：Linux CPUfreq 与 cpuidle | 树莓派 Zero 2 W 外设/寄存器速查表：Linux CPUfreq 与 cpuidle（Raspberry Pi Zero 2 W · R06-003） |
| [r06-rpi-periph-004.md](./r06-rpi-periph-004.md) | 外设/寄存器 | rpi | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | 树莓派 4B/CM4 外设/寄存器速查表：8051 WDT_CONTR 喂狗（Raspberry Pi CM4 · R06-004） |
| [r06-rpi-periph-005.md](./r06-rpi-periph-005.md) | 外设/寄存器 | rpi | 调度与实时性：irq affinity 与负载隔离 | 树莓派 5 外设/寄存器速查表：irq affinity 与负载隔离（Raspberry Pi 5 (8GB) · R06-005） |
| [r06-rpi-periph-006.md](./r06-rpi-periph-006.md) | 外设/寄存器 | rpi | RTOS 内核与并发：实时线程启动顺序与优先级设置 | 树莓派 4B/CM4 外设/寄存器速查表：实时线程启动顺序与优先级设置（Raspberry Pi 4B · R06-006） |
| [r06-rpi-periph-007.md](./r06-rpi-periph-007.md) | 外设/寄存器 | rpi | 中断优先级与响应：串口接收中断与环形缓冲 | 树莓派 3B+ 外设/寄存器速查表：串口接收中断与环形缓冲（Raspberry Pi 3B+ · R06-007） |
| [r06-rpi-periph-008.md](./r06-rpi-periph-008.md) | 外设/寄存器 | rpi | 时钟树与定时源：RTC/定时器漂移校准 | 树莓派 Zero 2 W 外设/寄存器速查表：RTC/定时器漂移校准（Raspberry Pi Zero 2 W · R06-008） |
| [r06-rpi-periph-009.md](./r06-rpi-periph-009.md) | 外设/寄存器 | rpi | 看门狗与复位安全：看门狗复位后的状态恢复 | 树莓派 4B/CM4 外设/寄存器速查表：看门狗复位后的状态恢复（Raspberry Pi CM4 · R06-009） |
| [r06-rpi-periph-010.md](./r06-rpi-periph-010.md) | 外设/寄存器 | rpi | 调度与实时性：perf/ftrace 调度追踪与统计 | 树莓派 5 外设/寄存器速查表：perf/ftrace 调度追踪与统计（Raspberry Pi 5 (8GB) · R06-010） |
| [r06-rpi-periph-011.md](./r06-rpi-periph-011.md) | 外设/寄存器 | rpi | RTOS 内核与并发：Linux 实时线程创建与优先级 | 树莓派 4B/CM4 外设/寄存器速查表：Linux 实时线程创建与优先级（Raspberry Pi 4B · R06-011） |
| [r06-rpi-periph-012.md](./r06-rpi-periph-012.md) | 外设/寄存器 | rpi | 中断优先级与响应：中断优先级与线程实时优先级 | 树莓派 3B+ 外设/寄存器速查表：中断优先级与线程实时优先级（Raspberry Pi 3B+ · R06-012） |
| [r06-rpi-periph-013.md](./r06-rpi-periph-013.md) | 外设/寄存器 | rpi | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | 树莓派 Zero 2 W 外设/寄存器速查表：AHB 与 APB 分频及定时器时钟（Raspberry Pi Zero 2 W · R06-013） |
| [r06-rpi-periph-014.md](./r06-rpi-periph-014.md) | 外设/寄存器 | rpi | 看门狗与复位安全：中断看门狗 IWDT | 树莓派 4B/CM4 外设/寄存器速查表：中断看门狗 IWDT（Raspberry Pi CM4 · R06-014） |
| [r06-rpi-periph-015.md](./r06-rpi-periph-015.md) | 外设/寄存器 | rpi | 调度与实时性：优先级反转与继承 | 树莓派 5 外设/寄存器速查表：优先级反转与继承（Raspberry Pi 5 (8GB) · R06-015） |
| [r06-rpi-periph-016.md](./r06-rpi-periph-016.md) | 外设/寄存器 | rpi | RTOS 内核与并发：pthread 互斥量与优先级继承 | 树莓派 4B/CM4 外设/寄存器速查表：pthread 互斥量与优先级继承（Raspberry Pi 4B · R06-016） |
| [r06-rpi-periph-017.md](./r06-rpi-periph-017.md) | 外设/寄存器 | rpi | 中断优先级与响应：设备树中断映射与触发沿 | 树莓派 3B+ 外设/寄存器速查表：设备树中断映射与触发沿（Raspberry Pi 3B+ · R06-017） |
| [r06-rpi-periph-018.md](./r06-rpi-periph-018.md) | 外设/寄存器 | rpi | 时钟树与定时源：MCO 时钟输出与测量 | 树莓派 Zero 2 W 外设/寄存器速查表：MCO 时钟输出与测量（Raspberry Pi Zero 2 W · R06-018） |
| [r06-rpi-periph-019.md](./r06-rpi-periph-019.md) | 外设/寄存器 | rpi | 看门狗与复位安全：低优先级任务喂狗风险 | 树莓派 4B/CM4 外设/寄存器速查表：低优先级任务喂狗风险（Raspberry Pi CM4 · R06-019） |
| [r06-rpi-periph-020.md](./r06-rpi-periph-020.md) | 外设/寄存器 | rpi | 调度与实时性：事件循环与协作式调度 | 树莓派 5 外设/寄存器速查表：事件循环与协作式调度（Raspberry Pi 5 (8GB) · R06-020） |
| [r06-rpi-periph-021.md](./r06-rpi-periph-021.md) | 外设/寄存器 | rpi | RTOS 内核与并发：timerfd 与 POSIX 定时器 | 树莓派 4B/CM4 外设/寄存器速查表：timerfd 与 POSIX 定时器（Raspberry Pi 4B · R06-021） |
| [r06-rpi-periph-022.md](./r06-rpi-periph-022.md) | 外设/寄存器 | rpi | 中断优先级与响应：实时线程优先级上限与 RT throttling | 树莓派 3B+ 外设/寄存器速查表：实时线程优先级上限与 RT throttling（Raspberry Pi 3B+ · R06-022） |
| [r06-rpi-periph-023.md](./r06-rpi-periph-023.md) | 外设/寄存器 | rpi | 时钟树与定时源：低功耗模式时钟切换 | 树莓派 Zero 2 W 外设/寄存器速查表：低功耗模式时钟切换（Raspberry Pi Zero 2 W · R06-023） |
| [r06-rpi-periph-024.md](./r06-rpi-periph-024.md) | 外设/寄存器 | rpi | 看门狗与复位安全：systemd 运行时看门狗 | 树莓派 4B/CM4 外设/寄存器速查表：systemd 运行时看门狗（Raspberry Pi CM4 · R06-024） |
| [r06-rpi-wiring-001.md](./r06-rpi-wiring-001.md) | 模块接线 | rpi | RTOS 内核与并发：timerfd 与 POSIX 定时器 | 树莓派 3B+ 模块接线速查表：timerfd 与 POSIX 定时器（Raspberry Pi 3B+ · R06-001） |
| [r06-rpi-wiring-002.md](./r06-rpi-wiring-002.md) | 模块接线 | rpi | 中断优先级与响应：实时线程优先级上限与 RT throttling | 树莓派 Zero 2 W 模块接线速查表：实时线程优先级上限与 RT throttling（Raspberry Pi Zero 2 W · R06-002） |
| [r06-rpi-wiring-003.md](./r06-rpi-wiring-003.md) | 模块接线 | rpi | 时钟树与定时源：低功耗模式时钟切换 | 树莓派 4B/CM4 模块接线速查表：低功耗模式时钟切换（Raspberry Pi CM4 · R06-003） |
| [r06-rpi-wiring-004.md](./r06-rpi-wiring-004.md) | 模块接线 | rpi | 看门狗与复位安全：systemd 运行时看门狗 | 树莓派 5 模块接线速查表：systemd 运行时看门狗（Raspberry Pi 5 (8GB) · R06-004） |
| [r06-rpi-wiring-005.md](./r06-rpi-wiring-005.md) | 模块接线 | rpi | 调度与实时性：Linux SCHED_DEADLINE | 树莓派 4B/CM4 模块接线速查表：Linux SCHED_DEADLINE（Raspberry Pi 4B · R06-005） |
| [r06-rpi-wiring-006.md](./r06-rpi-wiring-006.md) | 模块接线 | rpi | RTOS 内核与并发：中断到线程的延迟处理（threaded IRQ） | 树莓派 3B+ 模块接线速查表：中断到线程的延迟处理（threaded IRQ）（Raspberry Pi 3B+ · R06-006） |
| [r06-rpi-wiring-007.md](./r06-rpi-wiring-007.md) | 模块接线 | rpi | 中断优先级与响应：看门狗与唤醒中断 | 树莓派 Zero 2 W 模块接线速查表：看门狗与唤醒中断（Raspberry Pi Zero 2 W · R06-007） |
| [r06-rpi-wiring-008.md](./r06-rpi-wiring-008.md) | 模块接线 | rpi | 时钟树与定时源：时钟精度与 RTOS tick 漂移 | 树莓派 4B/CM4 模块接线速查表：时钟精度与 RTOS tick 漂移（Raspberry Pi CM4 · R06-008） |
| [r06-rpi-wiring-009.md](./r06-rpi-wiring-009.md) | 模块接线 | rpi | 看门狗与复位安全：nRF WDT 重载与配置 | 树莓派 5 模块接线速查表：nRF WDT 重载与配置（Raspberry Pi 5 (8GB) · R06-009） |
| [r06-rpi-wiring-010.md](./r06-rpi-wiring-010.md) | 模块接线 | rpi | 调度与实时性：PREEMPT_RT 抢占配置 | 树莓派 4B/CM4 模块接线速查表：PREEMPT_RT 抢占配置（Raspberry Pi 4B · R06-010） |
| [r06-rpi-wiring-011.md](./r06-rpi-wiring-011.md) | 模块接线 | rpi | RTOS 内核与并发：Linux 调度策略与 RT 组配置 | 树莓派 3B+ 模块接线速查表：Linux 调度策略与 RT 组配置（Raspberry Pi 3B+ · R06-011） |
| [r06-rpi-wiring-012.md](./r06-rpi-wiring-012.md) | 模块接线 | rpi | 中断优先级与响应：DMA 完成中断与半传输 | 树莓派 Zero 2 W 模块接线速查表：DMA 完成中断与半传输（Raspberry Pi Zero 2 W · R06-012） |
| [r06-rpi-wiring-013.md](./r06-rpi-wiring-013.md) | 模块接线 | rpi | 时钟树与定时源：定时器时钟与 PWM 频率 | 树莓派 4B/CM4 模块接线速查表：定时器时钟与 PWM 频率（Raspberry Pi CM4 · R06-013） |
| [r06-rpi-wiring-014.md](./r06-rpi-wiring-014.md) | 模块接线 | rpi | 看门狗与复位安全：看门狗熔丝与选项字节 | 树莓派 5 模块接线速查表：看门狗熔丝与选项字节（Raspberry Pi 5 (8GB) · R06-014） |
| [r06-rpi-wiring-015.md](./r06-rpi-wiring-015.md) | 模块接线 | rpi | 调度与实时性：CFS 抢占与时间片 | 树莓派 4B/CM4 模块接线速查表：CFS 抢占与时间片（Raspberry Pi 4B · R06-015） |
| [r06-rpi-wiring-016.md](./r06-rpi-wiring-016.md) | 模块接线 | rpi | RTOS 内核与并发：实时线程栈与 mlockall 内存锁定 | 树莓派 3B+ 模块接线速查表：实时线程栈与 mlockall 内存锁定（Raspberry Pi 3B+ · R06-016） |
| [r06-rpi-toolchain-001.md](./r06-rpi-toolchain-001.md) | 工具链命令 | rpi | 中断优先级与响应：向量表重定位与 Bootloader | 树莓派 Zero 2 W 工具链命令速查表：向量表重定位与 Bootloader（Raspberry Pi Zero 2 W · R06-001） |
| [r06-rpi-toolchain-002.md](./r06-rpi-toolchain-002.md) | 工具链命令 | rpi | 时钟树与定时源：时钟安全系统 CSS | 树莓派 4B/CM4 工具链命令速查表：时钟安全系统 CSS（Raspberry Pi CM4 · R06-002） |
| [r06-rpi-toolchain-003.md](./r06-rpi-toolchain-003.md) | 工具链命令 | rpi | 看门狗与复位安全：看门狗与调试冻结 | 树莓派 5 工具链命令速查表：看门狗与调试冻结（Raspberry Pi 5 (8GB) · R06-003） |
| [r06-rpi-toolchain-004.md](./r06-rpi-toolchain-004.md) | 工具链命令 | rpi | 调度与实时性：抖动测量与周期抖动 | 树莓派 4B/CM4 工具链命令速查表：抖动测量与周期抖动（Raspberry Pi 4B · R06-004） |
| [r06-rpi-toolchain-005.md](./r06-rpi-toolchain-005.md) | 工具链命令 | rpi | RTOS 内核与并发：pipe/socket 缓冲与 ring buffer | 树莓派 3B+ 工具链命令速查表：pipe/socket 缓冲与 ring buffer（Raspberry Pi 3B+ · R06-005） |
| [r06-rpi-toolchain-006.md](./r06-rpi-toolchain-006.md) | 工具链命令 | rpi | 中断优先级与响应：中断上半部/下半部与线程化处理 | 树莓派 Zero 2 W 工具链命令速查表：中断上半部/下半部与线程化处理（Raspberry Pi Zero 2 W · R06-006） |
| [r06-rpi-toolchain-007.md](./r06-rpi-toolchain-007.md) | 工具链命令 | rpi | 时钟树与定时源：晶振频偏与负载电容 | 树莓派 4B/CM4 工具链命令速查表：晶振频偏与负载电容（Raspberry Pi CM4 · R06-007） |
| [r06-rpi-toolchain-008.md](./r06-rpi-toolchain-008.md) | 工具链命令 | rpi | 看门狗与复位安全：Linux /dev/watchdog 使用 | 树莓派 5 工具链命令速查表：Linux /dev/watchdog 使用（Raspberry Pi 5 (8GB) · R06-008） |
| [r06-rpi-toolchain-009.md](./r06-rpi-toolchain-009.md) | 工具链命令 | rpi | 调度与实时性：Linux SCHED_FIFO 与 SCHED_RR | 树莓派 4B/CM4 工具链命令速查表：Linux SCHED_FIFO 与 SCHED_RR（Raspberry Pi 4B · R06-009） |
| [r06-rpi-toolchain-010.md](./r06-rpi-toolchain-010.md) | 工具链命令 | rpi | RTOS 内核与并发：多核 CPU 亲和与 isolcpus | 树莓派 3B+ 工具链命令速查表：多核 CPU 亲和与 isolcpus（Raspberry Pi 3B+ · R06-010） |
| [r06-rpi-toolchain-011.md](./r06-rpi-toolchain-011.md) | 工具链命令 | rpi | 中断优先级与响应：GIC 中断分发与亲和 | 树莓派 Zero 2 W 工具链命令速查表：GIC 中断分发与亲和（Raspberry Pi Zero 2 W · R06-011） |
| [r06-rpi-toolchain-012.md](./r06-rpi-toolchain-012.md) | 工具链命令 | rpi | 时钟树与定时源：Linux CPUfreq 与 cpuidle | 树莓派 4B/CM4 工具链命令速查表：Linux CPUfreq 与 cpuidle（Raspberry Pi CM4 · R06-012） |
| [r06-rpi-toolchain-013.md](./r06-rpi-toolchain-013.md) | 工具链命令 | rpi | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | 树莓派 5 工具链命令速查表：8051 WDT_CONTR 喂狗（Raspberry Pi 5 (8GB) · R06-013） |
| [r06-rpi-toolchain-014.md](./r06-rpi-toolchain-014.md) | 工具链命令 | rpi | 调度与实时性：irq affinity 与负载隔离 | 树莓派 4B/CM4 工具链命令速查表：irq affinity 与负载隔离（Raspberry Pi 4B · R06-014） |
| [r06-rpi-toolchain-015.md](./r06-rpi-toolchain-015.md) | 工具链命令 | rpi | RTOS 内核与并发：实时线程启动顺序与优先级设置 | 树莓派 3B+ 工具链命令速查表：实时线程启动顺序与优先级设置（Raspberry Pi 3B+ · R06-015） |
| [r06-rpi-toolchain-016.md](./r06-rpi-toolchain-016.md) | 工具链命令 | rpi | 中断优先级与响应：串口接收中断与环形缓冲 | 树莓派 Zero 2 W 工具链命令速查表：串口接收中断与环形缓冲（Raspberry Pi Zero 2 W · R06-016） |
| [r06-rpi-toolchain-017.md](./r06-rpi-toolchain-017.md) | 工具链命令 | rpi | 时钟树与定时源：RTC/定时器漂移校准 | 树莓派 4B/CM4 工具链命令速查表：RTC/定时器漂移校准（Raspberry Pi CM4 · R06-017） |
| [r06-rpi-toolchain-018.md](./r06-rpi-toolchain-018.md) | 工具链命令 | rpi | 看门狗与复位安全：看门狗复位后的状态恢复 | 树莓派 5 工具链命令速查表：看门狗复位后的状态恢复（Raspberry Pi 5 (8GB) · R06-018） |
| [r06-rpi-toolchain-019.md](./r06-rpi-toolchain-019.md) | 工具链命令 | rpi | 调度与实时性：perf/ftrace 调度追踪与统计 | 树莓派 4B/CM4 工具链命令速查表：perf/ftrace 调度追踪与统计（Raspberry Pi 4B · R06-019） |
| [r06-rpi-toolchain-020.md](./r06-rpi-toolchain-020.md) | 工具链命令 | rpi | RTOS 内核与并发：Linux 实时线程创建与优先级 | 树莓派 3B+ 工具链命令速查表：Linux 实时线程创建与优先级（Raspberry Pi 3B+ · R06-020） |
| [r06-rpi-toolchain-021.md](./r06-rpi-toolchain-021.md) | 工具链命令 | rpi | 中断优先级与响应：中断优先级与线程实时优先级 | 树莓派 Zero 2 W 工具链命令速查表：中断优先级与线程实时优先级（Raspberry Pi Zero 2 W · R06-021） |
| [r06-rpi-toolchain-022.md](./r06-rpi-toolchain-022.md) | 工具链命令 | rpi | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | 树莓派 4B/CM4 工具链命令速查表：AHB 与 APB 分频及定时器时钟（Raspberry Pi CM4 · R06-022） |
| [r06-rpi-toolchain-023.md](./r06-rpi-toolchain-023.md) | 工具链命令 | rpi | 看门狗与复位安全：中断看门狗 IWDT | 树莓派 5 工具链命令速查表：中断看门狗 IWDT（Raspberry Pi 5 (8GB) · R06-023） |
| [r06-rpi-toolchain-024.md](./r06-rpi-toolchain-024.md) | 工具链命令 | rpi | 调度与实时性：优先级反转与继承 | 树莓派 4B/CM4 工具链命令速查表：优先级反转与继承（Raspberry Pi 4B · R06-024） |
| [r06-rpi-error-001.md](./r06-rpi-error-001.md) | 错误码 | rpi | 中断优先级与响应：GIC 中断分发与亲和 | 树莓派 4B/CM4 错误码速查表：GIC 中断分发与亲和（Raspberry Pi CM4 · R06-001） |
| [r06-rpi-error-002.md](./r06-rpi-error-002.md) | 错误码 | rpi | 时钟树与定时源：Linux CPUfreq 与 cpuidle | 树莓派 5 错误码速查表：Linux CPUfreq 与 cpuidle（Raspberry Pi 5 (8GB) · R06-002） |
| [r06-rpi-error-003.md](./r06-rpi-error-003.md) | 错误码 | rpi | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | 树莓派 4B/CM4 错误码速查表：8051 WDT_CONTR 喂狗（Raspberry Pi 4B · R06-003） |
| [r06-rpi-error-004.md](./r06-rpi-error-004.md) | 错误码 | rpi | 调度与实时性：irq affinity 与负载隔离 | 树莓派 3B+ 错误码速查表：irq affinity 与负载隔离（Raspberry Pi 3B+ · R06-004） |
| [r06-rpi-error-005.md](./r06-rpi-error-005.md) | 错误码 | rpi | RTOS 内核与并发：实时线程启动顺序与优先级设置 | 树莓派 Zero 2 W 错误码速查表：实时线程启动顺序与优先级设置（Raspberry Pi Zero 2 W · R06-005） |
| [r06-rpi-error-006.md](./r06-rpi-error-006.md) | 错误码 | rpi | 中断优先级与响应：串口接收中断与环形缓冲 | 树莓派 4B/CM4 错误码速查表：串口接收中断与环形缓冲（Raspberry Pi CM4 · R06-006） |
| [r06-rpi-error-007.md](./r06-rpi-error-007.md) | 错误码 | rpi | 时钟树与定时源：RTC/定时器漂移校准 | 树莓派 5 错误码速查表：RTC/定时器漂移校准（Raspberry Pi 5 (8GB) · R06-007） |
| [r06-rpi-error-008.md](./r06-rpi-error-008.md) | 错误码 | rpi | 看门狗与复位安全：看门狗复位后的状态恢复 | 树莓派 4B/CM4 错误码速查表：看门狗复位后的状态恢复（Raspberry Pi 4B · R06-008） |
| [r06-rpi-error-009.md](./r06-rpi-error-009.md) | 错误码 | rpi | 调度与实时性：perf/ftrace 调度追踪与统计 | 树莓派 3B+ 错误码速查表：perf/ftrace 调度追踪与统计（Raspberry Pi 3B+ · R06-009） |
| [r06-rpi-error-010.md](./r06-rpi-error-010.md) | 错误码 | rpi | RTOS 内核与并发：Linux 实时线程创建与优先级 | 树莓派 Zero 2 W 错误码速查表：Linux 实时线程创建与优先级（Raspberry Pi Zero 2 W · R06-010） |
| [r06-rpi-error-011.md](./r06-rpi-error-011.md) | 错误码 | rpi | 中断优先级与响应：中断优先级与线程实时优先级 | 树莓派 4B/CM4 错误码速查表：中断优先级与线程实时优先级（Raspberry Pi CM4 · R06-011） |
| [r06-rpi-error-012.md](./r06-rpi-error-012.md) | 错误码 | rpi | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | 树莓派 5 错误码速查表：AHB 与 APB 分频及定时器时钟（Raspberry Pi 5 (8GB) · R06-012） |
| [r06-rpi-error-013.md](./r06-rpi-error-013.md) | 错误码 | rpi | 看门狗与复位安全：中断看门狗 IWDT | 树莓派 4B/CM4 错误码速查表：中断看门狗 IWDT（Raspberry Pi 4B · R06-013） |
| [r06-rpi-error-014.md](./r06-rpi-error-014.md) | 错误码 | rpi | 调度与实时性：优先级反转与继承 | 树莓派 3B+ 错误码速查表：优先级反转与继承（Raspberry Pi 3B+ · R06-014） |
| [r06-rpi-error-015.md](./r06-rpi-error-015.md) | 错误码 | rpi | RTOS 内核与并发：pthread 互斥量与优先级继承 | 树莓派 Zero 2 W 错误码速查表：pthread 互斥量与优先级继承（Raspberry Pi Zero 2 W · R06-015） |
| [r06-rpi-error-016.md](./r06-rpi-error-016.md) | 错误码 | rpi | 中断优先级与响应：设备树中断映射与触发沿 | 树莓派 4B/CM4 错误码速查表：设备树中断映射与触发沿（Raspberry Pi CM4 · R06-016） |
| [r06-rpi-error-017.md](./r06-rpi-error-017.md) | 错误码 | rpi | 时钟树与定时源：MCO 时钟输出与测量 | 树莓派 5 错误码速查表：MCO 时钟输出与测量（Raspberry Pi 5 (8GB) · R06-017） |
| [r06-rpi-error-018.md](./r06-rpi-error-018.md) | 错误码 | rpi | 看门狗与复位安全：低优先级任务喂狗风险 | 树莓派 4B/CM4 错误码速查表：低优先级任务喂狗风险（Raspberry Pi 4B · R06-018） |
| [r06-rpi-api-001.md](./r06-rpi-api-001.md) | API 对照 | rpi | 看门狗与复位安全：MSP430 WDT_A 间隔模式 | 树莓派 5 API 对照速查表：MSP430 WDT_A 间隔模式（Raspberry Pi 5 (8GB) · R06-001） |
| [r06-rpi-api-002.md](./r06-rpi-api-002.md) | API 对照 | rpi | 调度与实时性：cyclictest 延迟测量 | 树莓派 4B/CM4 API 对照速查表：cyclictest 延迟测量（Raspberry Pi 4B · R06-002） |
| [r06-rpi-api-003.md](./r06-rpi-api-003.md) | API 对照 | rpi | RTOS 内核与并发：Linux IPC（共享内存/消息队列/socket） | 树莓派 3B+ API 对照速查表：Linux IPC（共享内存/消息队列/socket）（Raspberry Pi 3B+ · R06-003） |
| [r06-rpi-api-004.md](./r06-rpi-api-004.md) | API 对照 | rpi | 中断优先级与响应：内核 Oops/panic 与故障日志定位 | 树莓派 Zero 2 W API 对照速查表：内核 Oops/panic 与故障日志定位（Raspberry Pi Zero 2 W · R06-004） |
| [r06-rpi-api-005.md](./r06-rpi-api-005.md) | API 对照 | rpi | 时钟树与定时源：外部 32.768 kHz 晶振 | 树莓派 4B/CM4 API 对照速查表：外部 32.768 kHz 晶振（Raspberry Pi CM4 · R06-005） |
| [r06-rpi-api-006.md](./r06-rpi-api-006.md) | API 对照 | rpi | 看门狗与复位安全：看门狗与 Bootloader 交接 | 树莓派 5 API 对照速查表：看门狗与 Bootloader 交接（Raspberry Pi 5 (8GB) · R06-006） |
| [r06-rpi-api-007.md](./r06-rpi-api-007.md) | API 对照 | rpi | 调度与实时性：优先级天花板协议 | 树莓派 4B/CM4 API 对照速查表：优先级天花板协议（Raspberry Pi 4B · R06-007） |
| [r06-rpi-api-008.md](./r06-rpi-api-008.md) | API 对照 | rpi | RTOS 内核与并发：线程优先级与中断亲和规则 | 树莓派 3B+ API 对照速查表：线程优先级与中断亲和规则（Raspberry Pi 3B+ · R06-008） |
| [r06-rpi-api-009.md](./r06-rpi-api-009.md) | API 对照 | rpi | 中断优先级与响应：GIC 中断优先级与抢占 | 树莓派 Zero 2 W API 对照速查表：GIC 中断优先级与抢占（Raspberry Pi Zero 2 W · R06-009） |
| [r06-rpi-api-010.md](./r06-rpi-api-010.md) | API 对照 | rpi | 时钟树与定时源：PLL 倍频与分频配置 | 树莓派 4B/CM4 API 对照速查表：PLL 倍频与分频配置（Raspberry Pi CM4 · R06-010） |
| [r06-rpi-api-011.md](./r06-rpi-api-011.md) | API 对照 | rpi | 看门狗与复位安全：任务看门狗 TWDT 与喂狗 | 树莓派 5 API 对照速查表：任务看门狗 TWDT 与喂狗（Raspberry Pi 5 (8GB) · R06-011） |
| [r06-rpi-api-012.md](./r06-rpi-api-012.md) | API 对照 | rpi | 调度与实时性：最早截止优先与 SCHED_DEADLINE | 树莓派 4B/CM4 API 对照速查表：最早截止优先与 SCHED_DEADLINE（Raspberry Pi 4B · R06-012） |
| [r06-rpi-api-013.md](./r06-rpi-api-013.md) | API 对照 | rpi | RTOS 内核与并发：POSIX 信号量与 futex 等待 | 树莓派 3B+ API 对照速查表：POSIX 信号量与 futex 等待（Raspberry Pi 3B+ · R06-013） |
| [r06-rpi-api-014.md](./r06-rpi-api-014.md) | API 对照 | rpi | 中断优先级与响应：向量表重定位与 Bootloader | 树莓派 Zero 2 W API 对照速查表：向量表重定位与 Bootloader（Raspberry Pi Zero 2 W · R06-014） |
| [r06-rpi-api-015.md](./r06-rpi-api-015.md) | API 对照 | rpi | 时钟树与定时源：时钟安全系统 CSS | 树莓派 4B/CM4 API 对照速查表：时钟安全系统 CSS（Raspberry Pi CM4 · R06-015） |
| [r06-rpi-api-016.md](./r06-rpi-api-016.md) | API 对照 | rpi | 看门狗与复位安全：看门狗与调试冻结 | 树莓派 5 API 对照速查表：看门狗与调试冻结（Raspberry Pi 5 (8GB) · R06-016） |
| [r06-rpi-api-017.md](./r06-rpi-api-017.md) | API 对照 | rpi | 调度与实时性：抖动测量与周期抖动 | 树莓派 4B/CM4 API 对照速查表：抖动测量与周期抖动（Raspberry Pi 4B · R06-017） |
| [r06-rpi-api-018.md](./r06-rpi-api-018.md) | API 对照 | rpi | RTOS 内核与并发：pipe/socket 缓冲与 ring buffer | 树莓派 3B+ API 对照速查表：pipe/socket 缓冲与 ring buffer（Raspberry Pi 3B+ · R06-018） |
| [r06-rpi-api-019.md](./r06-rpi-api-019.md) | API 对照 | rpi | 中断优先级与响应：中断上半部/下半部与线程化处理 | 树莓派 Zero 2 W API 对照速查表：中断上半部/下半部与线程化处理（Raspberry Pi Zero 2 W · R06-019） |
| [r06-rpi-api-020.md](./r06-rpi-api-020.md) | API 对照 | rpi | 时钟树与定时源：晶振频偏与负载电容 | 树莓派 4B/CM4 API 对照速查表：晶振频偏与负载电容（Raspberry Pi CM4 · R06-020） |
| [r06-rpi-porting-001.md](./r06-rpi-porting-001.md) | 移植/验证 | rpi | 时钟树与定时源：Linux CPUfreq 与 cpuidle | 树莓派 4B/CM4 移植/验证速查表：从 RK3568 迁到 树莓派 4B/CM4——Linux CPUfreq 与 cpuidle（RK3568 → 树莓派 4B/CM4 · R06-001） |
| [r06-rpi-porting-002.md](./r06-rpi-porting-002.md) | 移植/验证 | rpi | 看门狗与复位安全：8051 WDT_CONTR 喂狗 | 树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——8051 WDT_CONTR 喂狗（STM32F4 → 树莓派 3B+ · R06-002） |
| [r06-rpi-porting-003.md](./r06-rpi-porting-003.md) | 移植/验证 | rpi | 调度与实时性：irq affinity 与负载隔离 | 树莓派 Zero 2 W 移植/验证速查表：从 全志 H3 迁到 树莓派 Zero 2 W——irq affinity 与负载隔离（全志 H3 → 树莓派 Zero 2 W · R06-003） |
| [r06-rpi-porting-004.md](./r06-rpi-porting-004.md) | 移植/验证 | rpi | RTOS 内核与并发：实时线程启动顺序与优先级设置 | 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——实时线程启动顺序与优先级设置（BeagleBone Black → 树莓派 4B/CM4 · R06-004） |
| [r06-rpi-porting-005.md](./r06-rpi-porting-005.md) | 移植/验证 | rpi | 中断优先级与响应：串口接收中断与环形缓冲 | 树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——串口接收中断与环形缓冲（ESP32-S3 → 树莓派 5 · R06-005） |
| [r06-rpi-porting-006.md](./r06-rpi-porting-006.md) | 移植/验证 | rpi | 时钟树与定时源：RTC/定时器漂移校准 | 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——RTC/定时器漂移校准（BeagleBone Black → 树莓派 4B/CM4 · R06-006） |
| [r06-rpi-porting-007.md](./r06-rpi-porting-007.md) | 移植/验证 | rpi | 看门狗与复位安全：看门狗复位后的状态恢复 | 树莓派 3B+ 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3B+——看门狗复位后的状态恢复（ESP32-S3 → 树莓派 3B+ · R06-007） |
| [r06-rpi-porting-008.md](./r06-rpi-porting-008.md) | 移植/验证 | rpi | 调度与实时性：perf/ftrace 调度追踪与统计 | 树莓派 Zero 2 W 移植/验证速查表：从 ESP32-S3 迁到 树莓派 Zero 2 W——perf/ftrace 调度追踪与统计（ESP32-S3 → 树莓派 Zero 2 W · R06-008） |
| [r06-rpi-porting-009.md](./r06-rpi-porting-009.md) | 移植/验证 | rpi | RTOS 内核与并发：Linux 实时线程创建与优先级 | 树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——Linux 实时线程创建与优先级（STM32F4 → 树莓派 4B/CM4 · R06-009） |
| [r06-rpi-porting-010.md](./r06-rpi-porting-010.md) | 移植/验证 | rpi | 中断优先级与响应：中断优先级与线程实时优先级 | 树莓派 5 移植/验证速查表：从 STM32F4 迁到 树莓派 5——中断优先级与线程实时优先级（STM32F4 → 树莓派 5 · R06-010） |
| [r06-rpi-porting-011.md](./r06-rpi-porting-011.md) | 移植/验证 | rpi | 时钟树与定时源：AHB 与 APB 分频及定时器时钟 | 树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——AHB 与 APB 分频及定时器时钟（全志 H3 → 树莓派 4B/CM4 · R06-011） |
| [r06-rpi-porting-012.md](./r06-rpi-porting-012.md) | 移植/验证 | rpi | 看门狗与复位安全：中断看门狗 IWDT | 树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——中断看门狗 IWDT（STM32F4 → 树莓派 3B+ · R06-012） |
| [r06-rpi-porting-013.md](./r06-rpi-porting-013.md) | 移植/验证 | rpi | 调度与实时性：优先级反转与继承 | 树莓派 Zero 2 W 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 Zero 2 W——优先级反转与继承（BeagleBone Black → 树莓派 Zero 2 W · R06-013） |
| [r06-rpi-porting-014.md](./r06-rpi-porting-014.md) | 移植/验证 | rpi | RTOS 内核与并发：pthread 互斥量与优先级继承 | 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——pthread 互斥量与优先级继承（BeagleBone Black → 树莓派 4B/CM4 · R06-014） |
| [r06-rpi-porting-015.md](./r06-rpi-porting-015.md) | 移植/验证 | rpi | 中断优先级与响应：设备树中断映射与触发沿 | 树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——设备树中断映射与触发沿（ESP32-S3 → 树莓派 5 · R06-015） |

## 相关入口

- [R06 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R06-INDEX-END -->
<!-- R07-INDEX-BEGIN -->

# R07 多平台硬件速查表（Flash / EEPROM / OTA / 分区表 / 文件系统）

> 本组 R07 新增 500 张速查表（全部新建，与 R01–R06 不重复，R01–R06 仍保留在上方）；涵盖 5 个细项、7 种表型、5 个存储主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R07 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| Flash 读写与擦除（`flash`） | 100 |
| EEPROM/NVS 配置存储（`eeprom`） | 97 |
| OTA/DFU/IAP 固件升级（`ota`） | 101 |
| 分区表与启动布局（`partition`） | 102 |
| 文件系统与掉电一致性（`filesystem`） | 100 |

## R07 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rpi | 150 | 引脚映射 33、外设/寄存器 24、模块接线 16、工具链命令 24、错误码 18、API 对照 20、移植/验证 15 |
| rockchip | 110 | 引脚映射 24、外设/寄存器 18、模块接线 12、工具链命令 18、错误码 13、API 对照 14、移植/验证 11 |
| allwinner | 90 | 引脚映射 20、外设/寄存器 14、模块接线 10、工具链命令 14、错误码 11、API 对照 12、移植/验证 9 |
| other-sbc | 100 | 引脚映射 22、外设/寄存器 16、模块接线 11、工具链命令 16、错误码 12、API 对照 13、移植/验证 10 |
| linux-tools | 50 | 引脚映射 11、外设/寄存器 8、模块接线 6、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |

## 全部 R07 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r07-allwinner-pinout-001.md](./r07-allwinner-pinout-001.md) | 引脚映射 | allwinner | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 全志 H3 引脚映射速查表：SPI NOR 读 JEDEC ID（Allwinner H3（Orange Pi PC/Zero） · R07-001） |
| [r07-allwinner-pinout-002.md](./r07-allwinner-pinout-002.md) | 引脚映射 | allwinner | EEPROM/NVS 配置存储：板载/外置 EEPROM 页写 | 全志 H6 引脚映射速查表：板载/外置 EEPROM 页写（Allwinner H6（Orange Pi 3/One Plus） · R07-002） |
| [r07-allwinner-pinout-003.md](./r07-allwinner-pinout-003.md) | 引脚映射 | allwinner | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 全志 A64 引脚映射速查表：A/B 双分区 OTA（Allwinner A64（Pine64/Orange Pi Win） · R07-003） |
| [r07-allwinner-pinout-004.md](./r07-allwinner-pinout-004.md) | 引脚映射 | allwinner | 分区表与启动布局：GPT 分区表与 fstab | 全志 D1 引脚映射速查表：GPT 分区表与 fstab（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-004） |
| [r07-allwinner-pinout-005.md](./r07-allwinner-pinout-005.md) | 引脚映射 | allwinner | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 全志 H616 引脚映射速查表：LittleFS 挂载与恢复（Allwinner H616（Orange Pi Zero 2/3） · R07-005） |
| [r07-allwinner-pinout-006.md](./r07-allwinner-pinout-006.md) | 引脚映射 | allwinner | Flash 读写与擦除：SPI NOR 模式与时序 | 全志 H3 引脚映射速查表：SPI NOR 模式与时序（Allwinner H3（Orange Pi PC/Zero） · R07-006） |
| [r07-allwinner-pinout-007.md](./r07-allwinner-pinout-007.md) | 引脚映射 | allwinner | EEPROM/NVS 配置存储：ACK 轮询与超时 | 全志 H6 引脚映射速查表：ACK 轮询与超时（Allwinner H6（Orange Pi 3/One Plus） · R07-007） |
| [r07-allwinner-pinout-008.md](./r07-allwinner-pinout-008.md) | 引脚映射 | allwinner | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 全志 A64 引脚映射速查表：OTA 回滚与确认标志（Allwinner A64（Pine64/Orange Pi Win） · R07-008） |
| [r07-allwinner-pinout-009.md](./r07-allwinner-pinout-009.md) | 引脚映射 | allwinner | 分区表与启动布局：boot/rootfs/userdata 分区 | 全志 D1 引脚映射速查表：boot/rootfs/userdata 分区（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-009） |
| [r07-allwinner-pinout-010.md](./r07-allwinner-pinout-010.md) | 引脚映射 | allwinner | 文件系统与掉电一致性：ext4 迁移与只读根文件系统 | 全志 H616 引脚映射速查表：ext4 迁移与只读根文件系统（Allwinner H616（Orange Pi Zero 2/3） · R07-010） |
| [r07-allwinner-pinout-011.md](./r07-allwinner-pinout-011.md) | 引脚映射 | allwinner | Flash 读写与擦除：擦除粒度与页编程 | 全志 H3 引脚映射速查表：擦除粒度与页编程（Allwinner H3（Orange Pi PC/Zero） · R07-011） |
| [r07-allwinner-pinout-012.md](./r07-allwinner-pinout-012.md) | 引脚映射 | allwinner | EEPROM/NVS 配置存储：WP 写保护引脚 | 全志 H6 引脚映射速查表：WP 写保护引脚（Allwinner H6（Orange Pi 3/One Plus） · R07-012） |
| [r07-allwinner-pinout-013.md](./r07-allwinner-pinout-013.md) | 引脚映射 | allwinner | OTA/DFU/IAP 固件升级：固件签名验证 | 全志 A64 引脚映射速查表：固件签名验证（Allwinner A64（Pine64/Orange Pi Win） · R07-013） |
| [r07-allwinner-pinout-014.md](./r07-allwinner-pinout-014.md) | 引脚映射 | allwinner | 分区表与启动布局：boot 分区与内核/DTB | 全志 D1 引脚映射速查表：boot 分区与内核/DTB（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-014） |
| [r07-allwinner-pinout-015.md](./r07-allwinner-pinout-015.md) | 引脚映射 | allwinner | 文件系统与掉电一致性：FAT32 /boot/firmware 挂载 | 全志 H616 引脚映射速查表：FAT32 /boot/firmware 挂载（Allwinner H616（Orange Pi Zero 2/3） · R07-015） |
| [r07-allwinner-pinout-016.md](./r07-allwinner-pinout-016.md) | 引脚映射 | allwinner | Flash 读写与擦除：写保护与状态寄存器 | 全志 H3 引脚映射速查表：写保护与状态寄存器（Allwinner H3（Orange Pi PC/Zero） · R07-016） |
| [r07-allwinner-pinout-017.md](./r07-allwinner-pinout-017.md) | 引脚映射 | allwinner | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 全志 H6 引脚映射速查表：I2C 地址偏移与 A2-A0（Allwinner H6（Orange Pi 3/One Plus） · R07-017） |
| [r07-allwinner-pinout-018.md](./r07-allwinner-pinout-018.md) | 引脚映射 | allwinner | OTA/DFU/IAP 固件升级：USB DFU 升级 | 全志 A64 引脚映射速查表：USB DFU 升级（Allwinner A64（Pine64/Orange Pi Win） · R07-018） |
| [r07-allwinner-pinout-019.md](./r07-allwinner-pinout-019.md) | 引脚映射 | allwinner | 分区表与启动布局：A/B rootfs 启动槽 | 全志 D1 引脚映射速查表：A/B rootfs 启动槽（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-019） |
| [r07-allwinner-pinout-020.md](./r07-allwinner-pinout-020.md) | 引脚映射 | allwinner | 文件系统与掉电一致性：ext4 根文件系统 | 全志 H616 引脚映射速查表：ext4 根文件系统（Allwinner H616（Orange Pi Zero 2/3） · R07-020） |
| [r07-allwinner-periph-001.md](./r07-allwinner-periph-001.md) | 外设/寄存器 | allwinner | OTA/DFU/IAP 固件升级：USB DFU 升级 | 全志 H6 外设/寄存器速查表：USB DFU 升级（Allwinner H6（Orange Pi 3/One Plus） · R07-001） |
| [r07-allwinner-periph-002.md](./r07-allwinner-periph-002.md) | 外设/寄存器 | allwinner | 分区表与启动布局：A/B rootfs 启动槽 | 全志 A64 外设/寄存器速查表：A/B rootfs 启动槽（Allwinner A64（Pine64/Orange Pi Win） · R07-002） |
| [r07-allwinner-periph-003.md](./r07-allwinner-periph-003.md) | 外设/寄存器 | allwinner | 文件系统与掉电一致性：ext4 根文件系统 | 全志 D1 外设/寄存器速查表：ext4 根文件系统（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-003） |
| [r07-allwinner-periph-004.md](./r07-allwinner-periph-004.md) | 外设/寄存器 | allwinner | Flash 读写与擦除：写保护与状态寄存器 | 全志 H616 外设/寄存器速查表：写保护与状态寄存器（Allwinner H616（Orange Pi Zero 2/3） · R07-004） |
| [r07-allwinner-periph-005.md](./r07-allwinner-periph-005.md) | 外设/寄存器 | allwinner | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 全志 H3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Allwinner H3（Orange Pi PC/Zero） · R07-005） |
| [r07-allwinner-periph-006.md](./r07-allwinner-periph-006.md) | 外设/寄存器 | allwinner | OTA/DFU/IAP 固件升级：UART IAP 升级 | 全志 H6 外设/寄存器速查表：UART IAP 升级（Allwinner H6（Orange Pi 3/One Plus） · R07-006） |
| [r07-allwinner-periph-007.md](./r07-allwinner-periph-007.md) | 外设/寄存器 | allwinner | 分区表与启动布局：A/B 应用分区 | 全志 A64 外设/寄存器速查表：A/B 应用分区（Allwinner A64（Pine64/Orange Pi Win） · R07-007） |
| [r07-allwinner-periph-008.md](./r07-allwinner-periph-008.md) | 外设/寄存器 | allwinner | 文件系统与掉电一致性：UBIFS 与 UBI 卷 | 全志 D1 外设/寄存器速查表：UBIFS 与 UBI 卷（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-008） |
| [r07-allwinner-periph-009.md](./r07-allwinner-periph-009.md) | 外设/寄存器 | allwinner | Flash 读写与擦除：XIP 与内存映射 | 全志 H616 外设/寄存器速查表：XIP 与内存映射（Allwinner H616（Orange Pi Zero 2/3） · R07-009） |
| [r07-allwinner-periph-010.md](./r07-allwinner-periph-010.md) | 外设/寄存器 | allwinner | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 全志 H3 外设/寄存器速查表：U-Boot 环境变量与 fw_env（Allwinner H3（Orange Pi PC/Zero） · R07-010） |
| [r07-allwinner-periph-011.md](./r07-allwinner-periph-011.md) | 外设/寄存器 | allwinner | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | 全志 H6 外设/寄存器速查表：A/B rootfs 启动槽（Allwinner H6（Orange Pi 3/One Plus） · R07-011） |
| [r07-allwinner-periph-012.md](./r07-allwinner-periph-012.md) | 外设/寄存器 | allwinner | 分区表与启动布局：存储数据分区 | 全志 A64 外设/寄存器速查表：存储数据分区（Allwinner A64（Pine64/Orange Pi Win） · R07-012） |
| [r07-allwinner-periph-013.md](./r07-allwinner-periph-013.md) | 外设/寄存器 | allwinner | 文件系统与掉电一致性：fsync 与原子 rename | 全志 D1 外设/寄存器速查表：fsync 与原子 rename（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-013） |
| [r07-allwinner-periph-014.md](./r07-allwinner-periph-014.md) | 外设/寄存器 | allwinner | Flash 读写与擦除：eMMC 加密与只读 rootfs | 全志 H616 外设/寄存器速查表：eMMC 加密与只读 rootfs（Allwinner H616（Orange Pi Zero 2/3） · R07-014） |
| [r07-allwinner-wiring-001.md](./r07-allwinner-wiring-001.md) | 模块接线 | allwinner | 文件系统与掉电一致性：临时文件写后替换 | 全志 A64 模块接线速查表：临时文件写后替换（Allwinner A64（Pine64/Orange Pi Win） · R07-001） |
| [r07-allwinner-wiring-002.md](./r07-allwinner-wiring-002.md) | 模块接线 | allwinner | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 全志 D1 模块接线速查表：A/B 槽切换与回滚与回滚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-002） |
| [r07-allwinner-wiring-003.md](./r07-allwinner-wiring-003.md) | 模块接线 | allwinner | EEPROM/NVS 配置存储：启动计数与升级状态记录 | 全志 H616 模块接线速查表：启动计数与升级状态记录（Allwinner H616（Orange Pi Zero 2/3） · R07-003） |
| [r07-allwinner-wiring-004.md](./r07-allwinner-wiring-004.md) | 模块接线 | allwinner | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 全志 H3 模块接线速查表：整盘镜像 dd 烧录（Allwinner H3（Orange Pi PC/Zero） · R07-004） |
| [r07-allwinner-wiring-005.md](./r07-allwinner-wiring-005.md) | 模块接线 | allwinner | 分区表与启动布局：链接脚本与 Flash 偏移 | 全志 H6 模块接线速查表：链接脚本与 Flash 偏移（Allwinner H6（Orange Pi 3/One Plus） · R07-005） |
| [r07-allwinner-wiring-006.md](./r07-allwinner-wiring-006.md) | 模块接线 | allwinner | 文件系统与掉电一致性：目录项与掉电恢复 | 全志 A64 模块接线速查表：目录项与掉电恢复（Allwinner A64（Pine64/Orange Pi Win） · R07-006） |
| [r07-allwinner-wiring-007.md](./r07-allwinner-wiring-007.md) | 模块接线 | allwinner | Flash 读写与擦除：坏块与寿命管理 | 全志 D1 模块接线速查表：坏块与寿命管理（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-007） |
| [r07-allwinner-wiring-008.md](./r07-allwinner-wiring-008.md) | 模块接线 | allwinner | EEPROM/NVS 配置存储：系统配置与 /etc 持久化 | 全志 H616 模块接线速查表：系统配置与 /etc 持久化（Allwinner H616（Orange Pi Zero 2/3） · R07-008） |
| [r07-allwinner-wiring-009.md](./r07-allwinner-wiring-009.md) | 模块接线 | allwinner | OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA | 全志 H3 模块接线速查表：rauc/swupdate 网络 OTA（Allwinner H3（Orange Pi PC/Zero） · R07-009） |
| [r07-allwinner-wiring-010.md](./r07-allwinner-wiring-010.md) | 模块接线 | allwinner | 分区表与启动布局：Bootloader 保留区 | 全志 H6 模块接线速查表：Bootloader 保留区（Allwinner H6（Orange Pi 3/One Plus） · R07-010） |
| [r07-allwinner-toolchain-001.md](./r07-allwinner-toolchain-001.md) | 工具链命令 | allwinner | EEPROM/NVS 配置存储：eMMC/EEPROM 原子写 | 全志 D1 工具链命令速查表：eMMC/EEPROM 原子写（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-001） |
| [r07-allwinner-toolchain-002.md](./r07-allwinner-toolchain-002.md) | 工具链命令 | allwinner | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 全志 H616 工具链命令速查表：Bootloader 自身升级（Allwinner H616（Orange Pi Zero 2/3） · R07-002） |
| [r07-allwinner-toolchain-003.md](./r07-allwinner-toolchain-003.md) | 工具链命令 | allwinner | 分区表与启动布局：参数页双备份 | 全志 H3 工具链命令速查表：参数页双备份（Allwinner H3（Orange Pi PC/Zero） · R07-003） |
| [r07-allwinner-toolchain-004.md](./r07-allwinner-toolchain-004.md) | 工具链命令 | allwinner | 文件系统与掉电一致性：挂载失败排查 | 全志 H6 工具链命令速查表：挂载失败排查（Allwinner H6（Orange Pi 3/One Plus） · R07-004） |
| [r07-allwinner-toolchain-005.md](./r07-allwinner-toolchain-005.md) | 工具链命令 | allwinner | Flash 读写与擦除：SPI 时序与上拉 | 全志 A64 工具链命令速查表：SPI 时序与上拉（Allwinner A64（Pine64/Orange Pi Win） · R07-005） |
| [r07-allwinner-toolchain-006.md](./r07-allwinner-toolchain-006.md) | 工具链命令 | allwinner | EEPROM/NVS 配置存储：掉电配置原子写 | 全志 D1 工具链命令速查表：掉电配置原子写（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-006） |
| [r07-allwinner-toolchain-007.md](./r07-allwinner-toolchain-007.md) | 工具链命令 | allwinner | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 全志 H616 工具链命令速查表：升级状态机与断电恢复（Allwinner H616（Orange Pi Zero 2/3） · R07-007） |
| [r07-allwinner-toolchain-008.md](./r07-allwinner-toolchain-008.md) | 工具链命令 | allwinner | 分区表与启动布局：扇区与分区边界对齐 | 全志 H3 工具链命令速查表：扇区与分区边界对齐（Allwinner H3（Orange Pi PC/Zero） · R07-008） |
| [r07-allwinner-toolchain-009.md](./r07-allwinner-toolchain-009.md) | 工具链命令 | allwinner | 文件系统与掉电一致性：空间不足与扩容 | 全志 H6 工具链命令速查表：空间不足与扩容（Allwinner H6（Orange Pi 3/One Plus） · R07-009） |
| [r07-allwinner-toolchain-010.md](./r07-allwinner-toolchain-010.md) | 工具链命令 | allwinner | Flash 读写与擦除：片选与总线共享 | 全志 A64 工具链命令速查表：片选与总线共享（Allwinner A64（Pine64/Orange Pi Win） · R07-010） |
| [r07-allwinner-toolchain-011.md](./r07-allwinner-toolchain-011.md) | 工具链命令 | allwinner | EEPROM/NVS 配置存储：双备份 CRC 配置块 | 全志 D1 工具链命令速查表：双备份 CRC 配置块（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-011） |
| [r07-allwinner-toolchain-012.md](./r07-allwinner-toolchain-012.md) | 工具链命令 | allwinner | OTA/DFU/IAP 固件升级：防降级与版本号检查 | 全志 H616 工具链命令速查表：防降级与版本号检查（Allwinner H616（Orange Pi Zero 2/3） · R07-012） |
| [r07-allwinner-toolchain-013.md](./r07-allwinner-toolchain-013.md) | 工具链命令 | allwinner | 分区表与启动布局：分区表二进制校验 | 全志 H3 工具链命令速查表：分区表二进制校验（Allwinner H3（Orange Pi PC/Zero） · R07-013） |
| [r07-allwinner-toolchain-014.md](./r07-allwinner-toolchain-014.md) | 工具链命令 | allwinner | 文件系统与掉电一致性：只读文件系统恢复 | 全志 H6 工具链命令速查表：只读文件系统恢复（Allwinner H6（Orange Pi 3/One Plus） · R07-014） |
| [r07-allwinner-error-001.md](./r07-allwinner-error-001.md) | 错误码 | allwinner | 分区表与启动布局：分区标签命名 | 全志 H616 错误码速查表：分区标签命名（Allwinner H616（Orange Pi Zero 2/3） · R07-001） |
| [r07-allwinner-error-002.md](./r07-allwinner-error-002.md) | 错误码 | allwinner | 文件系统与掉电一致性：磨损均衡与块分配 | 全志 H3 错误码速查表：磨损均衡与块分配（Allwinner H3（Orange Pi PC/Zero） · R07-002） |
| [r07-allwinner-error-003.md](./r07-allwinner-error-003.md) | 错误码 | allwinner | Flash 读写与擦除：容量识别与 0x9F 命令 | 全志 H6 错误码速查表：容量识别与 0x9F 命令（Allwinner H6（Orange Pi 3/One Plus） · R07-003） |
| [r07-allwinner-error-004.md](./r07-allwinner-error-004.md) | 错误码 | allwinner | EEPROM/NVS 配置存储：配置版本迁移 | 全志 A64 错误码速查表：配置版本迁移（Allwinner A64（Pine64/Orange Pi Win） · R07-004） |
| [r07-allwinner-error-005.md](./r07-allwinner-error-005.md) | 错误码 | allwinner | OTA/DFU/IAP 固件升级：升级前后配置保留 | 全志 D1 错误码速查表：升级前后配置保留（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-005） |
| [r07-allwinner-error-006.md](./r07-allwinner-error-006.md) | 错误码 | allwinner | 分区表与启动布局：分区容量计算 | 全志 H616 错误码速查表：分区容量计算（Allwinner H616（Orange Pi Zero 2/3） · R07-006） |
| [r07-allwinner-error-007.md](./r07-allwinner-error-007.md) | 错误码 | allwinner | 文件系统与掉电一致性：文件系统块大小 | 全志 H3 错误码速查表：文件系统块大小（Allwinner H3（Orange Pi PC/Zero） · R07-007） |
| [r07-allwinner-error-008.md](./r07-allwinner-error-008.md) | 错误码 | allwinner | Flash 读写与擦除：页编程对齐边界 | 全志 H6 错误码速查表：页编程对齐边界（Allwinner H6（Orange Pi 3/One Plus） · R07-008） |
| [r07-allwinner-error-009.md](./r07-allwinner-error-009.md) | 错误码 | allwinner | EEPROM/NVS 配置存储：写次数寿命预算 | 全志 A64 错误码速查表：写次数寿命预算（Allwinner A64（Pine64/Orange Pi Win） · R07-009） |
| [r07-allwinner-error-010.md](./r07-allwinner-error-010.md) | 错误码 | allwinner | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | 全志 D1 错误码速查表：A/B 槽切换与回滚（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-010） |
| [r07-allwinner-error-011.md](./r07-allwinner-error-011.md) | 错误码 | allwinner | 分区表与启动布局：OTA 分区最小尺寸 | 全志 H616 错误码速查表：OTA 分区最小尺寸（Allwinner H616（Orange Pi Zero 2/3） · R07-011） |
| [r07-allwinner-api-001.md](./r07-allwinner-api-001.md) | API 对照 | allwinner | Flash 读写与擦除：Flash 寿命与数据保持 | 全志 H3 API 对照速查表：Flash 寿命与数据保持（Allwinner H3（Orange Pi PC/Zero） · R07-001） |
| [r07-allwinner-api-002.md](./r07-allwinner-api-002.md) | API 对照 | allwinner | EEPROM/NVS 配置存储：配置区对齐与填充 | 全志 H6 API 对照速查表：配置区对齐与填充（Allwinner H6（Orange Pi 3/One Plus） · R07-002） |
| [r07-allwinner-api-003.md](./r07-allwinner-api-003.md) | API 对照 | allwinner | OTA/DFU/IAP 固件升级：升级日志与上报 | 全志 A64 API 对照速查表：升级日志与上报（Allwinner A64（Pine64/Orange Pi Win） · R07-003） |
| [r07-allwinner-api-004.md](./r07-allwinner-api-004.md) | API 对照 | allwinner | 分区表与启动布局：FATFS 分区对齐 | 全志 D1 API 对照速查表：FATFS 分区对齐（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-004） |
| [r07-allwinner-api-005.md](./r07-allwinner-api-005.md) | API 对照 | allwinner | 文件系统与掉电一致性：文件系统日志模式 | 全志 H616 API 对照速查表：文件系统日志模式（Allwinner H616（Orange Pi Zero 2/3） · R07-005） |
| [r07-allwinner-api-006.md](./r07-allwinner-api-006.md) | API 对照 | allwinner | Flash 读写与擦除：外部 Flash 供电与去耦 | 全志 H3 API 对照速查表：外部 Flash 供电与去耦（Allwinner H3（Orange Pi PC/Zero） · R07-006） |
| [r07-allwinner-api-007.md](./r07-allwinner-api-007.md) | API 对照 | allwinner | EEPROM/NVS 配置存储：OTP/板卡 EEPROM 信息 | 全志 H6 API 对照速查表：OTP/板卡 EEPROM 信息（Allwinner H6（Orange Pi 3/One Plus） · R07-007） |
| [r07-allwinner-api-008.md](./r07-allwinner-api-008.md) | API 对照 | allwinner | OTA/DFU/IAP 固件升级：分区表匹配校验 | 全志 A64 API 对照速查表：分区表匹配校验（Allwinner A64（Pine64/Orange Pi Win） · R07-008） |
| [r07-allwinner-api-009.md](./r07-allwinner-api-009.md) | API 对照 | allwinner | 分区表与启动布局：LittleFS 分区起点 | 全志 D1 API 对照速查表：LittleFS 分区起点（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-009） |
| [r07-allwinner-api-010.md](./r07-allwinner-api-010.md) | API 对照 | allwinner | 文件系统与掉电一致性：镜像制作与烧录 | 全志 H616 API 对照速查表：镜像制作与烧录（Allwinner H616（Orange Pi Zero 2/3） · R07-010） |
| [r07-allwinner-api-011.md](./r07-allwinner-api-011.md) | API 对照 | allwinner | Flash 读写与擦除：SPI 模式 0/3 核对 | 全志 H3 API 对照速查表：SPI 模式 0/3 核对（Allwinner H3（Orange Pi PC/Zero） · R07-011） |
| [r07-allwinner-api-012.md](./r07-allwinner-api-012.md) | API 对照 | allwinner | EEPROM/NVS 配置存储：RTC 备份寄存器 | 全志 H6 API 对照速查表：RTC 备份寄存器（Allwinner H6（Orange Pi 3/One Plus） · R07-012） |
| [r07-allwinner-porting-001.md](./r07-allwinner-porting-001.md) | 移植/验证 | allwinner | OTA/DFU/IAP 固件升级：密文固件与解密 | 全志 H6 移植/验证速查表：从 树莓派 5 迁到 全志 H6——密文固件与解密（树莓派 5 → 全志 H6 · R07-001） |
| [r07-allwinner-porting-002.md](./r07-allwinner-porting-002.md) | 移植/验证 | allwinner | 分区表与启动布局：parameter.txt 分区 | 全志 A64 移植/验证速查表：从 RK3568 迁到 全志 A64——parameter.txt 分区（RK3568 → 全志 A64 · R07-002） |
| [r07-allwinner-porting-003.md](./r07-allwinner-porting-003.md) | 移植/验证 | allwinner | 文件系统与掉电一致性：分区格式化 | 全志 D1 移植/验证速查表：从 ESP32-S3 迁到 全志 D1——分区格式化（ESP32-S3 → 全志 D1 · R07-003） |
| [r07-allwinner-porting-004.md](./r07-allwinner-porting-004.md) | 移植/验证 | allwinner | Flash 读写与擦除：量产烧录与校验 | 全志 H616 移植/验证速查表：从 BeagleBone Black 迁到 全志 H616——量产烧录与校验（BeagleBone Black → 全志 H616 · R07-004） |
| [r07-allwinner-porting-005.md](./r07-allwinner-porting-005.md) | 移植/验证 | allwinner | EEPROM/NVS 配置存储：配置回滚与默认值 | 全志 H3 移植/验证速查表：从 树莓派 5 迁到 全志 H3——配置回滚与默认值（树莓派 5 → 全志 H3 · R07-005） |
| [r07-allwinner-porting-006.md](./r07-allwinner-porting-006.md) | 移植/验证 | allwinner | OTA/DFU/IAP 固件升级：升级失败自动回退 | 全志 H6 移植/验证速查表：从 RK3568 迁到 全志 H6——升级失败自动回退（RK3568 → 全志 H6 · R07-006） |
| [r07-allwinner-porting-007.md](./r07-allwinner-porting-007.md) | 移植/验证 | allwinner | 分区表与启动布局：MTD 分区表 | 全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——MTD 分区表（STM32F4 → 全志 A64 · R07-007） |
| [r07-allwinner-porting-008.md](./r07-allwinner-porting-008.md) | 移植/验证 | allwinner | 文件系统与掉电一致性：挂载点与 fstab | 全志 D1 移植/验证速查表：从 BeagleBone Black 迁到 全志 D1——挂载点与 fstab（BeagleBone Black → 全志 D1 · R07-008） |
| [r07-allwinner-porting-009.md](./r07-allwinner-porting-009.md) | 移植/验证 | allwinner | Flash 读写与擦除：只读分区与写保护 | 全志 H616 移植/验证速查表：从 ESP32-S3 迁到 全志 H616——只读分区与写保护（ESP32-S3 → 全志 H616 · R07-009） |
| [r07-linux-tools-pinout-001.md](./r07-linux-tools-pinout-001.md) | 引脚映射 | linux-tools | Flash 读写与擦除：SPI NOR 读 JEDEC ID | Linux pinmux/设备树/工具 引脚映射速查表：SPI NOR 读 JEDEC ID（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-001） |
| [r07-linux-tools-pinout-002.md](./r07-linux-tools-pinout-002.md) | 引脚映射 | linux-tools | EEPROM/NVS 配置存储：板载/外置 EEPROM 页写 | Linux pinmux/设备树/工具 引脚映射速查表：板载/外置 EEPROM 页写（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-002） |
| [r07-linux-tools-pinout-003.md](./r07-linux-tools-pinout-003.md) | 引脚映射 | linux-tools | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | Linux pinmux/设备树/工具 引脚映射速查表：A/B 双分区 OTA（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-003） |
| [r07-linux-tools-pinout-004.md](./r07-linux-tools-pinout-004.md) | 引脚映射 | linux-tools | 分区表与启动布局：GPT 分区表与 fstab | Linux pinmux/设备树/工具 引脚映射速查表：GPT 分区表与 fstab（Device Tree Compiler（dtc 1.7.x） · R07-004） |
| [r07-linux-tools-pinout-005.md](./r07-linux-tools-pinout-005.md) | 引脚映射 | linux-tools | 文件系统与掉电一致性：LittleFS 挂载与恢复 | Linux pinmux/设备树/工具 引脚映射速查表：LittleFS 挂载与恢复（Linux pwm/pinctrl/watchdog 子系统 · R07-005） |
| [r07-linux-tools-pinout-006.md](./r07-linux-tools-pinout-006.md) | 引脚映射 | linux-tools | Flash 读写与擦除：SPI NOR 模式与时序 | Linux pinmux/设备树/工具 引脚映射速查表：SPI NOR 模式与时序（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-006） |
| [r07-linux-tools-pinout-007.md](./r07-linux-tools-pinout-007.md) | 引脚映射 | linux-tools | EEPROM/NVS 配置存储：ACK 轮询与超时 | Linux pinmux/设备树/工具 引脚映射速查表：ACK 轮询与超时（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-007） |
| [r07-linux-tools-pinout-008.md](./r07-linux-tools-pinout-008.md) | 引脚映射 | linux-tools | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | Linux pinmux/设备树/工具 引脚映射速查表：OTA 回滚与确认标志（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-008） |
| [r07-linux-tools-pinout-009.md](./r07-linux-tools-pinout-009.md) | 引脚映射 | linux-tools | 分区表与启动布局：boot/rootfs/userdata 分区 | Linux pinmux/设备树/工具 引脚映射速查表：boot/rootfs/userdata 分区（Device Tree Compiler（dtc 1.7.x） · R07-009） |
| [r07-linux-tools-pinout-010.md](./r07-linux-tools-pinout-010.md) | 引脚映射 | linux-tools | 文件系统与掉电一致性：ext4 迁移与只读根文件系统 | Linux pinmux/设备树/工具 引脚映射速查表：ext4 迁移与只读根文件系统（Linux pwm/pinctrl/watchdog 子系统 · R07-010） |
| [r07-linux-tools-pinout-011.md](./r07-linux-tools-pinout-011.md) | 引脚映射 | linux-tools | Flash 读写与擦除：擦除粒度与页编程 | Linux pinmux/设备树/工具 引脚映射速查表：擦除粒度与页编程（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-011） |
| [r07-linux-tools-periph-001.md](./r07-linux-tools-periph-001.md) | 外设/寄存器 | linux-tools | OTA/DFU/IAP 固件升级：USB DFU 升级 | Linux pinmux/设备树/工具 外设/寄存器速查表：USB DFU 升级（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-001） |
| [r07-linux-tools-periph-002.md](./r07-linux-tools-periph-002.md) | 外设/寄存器 | linux-tools | 分区表与启动布局：A/B rootfs 启动槽 | Linux pinmux/设备树/工具 外设/寄存器速查表：A/B rootfs 启动槽（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-002） |
| [r07-linux-tools-periph-003.md](./r07-linux-tools-periph-003.md) | 外设/寄存器 | linux-tools | 文件系统与掉电一致性：ext4 根文件系统 | Linux pinmux/设备树/工具 外设/寄存器速查表：ext4 根文件系统（Device Tree Compiler（dtc 1.7.x） · R07-003） |
| [r07-linux-tools-periph-004.md](./r07-linux-tools-periph-004.md) | 外设/寄存器 | linux-tools | Flash 读写与擦除：写保护与状态寄存器 | Linux pinmux/设备树/工具 外设/寄存器速查表：写保护与状态寄存器（Linux pwm/pinctrl/watchdog 子系统 · R07-004） |
| [r07-linux-tools-periph-005.md](./r07-linux-tools-periph-005.md) | 外设/寄存器 | linux-tools | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | Linux pinmux/设备树/工具 外设/寄存器速查表：I2C 地址偏移与 A2-A0（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-005） |
| [r07-linux-tools-periph-006.md](./r07-linux-tools-periph-006.md) | 外设/寄存器 | linux-tools | OTA/DFU/IAP 固件升级：UART IAP 升级 | Linux pinmux/设备树/工具 外设/寄存器速查表：UART IAP 升级（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-006） |
| [r07-linux-tools-periph-007.md](./r07-linux-tools-periph-007.md) | 外设/寄存器 | linux-tools | 分区表与启动布局：A/B 应用分区 | Linux pinmux/设备树/工具 外设/寄存器速查表：A/B 应用分区（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-007） |
| [r07-linux-tools-periph-008.md](./r07-linux-tools-periph-008.md) | 外设/寄存器 | linux-tools | 文件系统与掉电一致性：UBIFS 与 UBI 卷 | Linux pinmux/设备树/工具 外设/寄存器速查表：UBIFS 与 UBI 卷（Device Tree Compiler（dtc 1.7.x） · R07-008） |
| [r07-linux-tools-wiring-001.md](./r07-linux-tools-wiring-001.md) | 模块接线 | linux-tools | 文件系统与掉电一致性：临时文件写后替换 | Linux pinmux/设备树/工具 模块接线速查表：临时文件写后替换（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-001） |
| [r07-linux-tools-wiring-002.md](./r07-linux-tools-wiring-002.md) | 模块接线 | linux-tools | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | Linux pinmux/设备树/工具 模块接线速查表：A/B 槽切换与回滚与回滚（Device Tree Compiler（dtc 1.7.x） · R07-002） |
| [r07-linux-tools-wiring-003.md](./r07-linux-tools-wiring-003.md) | 模块接线 | linux-tools | EEPROM/NVS 配置存储：启动计数与升级状态记录 | Linux pinmux/设备树/工具 模块接线速查表：启动计数与升级状态记录（Linux pwm/pinctrl/watchdog 子系统 · R07-003） |
| [r07-linux-tools-wiring-004.md](./r07-linux-tools-wiring-004.md) | 模块接线 | linux-tools | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | Linux pinmux/设备树/工具 模块接线速查表：整盘镜像 dd 烧录（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-004） |
| [r07-linux-tools-wiring-005.md](./r07-linux-tools-wiring-005.md) | 模块接线 | linux-tools | 分区表与启动布局：链接脚本与 Flash 偏移 | Linux pinmux/设备树/工具 模块接线速查表：链接脚本与 Flash 偏移（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-005） |
| [r07-linux-tools-wiring-006.md](./r07-linux-tools-wiring-006.md) | 模块接线 | linux-tools | 文件系统与掉电一致性：目录项与掉电恢复 | Linux pinmux/设备树/工具 模块接线速查表：目录项与掉电恢复（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-006） |
| [r07-linux-tools-toolchain-001.md](./r07-linux-tools-toolchain-001.md) | 工具链命令 | linux-tools | EEPROM/NVS 配置存储：eMMC/EEPROM 原子写 | Linux pinmux/设备树/工具 工具链命令速查表：eMMC/EEPROM 原子写（Device Tree Compiler（dtc 1.7.x） · R07-001） |
| [r07-linux-tools-toolchain-002.md](./r07-linux-tools-toolchain-002.md) | 工具链命令 | linux-tools | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | Linux pinmux/设备树/工具 工具链命令速查表：Bootloader 自身升级（Linux pwm/pinctrl/watchdog 子系统 · R07-002） |
| [r07-linux-tools-toolchain-003.md](./r07-linux-tools-toolchain-003.md) | 工具链命令 | linux-tools | 分区表与启动布局：参数页双备份 | Linux pinmux/设备树/工具 工具链命令速查表：参数页双备份（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-003） |
| [r07-linux-tools-toolchain-004.md](./r07-linux-tools-toolchain-004.md) | 工具链命令 | linux-tools | 文件系统与掉电一致性：挂载失败排查 | Linux pinmux/设备树/工具 工具链命令速查表：挂载失败排查（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-004） |
| [r07-linux-tools-toolchain-005.md](./r07-linux-tools-toolchain-005.md) | 工具链命令 | linux-tools | Flash 读写与擦除：SPI 时序与上拉 | Linux pinmux/设备树/工具 工具链命令速查表：SPI 时序与上拉（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-005） |
| [r07-linux-tools-toolchain-006.md](./r07-linux-tools-toolchain-006.md) | 工具链命令 | linux-tools | EEPROM/NVS 配置存储：掉电配置原子写 | Linux pinmux/设备树/工具 工具链命令速查表：掉电配置原子写（Device Tree Compiler（dtc 1.7.x） · R07-006） |
| [r07-linux-tools-toolchain-007.md](./r07-linux-tools-toolchain-007.md) | 工具链命令 | linux-tools | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | Linux pinmux/设备树/工具 工具链命令速查表：升级状态机与断电恢复（Linux pwm/pinctrl/watchdog 子系统 · R07-007） |
| [r07-linux-tools-toolchain-008.md](./r07-linux-tools-toolchain-008.md) | 工具链命令 | linux-tools | 分区表与启动布局：扇区与分区边界对齐 | Linux pinmux/设备树/工具 工具链命令速查表：扇区与分区边界对齐（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-008） |
| [r07-linux-tools-error-001.md](./r07-linux-tools-error-001.md) | 错误码 | linux-tools | 分区表与启动布局：分区标签命名 | Linux pinmux/设备树/工具 错误码速查表：分区标签命名（Linux pwm/pinctrl/watchdog 子系统 · R07-001） |
| [r07-linux-tools-error-002.md](./r07-linux-tools-error-002.md) | 错误码 | linux-tools | 文件系统与掉电一致性：磨损均衡与块分配 | Linux pinmux/设备树/工具 错误码速查表：磨损均衡与块分配（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-002） |
| [r07-linux-tools-error-003.md](./r07-linux-tools-error-003.md) | 错误码 | linux-tools | Flash 读写与擦除：容量识别与 0x9F 命令 | Linux pinmux/设备树/工具 错误码速查表：容量识别与 0x9F 命令（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-003） |
| [r07-linux-tools-error-004.md](./r07-linux-tools-error-004.md) | 错误码 | linux-tools | EEPROM/NVS 配置存储：配置版本迁移 | Linux pinmux/设备树/工具 错误码速查表：配置版本迁移（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-004） |
| [r07-linux-tools-error-005.md](./r07-linux-tools-error-005.md) | 错误码 | linux-tools | OTA/DFU/IAP 固件升级：升级前后配置保留 | Linux pinmux/设备树/工具 错误码速查表：升级前后配置保留（Device Tree Compiler（dtc 1.7.x） · R07-005） |
| [r07-linux-tools-error-006.md](./r07-linux-tools-error-006.md) | 错误码 | linux-tools | 分区表与启动布局：分区容量计算 | Linux pinmux/设备树/工具 错误码速查表：分区容量计算（Linux pwm/pinctrl/watchdog 子系统 · R07-006） |
| [r07-linux-tools-api-001.md](./r07-linux-tools-api-001.md) | API 对照 | linux-tools | Flash 读写与擦除：Flash 寿命与数据保持 | Linux pinmux/设备树/工具 API 对照速查表：Flash 寿命与数据保持（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-001） |
| [r07-linux-tools-api-002.md](./r07-linux-tools-api-002.md) | API 对照 | linux-tools | EEPROM/NVS 配置存储：配置区对齐与填充 | Linux pinmux/设备树/工具 API 对照速查表：配置区对齐与填充（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-002） |
| [r07-linux-tools-api-003.md](./r07-linux-tools-api-003.md) | API 对照 | linux-tools | OTA/DFU/IAP 固件升级：升级日志与上报 | Linux pinmux/设备树/工具 API 对照速查表：升级日志与上报（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-003） |
| [r07-linux-tools-api-004.md](./r07-linux-tools-api-004.md) | API 对照 | linux-tools | 分区表与启动布局：FATFS 分区对齐 | Linux pinmux/设备树/工具 API 对照速查表：FATFS 分区对齐（Device Tree Compiler（dtc 1.7.x） · R07-004） |
| [r07-linux-tools-api-005.md](./r07-linux-tools-api-005.md) | API 对照 | linux-tools | 文件系统与掉电一致性：文件系统日志模式 | Linux pinmux/设备树/工具 API 对照速查表：文件系统日志模式（Linux pwm/pinctrl/watchdog 子系统 · R07-005） |
| [r07-linux-tools-api-006.md](./r07-linux-tools-api-006.md) | API 对照 | linux-tools | Flash 读写与擦除：外部 Flash 供电与去耦 | Linux pinmux/设备树/工具 API 对照速查表：外部 Flash 供电与去耦（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-006） |
| [r07-linux-tools-porting-001.md](./r07-linux-tools-porting-001.md) | 移植/验证 | linux-tools | OTA/DFU/IAP 固件升级：密文固件与解密 | Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——密文固件与解密（ESP32-S3 → Linux pinmux/设备树/工具 · R07-001） |
| [r07-linux-tools-porting-002.md](./r07-linux-tools-porting-002.md) | 移植/验证 | linux-tools | 分区表与启动布局：parameter.txt 分区 | Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——parameter.txt 分区（STM32F4 → Linux pinmux/设备树/工具 · R07-002） |
| [r07-linux-tools-porting-003.md](./r07-linux-tools-porting-003.md) | 移植/验证 | linux-tools | 文件系统与掉电一致性：分区格式化 | Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——分区格式化（STM32F4 → Linux pinmux/设备树/工具 · R07-003） |
| [r07-linux-tools-porting-004.md](./r07-linux-tools-porting-004.md) | 移植/验证 | linux-tools | Flash 读写与擦除：量产烧录与校验 | Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——量产烧录与校验（全志 H3 → Linux pinmux/设备树/工具 · R07-004） |
| [r07-linux-tools-porting-005.md](./r07-linux-tools-porting-005.md) | 移植/验证 | linux-tools | EEPROM/NVS 配置存储：配置回滚与默认值 | Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——配置回滚与默认值（全志 H3 → Linux pinmux/设备树/工具 · R07-005） |
| [r07-other-sbc-pinout-001.md](./r07-other-sbc-pinout-001.md) | 引脚映射 | other-sbc | Flash 读写与擦除：SPI NOR 读 JEDEC ID | BeagleBone Black 引脚映射速查表：SPI NOR 读 JEDEC ID（BeagleBone Black（AM335x） · R07-001） |
| [r07-other-sbc-pinout-002.md](./r07-other-sbc-pinout-002.md) | 引脚映射 | other-sbc | EEPROM/NVS 配置存储：板载/外置 EEPROM 页写 | NVIDIA Jetson 引脚映射速查表：板载/外置 EEPROM 页写（NVIDIA Jetson Nano/Orin Nano · R07-002） |
| [r07-other-sbc-pinout-003.md](./r07-other-sbc-pinout-003.md) | 引脚映射 | other-sbc | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | Orange Pi/NanoPi 引脚映射速查表：A/B 双分区 OTA（Orange Pi Zero 3/Orange Pi 3B · R07-003） |
| [r07-other-sbc-pinout-004.md](./r07-other-sbc-pinout-004.md) | 引脚映射 | other-sbc | 分区表与启动布局：GPT 分区表与 fstab | Orange Pi/NanoPi 引脚映射速查表：GPT 分区表与 fstab（NanoPi NEO3/R6S · R07-004） |
| [r07-other-sbc-pinout-005.md](./r07-other-sbc-pinout-005.md) | 引脚映射 | other-sbc | 文件系统与掉电一致性：LittleFS 挂载与恢复 | Lichee RV（D1） 引脚映射速查表：LittleFS 挂载与恢复（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-005） |
| [r07-other-sbc-pinout-006.md](./r07-other-sbc-pinout-006.md) | 引脚映射 | other-sbc | Flash 读写与擦除：SPI NOR 模式与时序 | BeagleBone Black 引脚映射速查表：SPI NOR 模式与时序（BeagleBone Black（AM335x） · R07-006） |
| [r07-other-sbc-pinout-007.md](./r07-other-sbc-pinout-007.md) | 引脚映射 | other-sbc | EEPROM/NVS 配置存储：ACK 轮询与超时 | NVIDIA Jetson 引脚映射速查表：ACK 轮询与超时（NVIDIA Jetson Nano/Orin Nano · R07-007） |
| [r07-other-sbc-pinout-008.md](./r07-other-sbc-pinout-008.md) | 引脚映射 | other-sbc | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | Orange Pi/NanoPi 引脚映射速查表：OTA 回滚与确认标志（Orange Pi Zero 3/Orange Pi 3B · R07-008） |
| [r07-other-sbc-pinout-009.md](./r07-other-sbc-pinout-009.md) | 引脚映射 | other-sbc | 分区表与启动布局：boot/rootfs/userdata 分区 | Orange Pi/NanoPi 引脚映射速查表：boot/rootfs/userdata 分区（NanoPi NEO3/R6S · R07-009） |
| [r07-other-sbc-pinout-010.md](./r07-other-sbc-pinout-010.md) | 引脚映射 | other-sbc | 文件系统与掉电一致性：ext4 迁移与只读根文件系统 | Lichee RV（D1） 引脚映射速查表：ext4 迁移与只读根文件系统（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-010） |
| [r07-other-sbc-pinout-011.md](./r07-other-sbc-pinout-011.md) | 引脚映射 | other-sbc | Flash 读写与擦除：擦除粒度与页编程 | BeagleBone Black 引脚映射速查表：擦除粒度与页编程（BeagleBone Black（AM335x） · R07-011） |
| [r07-other-sbc-pinout-012.md](./r07-other-sbc-pinout-012.md) | 引脚映射 | other-sbc | EEPROM/NVS 配置存储：WP 写保护引脚 | NVIDIA Jetson 引脚映射速查表：WP 写保护引脚（NVIDIA Jetson Nano/Orin Nano · R07-012） |
| [r07-other-sbc-pinout-013.md](./r07-other-sbc-pinout-013.md) | 引脚映射 | other-sbc | OTA/DFU/IAP 固件升级：固件签名验证 | Orange Pi/NanoPi 引脚映射速查表：固件签名验证（Orange Pi Zero 3/Orange Pi 3B · R07-013） |
| [r07-other-sbc-pinout-014.md](./r07-other-sbc-pinout-014.md) | 引脚映射 | other-sbc | 分区表与启动布局：boot 分区与内核/DTB | Orange Pi/NanoPi 引脚映射速查表：boot 分区与内核/DTB（NanoPi NEO3/R6S · R07-014） |
| [r07-other-sbc-pinout-015.md](./r07-other-sbc-pinout-015.md) | 引脚映射 | other-sbc | 文件系统与掉电一致性：FAT32 /boot/firmware 挂载 | Lichee RV（D1） 引脚映射速查表：FAT32 /boot/firmware 挂载（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-015） |
| [r07-other-sbc-pinout-016.md](./r07-other-sbc-pinout-016.md) | 引脚映射 | other-sbc | Flash 读写与擦除：写保护与状态寄存器 | BeagleBone Black 引脚映射速查表：写保护与状态寄存器（BeagleBone Black（AM335x） · R07-016） |
| [r07-other-sbc-pinout-017.md](./r07-other-sbc-pinout-017.md) | 引脚映射 | other-sbc | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | NVIDIA Jetson 引脚映射速查表：I2C 地址偏移与 A2-A0（NVIDIA Jetson Nano/Orin Nano · R07-017） |
| [r07-other-sbc-pinout-018.md](./r07-other-sbc-pinout-018.md) | 引脚映射 | other-sbc | OTA/DFU/IAP 固件升级：USB DFU 升级 | Orange Pi/NanoPi 引脚映射速查表：USB DFU 升级（Orange Pi Zero 3/Orange Pi 3B · R07-018） |
| [r07-other-sbc-pinout-019.md](./r07-other-sbc-pinout-019.md) | 引脚映射 | other-sbc | 分区表与启动布局：A/B rootfs 启动槽 | Orange Pi/NanoPi 引脚映射速查表：A/B rootfs 启动槽（NanoPi NEO3/R6S · R07-019） |
| [r07-other-sbc-pinout-020.md](./r07-other-sbc-pinout-020.md) | 引脚映射 | other-sbc | 文件系统与掉电一致性：ext4 根文件系统 | Lichee RV（D1） 引脚映射速查表：ext4 根文件系统（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-020） |
| [r07-other-sbc-pinout-021.md](./r07-other-sbc-pinout-021.md) | 引脚映射 | other-sbc | Flash 读写与擦除：XIP 与内存映射 | BeagleBone Black 引脚映射速查表：XIP 与内存映射（BeagleBone Black（AM335x） · R07-021） |
| [r07-other-sbc-pinout-022.md](./r07-other-sbc-pinout-022.md) | 引脚映射 | other-sbc | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | NVIDIA Jetson 引脚映射速查表：U-Boot 环境变量与 fw_env（NVIDIA Jetson Nano/Orin Nano · R07-022） |
| [r07-other-sbc-periph-001.md](./r07-other-sbc-periph-001.md) | 外设/寄存器 | other-sbc | OTA/DFU/IAP 固件升级：USB DFU 升级 | NVIDIA Jetson 外设/寄存器速查表：USB DFU 升级（NVIDIA Jetson Nano/Orin Nano · R07-001） |
| [r07-other-sbc-periph-002.md](./r07-other-sbc-periph-002.md) | 外设/寄存器 | other-sbc | 分区表与启动布局：A/B rootfs 启动槽 | Orange Pi/NanoPi 外设/寄存器速查表：A/B rootfs 启动槽（Orange Pi Zero 3/Orange Pi 3B · R07-002） |
| [r07-other-sbc-periph-003.md](./r07-other-sbc-periph-003.md) | 外设/寄存器 | other-sbc | 文件系统与掉电一致性：ext4 根文件系统 | Orange Pi/NanoPi 外设/寄存器速查表：ext4 根文件系统（NanoPi NEO3/R6S · R07-003） |
| [r07-other-sbc-periph-004.md](./r07-other-sbc-periph-004.md) | 外设/寄存器 | other-sbc | Flash 读写与擦除：写保护与状态寄存器 | Lichee RV（D1） 外设/寄存器速查表：写保护与状态寄存器（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-004） |
| [r07-other-sbc-periph-005.md](./r07-other-sbc-periph-005.md) | 外设/寄存器 | other-sbc | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | BeagleBone Black 外设/寄存器速查表：I2C 地址偏移与 A2-A0（BeagleBone Black（AM335x） · R07-005） |
| [r07-other-sbc-periph-006.md](./r07-other-sbc-periph-006.md) | 外设/寄存器 | other-sbc | OTA/DFU/IAP 固件升级：UART IAP 升级 | NVIDIA Jetson 外设/寄存器速查表：UART IAP 升级（NVIDIA Jetson Nano/Orin Nano · R07-006） |
| [r07-other-sbc-periph-007.md](./r07-other-sbc-periph-007.md) | 外设/寄存器 | other-sbc | 分区表与启动布局：A/B 应用分区 | Orange Pi/NanoPi 外设/寄存器速查表：A/B 应用分区（Orange Pi Zero 3/Orange Pi 3B · R07-007） |
| [r07-other-sbc-periph-008.md](./r07-other-sbc-periph-008.md) | 外设/寄存器 | other-sbc | 文件系统与掉电一致性：UBIFS 与 UBI 卷 | Orange Pi/NanoPi 外设/寄存器速查表：UBIFS 与 UBI 卷（NanoPi NEO3/R6S · R07-008） |
| [r07-other-sbc-periph-009.md](./r07-other-sbc-periph-009.md) | 外设/寄存器 | other-sbc | Flash 读写与擦除：XIP 与内存映射 | Lichee RV（D1） 外设/寄存器速查表：XIP 与内存映射（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-009） |
| [r07-other-sbc-periph-010.md](./r07-other-sbc-periph-010.md) | 外设/寄存器 | other-sbc | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | BeagleBone Black 外设/寄存器速查表：U-Boot 环境变量与 fw_env（BeagleBone Black（AM335x） · R07-010） |
| [r07-other-sbc-periph-011.md](./r07-other-sbc-periph-011.md) | 外设/寄存器 | other-sbc | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | NVIDIA Jetson 外设/寄存器速查表：A/B rootfs 启动槽（NVIDIA Jetson Nano/Orin Nano · R07-011） |
| [r07-other-sbc-periph-012.md](./r07-other-sbc-periph-012.md) | 外设/寄存器 | other-sbc | 分区表与启动布局：存储数据分区 | Orange Pi/NanoPi 外设/寄存器速查表：存储数据分区（Orange Pi Zero 3/Orange Pi 3B · R07-012） |
| [r07-other-sbc-periph-013.md](./r07-other-sbc-periph-013.md) | 外设/寄存器 | other-sbc | 文件系统与掉电一致性：fsync 与原子 rename | Orange Pi/NanoPi 外设/寄存器速查表：fsync 与原子 rename（NanoPi NEO3/R6S · R07-013） |
| [r07-other-sbc-periph-014.md](./r07-other-sbc-periph-014.md) | 外设/寄存器 | other-sbc | Flash 读写与擦除：eMMC 加密与只读 rootfs | Lichee RV（D1） 外设/寄存器速查表：eMMC 加密与只读 rootfs（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-014） |
| [r07-other-sbc-periph-015.md](./r07-other-sbc-periph-015.md) | 外设/寄存器 | other-sbc | EEPROM/NVS 配置存储：env 分区冗余与恢复 | BeagleBone Black 外设/寄存器速查表：env 分区冗余与恢复（BeagleBone Black（AM335x） · R07-015） |
| [r07-other-sbc-periph-016.md](./r07-other-sbc-periph-016.md) | 外设/寄存器 | other-sbc | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | NVIDIA Jetson 外设/寄存器速查表：整盘镜像 dd 烧录（NVIDIA Jetson Nano/Orin Nano · R07-016） |
| [r07-other-sbc-wiring-001.md](./r07-other-sbc-wiring-001.md) | 模块接线 | other-sbc | 文件系统与掉电一致性：临时文件写后替换 | Orange Pi/NanoPi 模块接线速查表：临时文件写后替换（Orange Pi Zero 3/Orange Pi 3B · R07-001） |
| [r07-other-sbc-wiring-002.md](./r07-other-sbc-wiring-002.md) | 模块接线 | other-sbc | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | Orange Pi/NanoPi 模块接线速查表：A/B 槽切换与回滚与回滚（NanoPi NEO3/R6S · R07-002） |
| [r07-other-sbc-wiring-003.md](./r07-other-sbc-wiring-003.md) | 模块接线 | other-sbc | EEPROM/NVS 配置存储：启动计数与升级状态记录 | Lichee RV（D1） 模块接线速查表：启动计数与升级状态记录（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-003） |
| [r07-other-sbc-wiring-004.md](./r07-other-sbc-wiring-004.md) | 模块接线 | other-sbc | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | BeagleBone Black 模块接线速查表：整盘镜像 dd 烧录（BeagleBone Black（AM335x） · R07-004） |
| [r07-other-sbc-wiring-005.md](./r07-other-sbc-wiring-005.md) | 模块接线 | other-sbc | 分区表与启动布局：链接脚本与 Flash 偏移 | NVIDIA Jetson 模块接线速查表：链接脚本与 Flash 偏移（NVIDIA Jetson Nano/Orin Nano · R07-005） |
| [r07-other-sbc-wiring-006.md](./r07-other-sbc-wiring-006.md) | 模块接线 | other-sbc | 文件系统与掉电一致性：目录项与掉电恢复 | Orange Pi/NanoPi 模块接线速查表：目录项与掉电恢复（Orange Pi Zero 3/Orange Pi 3B · R07-006） |
| [r07-other-sbc-wiring-007.md](./r07-other-sbc-wiring-007.md) | 模块接线 | other-sbc | Flash 读写与擦除：坏块与寿命管理 | Orange Pi/NanoPi 模块接线速查表：坏块与寿命管理（NanoPi NEO3/R6S · R07-007） |
| [r07-other-sbc-wiring-008.md](./r07-other-sbc-wiring-008.md) | 模块接线 | other-sbc | EEPROM/NVS 配置存储：系统配置与 /etc 持久化 | Lichee RV（D1） 模块接线速查表：系统配置与 /etc 持久化（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-008） |
| [r07-other-sbc-wiring-009.md](./r07-other-sbc-wiring-009.md) | 模块接线 | other-sbc | OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA | BeagleBone Black 模块接线速查表：rauc/swupdate 网络 OTA（BeagleBone Black（AM335x） · R07-009） |
| [r07-other-sbc-wiring-010.md](./r07-other-sbc-wiring-010.md) | 模块接线 | other-sbc | 分区表与启动布局：Bootloader 保留区 | NVIDIA Jetson 模块接线速查表：Bootloader 保留区（NVIDIA Jetson Nano/Orin Nano · R07-010） |
| [r07-other-sbc-wiring-011.md](./r07-other-sbc-wiring-011.md) | 模块接线 | other-sbc | 文件系统与掉电一致性：文件系统检查 fsck | Orange Pi/NanoPi 模块接线速查表：文件系统检查 fsck（Orange Pi Zero 3/Orange Pi 3B · R07-011） |
| [r07-other-sbc-toolchain-001.md](./r07-other-sbc-toolchain-001.md) | 工具链命令 | other-sbc | EEPROM/NVS 配置存储：eMMC/EEPROM 原子写 | Orange Pi/NanoPi 工具链命令速查表：eMMC/EEPROM 原子写（NanoPi NEO3/R6S · R07-001） |
| [r07-other-sbc-toolchain-002.md](./r07-other-sbc-toolchain-002.md) | 工具链命令 | other-sbc | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | Lichee RV（D1） 工具链命令速查表：Bootloader 自身升级（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-002） |
| [r07-other-sbc-toolchain-003.md](./r07-other-sbc-toolchain-003.md) | 工具链命令 | other-sbc | 分区表与启动布局：参数页双备份 | BeagleBone Black 工具链命令速查表：参数页双备份（BeagleBone Black（AM335x） · R07-003） |
| [r07-other-sbc-toolchain-004.md](./r07-other-sbc-toolchain-004.md) | 工具链命令 | other-sbc | 文件系统与掉电一致性：挂载失败排查 | NVIDIA Jetson 工具链命令速查表：挂载失败排查（NVIDIA Jetson Nano/Orin Nano · R07-004） |
| [r07-other-sbc-toolchain-005.md](./r07-other-sbc-toolchain-005.md) | 工具链命令 | other-sbc | Flash 读写与擦除：SPI 时序与上拉 | Orange Pi/NanoPi 工具链命令速查表：SPI 时序与上拉（Orange Pi Zero 3/Orange Pi 3B · R07-005） |
| [r07-other-sbc-toolchain-006.md](./r07-other-sbc-toolchain-006.md) | 工具链命令 | other-sbc | EEPROM/NVS 配置存储：掉电配置原子写 | Orange Pi/NanoPi 工具链命令速查表：掉电配置原子写（NanoPi NEO3/R6S · R07-006） |
| [r07-other-sbc-toolchain-007.md](./r07-other-sbc-toolchain-007.md) | 工具链命令 | other-sbc | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | Lichee RV（D1） 工具链命令速查表：升级状态机与断电恢复（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-007） |
| [r07-other-sbc-toolchain-008.md](./r07-other-sbc-toolchain-008.md) | 工具链命令 | other-sbc | 分区表与启动布局：扇区与分区边界对齐 | BeagleBone Black 工具链命令速查表：扇区与分区边界对齐（BeagleBone Black（AM335x） · R07-008） |
| [r07-other-sbc-toolchain-009.md](./r07-other-sbc-toolchain-009.md) | 工具链命令 | other-sbc | 文件系统与掉电一致性：空间不足与扩容 | NVIDIA Jetson 工具链命令速查表：空间不足与扩容（NVIDIA Jetson Nano/Orin Nano · R07-009） |
| [r07-other-sbc-toolchain-010.md](./r07-other-sbc-toolchain-010.md) | 工具链命令 | other-sbc | Flash 读写与擦除：片选与总线共享 | Orange Pi/NanoPi 工具链命令速查表：片选与总线共享（Orange Pi Zero 3/Orange Pi 3B · R07-010） |
| [r07-other-sbc-toolchain-011.md](./r07-other-sbc-toolchain-011.md) | 工具链命令 | other-sbc | EEPROM/NVS 配置存储：双备份 CRC 配置块 | Orange Pi/NanoPi 工具链命令速查表：双备份 CRC 配置块（NanoPi NEO3/R6S · R07-011） |
| [r07-other-sbc-toolchain-012.md](./r07-other-sbc-toolchain-012.md) | 工具链命令 | other-sbc | OTA/DFU/IAP 固件升级：防降级与版本号检查 | Lichee RV（D1） 工具链命令速查表：防降级与版本号检查（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-012） |
| [r07-other-sbc-toolchain-013.md](./r07-other-sbc-toolchain-013.md) | 工具链命令 | other-sbc | 分区表与启动布局：分区表二进制校验 | BeagleBone Black 工具链命令速查表：分区表二进制校验（BeagleBone Black（AM335x） · R07-013） |
| [r07-other-sbc-toolchain-014.md](./r07-other-sbc-toolchain-014.md) | 工具链命令 | other-sbc | 文件系统与掉电一致性：只读文件系统恢复 | NVIDIA Jetson 工具链命令速查表：只读文件系统恢复（NVIDIA Jetson Nano/Orin Nano · R07-014） |
| [r07-other-sbc-toolchain-015.md](./r07-other-sbc-toolchain-015.md) | 工具链命令 | other-sbc | Flash 读写与擦除：擦除时间与超时 | Orange Pi/NanoPi 工具链命令速查表：擦除时间与超时（Orange Pi Zero 3/Orange Pi 3B · R07-015） |
| [r07-other-sbc-toolchain-016.md](./r07-other-sbc-toolchain-016.md) | 工具链命令 | other-sbc | EEPROM/NVS 配置存储：配置版本迁移 | Orange Pi/NanoPi 工具链命令速查表：配置版本迁移（NanoPi NEO3/R6S · R07-016） |
| [r07-other-sbc-error-001.md](./r07-other-sbc-error-001.md) | 错误码 | other-sbc | 分区表与启动布局：分区标签命名 | Lichee RV（D1） 错误码速查表：分区标签命名（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-001） |
| [r07-other-sbc-error-002.md](./r07-other-sbc-error-002.md) | 错误码 | other-sbc | 文件系统与掉电一致性：磨损均衡与块分配 | BeagleBone Black 错误码速查表：磨损均衡与块分配（BeagleBone Black（AM335x） · R07-002） |
| [r07-other-sbc-error-003.md](./r07-other-sbc-error-003.md) | 错误码 | other-sbc | Flash 读写与擦除：容量识别与 0x9F 命令 | NVIDIA Jetson 错误码速查表：容量识别与 0x9F 命令（NVIDIA Jetson Nano/Orin Nano · R07-003） |
| [r07-other-sbc-error-004.md](./r07-other-sbc-error-004.md) | 错误码 | other-sbc | EEPROM/NVS 配置存储：配置版本迁移 | Orange Pi/NanoPi 错误码速查表：配置版本迁移（Orange Pi Zero 3/Orange Pi 3B · R07-004） |
| [r07-other-sbc-error-005.md](./r07-other-sbc-error-005.md) | 错误码 | other-sbc | OTA/DFU/IAP 固件升级：升级前后配置保留 | Orange Pi/NanoPi 错误码速查表：升级前后配置保留（NanoPi NEO3/R6S · R07-005） |
| [r07-other-sbc-error-006.md](./r07-other-sbc-error-006.md) | 错误码 | other-sbc | 分区表与启动布局：分区容量计算 | Lichee RV（D1） 错误码速查表：分区容量计算（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-006） |
| [r07-other-sbc-error-007.md](./r07-other-sbc-error-007.md) | 错误码 | other-sbc | 文件系统与掉电一致性：文件系统块大小 | BeagleBone Black 错误码速查表：文件系统块大小（BeagleBone Black（AM335x） · R07-007） |
| [r07-other-sbc-error-008.md](./r07-other-sbc-error-008.md) | 错误码 | other-sbc | Flash 读写与擦除：页编程对齐边界 | NVIDIA Jetson 错误码速查表：页编程对齐边界（NVIDIA Jetson Nano/Orin Nano · R07-008） |
| [r07-other-sbc-error-009.md](./r07-other-sbc-error-009.md) | 错误码 | other-sbc | EEPROM/NVS 配置存储：写次数寿命预算 | Orange Pi/NanoPi 错误码速查表：写次数寿命预算（Orange Pi Zero 3/Orange Pi 3B · R07-009） |
| [r07-other-sbc-error-010.md](./r07-other-sbc-error-010.md) | 错误码 | other-sbc | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | Orange Pi/NanoPi 错误码速查表：A/B 槽切换与回滚（NanoPi NEO3/R6S · R07-010） |
| [r07-other-sbc-error-011.md](./r07-other-sbc-error-011.md) | 错误码 | other-sbc | 分区表与启动布局：OTA 分区最小尺寸 | Lichee RV（D1） 错误码速查表：OTA 分区最小尺寸（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-011） |
| [r07-other-sbc-error-012.md](./r07-other-sbc-error-012.md) | 错误码 | other-sbc | 文件系统与掉电一致性：缓存与写回策略 | BeagleBone Black 错误码速查表：缓存与写回策略（BeagleBone Black（AM335x） · R07-012） |
| [r07-other-sbc-api-001.md](./r07-other-sbc-api-001.md) | API 对照 | other-sbc | Flash 读写与擦除：Flash 寿命与数据保持 | BeagleBone Black API 对照速查表：Flash 寿命与数据保持（BeagleBone Black（AM335x） · R07-001） |
| [r07-other-sbc-api-002.md](./r07-other-sbc-api-002.md) | API 对照 | other-sbc | EEPROM/NVS 配置存储：配置区对齐与填充 | NVIDIA Jetson API 对照速查表：配置区对齐与填充（NVIDIA Jetson Nano/Orin Nano · R07-002） |
| [r07-other-sbc-api-003.md](./r07-other-sbc-api-003.md) | API 对照 | other-sbc | OTA/DFU/IAP 固件升级：升级日志与上报 | Orange Pi/NanoPi API 对照速查表：升级日志与上报（Orange Pi Zero 3/Orange Pi 3B · R07-003） |
| [r07-other-sbc-api-004.md](./r07-other-sbc-api-004.md) | API 对照 | other-sbc | 分区表与启动布局：FATFS 分区对齐 | Orange Pi/NanoPi API 对照速查表：FATFS 分区对齐（NanoPi NEO3/R6S · R07-004） |
| [r07-other-sbc-api-005.md](./r07-other-sbc-api-005.md) | API 对照 | other-sbc | 文件系统与掉电一致性：文件系统日志模式 | Lichee RV（D1） API 对照速查表：文件系统日志模式（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-005） |
| [r07-other-sbc-api-006.md](./r07-other-sbc-api-006.md) | API 对照 | other-sbc | Flash 读写与擦除：外部 Flash 供电与去耦 | BeagleBone Black API 对照速查表：外部 Flash 供电与去耦（BeagleBone Black（AM335x） · R07-006） |
| [r07-other-sbc-api-007.md](./r07-other-sbc-api-007.md) | API 对照 | other-sbc | EEPROM/NVS 配置存储：OTP/板卡 EEPROM 信息 | NVIDIA Jetson API 对照速查表：OTP/板卡 EEPROM 信息（NVIDIA Jetson Nano/Orin Nano · R07-007） |
| [r07-other-sbc-api-008.md](./r07-other-sbc-api-008.md) | API 对照 | other-sbc | OTA/DFU/IAP 固件升级：分区表匹配校验 | Orange Pi/NanoPi API 对照速查表：分区表匹配校验（Orange Pi Zero 3/Orange Pi 3B · R07-008） |
| [r07-other-sbc-api-009.md](./r07-other-sbc-api-009.md) | API 对照 | other-sbc | 分区表与启动布局：LittleFS 分区起点 | Orange Pi/NanoPi API 对照速查表：LittleFS 分区起点（NanoPi NEO3/R6S · R07-009） |
| [r07-other-sbc-api-010.md](./r07-other-sbc-api-010.md) | API 对照 | other-sbc | 文件系统与掉电一致性：镜像制作与烧录 | Lichee RV（D1） API 对照速查表：镜像制作与烧录（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-010） |
| [r07-other-sbc-api-011.md](./r07-other-sbc-api-011.md) | API 对照 | other-sbc | Flash 读写与擦除：SPI 模式 0/3 核对 | BeagleBone Black API 对照速查表：SPI 模式 0/3 核对（BeagleBone Black（AM335x） · R07-011） |
| [r07-other-sbc-api-012.md](./r07-other-sbc-api-012.md) | API 对照 | other-sbc | EEPROM/NVS 配置存储：RTC 备份寄存器 | NVIDIA Jetson API 对照速查表：RTC 备份寄存器（NVIDIA Jetson Nano/Orin Nano · R07-012） |
| [r07-other-sbc-api-013.md](./r07-other-sbc-api-013.md) | API 对照 | other-sbc | OTA/DFU/IAP 固件升级：固件校验和与 SHA-256 | Orange Pi/NanoPi API 对照速查表：固件校验和与 SHA-256（Orange Pi Zero 3/Orange Pi 3B · R07-013） |
| [r07-other-sbc-porting-001.md](./r07-other-sbc-porting-001.md) | 移植/验证 | other-sbc | OTA/DFU/IAP 固件升级：密文固件与解密 | NVIDIA Jetson 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 NVIDIA Jetson——密文固件与解密（Linux pinmux/设备树/工具 → NVIDIA Jetson · R07-001） |
| [r07-other-sbc-porting-002.md](./r07-other-sbc-porting-002.md) | 移植/验证 | other-sbc | 分区表与启动布局：parameter.txt 分区 | Orange Pi/NanoPi 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Orange Pi/NanoPi——parameter.txt 分区（Linux pinmux/设备树/工具 → Orange Pi/NanoPi · R07-002） |
| [r07-other-sbc-porting-003.md](./r07-other-sbc-porting-003.md) | 移植/验证 | other-sbc | 文件系统与掉电一致性：分区格式化 | Orange Pi/NanoPi 移植/验证速查表：从 ESP32-S3 迁到 Orange Pi/NanoPi——分区格式化（ESP32-S3 → Orange Pi/NanoPi · R07-003） |
| [r07-other-sbc-porting-004.md](./r07-other-sbc-porting-004.md) | 移植/验证 | other-sbc | Flash 读写与擦除：量产烧录与校验 | Lichee RV（D1） 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Lichee RV（D1）——量产烧录与校验（Linux pinmux/设备树/工具 → Lichee RV（D1） · R07-004） |
| [r07-other-sbc-porting-005.md](./r07-other-sbc-porting-005.md) | 移植/验证 | other-sbc | EEPROM/NVS 配置存储：配置回滚与默认值 | BeagleBone Black 移植/验证速查表：从 RK3568 迁到 BeagleBone Black——配置回滚与默认值（RK3568 → BeagleBone Black · R07-005） |
| [r07-other-sbc-porting-006.md](./r07-other-sbc-porting-006.md) | 移植/验证 | other-sbc | OTA/DFU/IAP 固件升级：升级失败自动回退 | NVIDIA Jetson 移植/验证速查表：从 STM32F4 迁到 NVIDIA Jetson——升级失败自动回退（STM32F4 → NVIDIA Jetson · R07-006） |
| [r07-other-sbc-porting-007.md](./r07-other-sbc-porting-007.md) | 移植/验证 | other-sbc | 分区表与启动布局：MTD 分区表 | Orange Pi/NanoPi 移植/验证速查表：从 ESP32-S3 迁到 Orange Pi/NanoPi——MTD 分区表（ESP32-S3 → Orange Pi/NanoPi · R07-007） |
| [r07-other-sbc-porting-008.md](./r07-other-sbc-porting-008.md) | 移植/验证 | other-sbc | 文件系统与掉电一致性：挂载点与 fstab | Orange Pi/NanoPi 移植/验证速查表：从 ESP32-S3 迁到 Orange Pi/NanoPi——挂载点与 fstab（ESP32-S3 → Orange Pi/NanoPi · R07-008） |
| [r07-other-sbc-porting-009.md](./r07-other-sbc-porting-009.md) | 移植/验证 | other-sbc | Flash 读写与擦除：只读分区与写保护 | Lichee RV（D1） 移植/验证速查表：从 RK3568 迁到 Lichee RV（D1）——只读分区与写保护（RK3568 → Lichee RV（D1） · R07-009） |
| [r07-other-sbc-porting-010.md](./r07-other-sbc-porting-010.md) | 移植/验证 | other-sbc | EEPROM/NVS 配置存储：只读配置与校准表 | BeagleBone Black 移植/验证速查表：从 树莓派 5 迁到 BeagleBone Black——只读配置与校准表（树莓派 5 → BeagleBone Black · R07-010） |
| [r07-rockchip-pinout-001.md](./r07-rockchip-pinout-001.md) | 引脚映射 | rockchip | Flash 读写与擦除：SPI NOR 读 JEDEC ID | RK3568 引脚映射速查表：SPI NOR 读 JEDEC ID（RK3568（Rock 3A / 泰山派） · R07-001） |
| [r07-rockchip-pinout-002.md](./r07-rockchip-pinout-002.md) | 引脚映射 | rockchip | EEPROM/NVS 配置存储：板载/外置 EEPROM 页写 | RK3566 引脚映射速查表：板载/外置 EEPROM 页写（RK3566（Orange Pi 3B / Zero 3） · R07-002） |
| [r07-rockchip-pinout-003.md](./r07-rockchip-pinout-003.md) | 引脚映射 | rockchip | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | RK3588/RK3588S 引脚映射速查表：A/B 双分区 OTA（RK3588（Rock 5B / Orange Pi 5） · R07-003） |
| [r07-rockchip-pinout-004.md](./r07-rockchip-pinout-004.md) | 引脚映射 | rockchip | 分区表与启动布局：GPT 分区表与 fstab | RK3588/RK3588S 引脚映射速查表：GPT 分区表与 fstab（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-004） |
| [r07-rockchip-pinout-005.md](./r07-rockchip-pinout-005.md) | 引脚映射 | rockchip | 文件系统与掉电一致性：LittleFS 挂载与恢复 | RK3568 引脚映射速查表：LittleFS 挂载与恢复（RK3568 EVB · R07-005） |
| [r07-rockchip-pinout-006.md](./r07-rockchip-pinout-006.md) | 引脚映射 | rockchip | Flash 读写与擦除：SPI NOR 模式与时序 | RK3568 引脚映射速查表：SPI NOR 模式与时序（RK3568（Rock 3A / 泰山派） · R07-006） |
| [r07-rockchip-pinout-007.md](./r07-rockchip-pinout-007.md) | 引脚映射 | rockchip | EEPROM/NVS 配置存储：ACK 轮询与超时 | RK3566 引脚映射速查表：ACK 轮询与超时（RK3566（Orange Pi 3B / Zero 3） · R07-007） |
| [r07-rockchip-pinout-008.md](./r07-rockchip-pinout-008.md) | 引脚映射 | rockchip | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | RK3588/RK3588S 引脚映射速查表：OTA 回滚与确认标志（RK3588（Rock 5B / Orange Pi 5） · R07-008） |
| [r07-rockchip-pinout-009.md](./r07-rockchip-pinout-009.md) | 引脚映射 | rockchip | 分区表与启动布局：boot/rootfs/userdata 分区 | RK3588/RK3588S 引脚映射速查表：boot/rootfs/userdata 分区（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-009） |
| [r07-rockchip-pinout-010.md](./r07-rockchip-pinout-010.md) | 引脚映射 | rockchip | 文件系统与掉电一致性：ext4 迁移与只读根文件系统 | RK3568 引脚映射速查表：ext4 迁移与只读根文件系统（RK3568 EVB · R07-010） |
| [r07-rockchip-pinout-011.md](./r07-rockchip-pinout-011.md) | 引脚映射 | rockchip | Flash 读写与擦除：擦除粒度与页编程 | RK3568 引脚映射速查表：擦除粒度与页编程（RK3568（Rock 3A / 泰山派） · R07-011） |
| [r07-rockchip-pinout-012.md](./r07-rockchip-pinout-012.md) | 引脚映射 | rockchip | EEPROM/NVS 配置存储：WP 写保护引脚 | RK3566 引脚映射速查表：WP 写保护引脚（RK3566（Orange Pi 3B / Zero 3） · R07-012） |
| [r07-rockchip-pinout-013.md](./r07-rockchip-pinout-013.md) | 引脚映射 | rockchip | OTA/DFU/IAP 固件升级：固件签名验证 | RK3588/RK3588S 引脚映射速查表：固件签名验证（RK3588（Rock 5B / Orange Pi 5） · R07-013） |
| [r07-rockchip-pinout-014.md](./r07-rockchip-pinout-014.md) | 引脚映射 | rockchip | 分区表与启动布局：boot 分区与内核/DTB | RK3588/RK3588S 引脚映射速查表：boot 分区与内核/DTB（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-014） |
| [r07-rockchip-pinout-015.md](./r07-rockchip-pinout-015.md) | 引脚映射 | rockchip | 文件系统与掉电一致性：FAT32 /boot/firmware 挂载 | RK3568 引脚映射速查表：FAT32 /boot/firmware 挂载（RK3568 EVB · R07-015） |
| [r07-rockchip-pinout-016.md](./r07-rockchip-pinout-016.md) | 引脚映射 | rockchip | Flash 读写与擦除：写保护与状态寄存器 | RK3568 引脚映射速查表：写保护与状态寄存器（RK3568（Rock 3A / 泰山派） · R07-016） |
| [r07-rockchip-pinout-017.md](./r07-rockchip-pinout-017.md) | 引脚映射 | rockchip | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | RK3566 引脚映射速查表：I2C 地址偏移与 A2-A0（RK3566（Orange Pi 3B / Zero 3） · R07-017） |
| [r07-rockchip-pinout-018.md](./r07-rockchip-pinout-018.md) | 引脚映射 | rockchip | OTA/DFU/IAP 固件升级：USB DFU 升级 | RK3588/RK3588S 引脚映射速查表：USB DFU 升级（RK3588（Rock 5B / Orange Pi 5） · R07-018） |
| [r07-rockchip-pinout-019.md](./r07-rockchip-pinout-019.md) | 引脚映射 | rockchip | 分区表与启动布局：A/B rootfs 启动槽 | RK3588/RK3588S 引脚映射速查表：A/B rootfs 启动槽（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-019） |
| [r07-rockchip-pinout-020.md](./r07-rockchip-pinout-020.md) | 引脚映射 | rockchip | 文件系统与掉电一致性：ext4 根文件系统 | RK3568 引脚映射速查表：ext4 根文件系统（RK3568 EVB · R07-020） |
| [r07-rockchip-pinout-021.md](./r07-rockchip-pinout-021.md) | 引脚映射 | rockchip | Flash 读写与擦除：XIP 与内存映射 | RK3568 引脚映射速查表：XIP 与内存映射（RK3568（Rock 3A / 泰山派） · R07-021） |
| [r07-rockchip-pinout-022.md](./r07-rockchip-pinout-022.md) | 引脚映射 | rockchip | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | RK3566 引脚映射速查表：U-Boot 环境变量与 fw_env（RK3566（Orange Pi 3B / Zero 3） · R07-022） |
| [r07-rockchip-pinout-023.md](./r07-rockchip-pinout-023.md) | 引脚映射 | rockchip | OTA/DFU/IAP 固件升级：UART IAP 升级 | RK3588/RK3588S 引脚映射速查表：UART IAP 升级（RK3588（Rock 5B / Orange Pi 5） · R07-023） |
| [r07-rockchip-pinout-024.md](./r07-rockchip-pinout-024.md) | 引脚映射 | rockchip | 分区表与启动布局：A/B 应用分区 | RK3588/RK3588S 引脚映射速查表：A/B 应用分区（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-024） |
| [r07-rockchip-periph-001.md](./r07-rockchip-periph-001.md) | 外设/寄存器 | rockchip | OTA/DFU/IAP 固件升级：USB DFU 升级 | RK3566 外设/寄存器速查表：USB DFU 升级（RK3566（Orange Pi 3B / Zero 3） · R07-001） |
| [r07-rockchip-periph-002.md](./r07-rockchip-periph-002.md) | 外设/寄存器 | rockchip | 分区表与启动布局：A/B rootfs 启动槽 | RK3588/RK3588S 外设/寄存器速查表：A/B rootfs 启动槽（RK3588（Rock 5B / Orange Pi 5） · R07-002） |
| [r07-rockchip-periph-003.md](./r07-rockchip-periph-003.md) | 外设/寄存器 | rockchip | 文件系统与掉电一致性：ext4 根文件系统 | RK3588/RK3588S 外设/寄存器速查表：ext4 根文件系统（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-003） |
| [r07-rockchip-periph-004.md](./r07-rockchip-periph-004.md) | 外设/寄存器 | rockchip | Flash 读写与擦除：写保护与状态寄存器 | RK3568 外设/寄存器速查表：写保护与状态寄存器（RK3568 EVB · R07-004） |
| [r07-rockchip-periph-005.md](./r07-rockchip-periph-005.md) | 外设/寄存器 | rockchip | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | RK3568 外设/寄存器速查表：I2C 地址偏移与 A2-A0（RK3568（Rock 3A / 泰山派） · R07-005） |
| [r07-rockchip-periph-006.md](./r07-rockchip-periph-006.md) | 外设/寄存器 | rockchip | OTA/DFU/IAP 固件升级：UART IAP 升级 | RK3566 外设/寄存器速查表：UART IAP 升级（RK3566（Orange Pi 3B / Zero 3） · R07-006） |
| [r07-rockchip-periph-007.md](./r07-rockchip-periph-007.md) | 外设/寄存器 | rockchip | 分区表与启动布局：A/B 应用分区 | RK3588/RK3588S 外设/寄存器速查表：A/B 应用分区（RK3588（Rock 5B / Orange Pi 5） · R07-007） |
| [r07-rockchip-periph-008.md](./r07-rockchip-periph-008.md) | 外设/寄存器 | rockchip | 文件系统与掉电一致性：UBIFS 与 UBI 卷 | RK3588/RK3588S 外设/寄存器速查表：UBIFS 与 UBI 卷（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-008） |
| [r07-rockchip-periph-009.md](./r07-rockchip-periph-009.md) | 外设/寄存器 | rockchip | Flash 读写与擦除：XIP 与内存映射 | RK3568 外设/寄存器速查表：XIP 与内存映射（RK3568 EVB · R07-009） |
| [r07-rockchip-periph-010.md](./r07-rockchip-periph-010.md) | 外设/寄存器 | rockchip | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | RK3568 外设/寄存器速查表：U-Boot 环境变量与 fw_env（RK3568（Rock 3A / 泰山派） · R07-010） |
| [r07-rockchip-periph-011.md](./r07-rockchip-periph-011.md) | 外设/寄存器 | rockchip | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | RK3566 外设/寄存器速查表：A/B rootfs 启动槽（RK3566（Orange Pi 3B / Zero 3） · R07-011） |
| [r07-rockchip-periph-012.md](./r07-rockchip-periph-012.md) | 外设/寄存器 | rockchip | 分区表与启动布局：存储数据分区 | RK3588/RK3588S 外设/寄存器速查表：存储数据分区（RK3588（Rock 5B / Orange Pi 5） · R07-012） |
| [r07-rockchip-periph-013.md](./r07-rockchip-periph-013.md) | 外设/寄存器 | rockchip | 文件系统与掉电一致性：fsync 与原子 rename | RK3588/RK3588S 外设/寄存器速查表：fsync 与原子 rename（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-013） |
| [r07-rockchip-periph-014.md](./r07-rockchip-periph-014.md) | 外设/寄存器 | rockchip | Flash 读写与擦除：eMMC 加密与只读 rootfs | RK3568 外设/寄存器速查表：eMMC 加密与只读 rootfs（RK3568 EVB · R07-014） |
| [r07-rockchip-periph-015.md](./r07-rockchip-periph-015.md) | 外设/寄存器 | rockchip | EEPROM/NVS 配置存储：env 分区冗余与恢复 | RK3568 外设/寄存器速查表：env 分区冗余与恢复（RK3568（Rock 3A / 泰山派） · R07-015） |
| [r07-rockchip-periph-016.md](./r07-rockchip-periph-016.md) | 外设/寄存器 | rockchip | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | RK3566 外设/寄存器速查表：整盘镜像 dd 烧录（RK3566（Orange Pi 3B / Zero 3） · R07-016） |
| [r07-rockchip-periph-017.md](./r07-rockchip-periph-017.md) | 外设/寄存器 | rockchip | 分区表与启动布局：链接脚本与 Flash 偏移 | RK3588/RK3588S 外设/寄存器速查表：链接脚本与 Flash 偏移（RK3588（Rock 5B / Orange Pi 5） · R07-017） |
| [r07-rockchip-periph-018.md](./r07-rockchip-periph-018.md) | 外设/寄存器 | rockchip | 文件系统与掉电一致性：临时文件写后替换 | RK3588/RK3588S 外设/寄存器速查表：临时文件写后替换（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-018） |
| [r07-rockchip-wiring-001.md](./r07-rockchip-wiring-001.md) | 模块接线 | rockchip | 文件系统与掉电一致性：临时文件写后替换 | RK3588/RK3588S 模块接线速查表：临时文件写后替换（RK3588（Rock 5B / Orange Pi 5） · R07-001） |
| [r07-rockchip-wiring-002.md](./r07-rockchip-wiring-002.md) | 模块接线 | rockchip | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | RK3588/RK3588S 模块接线速查表：A/B 槽切换与回滚与回滚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-002） |
| [r07-rockchip-wiring-003.md](./r07-rockchip-wiring-003.md) | 模块接线 | rockchip | EEPROM/NVS 配置存储：启动计数与升级状态记录 | RK3568 模块接线速查表：启动计数与升级状态记录（RK3568 EVB · R07-003） |
| [r07-rockchip-wiring-004.md](./r07-rockchip-wiring-004.md) | 模块接线 | rockchip | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | RK3568 模块接线速查表：整盘镜像 dd 烧录（RK3568（Rock 3A / 泰山派） · R07-004） |
| [r07-rockchip-wiring-005.md](./r07-rockchip-wiring-005.md) | 模块接线 | rockchip | 分区表与启动布局：链接脚本与 Flash 偏移 | RK3566 模块接线速查表：链接脚本与 Flash 偏移（RK3566（Orange Pi 3B / Zero 3） · R07-005） |
| [r07-rockchip-wiring-006.md](./r07-rockchip-wiring-006.md) | 模块接线 | rockchip | 文件系统与掉电一致性：目录项与掉电恢复 | RK3588/RK3588S 模块接线速查表：目录项与掉电恢复（RK3588（Rock 5B / Orange Pi 5） · R07-006） |
| [r07-rockchip-wiring-007.md](./r07-rockchip-wiring-007.md) | 模块接线 | rockchip | Flash 读写与擦除：坏块与寿命管理 | RK3588/RK3588S 模块接线速查表：坏块与寿命管理（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-007） |
| [r07-rockchip-wiring-008.md](./r07-rockchip-wiring-008.md) | 模块接线 | rockchip | EEPROM/NVS 配置存储：系统配置与 /etc 持久化 | RK3568 模块接线速查表：系统配置与 /etc 持久化（RK3568 EVB · R07-008） |
| [r07-rockchip-wiring-009.md](./r07-rockchip-wiring-009.md) | 模块接线 | rockchip | OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA | RK3568 模块接线速查表：rauc/swupdate 网络 OTA（RK3568（Rock 3A / 泰山派） · R07-009） |
| [r07-rockchip-wiring-010.md](./r07-rockchip-wiring-010.md) | 模块接线 | rockchip | 分区表与启动布局：Bootloader 保留区 | RK3566 模块接线速查表：Bootloader 保留区（RK3566（Orange Pi 3B / Zero 3） · R07-010） |
| [r07-rockchip-wiring-011.md](./r07-rockchip-wiring-011.md) | 模块接线 | rockchip | 文件系统与掉电一致性：文件系统检查 fsck | RK3588/RK3588S 模块接线速查表：文件系统检查 fsck（RK3588（Rock 5B / Orange Pi 5） · R07-011） |
| [r07-rockchip-wiring-012.md](./r07-rockchip-wiring-012.md) | 模块接线 | rockchip | Flash 读写与擦除：写放大与磨损均衡 | RK3588/RK3588S 模块接线速查表：写放大与磨损均衡（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-012） |
| [r07-rockchip-toolchain-001.md](./r07-rockchip-toolchain-001.md) | 工具链命令 | rockchip | EEPROM/NVS 配置存储：eMMC/EEPROM 原子写 | RK3588/RK3588S 工具链命令速查表：eMMC/EEPROM 原子写（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-001） |
| [r07-rockchip-toolchain-002.md](./r07-rockchip-toolchain-002.md) | 工具链命令 | rockchip | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | RK3568 工具链命令速查表：Bootloader 自身升级（RK3568 EVB · R07-002） |
| [r07-rockchip-toolchain-003.md](./r07-rockchip-toolchain-003.md) | 工具链命令 | rockchip | 分区表与启动布局：参数页双备份 | RK3568 工具链命令速查表：参数页双备份（RK3568（Rock 3A / 泰山派） · R07-003） |
| [r07-rockchip-toolchain-004.md](./r07-rockchip-toolchain-004.md) | 工具链命令 | rockchip | 文件系统与掉电一致性：挂载失败排查 | RK3566 工具链命令速查表：挂载失败排查（RK3566（Orange Pi 3B / Zero 3） · R07-004） |
| [r07-rockchip-toolchain-005.md](./r07-rockchip-toolchain-005.md) | 工具链命令 | rockchip | Flash 读写与擦除：SPI 时序与上拉 | RK3588/RK3588S 工具链命令速查表：SPI 时序与上拉（RK3588（Rock 5B / Orange Pi 5） · R07-005） |
| [r07-rockchip-toolchain-006.md](./r07-rockchip-toolchain-006.md) | 工具链命令 | rockchip | EEPROM/NVS 配置存储：掉电配置原子写 | RK3588/RK3588S 工具链命令速查表：掉电配置原子写（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-006） |
| [r07-rockchip-toolchain-007.md](./r07-rockchip-toolchain-007.md) | 工具链命令 | rockchip | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | RK3568 工具链命令速查表：升级状态机与断电恢复（RK3568 EVB · R07-007） |
| [r07-rockchip-toolchain-008.md](./r07-rockchip-toolchain-008.md) | 工具链命令 | rockchip | 分区表与启动布局：扇区与分区边界对齐 | RK3568 工具链命令速查表：扇区与分区边界对齐（RK3568（Rock 3A / 泰山派） · R07-008） |
| [r07-rockchip-toolchain-009.md](./r07-rockchip-toolchain-009.md) | 工具链命令 | rockchip | 文件系统与掉电一致性：空间不足与扩容 | RK3566 工具链命令速查表：空间不足与扩容（RK3566（Orange Pi 3B / Zero 3） · R07-009） |
| [r07-rockchip-toolchain-010.md](./r07-rockchip-toolchain-010.md) | 工具链命令 | rockchip | Flash 读写与擦除：片选与总线共享 | RK3588/RK3588S 工具链命令速查表：片选与总线共享（RK3588（Rock 5B / Orange Pi 5） · R07-010） |
| [r07-rockchip-toolchain-011.md](./r07-rockchip-toolchain-011.md) | 工具链命令 | rockchip | EEPROM/NVS 配置存储：双备份 CRC 配置块 | RK3588/RK3588S 工具链命令速查表：双备份 CRC 配置块（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-011） |
| [r07-rockchip-toolchain-012.md](./r07-rockchip-toolchain-012.md) | 工具链命令 | rockchip | OTA/DFU/IAP 固件升级：防降级与版本号检查 | RK3568 工具链命令速查表：防降级与版本号检查（RK3568 EVB · R07-012） |
| [r07-rockchip-toolchain-013.md](./r07-rockchip-toolchain-013.md) | 工具链命令 | rockchip | 分区表与启动布局：分区表二进制校验 | RK3568 工具链命令速查表：分区表二进制校验（RK3568（Rock 3A / 泰山派） · R07-013） |
| [r07-rockchip-toolchain-014.md](./r07-rockchip-toolchain-014.md) | 工具链命令 | rockchip | 文件系统与掉电一致性：只读文件系统恢复 | RK3566 工具链命令速查表：只读文件系统恢复（RK3566（Orange Pi 3B / Zero 3） · R07-014） |
| [r07-rockchip-toolchain-015.md](./r07-rockchip-toolchain-015.md) | 工具链命令 | rockchip | Flash 读写与擦除：擦除时间与超时 | RK3588/RK3588S 工具链命令速查表：擦除时间与超时（RK3588（Rock 5B / Orange Pi 5） · R07-015） |
| [r07-rockchip-toolchain-016.md](./r07-rockchip-toolchain-016.md) | 工具链命令 | rockchip | EEPROM/NVS 配置存储：配置版本迁移 | RK3588/RK3588S 工具链命令速查表：配置版本迁移（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-016） |
| [r07-rockchip-toolchain-017.md](./r07-rockchip-toolchain-017.md) | 工具链命令 | rockchip | OTA/DFU/IAP 固件升级：升级前后配置保留 | RK3568 工具链命令速查表：升级前后配置保留（RK3568 EVB · R07-017） |
| [r07-rockchip-toolchain-018.md](./r07-rockchip-toolchain-018.md) | 工具链命令 | rockchip | 分区表与启动布局：分区标签命名 | RK3568 工具链命令速查表：分区标签命名（RK3568（Rock 3A / 泰山派） · R07-018） |
| [r07-rockchip-error-001.md](./r07-rockchip-error-001.md) | 错误码 | rockchip | 分区表与启动布局：分区标签命名 | RK3568 错误码速查表：分区标签命名（RK3568 EVB · R07-001） |
| [r07-rockchip-error-002.md](./r07-rockchip-error-002.md) | 错误码 | rockchip | 文件系统与掉电一致性：磨损均衡与块分配 | RK3568 错误码速查表：磨损均衡与块分配（RK3568（Rock 3A / 泰山派） · R07-002） |
| [r07-rockchip-error-003.md](./r07-rockchip-error-003.md) | 错误码 | rockchip | Flash 读写与擦除：容量识别与 0x9F 命令 | RK3566 错误码速查表：容量识别与 0x9F 命令（RK3566（Orange Pi 3B / Zero 3） · R07-003） |
| [r07-rockchip-error-004.md](./r07-rockchip-error-004.md) | 错误码 | rockchip | EEPROM/NVS 配置存储：配置版本迁移 | RK3588/RK3588S 错误码速查表：配置版本迁移（RK3588（Rock 5B / Orange Pi 5） · R07-004） |
| [r07-rockchip-error-005.md](./r07-rockchip-error-005.md) | 错误码 | rockchip | OTA/DFU/IAP 固件升级：升级前后配置保留 | RK3588/RK3588S 错误码速查表：升级前后配置保留（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-005） |
| [r07-rockchip-error-006.md](./r07-rockchip-error-006.md) | 错误码 | rockchip | 分区表与启动布局：分区容量计算 | RK3568 错误码速查表：分区容量计算（RK3568 EVB · R07-006） |
| [r07-rockchip-error-007.md](./r07-rockchip-error-007.md) | 错误码 | rockchip | 文件系统与掉电一致性：文件系统块大小 | RK3568 错误码速查表：文件系统块大小（RK3568（Rock 3A / 泰山派） · R07-007） |
| [r07-rockchip-error-008.md](./r07-rockchip-error-008.md) | 错误码 | rockchip | Flash 读写与擦除：页编程对齐边界 | RK3566 错误码速查表：页编程对齐边界（RK3566（Orange Pi 3B / Zero 3） · R07-008） |
| [r07-rockchip-error-009.md](./r07-rockchip-error-009.md) | 错误码 | rockchip | EEPROM/NVS 配置存储：写次数寿命预算 | RK3588/RK3588S 错误码速查表：写次数寿命预算（RK3588（Rock 5B / Orange Pi 5） · R07-009） |
| [r07-rockchip-error-010.md](./r07-rockchip-error-010.md) | 错误码 | rockchip | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | RK3588/RK3588S 错误码速查表：A/B 槽切换与回滚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-010） |
| [r07-rockchip-error-011.md](./r07-rockchip-error-011.md) | 错误码 | rockchip | 分区表与启动布局：OTA 分区最小尺寸 | RK3568 错误码速查表：OTA 分区最小尺寸（RK3568 EVB · R07-011） |
| [r07-rockchip-error-012.md](./r07-rockchip-error-012.md) | 错误码 | rockchip | 文件系统与掉电一致性：缓存与写回策略 | RK3568 错误码速查表：缓存与写回策略（RK3568（Rock 3A / 泰山派） · R07-012） |
| [r07-rockchip-error-013.md](./r07-rockchip-error-013.md) | 错误码 | rockchip | Flash 读写与擦除：BUSY 轮询与超时 | RK3566 错误码速查表：BUSY 轮询与超时（RK3566（Orange Pi 3B / Zero 3） · R07-013） |
| [r07-rockchip-api-001.md](./r07-rockchip-api-001.md) | API 对照 | rockchip | Flash 读写与擦除：Flash 寿命与数据保持 | RK3568 API 对照速查表：Flash 寿命与数据保持（RK3568（Rock 3A / 泰山派） · R07-001） |
| [r07-rockchip-api-002.md](./r07-rockchip-api-002.md) | API 对照 | rockchip | EEPROM/NVS 配置存储：配置区对齐与填充 | RK3566 API 对照速查表：配置区对齐与填充（RK3566（Orange Pi 3B / Zero 3） · R07-002） |
| [r07-rockchip-api-003.md](./r07-rockchip-api-003.md) | API 对照 | rockchip | OTA/DFU/IAP 固件升级：升级日志与上报 | RK3588/RK3588S API 对照速查表：升级日志与上报（RK3588（Rock 5B / Orange Pi 5） · R07-003） |
| [r07-rockchip-api-004.md](./r07-rockchip-api-004.md) | API 对照 | rockchip | 分区表与启动布局：FATFS 分区对齐 | RK3588/RK3588S API 对照速查表：FATFS 分区对齐（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-004） |
| [r07-rockchip-api-005.md](./r07-rockchip-api-005.md) | API 对照 | rockchip | 文件系统与掉电一致性：文件系统日志模式 | RK3568 API 对照速查表：文件系统日志模式（RK3568 EVB · R07-005） |
| [r07-rockchip-api-006.md](./r07-rockchip-api-006.md) | API 对照 | rockchip | Flash 读写与擦除：外部 Flash 供电与去耦 | RK3568 API 对照速查表：外部 Flash 供电与去耦（RK3568（Rock 3A / 泰山派） · R07-006） |
| [r07-rockchip-api-007.md](./r07-rockchip-api-007.md) | API 对照 | rockchip | EEPROM/NVS 配置存储：OTP/板卡 EEPROM 信息 | RK3566 API 对照速查表：OTP/板卡 EEPROM 信息（RK3566（Orange Pi 3B / Zero 3） · R07-007） |
| [r07-rockchip-api-008.md](./r07-rockchip-api-008.md) | API 对照 | rockchip | OTA/DFU/IAP 固件升级：分区表匹配校验 | RK3588/RK3588S API 对照速查表：分区表匹配校验（RK3588（Rock 5B / Orange Pi 5） · R07-008） |
| [r07-rockchip-api-009.md](./r07-rockchip-api-009.md) | API 对照 | rockchip | 分区表与启动布局：LittleFS 分区起点 | RK3588/RK3588S API 对照速查表：LittleFS 分区起点（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-009） |
| [r07-rockchip-api-010.md](./r07-rockchip-api-010.md) | API 对照 | rockchip | 文件系统与掉电一致性：镜像制作与烧录 | RK3568 API 对照速查表：镜像制作与烧录（RK3568 EVB · R07-010） |
| [r07-rockchip-api-011.md](./r07-rockchip-api-011.md) | API 对照 | rockchip | Flash 读写与擦除：SPI 模式 0/3 核对 | RK3568 API 对照速查表：SPI 模式 0/3 核对（RK3568（Rock 3A / 泰山派） · R07-011） |
| [r07-rockchip-api-012.md](./r07-rockchip-api-012.md) | API 对照 | rockchip | EEPROM/NVS 配置存储：RTC 备份寄存器 | RK3566 API 对照速查表：RTC 备份寄存器（RK3566（Orange Pi 3B / Zero 3） · R07-012） |
| [r07-rockchip-api-013.md](./r07-rockchip-api-013.md) | API 对照 | rockchip | OTA/DFU/IAP 固件升级：固件校验和与 SHA-256 | RK3588/RK3588S API 对照速查表：固件校验和与 SHA-256（RK3588（Rock 5B / Orange Pi 5） · R07-013） |
| [r07-rockchip-api-014.md](./r07-rockchip-api-014.md) | API 对照 | rockchip | 分区表与启动布局：eMMC GPT 分区 | RK3588/RK3588S API 对照速查表：eMMC GPT 分区（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-014） |
| [r07-rockchip-porting-001.md](./r07-rockchip-porting-001.md) | 移植/验证 | rockchip | OTA/DFU/IAP 固件升级：密文固件与解密 | RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——密文固件与解密（树莓派 5 → RK3566 · R07-001） |
| [r07-rockchip-porting-002.md](./r07-rockchip-porting-002.md) | 移植/验证 | rockchip | 分区表与启动布局：parameter.txt 分区 | RK3588/RK3588S 移植/验证速查表：从 STM32F4 迁到 RK3588/RK3588S——parameter.txt 分区（STM32F4 → RK3588/RK3588S · R07-002） |
| [r07-rockchip-porting-003.md](./r07-rockchip-porting-003.md) | 移植/验证 | rockchip | 文件系统与掉电一致性：分区格式化 | RK3588/RK3588S 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3588/RK3588S——分区格式化（Linux pinmux/设备树/工具 → RK3588/RK3588S · R07-003） |
| [r07-rockchip-porting-004.md](./r07-rockchip-porting-004.md) | 移植/验证 | rockchip | Flash 读写与擦除：量产烧录与校验 | RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——量产烧录与校验（STM32F4 → RK3568 · R07-004） |
| [r07-rockchip-porting-005.md](./r07-rockchip-porting-005.md) | 移植/验证 | rockchip | EEPROM/NVS 配置存储：配置回滚与默认值 | RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——配置回滚与默认值（STM32F4 → RK3568 · R07-005） |
| [r07-rockchip-porting-006.md](./r07-rockchip-porting-006.md) | 移植/验证 | rockchip | OTA/DFU/IAP 固件升级：升级失败自动回退 | RK3566 移植/验证速查表：从 STM32F4 迁到 RK3566——升级失败自动回退（STM32F4 → RK3566 · R07-006） |
| [r07-rockchip-porting-007.md](./r07-rockchip-porting-007.md) | 移植/验证 | rockchip | 分区表与启动布局：MTD 分区表 | RK3588/RK3588S 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3588/RK3588S——MTD 分区表（Linux pinmux/设备树/工具 → RK3588/RK3588S · R07-007） |
| [r07-rockchip-porting-008.md](./r07-rockchip-porting-008.md) | 移植/验证 | rockchip | 文件系统与掉电一致性：挂载点与 fstab | RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——挂载点与 fstab（全志 H3 → RK3588/RK3588S · R07-008） |
| [r07-rockchip-porting-009.md](./r07-rockchip-porting-009.md) | 移植/验证 | rockchip | Flash 读写与擦除：只读分区与写保护 | RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——只读分区与写保护（树莓派 5 → RK3568 · R07-009） |
| [r07-rockchip-porting-010.md](./r07-rockchip-porting-010.md) | 移植/验证 | rockchip | EEPROM/NVS 配置存储：只读配置与校准表 | RK3568 移植/验证速查表：从 BeagleBone Black 迁到 RK3568——只读配置与校准表（BeagleBone Black → RK3568 · R07-010） |
| [r07-rockchip-porting-011.md](./r07-rockchip-porting-011.md) | 移植/验证 | rockchip | OTA/DFU/IAP 固件升级：出厂恢复分区 | RK3566 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3566——出厂恢复分区（Linux pinmux/设备树/工具 → RK3566 · R07-011） |
| [r07-rpi-pinout-001.md](./r07-rpi-pinout-001.md) | 引脚映射 | rpi | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 树莓派 5 引脚映射速查表：SPI NOR 读 JEDEC ID（Raspberry Pi 5 (8GB) · R07-001） |
| [r07-rpi-pinout-002.md](./r07-rpi-pinout-002.md) | 引脚映射 | rpi | EEPROM/NVS 配置存储：板载/外置 EEPROM 页写 | 树莓派 4B/CM4 引脚映射速查表：板载/外置 EEPROM 页写（Raspberry Pi 4B · R07-002） |
| [r07-rpi-pinout-003.md](./r07-rpi-pinout-003.md) | 引脚映射 | rpi | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 树莓派 3B+ 引脚映射速查表：A/B 双分区 OTA（Raspberry Pi 3B+ · R07-003） |
| [r07-rpi-pinout-004.md](./r07-rpi-pinout-004.md) | 引脚映射 | rpi | 分区表与启动布局：GPT 分区表与 fstab | 树莓派 Zero 2 W 引脚映射速查表：GPT 分区表与 fstab（Raspberry Pi Zero 2 W · R07-004） |
| [r07-rpi-pinout-005.md](./r07-rpi-pinout-005.md) | 引脚映射 | rpi | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 树莓派 4B/CM4 引脚映射速查表：LittleFS 挂载与恢复（Raspberry Pi CM4 · R07-005） |
| [r07-rpi-pinout-006.md](./r07-rpi-pinout-006.md) | 引脚映射 | rpi | Flash 读写与擦除：SPI NOR 模式与时序 | 树莓派 5 引脚映射速查表：SPI NOR 模式与时序（Raspberry Pi 5 (8GB) · R07-006） |
| [r07-rpi-pinout-007.md](./r07-rpi-pinout-007.md) | 引脚映射 | rpi | EEPROM/NVS 配置存储：ACK 轮询与超时 | 树莓派 4B/CM4 引脚映射速查表：ACK 轮询与超时（Raspberry Pi 4B · R07-007） |
| [r07-rpi-pinout-008.md](./r07-rpi-pinout-008.md) | 引脚映射 | rpi | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 树莓派 3B+ 引脚映射速查表：OTA 回滚与确认标志（Raspberry Pi 3B+ · R07-008） |
| [r07-rpi-pinout-009.md](./r07-rpi-pinout-009.md) | 引脚映射 | rpi | 分区表与启动布局：boot/rootfs/userdata 分区 | 树莓派 Zero 2 W 引脚映射速查表：boot/rootfs/userdata 分区（Raspberry Pi Zero 2 W · R07-009） |
| [r07-rpi-pinout-010.md](./r07-rpi-pinout-010.md) | 引脚映射 | rpi | 文件系统与掉电一致性：ext4 迁移与只读根文件系统 | 树莓派 4B/CM4 引脚映射速查表：ext4 迁移与只读根文件系统（Raspberry Pi CM4 · R07-010） |
| [r07-rpi-pinout-011.md](./r07-rpi-pinout-011.md) | 引脚映射 | rpi | Flash 读写与擦除：擦除粒度与页编程 | 树莓派 5 引脚映射速查表：擦除粒度与页编程（Raspberry Pi 5 (8GB) · R07-011） |
| [r07-rpi-pinout-012.md](./r07-rpi-pinout-012.md) | 引脚映射 | rpi | EEPROM/NVS 配置存储：WP 写保护引脚 | 树莓派 4B/CM4 引脚映射速查表：WP 写保护引脚（Raspberry Pi 4B · R07-012） |
| [r07-rpi-pinout-013.md](./r07-rpi-pinout-013.md) | 引脚映射 | rpi | OTA/DFU/IAP 固件升级：固件签名验证 | 树莓派 3B+ 引脚映射速查表：固件签名验证（Raspberry Pi 3B+ · R07-013） |
| [r07-rpi-pinout-014.md](./r07-rpi-pinout-014.md) | 引脚映射 | rpi | 分区表与启动布局：boot 分区与内核/DTB | 树莓派 Zero 2 W 引脚映射速查表：boot 分区与内核/DTB（Raspberry Pi Zero 2 W · R07-014） |
| [r07-rpi-pinout-015.md](./r07-rpi-pinout-015.md) | 引脚映射 | rpi | 文件系统与掉电一致性：FAT32 /boot/firmware 挂载 | 树莓派 4B/CM4 引脚映射速查表：FAT32 /boot/firmware 挂载（Raspberry Pi CM4 · R07-015） |
| [r07-rpi-pinout-016.md](./r07-rpi-pinout-016.md) | 引脚映射 | rpi | Flash 读写与擦除：写保护与状态寄存器 | 树莓派 5 引脚映射速查表：写保护与状态寄存器（Raspberry Pi 5 (8GB) · R07-016） |
| [r07-rpi-pinout-017.md](./r07-rpi-pinout-017.md) | 引脚映射 | rpi | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 树莓派 4B/CM4 引脚映射速查表：I2C 地址偏移与 A2-A0（Raspberry Pi 4B · R07-017） |
| [r07-rpi-pinout-018.md](./r07-rpi-pinout-018.md) | 引脚映射 | rpi | OTA/DFU/IAP 固件升级：USB DFU 升级 | 树莓派 3B+ 引脚映射速查表：USB DFU 升级（Raspberry Pi 3B+ · R07-018） |
| [r07-rpi-pinout-019.md](./r07-rpi-pinout-019.md) | 引脚映射 | rpi | 分区表与启动布局：A/B rootfs 启动槽 | 树莓派 Zero 2 W 引脚映射速查表：A/B rootfs 启动槽（Raspberry Pi Zero 2 W · R07-019） |
| [r07-rpi-pinout-020.md](./r07-rpi-pinout-020.md) | 引脚映射 | rpi | 文件系统与掉电一致性：ext4 根文件系统 | 树莓派 4B/CM4 引脚映射速查表：ext4 根文件系统（Raspberry Pi CM4 · R07-020） |
| [r07-rpi-pinout-021.md](./r07-rpi-pinout-021.md) | 引脚映射 | rpi | Flash 读写与擦除：XIP 与内存映射 | 树莓派 5 引脚映射速查表：XIP 与内存映射（Raspberry Pi 5 (8GB) · R07-021） |
| [r07-rpi-pinout-022.md](./r07-rpi-pinout-022.md) | 引脚映射 | rpi | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 树莓派 4B/CM4 引脚映射速查表：U-Boot 环境变量与 fw_env（Raspberry Pi 4B · R07-022） |
| [r07-rpi-pinout-023.md](./r07-rpi-pinout-023.md) | 引脚映射 | rpi | OTA/DFU/IAP 固件升级：UART IAP 升级 | 树莓派 3B+ 引脚映射速查表：UART IAP 升级（Raspberry Pi 3B+ · R07-023） |
| [r07-rpi-pinout-024.md](./r07-rpi-pinout-024.md) | 引脚映射 | rpi | 分区表与启动布局：A/B 应用分区 | 树莓派 Zero 2 W 引脚映射速查表：A/B 应用分区（Raspberry Pi Zero 2 W · R07-024） |
| [r07-rpi-pinout-025.md](./r07-rpi-pinout-025.md) | 引脚映射 | rpi | 文件系统与掉电一致性：UBIFS 与 UBI 卷 | 树莓派 4B/CM4 引脚映射速查表：UBIFS 与 UBI 卷（Raspberry Pi CM4 · R07-025） |
| [r07-rpi-pinout-026.md](./r07-rpi-pinout-026.md) | 引脚映射 | rpi | Flash 读写与擦除：eMMC 加密与只读 rootfs | 树莓派 5 引脚映射速查表：eMMC 加密与只读 rootfs（Raspberry Pi 5 (8GB) · R07-026） |
| [r07-rpi-pinout-027.md](./r07-rpi-pinout-027.md) | 引脚映射 | rpi | EEPROM/NVS 配置存储：env 分区冗余与恢复 | 树莓派 4B/CM4 引脚映射速查表：env 分区冗余与恢复（Raspberry Pi 4B · R07-027） |
| [r07-rpi-pinout-028.md](./r07-rpi-pinout-028.md) | 引脚映射 | rpi | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | 树莓派 3B+ 引脚映射速查表：A/B rootfs 启动槽（Raspberry Pi 3B+ · R07-028） |
| [r07-rpi-pinout-029.md](./r07-rpi-pinout-029.md) | 引脚映射 | rpi | 分区表与启动布局：存储数据分区 | 树莓派 Zero 2 W 引脚映射速查表：存储数据分区（Raspberry Pi Zero 2 W · R07-029） |
| [r07-rpi-pinout-030.md](./r07-rpi-pinout-030.md) | 引脚映射 | rpi | 文件系统与掉电一致性：fsync 与原子 rename | 树莓派 4B/CM4 引脚映射速查表：fsync 与原子 rename（Raspberry Pi CM4 · R07-030） |
| [r07-rpi-pinout-031.md](./r07-rpi-pinout-031.md) | 引脚映射 | rpi | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 树莓派 5 引脚映射速查表：A/B 槽切换与回滚与回滚（Raspberry Pi 5 (8GB) · R07-031） |
| [r07-rpi-pinout-032.md](./r07-rpi-pinout-032.md) | 引脚映射 | rpi | EEPROM/NVS 配置存储：启动计数与升级状态记录 | 树莓派 4B/CM4 引脚映射速查表：启动计数与升级状态记录（Raspberry Pi 4B · R07-032） |
| [r07-rpi-pinout-033.md](./r07-rpi-pinout-033.md) | 引脚映射 | rpi | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 树莓派 3B+ 引脚映射速查表：整盘镜像 dd 烧录（Raspberry Pi 3B+ · R07-033） |
| [r07-rpi-periph-001.md](./r07-rpi-periph-001.md) | 外设/寄存器 | rpi | OTA/DFU/IAP 固件升级：USB DFU 升级 | 树莓派 4B/CM4 外设/寄存器速查表：USB DFU 升级（Raspberry Pi 4B · R07-001） |
| [r07-rpi-periph-002.md](./r07-rpi-periph-002.md) | 外设/寄存器 | rpi | 分区表与启动布局：A/B rootfs 启动槽 | 树莓派 3B+ 外设/寄存器速查表：A/B rootfs 启动槽（Raspberry Pi 3B+ · R07-002） |
| [r07-rpi-periph-003.md](./r07-rpi-periph-003.md) | 外设/寄存器 | rpi | 文件系统与掉电一致性：ext4 根文件系统 | 树莓派 Zero 2 W 外设/寄存器速查表：ext4 根文件系统（Raspberry Pi Zero 2 W · R07-003） |
| [r07-rpi-periph-004.md](./r07-rpi-periph-004.md) | 外设/寄存器 | rpi | Flash 读写与擦除：写保护与状态寄存器 | 树莓派 4B/CM4 外设/寄存器速查表：写保护与状态寄存器（Raspberry Pi CM4 · R07-004） |
| [r07-rpi-periph-005.md](./r07-rpi-periph-005.md) | 外设/寄存器 | rpi | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 树莓派 5 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Raspberry Pi 5 (8GB) · R07-005） |
| [r07-rpi-periph-006.md](./r07-rpi-periph-006.md) | 外设/寄存器 | rpi | OTA/DFU/IAP 固件升级：UART IAP 升级 | 树莓派 4B/CM4 外设/寄存器速查表：UART IAP 升级（Raspberry Pi 4B · R07-006） |
| [r07-rpi-periph-007.md](./r07-rpi-periph-007.md) | 外设/寄存器 | rpi | 分区表与启动布局：A/B 应用分区 | 树莓派 3B+ 外设/寄存器速查表：A/B 应用分区（Raspberry Pi 3B+ · R07-007） |
| [r07-rpi-periph-008.md](./r07-rpi-periph-008.md) | 外设/寄存器 | rpi | 文件系统与掉电一致性：UBIFS 与 UBI 卷 | 树莓派 Zero 2 W 外设/寄存器速查表：UBIFS 与 UBI 卷（Raspberry Pi Zero 2 W · R07-008） |
| [r07-rpi-periph-009.md](./r07-rpi-periph-009.md) | 外设/寄存器 | rpi | Flash 读写与擦除：XIP 与内存映射 | 树莓派 4B/CM4 外设/寄存器速查表：XIP 与内存映射（Raspberry Pi CM4 · R07-009） |
| [r07-rpi-periph-010.md](./r07-rpi-periph-010.md) | 外设/寄存器 | rpi | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 树莓派 5 外设/寄存器速查表：U-Boot 环境变量与 fw_env（Raspberry Pi 5 (8GB) · R07-010） |
| [r07-rpi-periph-011.md](./r07-rpi-periph-011.md) | 外设/寄存器 | rpi | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | 树莓派 4B/CM4 外设/寄存器速查表：A/B rootfs 启动槽（Raspberry Pi 4B · R07-011） |
| [r07-rpi-periph-012.md](./r07-rpi-periph-012.md) | 外设/寄存器 | rpi | 分区表与启动布局：存储数据分区 | 树莓派 3B+ 外设/寄存器速查表：存储数据分区（Raspberry Pi 3B+ · R07-012） |
| [r07-rpi-periph-013.md](./r07-rpi-periph-013.md) | 外设/寄存器 | rpi | 文件系统与掉电一致性：fsync 与原子 rename | 树莓派 Zero 2 W 外设/寄存器速查表：fsync 与原子 rename（Raspberry Pi Zero 2 W · R07-013） |
| [r07-rpi-periph-014.md](./r07-rpi-periph-014.md) | 外设/寄存器 | rpi | Flash 读写与擦除：eMMC 加密与只读 rootfs | 树莓派 4B/CM4 外设/寄存器速查表：eMMC 加密与只读 rootfs（Raspberry Pi CM4 · R07-014） |
| [r07-rpi-periph-015.md](./r07-rpi-periph-015.md) | 外设/寄存器 | rpi | EEPROM/NVS 配置存储：env 分区冗余与恢复 | 树莓派 5 外设/寄存器速查表：env 分区冗余与恢复（Raspberry Pi 5 (8GB) · R07-015） |
| [r07-rpi-periph-016.md](./r07-rpi-periph-016.md) | 外设/寄存器 | rpi | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 树莓派 4B/CM4 外设/寄存器速查表：整盘镜像 dd 烧录（Raspberry Pi 4B · R07-016） |
| [r07-rpi-periph-017.md](./r07-rpi-periph-017.md) | 外设/寄存器 | rpi | 分区表与启动布局：链接脚本与 Flash 偏移 | 树莓派 3B+ 外设/寄存器速查表：链接脚本与 Flash 偏移（Raspberry Pi 3B+ · R07-017） |
| [r07-rpi-periph-018.md](./r07-rpi-periph-018.md) | 外设/寄存器 | rpi | 文件系统与掉电一致性：临时文件写后替换 | 树莓派 Zero 2 W 外设/寄存器速查表：临时文件写后替换（Raspberry Pi Zero 2 W · R07-018） |
| [r07-rpi-periph-019.md](./r07-rpi-periph-019.md) | 外设/寄存器 | rpi | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 树莓派 4B/CM4 外设/寄存器速查表：A/B 槽切换与回滚与回滚（Raspberry Pi CM4 · R07-019） |
| [r07-rpi-periph-020.md](./r07-rpi-periph-020.md) | 外设/寄存器 | rpi | EEPROM/NVS 配置存储：启动计数与升级状态记录 | 树莓派 5 外设/寄存器速查表：启动计数与升级状态记录（Raspberry Pi 5 (8GB) · R07-020） |
| [r07-rpi-periph-021.md](./r07-rpi-periph-021.md) | 外设/寄存器 | rpi | OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA | 树莓派 4B/CM4 外设/寄存器速查表：rauc/swupdate 网络 OTA（Raspberry Pi 4B · R07-021） |
| [r07-rpi-periph-022.md](./r07-rpi-periph-022.md) | 外设/寄存器 | rpi | 分区表与启动布局：Bootloader 保留区 | 树莓派 3B+ 外设/寄存器速查表：Bootloader 保留区（Raspberry Pi 3B+ · R07-022） |
| [r07-rpi-periph-023.md](./r07-rpi-periph-023.md) | 外设/寄存器 | rpi | 文件系统与掉电一致性：目录项与掉电恢复 | 树莓派 Zero 2 W 外设/寄存器速查表：目录项与掉电恢复（Raspberry Pi Zero 2 W · R07-023） |
| [r07-rpi-periph-024.md](./r07-rpi-periph-024.md) | 外设/寄存器 | rpi | Flash 读写与擦除：坏块与寿命管理 | 树莓派 4B/CM4 外设/寄存器速查表：坏块与寿命管理（Raspberry Pi CM4 · R07-024） |
| [r07-rpi-wiring-001.md](./r07-rpi-wiring-001.md) | 模块接线 | rpi | 文件系统与掉电一致性：临时文件写后替换 | 树莓派 3B+ 模块接线速查表：临时文件写后替换（Raspberry Pi 3B+ · R07-001） |
| [r07-rpi-wiring-002.md](./r07-rpi-wiring-002.md) | 模块接线 | rpi | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 树莓派 Zero 2 W 模块接线速查表：A/B 槽切换与回滚与回滚（Raspberry Pi Zero 2 W · R07-002） |
| [r07-rpi-wiring-003.md](./r07-rpi-wiring-003.md) | 模块接线 | rpi | EEPROM/NVS 配置存储：启动计数与升级状态记录 | 树莓派 4B/CM4 模块接线速查表：启动计数与升级状态记录（Raspberry Pi CM4 · R07-003） |
| [r07-rpi-wiring-004.md](./r07-rpi-wiring-004.md) | 模块接线 | rpi | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 树莓派 5 模块接线速查表：整盘镜像 dd 烧录（Raspberry Pi 5 (8GB) · R07-004） |
| [r07-rpi-wiring-005.md](./r07-rpi-wiring-005.md) | 模块接线 | rpi | 分区表与启动布局：链接脚本与 Flash 偏移 | 树莓派 4B/CM4 模块接线速查表：链接脚本与 Flash 偏移（Raspberry Pi 4B · R07-005） |
| [r07-rpi-wiring-006.md](./r07-rpi-wiring-006.md) | 模块接线 | rpi | 文件系统与掉电一致性：目录项与掉电恢复 | 树莓派 3B+ 模块接线速查表：目录项与掉电恢复（Raspberry Pi 3B+ · R07-006） |
| [r07-rpi-wiring-007.md](./r07-rpi-wiring-007.md) | 模块接线 | rpi | Flash 读写与擦除：坏块与寿命管理 | 树莓派 Zero 2 W 模块接线速查表：坏块与寿命管理（Raspberry Pi Zero 2 W · R07-007） |
| [r07-rpi-wiring-008.md](./r07-rpi-wiring-008.md) | 模块接线 | rpi | EEPROM/NVS 配置存储：系统配置与 /etc 持久化 | 树莓派 4B/CM4 模块接线速查表：系统配置与 /etc 持久化（Raspberry Pi CM4 · R07-008） |
| [r07-rpi-wiring-009.md](./r07-rpi-wiring-009.md) | 模块接线 | rpi | OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA | 树莓派 5 模块接线速查表：rauc/swupdate 网络 OTA（Raspberry Pi 5 (8GB) · R07-009） |
| [r07-rpi-wiring-010.md](./r07-rpi-wiring-010.md) | 模块接线 | rpi | 分区表与启动布局：Bootloader 保留区 | 树莓派 4B/CM4 模块接线速查表：Bootloader 保留区（Raspberry Pi 4B · R07-010） |
| [r07-rpi-wiring-011.md](./r07-rpi-wiring-011.md) | 模块接线 | rpi | 文件系统与掉电一致性：文件系统检查 fsck | 树莓派 3B+ 模块接线速查表：文件系统检查 fsck（Raspberry Pi 3B+ · R07-011） |
| [r07-rpi-wiring-012.md](./r07-rpi-wiring-012.md) | 模块接线 | rpi | Flash 读写与擦除：写放大与磨损均衡 | 树莓派 Zero 2 W 模块接线速查表：写放大与磨损均衡（Raspberry Pi Zero 2 W · R07-012） |
| [r07-rpi-wiring-013.md](./r07-rpi-wiring-013.md) | 模块接线 | rpi | EEPROM/NVS 配置存储：EEPROM 模拟双页 | 树莓派 4B/CM4 模块接线速查表：EEPROM 模拟双页（Raspberry Pi CM4 · R07-013） |
| [r07-rpi-wiring-014.md](./r07-rpi-wiring-014.md) | 模块接线 | rpi | OTA/DFU/IAP 固件升级：差分包与压缩升级 | 树莓派 5 模块接线速查表：差分包与压缩升级（Raspberry Pi 5 (8GB) · R07-014） |
| [r07-rpi-wiring-015.md](./r07-rpi-wiring-015.md) | 模块接线 | rpi | 分区表与启动布局：向量表重定位偏移 | 树莓派 4B/CM4 模块接线速查表：向量表重定位偏移（Raspberry Pi 4B · R07-015） |
| [r07-rpi-wiring-016.md](./r07-rpi-wiring-016.md) | 模块接线 | rpi | 文件系统与掉电一致性：挂载失败排查 | 树莓派 3B+ 模块接线速查表：挂载失败排查（Raspberry Pi 3B+ · R07-016） |
| [r07-rpi-toolchain-001.md](./r07-rpi-toolchain-001.md) | 工具链命令 | rpi | EEPROM/NVS 配置存储：eMMC/EEPROM 原子写 | 树莓派 Zero 2 W 工具链命令速查表：eMMC/EEPROM 原子写（Raspberry Pi Zero 2 W · R07-001） |
| [r07-rpi-toolchain-002.md](./r07-rpi-toolchain-002.md) | 工具链命令 | rpi | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 树莓派 4B/CM4 工具链命令速查表：Bootloader 自身升级（Raspberry Pi CM4 · R07-002） |
| [r07-rpi-toolchain-003.md](./r07-rpi-toolchain-003.md) | 工具链命令 | rpi | 分区表与启动布局：参数页双备份 | 树莓派 5 工具链命令速查表：参数页双备份（Raspberry Pi 5 (8GB) · R07-003） |
| [r07-rpi-toolchain-004.md](./r07-rpi-toolchain-004.md) | 工具链命令 | rpi | 文件系统与掉电一致性：挂载失败排查 | 树莓派 4B/CM4 工具链命令速查表：挂载失败排查（Raspberry Pi 4B · R07-004） |
| [r07-rpi-toolchain-005.md](./r07-rpi-toolchain-005.md) | 工具链命令 | rpi | Flash 读写与擦除：SPI 时序与上拉 | 树莓派 3B+ 工具链命令速查表：SPI 时序与上拉（Raspberry Pi 3B+ · R07-005） |
| [r07-rpi-toolchain-006.md](./r07-rpi-toolchain-006.md) | 工具链命令 | rpi | EEPROM/NVS 配置存储：掉电配置原子写 | 树莓派 Zero 2 W 工具链命令速查表：掉电配置原子写（Raspberry Pi Zero 2 W · R07-006） |
| [r07-rpi-toolchain-007.md](./r07-rpi-toolchain-007.md) | 工具链命令 | rpi | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 树莓派 4B/CM4 工具链命令速查表：升级状态机与断电恢复（Raspberry Pi CM4 · R07-007） |
| [r07-rpi-toolchain-008.md](./r07-rpi-toolchain-008.md) | 工具链命令 | rpi | 分区表与启动布局：扇区与分区边界对齐 | 树莓派 5 工具链命令速查表：扇区与分区边界对齐（Raspberry Pi 5 (8GB) · R07-008） |
| [r07-rpi-toolchain-009.md](./r07-rpi-toolchain-009.md) | 工具链命令 | rpi | 文件系统与掉电一致性：空间不足与扩容 | 树莓派 4B/CM4 工具链命令速查表：空间不足与扩容（Raspberry Pi 4B · R07-009） |
| [r07-rpi-toolchain-010.md](./r07-rpi-toolchain-010.md) | 工具链命令 | rpi | Flash 读写与擦除：片选与总线共享 | 树莓派 3B+ 工具链命令速查表：片选与总线共享（Raspberry Pi 3B+ · R07-010） |
| [r07-rpi-toolchain-011.md](./r07-rpi-toolchain-011.md) | 工具链命令 | rpi | EEPROM/NVS 配置存储：双备份 CRC 配置块 | 树莓派 Zero 2 W 工具链命令速查表：双备份 CRC 配置块（Raspberry Pi Zero 2 W · R07-011） |
| [r07-rpi-toolchain-012.md](./r07-rpi-toolchain-012.md) | 工具链命令 | rpi | OTA/DFU/IAP 固件升级：防降级与版本号检查 | 树莓派 4B/CM4 工具链命令速查表：防降级与版本号检查（Raspberry Pi CM4 · R07-012） |
| [r07-rpi-toolchain-013.md](./r07-rpi-toolchain-013.md) | 工具链命令 | rpi | 分区表与启动布局：分区表二进制校验 | 树莓派 5 工具链命令速查表：分区表二进制校验（Raspberry Pi 5 (8GB) · R07-013） |
| [r07-rpi-toolchain-014.md](./r07-rpi-toolchain-014.md) | 工具链命令 | rpi | 文件系统与掉电一致性：只读文件系统恢复 | 树莓派 4B/CM4 工具链命令速查表：只读文件系统恢复（Raspberry Pi 4B · R07-014） |
| [r07-rpi-toolchain-015.md](./r07-rpi-toolchain-015.md) | 工具链命令 | rpi | Flash 读写与擦除：擦除时间与超时 | 树莓派 3B+ 工具链命令速查表：擦除时间与超时（Raspberry Pi 3B+ · R07-015） |
| [r07-rpi-toolchain-016.md](./r07-rpi-toolchain-016.md) | 工具链命令 | rpi | EEPROM/NVS 配置存储：配置版本迁移 | 树莓派 Zero 2 W 工具链命令速查表：配置版本迁移（Raspberry Pi Zero 2 W · R07-016） |
| [r07-rpi-toolchain-017.md](./r07-rpi-toolchain-017.md) | 工具链命令 | rpi | OTA/DFU/IAP 固件升级：升级前后配置保留 | 树莓派 4B/CM4 工具链命令速查表：升级前后配置保留（Raspberry Pi CM4 · R07-017） |
| [r07-rpi-toolchain-018.md](./r07-rpi-toolchain-018.md) | 工具链命令 | rpi | 分区表与启动布局：分区标签命名 | 树莓派 5 工具链命令速查表：分区标签命名（Raspberry Pi 5 (8GB) · R07-018） |
| [r07-rpi-toolchain-019.md](./r07-rpi-toolchain-019.md) | 工具链命令 | rpi | 文件系统与掉电一致性：磨损均衡与块分配 | 树莓派 4B/CM4 工具链命令速查表：磨损均衡与块分配（Raspberry Pi 4B · R07-019） |
| [r07-rpi-toolchain-020.md](./r07-rpi-toolchain-020.md) | 工具链命令 | rpi | Flash 读写与擦除：容量识别与 0x9F 命令 | 树莓派 3B+ 工具链命令速查表：容量识别与 0x9F 命令（Raspberry Pi 3B+ · R07-020） |
| [r07-rpi-toolchain-021.md](./r07-rpi-toolchain-021.md) | 工具链命令 | rpi | EEPROM/NVS 配置存储：写次数寿命预算 | 树莓派 Zero 2 W 工具链命令速查表：写次数寿命预算（Raspberry Pi Zero 2 W · R07-021） |
| [r07-rpi-toolchain-022.md](./r07-rpi-toolchain-022.md) | 工具链命令 | rpi | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | 树莓派 4B/CM4 工具链命令速查表：A/B 槽切换与回滚（Raspberry Pi CM4 · R07-022） |
| [r07-rpi-toolchain-023.md](./r07-rpi-toolchain-023.md) | 工具链命令 | rpi | 分区表与启动布局：分区容量计算 | 树莓派 5 工具链命令速查表：分区容量计算（Raspberry Pi 5 (8GB) · R07-023） |
| [r07-rpi-toolchain-024.md](./r07-rpi-toolchain-024.md) | 工具链命令 | rpi | 文件系统与掉电一致性：文件系统块大小 | 树莓派 4B/CM4 工具链命令速查表：文件系统块大小（Raspberry Pi 4B · R07-024） |
| [r07-rpi-error-001.md](./r07-rpi-error-001.md) | 错误码 | rpi | 分区表与启动布局：分区标签命名 | 树莓派 4B/CM4 错误码速查表：分区标签命名（Raspberry Pi CM4 · R07-001） |
| [r07-rpi-error-002.md](./r07-rpi-error-002.md) | 错误码 | rpi | 文件系统与掉电一致性：磨损均衡与块分配 | 树莓派 5 错误码速查表：磨损均衡与块分配（Raspberry Pi 5 (8GB) · R07-002） |
| [r07-rpi-error-003.md](./r07-rpi-error-003.md) | 错误码 | rpi | Flash 读写与擦除：容量识别与 0x9F 命令 | 树莓派 4B/CM4 错误码速查表：容量识别与 0x9F 命令（Raspberry Pi 4B · R07-003） |
| [r07-rpi-error-004.md](./r07-rpi-error-004.md) | 错误码 | rpi | EEPROM/NVS 配置存储：配置版本迁移 | 树莓派 3B+ 错误码速查表：配置版本迁移（Raspberry Pi 3B+ · R07-004） |
| [r07-rpi-error-005.md](./r07-rpi-error-005.md) | 错误码 | rpi | OTA/DFU/IAP 固件升级：升级前后配置保留 | 树莓派 Zero 2 W 错误码速查表：升级前后配置保留（Raspberry Pi Zero 2 W · R07-005） |
| [r07-rpi-error-006.md](./r07-rpi-error-006.md) | 错误码 | rpi | 分区表与启动布局：分区容量计算 | 树莓派 4B/CM4 错误码速查表：分区容量计算（Raspberry Pi CM4 · R07-006） |
| [r07-rpi-error-007.md](./r07-rpi-error-007.md) | 错误码 | rpi | 文件系统与掉电一致性：文件系统块大小 | 树莓派 5 错误码速查表：文件系统块大小（Raspberry Pi 5 (8GB) · R07-007） |
| [r07-rpi-error-008.md](./r07-rpi-error-008.md) | 错误码 | rpi | Flash 读写与擦除：页编程对齐边界 | 树莓派 4B/CM4 错误码速查表：页编程对齐边界（Raspberry Pi 4B · R07-008） |
| [r07-rpi-error-009.md](./r07-rpi-error-009.md) | 错误码 | rpi | EEPROM/NVS 配置存储：写次数寿命预算 | 树莓派 3B+ 错误码速查表：写次数寿命预算（Raspberry Pi 3B+ · R07-009） |
| [r07-rpi-error-010.md](./r07-rpi-error-010.md) | 错误码 | rpi | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | 树莓派 Zero 2 W 错误码速查表：A/B 槽切换与回滚（Raspberry Pi Zero 2 W · R07-010） |
| [r07-rpi-error-011.md](./r07-rpi-error-011.md) | 错误码 | rpi | 分区表与启动布局：OTA 分区最小尺寸 | 树莓派 4B/CM4 错误码速查表：OTA 分区最小尺寸（Raspberry Pi CM4 · R07-011） |
| [r07-rpi-error-012.md](./r07-rpi-error-012.md) | 错误码 | rpi | 文件系统与掉电一致性：缓存与写回策略 | 树莓派 5 错误码速查表：缓存与写回策略（Raspberry Pi 5 (8GB) · R07-012） |
| [r07-rpi-error-013.md](./r07-rpi-error-013.md) | 错误码 | rpi | Flash 读写与擦除：BUSY 轮询与超时 | 树莓派 4B/CM4 错误码速查表：BUSY 轮询与超时（Raspberry Pi 4B · R07-013） |
| [r07-rpi-error-014.md](./r07-rpi-error-014.md) | 错误码 | rpi | EEPROM/NVS 配置存储：I2C 上拉与波形 | 树莓派 3B+ 错误码速查表：I2C 上拉与波形（Raspberry Pi 3B+ · R07-014） |
| [r07-rpi-error-015.md](./r07-rpi-error-015.md) | 错误码 | rpi | OTA/DFU/IAP 固件升级：升级超时与重试 | 树莓派 Zero 2 W 错误码速查表：升级超时与重试（Raspberry Pi Zero 2 W · R07-015） |
| [r07-rpi-error-016.md](./r07-rpi-error-016.md) | 错误码 | rpi | 分区表与启动布局：FATFS 分区对齐 | 树莓派 4B/CM4 错误码速查表：FATFS 分区对齐（Raspberry Pi CM4 · R07-016） |
| [r07-rpi-error-017.md](./r07-rpi-error-017.md) | 错误码 | rpi | 文件系统与掉电一致性：文件系统日志模式 | 树莓派 5 错误码速查表：文件系统日志模式（Raspberry Pi 5 (8GB) · R07-017） |
| [r07-rpi-error-018.md](./r07-rpi-error-018.md) | 错误码 | rpi | Flash 读写与擦除：Flash 寿命与数据保持 | 树莓派 4B/CM4 错误码速查表：Flash 寿命与数据保持（Raspberry Pi 4B · R07-018） |
| [r07-rpi-api-001.md](./r07-rpi-api-001.md) | API 对照 | rpi | Flash 读写与擦除：Flash 寿命与数据保持 | 树莓派 5 API 对照速查表：Flash 寿命与数据保持（Raspberry Pi 5 (8GB) · R07-001） |
| [r07-rpi-api-002.md](./r07-rpi-api-002.md) | API 对照 | rpi | EEPROM/NVS 配置存储：配置区对齐与填充 | 树莓派 4B/CM4 API 对照速查表：配置区对齐与填充（Raspberry Pi 4B · R07-002） |
| [r07-rpi-api-003.md](./r07-rpi-api-003.md) | API 对照 | rpi | OTA/DFU/IAP 固件升级：升级日志与上报 | 树莓派 3B+ API 对照速查表：升级日志与上报（Raspberry Pi 3B+ · R07-003） |
| [r07-rpi-api-004.md](./r07-rpi-api-004.md) | API 对照 | rpi | 分区表与启动布局：FATFS 分区对齐 | 树莓派 Zero 2 W API 对照速查表：FATFS 分区对齐（Raspberry Pi Zero 2 W · R07-004） |
| [r07-rpi-api-005.md](./r07-rpi-api-005.md) | API 对照 | rpi | 文件系统与掉电一致性：文件系统日志模式 | 树莓派 4B/CM4 API 对照速查表：文件系统日志模式（Raspberry Pi CM4 · R07-005） |
| [r07-rpi-api-006.md](./r07-rpi-api-006.md) | API 对照 | rpi | Flash 读写与擦除：外部 Flash 供电与去耦 | 树莓派 5 API 对照速查表：外部 Flash 供电与去耦（Raspberry Pi 5 (8GB) · R07-006） |
| [r07-rpi-api-007.md](./r07-rpi-api-007.md) | API 对照 | rpi | EEPROM/NVS 配置存储：OTP/板卡 EEPROM 信息 | 树莓派 4B/CM4 API 对照速查表：OTP/板卡 EEPROM 信息（Raspberry Pi 4B · R07-007） |
| [r07-rpi-api-008.md](./r07-rpi-api-008.md) | API 对照 | rpi | OTA/DFU/IAP 固件升级：分区表匹配校验 | 树莓派 3B+ API 对照速查表：分区表匹配校验（Raspberry Pi 3B+ · R07-008） |
| [r07-rpi-api-009.md](./r07-rpi-api-009.md) | API 对照 | rpi | 分区表与启动布局：LittleFS 分区起点 | 树莓派 Zero 2 W API 对照速查表：LittleFS 分区起点（Raspberry Pi Zero 2 W · R07-009） |
| [r07-rpi-api-010.md](./r07-rpi-api-010.md) | API 对照 | rpi | 文件系统与掉电一致性：镜像制作与烧录 | 树莓派 4B/CM4 API 对照速查表：镜像制作与烧录（Raspberry Pi CM4 · R07-010） |
| [r07-rpi-api-011.md](./r07-rpi-api-011.md) | API 对照 | rpi | Flash 读写与擦除：SPI 模式 0/3 核对 | 树莓派 5 API 对照速查表：SPI 模式 0/3 核对（Raspberry Pi 5 (8GB) · R07-011） |
| [r07-rpi-api-012.md](./r07-rpi-api-012.md) | API 对照 | rpi | EEPROM/NVS 配置存储：RTC 备份寄存器 | 树莓派 4B/CM4 API 对照速查表：RTC 备份寄存器（Raspberry Pi 4B · R07-012） |
| [r07-rpi-api-013.md](./r07-rpi-api-013.md) | API 对照 | rpi | OTA/DFU/IAP 固件升级：固件校验和与 SHA-256 | 树莓派 3B+ API 对照速查表：固件校验和与 SHA-256（Raspberry Pi 3B+ · R07-013） |
| [r07-rpi-api-014.md](./r07-rpi-api-014.md) | API 对照 | rpi | 分区表与启动布局：eMMC GPT 分区 | 树莓派 Zero 2 W API 对照速查表：eMMC GPT 分区（Raspberry Pi Zero 2 W · R07-014） |
| [r07-rpi-api-015.md](./r07-rpi-api-015.md) | API 对照 | rpi | 文件系统与掉电一致性：文件系统损坏恢复 | 树莓派 4B/CM4 API 对照速查表：文件系统损坏恢复（Raspberry Pi CM4 · R07-015） |
| [r07-rpi-api-016.md](./r07-rpi-api-016.md) | API 对照 | rpi | Flash 读写与擦除：量产烧录与校验 | 树莓派 5 API 对照速查表：量产烧录与校验（Raspberry Pi 5 (8GB) · R07-016） |
| [r07-rpi-api-017.md](./r07-rpi-api-017.md) | API 对照 | rpi | EEPROM/NVS 配置存储：配置回滚与默认值 | 树莓派 4B/CM4 API 对照速查表：配置回滚与默认值（Raspberry Pi 4B · R07-017） |
| [r07-rpi-api-018.md](./r07-rpi-api-018.md) | API 对照 | rpi | OTA/DFU/IAP 固件升级：密文固件与解密 | 树莓派 3B+ API 对照速查表：密文固件与解密（Raspberry Pi 3B+ · R07-018） |
| [r07-rpi-api-019.md](./r07-rpi-api-019.md) | API 对照 | rpi | 分区表与启动布局：parameter.txt 分区 | 树莓派 Zero 2 W API 对照速查表：parameter.txt 分区（Raspberry Pi Zero 2 W · R07-019） |
| [r07-rpi-api-020.md](./r07-rpi-api-020.md) | API 对照 | rpi | 文件系统与掉电一致性：分区格式化 | 树莓派 4B/CM4 API 对照速查表：分区格式化（Raspberry Pi CM4 · R07-020） |
| [r07-rpi-porting-001.md](./r07-rpi-porting-001.md) | 移植/验证 | rpi | OTA/DFU/IAP 固件升级：密文固件与解密 | 树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——密文固件与解密（STM32F4 → 树莓派 4B/CM4 · R07-001） |
| [r07-rpi-porting-002.md](./r07-rpi-porting-002.md) | 移植/验证 | rpi | 分区表与启动布局：parameter.txt 分区 | 树莓派 3B+ 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 3B+——parameter.txt 分区（Linux pinmux/设备树/工具 → 树莓派 3B+ · R07-002） |
| [r07-rpi-porting-003.md](./r07-rpi-porting-003.md) | 移植/验证 | rpi | 文件系统与掉电一致性：分区格式化 | 树莓派 Zero 2 W 移植/验证速查表：从 STM32F4 迁到 树莓派 Zero 2 W——分区格式化（STM32F4 → 树莓派 Zero 2 W · R07-003） |
| [r07-rpi-porting-004.md](./r07-rpi-porting-004.md) | 移植/验证 | rpi | Flash 读写与擦除：量产烧录与校验 | 树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——量产烧录与校验（STM32F4 → 树莓派 4B/CM4 · R07-004） |
| [r07-rpi-porting-005.md](./r07-rpi-porting-005.md) | 移植/验证 | rpi | EEPROM/NVS 配置存储：配置回滚与默认值 | 树莓派 5 移植/验证速查表：从 全志 H3 迁到 树莓派 5——配置回滚与默认值（全志 H3 → 树莓派 5 · R07-005） |
| [r07-rpi-porting-006.md](./r07-rpi-porting-006.md) | 移植/验证 | rpi | OTA/DFU/IAP 固件升级：升级失败自动回退 | 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——升级失败自动回退（BeagleBone Black → 树莓派 4B/CM4 · R07-006） |
| [r07-rpi-porting-007.md](./r07-rpi-porting-007.md) | 移植/验证 | rpi | 分区表与启动布局：MTD 分区表 | 树莓派 3B+ 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 3B+——MTD 分区表（BeagleBone Black → 树莓派 3B+ · R07-007） |
| [r07-rpi-porting-008.md](./r07-rpi-porting-008.md) | 移植/验证 | rpi | 文件系统与掉电一致性：挂载点与 fstab | 树莓派 Zero 2 W 移植/验证速查表：从 ESP32-S3 迁到 树莓派 Zero 2 W——挂载点与 fstab（ESP32-S3 → 树莓派 Zero 2 W · R07-008） |
| [r07-rpi-porting-009.md](./r07-rpi-porting-009.md) | 移植/验证 | rpi | Flash 读写与擦除：只读分区与写保护 | 树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——只读分区与写保护（全志 H3 → 树莓派 4B/CM4 · R07-009） |
| [r07-rpi-porting-010.md](./r07-rpi-porting-010.md) | 移植/验证 | rpi | EEPROM/NVS 配置存储：只读配置与校准表 | 树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——只读配置与校准表（ESP32-S3 → 树莓派 5 · R07-010） |
| [r07-rpi-porting-011.md](./r07-rpi-porting-011.md) | 移植/验证 | rpi | OTA/DFU/IAP 固件升级：出厂恢复分区 | 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——出厂恢复分区（BeagleBone Black → 树莓派 4B/CM4 · R07-011） |
| [r07-rpi-porting-012.md](./r07-rpi-porting-012.md) | 移植/验证 | rpi | 分区表与启动布局：BootFS/固件分区与 rootfs | 树莓派 3B+ 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3B+——BootFS/固件分区与 rootfs（ESP32-S3 → 树莓派 3B+ · R07-012） |
| [r07-rpi-porting-013.md](./r07-rpi-porting-013.md) | 移植/验证 | rpi | 文件系统与掉电一致性：PARTUUID 与设备名 | 树莓派 Zero 2 W 移植/验证速查表：从 STM32F4 迁到 树莓派 Zero 2 W——PARTUUID 与设备名（STM32F4 → 树莓派 Zero 2 W · R07-013） |
| [r07-rpi-porting-014.md](./r07-rpi-porting-014.md) | 移植/验证 | rpi | Flash 读写与擦除：XIP 缓存与失效 | 树莓派 4B/CM4 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 4B/CM4——XIP 缓存与失效（Linux pinmux/设备树/工具 → 树莓派 4B/CM4 · R07-014） |
| [r07-rpi-porting-015.md](./r07-rpi-porting-015.md) | 移植/验证 | rpi | EEPROM/NVS 配置存储：配置校验与恢复 | 树莓派 5 移植/验证速查表：从 全志 H3 迁到 树莓派 5——配置校验与恢复（全志 H3 → 树莓派 5 · R07-015） |

## 相关入口

- [R07 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R07-INDEX-END -->
<!-- R08-INDEX-BEGIN -->

# R08 多平台硬件速查表（显示 / 音频 / 摄像头 / 边缘 AI）

> 本组 R08 新增 500 张速查表（全部新建，与 R01–R07 不重复，R01–R07 仍保留在上方）；涵盖 5 个细项、7 种表型、5 个媒体主题域；核验日期 2026-12-17；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。

## R08 主题域分布

| 主题域 | 张数 |
| --- | ---: |
| SPI/I2C 屏与触摸（`spi-lcd`） | 100 |
| 音频接口与采集（`i2s-audio`） | 97 |
| 摄像头采集与接口（`camera`） | 101 |
| 显示接口与图形（`display`） | 102 |
| 边缘 AI 推理与加速（`edge-ai`） | 100 |

## R08 细分与表型分布

| 细项 | 张数 | 表型分布 |
| --- | ---: | --- |
| rpi | 150 | 引脚映射 33、外设/寄存器 24、模块接线 16、工具链命令 24、错误码 18、API 对照 20、移植/验证 15 |
| rockchip | 110 | 引脚映射 24、外设/寄存器 18、模块接线 12、工具链命令 18、错误码 13、API 对照 14、移植/验证 11 |
| allwinner | 90 | 引脚映射 20、外设/寄存器 14、模块接线 10、工具链命令 14、错误码 11、API 对照 12、移植/验证 9 |
| other-sbc | 100 | 引脚映射 22、外设/寄存器 16、模块接线 11、工具链命令 16、错误码 12、API 对照 13、移植/验证 10 |
| linux-tools | 50 | 引脚映射 11、外设/寄存器 8、模块接线 6、工具链命令 8、错误码 6、API 对照 6、移植/验证 5 |

## 全部 R08 速查表

| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |
| --- | --- | --- | --- | --- |
| [r08-allwinner-pinout-001.md](./r08-allwinner-pinout-001.md) | 引脚映射 | allwinner | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 全志 H3 引脚映射速查表：SPI 屏片选与 DC 时序（Allwinner H3（Orange Pi PC/Zero） · R08-001） |
| [r08-allwinner-pinout-002.md](./r08-allwinner-pinout-002.md) | 引脚映射 | allwinner | 音频接口与采集：I2S 主从时钟与采样率 | 全志 H6 引脚映射速查表：I2S 主从时钟与采样率（Allwinner H6（Orange Pi 3/One Plus） · R08-002） |
| [r08-allwinner-pinout-003.md](./r08-allwinner-pinout-003.md) | 引脚映射 | allwinner | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 全志 A64 引脚映射速查表：SPI/UART 摄像头模块时序（Allwinner A64（Pine64/Orange Pi Win） · R08-003） |
| [r08-allwinner-pinout-004.md](./r08-allwinner-pinout-004.md) | 引脚映射 | allwinner | 显示接口与图形：并口 RGB 屏行场同步 | 全志 D1 引脚映射速查表：并口 RGB 屏行场同步（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-004） |
| [r08-allwinner-pinout-005.md](./r08-allwinner-pinout-005.md) | 引脚映射 | allwinner | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 全志 H616 引脚映射速查表：TinyML 模型量化 int8（Allwinner H616（Orange Pi Zero 2/3） · R08-005） |
| [r08-allwinner-pinout-006.md](./r08-allwinner-pinout-006.md) | 引脚映射 | allwinner | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 全志 H3 引脚映射速查表：SPI 时钟频率与刷新率（Allwinner H3（Orange Pi PC/Zero） · R08-006） |
| [r08-allwinner-pinout-007.md](./r08-allwinner-pinout-007.md) | 引脚映射 | allwinner | 音频接口与采集：I2S 位深与帧格式 | 全志 H6 引脚映射速查表：I2S 位深与帧格式（Allwinner H6（Orange Pi 3/One Plus） · R08-007） |
| [r08-allwinner-pinout-008.md](./r08-allwinner-pinout-008.md) | 引脚映射 | allwinner | 摄像头采集与接口：摄像头串口链路 通道与速率 | 全志 A64 引脚映射速查表：摄像头串口链路 通道与速率（Allwinner A64（Pine64/Orange Pi Win） · R08-008） |
| [r08-allwinner-pinout-009.md](./r08-allwinner-pinout-009.md) | 引脚映射 | allwinner | 显示接口与图形：MIPI DSI 通道初始化 | 全志 D1 引脚映射速查表：MIPI DSI 通道初始化（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-009） |
| [r08-allwinner-pinout-010.md](./r08-allwinner-pinout-010.md) | 引脚映射 | allwinner | 边缘 AI 推理与加速：模型算子与内存规划 | 全志 H616 引脚映射速查表：模型算子与内存规划（Allwinner H616（Orange Pi Zero 2/3） · R08-010） |
| [r08-allwinner-pinout-011.md](./r08-allwinner-pinout-011.md) | 引脚映射 | allwinner | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 全志 H3 引脚映射速查表：I2C OLED 地址与页刷新（Allwinner H3（Orange Pi PC/Zero） · R08-011） |
| [r08-allwinner-pinout-012.md](./r08-allwinner-pinout-012.md) | 引脚映射 | allwinner | 音频接口与采集：I2S DMA 循环缓冲 | 全志 H6 引脚映射速查表：I2S DMA 循环缓冲（Allwinner H6（Orange Pi 3/One Plus） · R08-012） |
| [r08-allwinner-pinout-013.md](./r08-allwinner-pinout-013.md) | 引脚映射 | allwinner | 摄像头采集与接口：摄像头 I2C 配置寄存器 | 全志 A64 引脚映射速查表：摄像头 I2C 配置寄存器（Allwinner A64（Pine64/Orange Pi Win） · R08-013） |
| [r08-allwinner-pinout-014.md](./r08-allwinner-pinout-014.md) | 引脚映射 | allwinner | 显示接口与图形：LVDS 屏与串行器 | 全志 D1 引脚映射速查表：LVDS 屏与串行器（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-014） |
| [r08-allwinner-pinout-015.md](./r08-allwinner-pinout-015.md) | 引脚映射 | allwinner | 边缘 AI 推理与加速：Tensor Arena 大小估算 | 全志 H616 引脚映射速查表：Tensor Arena 大小估算（Allwinner H616（Orange Pi Zero 2/3） · R08-015） |
| [r08-allwinner-pinout-016.md](./r08-allwinner-pinout-016.md) | 引脚映射 | allwinner | SPI/I2C 屏与触摸：字库与位图存储布局 | 全志 H3 引脚映射速查表：字库与位图存储布局（Allwinner H3（Orange Pi PC/Zero） · R08-016） |
| [r08-allwinner-pinout-017.md](./r08-allwinner-pinout-017.md) | 引脚映射 | allwinner | 音频接口与采集：数字麦克风 I2S 采集 | 全志 H6 引脚映射速查表：数字麦克风 I2S 采集（Allwinner H6（Orange Pi 3/One Plus） · R08-017） |
| [r08-allwinner-pinout-018.md](./r08-allwinner-pinout-018.md) | 引脚映射 | allwinner | 摄像头采集与接口：摄像头模块时钟与帧同步 | 全志 A64 引脚映射速查表：摄像头模块时钟与帧同步（Allwinner A64（Pine64/Orange Pi Win） · R08-018） |
| [r08-allwinner-pinout-019.md](./r08-allwinner-pinout-019.md) | 引脚映射 | allwinner | 显示接口与图形：eDP/HDMI 输出配置 | 全志 D1 引脚映射速查表：eDP/HDMI 输出配置（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-019） |
| [r08-allwinner-pinout-020.md](./r08-allwinner-pinout-020.md) | 引脚映射 | allwinner | 边缘 AI 推理与加速：推理时延测量 | 全志 H616 引脚映射速查表：推理时延测量（Allwinner H616（Orange Pi Zero 2/3） · R08-020） |
| [r08-allwinner-periph-001.md](./r08-allwinner-periph-001.md) | 外设/寄存器 | allwinner | 摄像头采集与接口：摄像头模块时钟与帧同步 | 全志 H6 外设/寄存器速查表：摄像头模块时钟与帧同步（Allwinner H6（Orange Pi 3/One Plus） · R08-001） |
| [r08-allwinner-periph-002.md](./r08-allwinner-periph-002.md) | 外设/寄存器 | allwinner | 显示接口与图形：小屏显示输出配置 | 全志 A64 外设/寄存器速查表：小屏显示输出配置（Allwinner A64（Pine64/Orange Pi Win） · R08-002） |
| [r08-allwinner-periph-003.md](./r08-allwinner-periph-003.md) | 外设/寄存器 | allwinner | 边缘 AI 推理与加速：推理时延测量 | 全志 D1 外设/寄存器速查表：推理时延测量（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-003） |
| [r08-allwinner-periph-004.md](./r08-allwinner-periph-004.md) | 外设/寄存器 | allwinner | SPI/I2C 屏与触摸：字库与位图存储布局 | 全志 H616 外设/寄存器速查表：字库与位图存储布局（Allwinner H616（Orange Pi Zero 2/3） · R08-004） |
| [r08-allwinner-periph-005.md](./r08-allwinner-periph-005.md) | 外设/寄存器 | allwinner | 音频接口与采集：数字麦克风 I2S 采集 | 全志 H3 外设/寄存器速查表：数字麦克风 I2S 采集（Allwinner H3（Orange Pi PC/Zero） · R08-005） |
| [r08-allwinner-periph-006.md](./r08-allwinner-periph-006.md) | 外设/寄存器 | allwinner | 摄像头采集与接口：帧缓冲与 DMA 采集 | 全志 H6 外设/寄存器速查表：帧缓冲与 DMA 采集（Allwinner H6（Orange Pi 3/One Plus） · R08-006） |
| [r08-allwinner-periph-007.md](./r08-allwinner-periph-007.md) | 外设/寄存器 | allwinner | 显示接口与图形：显示图层与窗口裁剪 | 全志 A64 外设/寄存器速查表：显示图层与窗口裁剪（Allwinner A64（Pine64/Orange Pi Win） · R08-007） |
| [r08-allwinner-periph-008.md](./r08-allwinner-periph-008.md) | 外设/寄存器 | allwinner | 边缘 AI 推理与加速：摄像头推理流水线 | 全志 D1 外设/寄存器速查表：摄像头推理流水线（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-008） |
| [r08-allwinner-periph-009.md](./r08-allwinner-periph-009.md) | 外设/寄存器 | allwinner | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 全志 H616 外设/寄存器速查表：LVGL 缓冲与刷新区域（Allwinner H616（Orange Pi Zero 2/3） · R08-009） |
| [r08-allwinner-periph-010.md](./r08-allwinner-periph-010.md) | 外设/寄存器 | allwinner | 音频接口与采集：I2S 与 I2S 接口差异 | 全志 H3 外设/寄存器速查表：I2S 与 I2S 接口差异（Allwinner H3（Orange Pi PC/Zero） · R08-010） |
| [r08-allwinner-periph-011.md](./r08-allwinner-periph-011.md) | 外设/寄存器 | allwinner | 摄像头采集与接口：JPEG 帧获取与解码 | 全志 H6 外设/寄存器速查表：JPEG 帧获取与解码（Allwinner H6（Orange Pi 3/One Plus） · R08-011） |
| [r08-allwinner-periph-012.md](./r08-allwinner-periph-012.md) | 外设/寄存器 | allwinner | 显示接口与图形：DMA/CPU 图形填充 | 全志 A64 外设/寄存器速查表：DMA/CPU 图形填充（Allwinner A64（Pine64/Orange Pi Win） · R08-012） |
| [r08-allwinner-periph-013.md](./r08-allwinner-periph-013.md) | 外设/寄存器 | allwinner | 边缘 AI 推理与加速：TinyML 算子适配 | 全志 D1 外设/寄存器速查表：TinyML 算子适配（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-013） |
| [r08-allwinner-periph-014.md](./r08-allwinner-periph-014.md) | 外设/寄存器 | allwinner | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 全志 H616 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Allwinner H616（Orange Pi Zero 2/3） · R08-014） |
| [r08-allwinner-wiring-001.md](./r08-allwinner-wiring-001.md) | 模块接线 | allwinner | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | 全志 A64 模块接线速查表：GPU 推理与 GPU 推理运行时（Allwinner A64（Pine64/Orange Pi Win） · R08-001） |
| [r08-allwinner-wiring-002.md](./r08-allwinner-wiring-002.md) | 模块接线 | allwinner | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 全志 D1 模块接线速查表：背光 PWM 调光频率（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-002） |
| [r08-allwinner-wiring-003.md](./r08-allwinner-wiring-003.md) | 模块接线 | allwinner | 音频接口与采集：ADC 麦克风采样与偏置 | 全志 H616 模块接线速查表：ADC 麦克风采样与偏置（Allwinner H616（Orange Pi Zero 2/3） · R08-003） |
| [r08-allwinner-wiring-004.md](./r08-allwinner-wiring-004.md) | 模块接线 | allwinner | 摄像头采集与接口：自动曝光与白平衡 | 全志 H3 模块接线速查表：自动曝光与白平衡（Allwinner H3（Orange Pi PC/Zero） · R08-004） |
| [r08-allwinner-wiring-005.md](./r08-allwinner-wiring-005.md) | 模块接线 | allwinner | 显示接口与图形：帧缓冲双缓冲与撕裂 | 全志 H6 模块接线速查表：帧缓冲双缓冲与撕裂（Allwinner H6（Orange Pi 3/One Plus） · R08-005） |
| [r08-allwinner-wiring-006.md](./r08-allwinner-wiring-006.md) | 模块接线 | allwinner | 边缘 AI 推理与加速：模型转换与校准集 | 全志 A64 模块接线速查表：模型转换与校准集（Allwinner A64（Pine64/Orange Pi Win） · R08-006） |
| [r08-allwinner-wiring-007.md](./r08-allwinner-wiring-007.md) | 模块接线 | allwinner | SPI/I2C 屏与触摸：SPI 屏初始化序列 | 全志 D1 模块接线速查表：SPI 屏初始化序列（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-007） |
| [r08-allwinner-wiring-008.md](./r08-allwinner-wiring-008.md) | 模块接线 | allwinner | 音频接口与采集：DAC 与功放使能时序 | 全志 H616 模块接线速查表：DAC 与功放使能时序（Allwinner H616（Orange Pi Zero 2/3） · R08-008） |
| [r08-allwinner-wiring-009.md](./r08-allwinner-wiring-009.md) | 模块接线 | allwinner | 摄像头采集与接口：摄像头分辨率与帧率 | 全志 H3 模块接线速查表：摄像头分辨率与帧率（Allwinner H3（Orange Pi PC/Zero） · R08-009） |
| [r08-allwinner-wiring-010.md](./r08-allwinner-wiring-010.md) | 模块接线 | allwinner | 显示接口与图形：SPI 时钟与刷新率 | 全志 H6 模块接线速查表：SPI 时钟与刷新率（Allwinner H6（Orange Pi 3/One Plus） · R08-010） |
| [r08-allwinner-toolchain-001.md](./r08-allwinner-toolchain-001.md) | 工具链命令 | allwinner | 音频接口与采集：音频采样率换算 | 全志 D1 工具链命令速查表：音频采样率换算（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-001） |
| [r08-allwinner-toolchain-002.md](./r08-allwinner-toolchain-002.md) | 工具链命令 | allwinner | 摄像头采集与接口：摄像头供电与去耦 | 全志 H616 工具链命令速查表：摄像头供电与去耦（Allwinner H616（Orange Pi Zero 2/3） · R08-002） |
| [r08-allwinner-toolchain-003.md](./r08-allwinner-toolchain-003.md) | 工具链命令 | allwinner | 显示接口与图形：显示电源上电时序 | 全志 H3 工具链命令速查表：显示电源上电时序（Allwinner H3（Orange Pi PC/Zero） · R08-003） |
| [r08-allwinner-toolchain-004.md](./r08-allwinner-toolchain-004.md) | 工具链命令 | allwinner | 边缘 AI 推理与加速：关键词唤醒 KWS | 全志 H6 工具链命令速查表：关键词唤醒 KWS（Allwinner H6（Orange Pi 3/One Plus） · R08-004） |
| [r08-allwinner-toolchain-005.md](./r08-allwinner-toolchain-005.md) | 工具链命令 | allwinner | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 全志 A64 工具链命令速查表：SPI 屏 DMA 刷新（Allwinner A64（Pine64/Orange Pi Win） · R08-005） |
| [r08-allwinner-toolchain-006.md](./r08-allwinner-toolchain-006.md) | 工具链命令 | allwinner | 音频接口与采集：音频缓冲欠载处理 | 全志 D1 工具链命令速查表：音频缓冲欠载处理（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-006） |
| [r08-allwinner-toolchain-007.md](./r08-allwinner-toolchain-007.md) | 工具链命令 | allwinner | 摄像头采集与接口：排线长度与信号完整性 | 全志 H616 工具链命令速查表：排线长度与信号完整性（Allwinner H616（Orange Pi Zero 2/3） · R08-007） |
| [r08-allwinner-toolchain-008.md](./r08-allwinner-toolchain-008.md) | 工具链命令 | allwinner | 显示接口与图形：屏初始化命令序列 | 全志 H3 工具链命令速查表：屏初始化命令序列（Allwinner H3（Orange Pi PC/Zero） · R08-008） |
| [r08-allwinner-toolchain-009.md](./r08-allwinner-toolchain-009.md) | 工具链命令 | allwinner | 边缘 AI 推理与加速：视觉唤醒词 | 全志 H6 工具链命令速查表：视觉唤醒词（Allwinner H6（Orange Pi 3/One Plus） · R08-009） |
| [r08-allwinner-toolchain-010.md](./r08-allwinner-toolchain-010.md) | 工具链命令 | allwinner | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | 全志 A64 工具链命令速查表：显示屏排线与电平匹配（Allwinner A64（Pine64/Orange Pi Win） · R08-010） |
| [r08-allwinner-toolchain-011.md](./r08-allwinner-toolchain-011.md) | 工具链命令 | allwinner | 音频接口与采集：音量调节与限幅 | 全志 D1 工具链命令速查表：音量调节与限幅（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-011） |
| [r08-allwinner-toolchain-012.md](./r08-allwinner-toolchain-012.md) | 工具链命令 | allwinner | 摄像头采集与接口：串口/SPI 帧协议解析 | 全志 H616 工具链命令速查表：串口/SPI 帧协议解析（Allwinner H616（Orange Pi Zero 2/3） · R08-012） |
| [r08-allwinner-toolchain-013.md](./r08-allwinner-toolchain-013.md) | 工具链命令 | allwinner | 显示接口与图形：显示旋转与镜像 | 全志 H3 工具链命令速查表：显示旋转与镜像（Allwinner H3（Orange Pi PC/Zero） · R08-013） |
| [r08-allwinner-toolchain-014.md](./r08-allwinner-toolchain-014.md) | 工具链命令 | allwinner | 边缘 AI 推理与加速：模型剪枝与蒸馏 | 全志 H6 工具链命令速查表：模型剪枝与蒸馏（Allwinner H6（Orange Pi 3/One Plus） · R08-014） |
| [r08-allwinner-error-001.md](./r08-allwinner-error-001.md) | 错误码 | allwinner | 显示接口与图形：窗口叠加与透明色 | 全志 H616 错误码速查表：窗口叠加与透明色（Allwinner H616（Orange Pi Zero 2/3） · R08-001） |
| [r08-allwinner-error-002.md](./r08-allwinner-error-002.md) | 错误码 | allwinner | 边缘 AI 推理与加速：内存带宽与推理 | 全志 H3 错误码速查表：内存带宽与推理（Allwinner H3（Orange Pi PC/Zero） · R08-002） |
| [r08-allwinner-error-003.md](./r08-allwinner-error-003.md) | 错误码 | allwinner | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 全志 H6 错误码速查表：RGB565 颜色格式转换（Allwinner H6（Orange Pi 3/One Plus） · R08-003） |
| [r08-allwinner-error-004.md](./r08-allwinner-error-004.md) | 错误码 | allwinner | 音频接口与采集：音频回环测试方法 | 全志 A64 错误码速查表：音频回环测试方法（Allwinner A64（Pine64/Orange Pi Win） · R08-004） |
| [r08-allwinner-error-005.md](./r08-allwinner-error-005.md) | 错误码 | allwinner | 摄像头采集与接口：摄像头帧丢弃排查 | 全志 D1 错误码速查表：摄像头帧丢弃排查（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-005） |
| [r08-allwinner-error-006.md](./r08-allwinner-error-006.md) | 错误码 | allwinner | 显示接口与图形：显示色彩格式与色深 | 全志 H616 错误码速查表：显示色彩格式与色深（Allwinner H616（Orange Pi Zero 2/3） · R08-006） |
| [r08-allwinner-error-007.md](./r08-allwinner-error-007.md) | 错误码 | allwinner | 边缘 AI 推理与加速：双缓冲采集推理 | 全志 H3 错误码速查表：双缓冲采集推理（Allwinner H3（Orange Pi PC/Zero） · R08-007） |
| [r08-allwinner-error-008.md](./r08-allwinner-error-008.md) | 错误码 | allwinner | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | 全志 H6 错误码速查表：SPI 屏双缓冲与撕裂（Allwinner H6（Orange Pi 3/One Plus） · R08-008） |
| [r08-allwinner-error-009.md](./r08-allwinner-error-009.md) | 错误码 | allwinner | 音频接口与采集：I2S 引脚复用核对 | 全志 A64 错误码速查表：I2S 引脚复用核对（Allwinner A64（Pine64/Orange Pi Win） · R08-009） |
| [r08-allwinner-error-010.md](./r08-allwinner-error-010.md) | 错误码 | allwinner | 摄像头采集与接口：图像旋转与裁剪 | 全志 D1 错误码速查表：图像旋转与裁剪（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-010） |
| [r08-allwinner-error-011.md](./r08-allwinner-error-011.md) | 错误码 | allwinner | 显示接口与图形：帧缓冲内存预算 | 全志 H616 错误码速查表：帧缓冲内存预算（Allwinner H616（Orange Pi Zero 2/3） · R08-011） |
| [r08-allwinner-api-001.md](./r08-allwinner-api-001.md) | API 对照 | allwinner | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 全志 H3 API 对照速查表：OLED 对比度与偏压设置（Allwinner H3（Orange Pi PC/Zero） · R08-001） |
| [r08-allwinner-api-002.md](./r08-allwinner-api-002.md) | API 对照 | allwinner | 音频接口与采集：麦克风增益与高通滤波 | 全志 H6 API 对照速查表：麦克风增益与高通滤波（Allwinner H6（Orange Pi 3/One Plus） · R08-002） |
| [r08-allwinner-api-003.md](./r08-allwinner-api-003.md) | API 对照 | allwinner | 摄像头采集与接口：摄像头时钟干扰 | 全志 A64 API 对照速查表：摄像头时钟干扰（Allwinner A64（Pine64/Orange Pi Win） · R08-003） |
| [r08-allwinner-api-004.md](./r08-allwinner-api-004.md) | API 对照 | allwinner | 显示接口与图形：DRM/KMS 显示管线 | 全志 D1 API 对照速查表：DRM/KMS 显示管线（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-004） |
| [r08-allwinner-api-005.md](./r08-allwinner-api-005.md) | API 对照 | allwinner | 边缘 AI 推理与加速：推理功耗与散热 | 全志 H616 API 对照速查表：推理功耗与散热（Allwinner H616（Orange Pi Zero 2/3） · R08-005） |
| [r08-allwinner-api-006.md](./r08-allwinner-api-006.md) | API 对照 | allwinner | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 全志 H3 API 对照速查表：TFT 复位与上电时序（Allwinner H3（Orange Pi PC/Zero） · R08-006） |
| [r08-allwinner-api-007.md](./r08-allwinner-api-007.md) | API 对照 | allwinner | 音频接口与采集：麦克风偏置与隔直电容 | 全志 H6 API 对照速查表：麦克风偏置与隔直电容（Allwinner H6（Orange Pi 3/One Plus） · R08-007） |
| [r08-allwinner-api-008.md](./r08-allwinner-api-008.md) | API 对照 | allwinner | 摄像头采集与接口：图像格式 RGB/YUV | 全志 A64 API 对照速查表：图像格式 RGB/YUV（Allwinner A64（Pine64/Orange Pi Win） · R08-008） |
| [r08-allwinner-api-009.md](./r08-allwinner-api-009.md) | API 对照 | allwinner | 显示接口与图形：modetest 与显示调试 | 全志 D1 API 对照速查表：modetest 与显示调试（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-009） |
| [r08-allwinner-api-010.md](./r08-allwinner-api-010.md) | API 对照 | allwinner | 边缘 AI 推理与加速：量化误差评估 | 全志 H616 API 对照速查表：量化误差评估（Allwinner H616（Orange Pi Zero 2/3） · R08-010） |
| [r08-allwinner-api-011.md](./r08-allwinner-api-011.md) | API 对照 | allwinner | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | 全志 H3 API 对照速查表：SPI 屏窗口裁剪（Allwinner H3（Orange Pi PC/Zero） · R08-011） |
| [r08-allwinner-api-012.md](./r08-allwinner-api-012.md) | API 对照 | allwinner | 音频接口与采集：扬声器功率与阻抗匹配 | 全志 H6 API 对照速查表：扬声器功率与阻抗匹配（Allwinner H6（Orange Pi 3/One Plus） · R08-012） |
| [r08-allwinner-porting-001.md](./r08-allwinner-porting-001.md) | 移植/验证 | allwinner | 摄像头采集与接口：摄像头待机功耗 | 全志 H6 移植/验证速查表：从 BeagleBone Black 迁到 全志 H6——摄像头待机功耗（BeagleBone Black → 全志 H6 · R08-001） |
| [r08-allwinner-porting-002.md](./r08-allwinner-porting-002.md) | 移植/验证 | allwinner | 显示接口与图形：显示撕裂与刷新同步 | 全志 A64 移植/验证速查表：从 ESP32-S3 迁到 全志 A64——显示撕裂与刷新同步（ESP32-S3 → 全志 A64 · R08-002） |
| [r08-allwinner-porting-003.md](./r08-allwinner-porting-003.md) | 移植/验证 | allwinner | 边缘 AI 推理与加速：边缘模型存储与加载 | 全志 D1 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 全志 D1——边缘模型存储与加载（Linux pinmux/设备树/工具 → 全志 D1 · R08-003） |
| [r08-allwinner-porting-004.md](./r08-allwinner-porting-004.md) | 移植/验证 | allwinner | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 全志 H616 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 全志 H616——低功耗显示刷新策略（Linux pinmux/设备树/工具 → 全志 H616 · R08-004） |
| [r08-allwinner-porting-005.md](./r08-allwinner-porting-005.md) | 移植/验证 | allwinner | 音频接口与采集：音频 THD 测量 | 全志 H3 移植/验证速查表：从 STM32F4 迁到 全志 H3——音频 THD 测量（STM32F4 → 全志 H3 · R08-005） |
| [r08-allwinner-porting-006.md](./r08-allwinner-porting-006.md) | 移植/验证 | allwinner | 摄像头采集与接口：图像校验与坏帧 | 全志 H6 移植/验证速查表：从 RK3568 迁到 全志 H6——图像校验与坏帧（RK3568 → 全志 H6 · R08-006） |
| [r08-allwinner-porting-007.md](./r08-allwinner-porting-007.md) | 移植/验证 | allwinner | 显示接口与图形：屏初始化参数读取 | 全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——屏初始化参数读取（STM32F4 → 全志 A64 · R08-007） |
| [r08-allwinner-porting-008.md](./r08-allwinner-porting-008.md) | 移植/验证 | allwinner | 边缘 AI 推理与加速：外部推理模块调用 | 全志 D1 移植/验证速查表：从 RK3568 迁到 全志 D1——外部推理模块调用（RK3568 → 全志 D1 · R08-008） |
| [r08-allwinner-porting-009.md](./r08-allwinner-porting-009.md) | 移植/验证 | allwinner | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 全志 H616 移植/验证速查表：从 ESP32-S3 迁到 全志 H616——显示内容 CRC 校验（ESP32-S3 → 全志 H616 · R08-009） |
| [r08-linux-tools-pinout-001.md](./r08-linux-tools-pinout-001.md) | 引脚映射 | linux-tools | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | Linux pinmux/设备树/工具 引脚映射速查表：SPI 屏片选与 DC 时序（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-001） |
| [r08-linux-tools-pinout-002.md](./r08-linux-tools-pinout-002.md) | 引脚映射 | linux-tools | 音频接口与采集：I2S 主从时钟与采样率 | Linux pinmux/设备树/工具 引脚映射速查表：I2S 主从时钟与采样率（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-002） |
| [r08-linux-tools-pinout-003.md](./r08-linux-tools-pinout-003.md) | 引脚映射 | linux-tools | 摄像头采集与接口：SPI/UART 摄像头模块时序 | Linux pinmux/设备树/工具 引脚映射速查表：SPI/UART 摄像头模块时序（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-003） |
| [r08-linux-tools-pinout-004.md](./r08-linux-tools-pinout-004.md) | 引脚映射 | linux-tools | 显示接口与图形：并口 RGB 屏行场同步 | Linux pinmux/设备树/工具 引脚映射速查表：并口 RGB 屏行场同步（Device Tree Compiler（dtc 1.7.x） · R08-004） |
| [r08-linux-tools-pinout-005.md](./r08-linux-tools-pinout-005.md) | 引脚映射 | linux-tools | 边缘 AI 推理与加速：TinyML 模型量化 int8 | Linux pinmux/设备树/工具 引脚映射速查表：TinyML 模型量化 int8（Linux pwm/pinctrl/watchdog 子系统 · R08-005） |
| [r08-linux-tools-pinout-006.md](./r08-linux-tools-pinout-006.md) | 引脚映射 | linux-tools | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | Linux pinmux/设备树/工具 引脚映射速查表：SPI 时钟频率与刷新率（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-006） |
| [r08-linux-tools-pinout-007.md](./r08-linux-tools-pinout-007.md) | 引脚映射 | linux-tools | 音频接口与采集：I2S 位深与帧格式 | Linux pinmux/设备树/工具 引脚映射速查表：I2S 位深与帧格式（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-007） |
| [r08-linux-tools-pinout-008.md](./r08-linux-tools-pinout-008.md) | 引脚映射 | linux-tools | 摄像头采集与接口：摄像头串口帧传输速率 | Linux pinmux/设备树/工具 引脚映射速查表：摄像头串口帧传输速率（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-008） |
| [r08-linux-tools-pinout-009.md](./r08-linux-tools-pinout-009.md) | 引脚映射 | linux-tools | 显示接口与图形：MIPI DSI 通道初始化 | Linux pinmux/设备树/工具 引脚映射速查表：MIPI DSI 通道初始化（Device Tree Compiler（dtc 1.7.x） · R08-009） |
| [r08-linux-tools-pinout-010.md](./r08-linux-tools-pinout-010.md) | 引脚映射 | linux-tools | 边缘 AI 推理与加速：模型算子与内存规划 | Linux pinmux/设备树/工具 引脚映射速查表：模型算子与内存规划（Linux pwm/pinctrl/watchdog 子系统 · R08-010） |
| [r08-linux-tools-pinout-011.md](./r08-linux-tools-pinout-011.md) | 引脚映射 | linux-tools | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | Linux pinmux/设备树/工具 引脚映射速查表：I2C OLED 地址与页刷新（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-011） |
| [r08-linux-tools-periph-001.md](./r08-linux-tools-periph-001.md) | 外设/寄存器 | linux-tools | 摄像头采集与接口：摄像头模块时钟与帧同步 | Linux pinmux/设备树/工具 外设/寄存器速查表：摄像头模块时钟与帧同步（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-001） |
| [r08-linux-tools-periph-002.md](./r08-linux-tools-periph-002.md) | 外设/寄存器 | linux-tools | 显示接口与图形：eDP/HDMI 输出配置 | Linux pinmux/设备树/工具 外设/寄存器速查表：eDP/HDMI 输出配置（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-002） |
| [r08-linux-tools-periph-003.md](./r08-linux-tools-periph-003.md) | 外设/寄存器 | linux-tools | 边缘 AI 推理与加速：推理时延测量 | Linux pinmux/设备树/工具 外设/寄存器速查表：推理时延测量（Device Tree Compiler（dtc 1.7.x） · R08-003） |
| [r08-linux-tools-periph-004.md](./r08-linux-tools-periph-004.md) | 外设/寄存器 | linux-tools | SPI/I2C 屏与触摸：字库与位图存储布局 | Linux pinmux/设备树/工具 外设/寄存器速查表：字库与位图存储布局（Linux pwm/pinctrl/watchdog 子系统 · R08-004） |
| [r08-linux-tools-periph-005.md](./r08-linux-tools-periph-005.md) | 外设/寄存器 | linux-tools | 音频接口与采集：数字麦克风 I2S 采集 | Linux pinmux/设备树/工具 外设/寄存器速查表：数字麦克风 I2S 采集（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-005） |
| [r08-linux-tools-periph-006.md](./r08-linux-tools-periph-006.md) | 外设/寄存器 | linux-tools | 摄像头采集与接口：帧缓冲与 DMA 采集 | Linux pinmux/设备树/工具 外设/寄存器速查表：帧缓冲与 DMA 采集（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-006） |
| [r08-linux-tools-periph-007.md](./r08-linux-tools-periph-007.md) | 外设/寄存器 | linux-tools | 显示接口与图形：显示控制器图层叠加 | Linux pinmux/设备树/工具 外设/寄存器速查表：显示控制器图层叠加（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-007） |
| [r08-linux-tools-periph-008.md](./r08-linux-tools-periph-008.md) | 外设/寄存器 | linux-tools | 边缘 AI 推理与加速：摄像头推理流水线 | Linux pinmux/设备树/工具 外设/寄存器速查表：摄像头推理流水线（Device Tree Compiler（dtc 1.7.x） · R08-008） |
| [r08-linux-tools-wiring-001.md](./r08-linux-tools-wiring-001.md) | 模块接线 | linux-tools | 边缘 AI 推理与加速：CPU/TinyML 推理 | Linux pinmux/设备树/工具 模块接线速查表：CPU/TinyML 推理（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-001） |
| [r08-linux-tools-wiring-002.md](./r08-linux-tools-wiring-002.md) | 模块接线 | linux-tools | SPI/I2C 屏与触摸：背光 PWM 调光频率 | Linux pinmux/设备树/工具 模块接线速查表：背光 PWM 调光频率（Device Tree Compiler（dtc 1.7.x） · R08-002） |
| [r08-linux-tools-wiring-003.md](./r08-linux-tools-wiring-003.md) | 模块接线 | linux-tools | 音频接口与采集：ADC 麦克风采样与偏置 | Linux pinmux/设备树/工具 模块接线速查表：ADC 麦克风采样与偏置（Linux pwm/pinctrl/watchdog 子系统 · R08-003） |
| [r08-linux-tools-wiring-004.md](./r08-linux-tools-wiring-004.md) | 模块接线 | linux-tools | 摄像头采集与接口：自动曝光与白平衡 | Linux pinmux/设备树/工具 模块接线速查表：自动曝光与白平衡（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-004） |
| [r08-linux-tools-wiring-005.md](./r08-linux-tools-wiring-005.md) | 模块接线 | linux-tools | 显示接口与图形：帧缓冲双缓冲与撕裂 | Linux pinmux/设备树/工具 模块接线速查表：帧缓冲双缓冲与撕裂（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-005） |
| [r08-linux-tools-wiring-006.md](./r08-linux-tools-wiring-006.md) | 模块接线 | linux-tools | 边缘 AI 推理与加速：模型转换与校准集 | Linux pinmux/设备树/工具 模块接线速查表：模型转换与校准集（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-006） |
| [r08-linux-tools-toolchain-001.md](./r08-linux-tools-toolchain-001.md) | 工具链命令 | linux-tools | 音频接口与采集：音频采样率换算 | Linux pinmux/设备树/工具 工具链命令速查表：音频采样率换算（Device Tree Compiler（dtc 1.7.x） · R08-001） |
| [r08-linux-tools-toolchain-002.md](./r08-linux-tools-toolchain-002.md) | 工具链命令 | linux-tools | 摄像头采集与接口：摄像头供电与去耦 | Linux pinmux/设备树/工具 工具链命令速查表：摄像头供电与去耦（Linux pwm/pinctrl/watchdog 子系统 · R08-002） |
| [r08-linux-tools-toolchain-003.md](./r08-linux-tools-toolchain-003.md) | 工具链命令 | linux-tools | 显示接口与图形：显示电源上电时序 | Linux pinmux/设备树/工具 工具链命令速查表：显示电源上电时序（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-003） |
| [r08-linux-tools-toolchain-004.md](./r08-linux-tools-toolchain-004.md) | 工具链命令 | linux-tools | 边缘 AI 推理与加速：关键词唤醒 KWS | Linux pinmux/设备树/工具 工具链命令速查表：关键词唤醒 KWS（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-004） |
| [r08-linux-tools-toolchain-005.md](./r08-linux-tools-toolchain-005.md) | 工具链命令 | linux-tools | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | Linux pinmux/设备树/工具 工具链命令速查表：SPI 屏 DMA 刷新（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-005） |
| [r08-linux-tools-toolchain-006.md](./r08-linux-tools-toolchain-006.md) | 工具链命令 | linux-tools | 音频接口与采集：音频缓冲欠载处理 | Linux pinmux/设备树/工具 工具链命令速查表：音频缓冲欠载处理（Device Tree Compiler（dtc 1.7.x） · R08-006） |
| [r08-linux-tools-toolchain-007.md](./r08-linux-tools-toolchain-007.md) | 工具链命令 | linux-tools | 摄像头采集与接口：排线长度与信号完整性 | Linux pinmux/设备树/工具 工具链命令速查表：排线长度与信号完整性（Linux pwm/pinctrl/watchdog 子系统 · R08-007） |
| [r08-linux-tools-toolchain-008.md](./r08-linux-tools-toolchain-008.md) | 工具链命令 | linux-tools | 显示接口与图形：DSI 命令与 DCS | Linux pinmux/设备树/工具 工具链命令速查表：DSI 命令与 DCS（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-008） |
| [r08-linux-tools-error-001.md](./r08-linux-tools-error-001.md) | 错误码 | linux-tools | 显示接口与图形：多图层透明度混合 | Linux pinmux/设备树/工具 错误码速查表：多图层透明度混合（Linux pwm/pinctrl/watchdog 子系统 · R08-001） |
| [r08-linux-tools-error-002.md](./r08-linux-tools-error-002.md) | 错误码 | linux-tools | 边缘 AI 推理与加速：内存带宽与推理 | Linux pinmux/设备树/工具 错误码速查表：内存带宽与推理（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-002） |
| [r08-linux-tools-error-003.md](./r08-linux-tools-error-003.md) | 错误码 | linux-tools | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | Linux pinmux/设备树/工具 错误码速查表：RGB565 颜色格式转换（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-003） |
| [r08-linux-tools-error-004.md](./r08-linux-tools-error-004.md) | 错误码 | linux-tools | 音频接口与采集：音频回环测试方法 | Linux pinmux/设备树/工具 错误码速查表：音频回环测试方法（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-004） |
| [r08-linux-tools-error-005.md](./r08-linux-tools-error-005.md) | 错误码 | linux-tools | 摄像头采集与接口：摄像头帧丢弃排查 | Linux pinmux/设备树/工具 错误码速查表：摄像头帧丢弃排查（Device Tree Compiler（dtc 1.7.x） · R08-005） |
| [r08-linux-tools-error-006.md](./r08-linux-tools-error-006.md) | 错误码 | linux-tools | 显示接口与图形：显示色彩格式与色深 | Linux pinmux/设备树/工具 错误码速查表：显示色彩格式与色深（Linux pwm/pinctrl/watchdog 子系统 · R08-006） |
| [r08-linux-tools-api-001.md](./r08-linux-tools-api-001.md) | API 对照 | linux-tools | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | Linux pinmux/设备树/工具 API 对照速查表：OLED 对比度与偏压设置（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-001） |
| [r08-linux-tools-api-002.md](./r08-linux-tools-api-002.md) | API 对照 | linux-tools | 音频接口与采集：麦克风增益与高通滤波 | Linux pinmux/设备树/工具 API 对照速查表：麦克风增益与高通滤波（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-002） |
| [r08-linux-tools-api-003.md](./r08-linux-tools-api-003.md) | API 对照 | linux-tools | 摄像头采集与接口：摄像头时钟干扰 | Linux pinmux/设备树/工具 API 对照速查表：摄像头时钟干扰（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-003） |
| [r08-linux-tools-api-004.md](./r08-linux-tools-api-004.md) | API 对照 | linux-tools | 显示接口与图形：DRM/KMS 显示管线 | Linux pinmux/设备树/工具 API 对照速查表：DRM/KMS 显示管线（Device Tree Compiler（dtc 1.7.x） · R08-004） |
| [r08-linux-tools-api-005.md](./r08-linux-tools-api-005.md) | API 对照 | linux-tools | 边缘 AI 推理与加速：推理功耗与散热 | Linux pinmux/设备树/工具 API 对照速查表：推理功耗与散热（Linux pwm/pinctrl/watchdog 子系统 · R08-005） |
| [r08-linux-tools-api-006.md](./r08-linux-tools-api-006.md) | API 对照 | linux-tools | SPI/I2C 屏与触摸：TFT 复位与上电时序 | Linux pinmux/设备树/工具 API 对照速查表：TFT 复位与上电时序（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-006） |
| [r08-linux-tools-porting-001.md](./r08-linux-tools-porting-001.md) | 移植/验证 | linux-tools | 摄像头采集与接口：摄像头待机功耗 | Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 5 迁到 Linux pinmux/设备树/工具——摄像头待机功耗（树莓派 5 → Linux pinmux/设备树/工具 · R08-001） |
| [r08-linux-tools-porting-002.md](./r08-linux-tools-porting-002.md) | 移植/验证 | linux-tools | 显示接口与图形：显示撕裂与 VSYNC | Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——显示撕裂与 VSYNC（ESP32-S3 → Linux pinmux/设备树/工具 · R08-002） |
| [r08-linux-tools-porting-003.md](./r08-linux-tools-porting-003.md) | 移植/验证 | linux-tools | 边缘 AI 推理与加速：边缘模型存储与加载 | Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568 迁到 Linux pinmux/设备树/工具——边缘模型存储与加载（RK3568 → Linux pinmux/设备树/工具 · R08-003） |
| [r08-linux-tools-porting-004.md](./r08-linux-tools-porting-004.md) | 移植/验证 | linux-tools | SPI/I2C 屏与触摸：低功耗显示刷新策略 | Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——低功耗显示刷新策略（全志 H3 → Linux pinmux/设备树/工具 · R08-004） |
| [r08-linux-tools-porting-005.md](./r08-linux-tools-porting-005.md) | 移植/验证 | linux-tools | 音频接口与采集：音频 THD 测量 | Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——音频 THD 测量（ESP32-S3 → Linux pinmux/设备树/工具 · R08-005） |
| [r08-other-sbc-pinout-001.md](./r08-other-sbc-pinout-001.md) | 引脚映射 | other-sbc | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | BeagleBone Black 引脚映射速查表：SPI 屏片选与 DC 时序（BeagleBone Black（AM335x） · R08-001） |
| [r08-other-sbc-pinout-002.md](./r08-other-sbc-pinout-002.md) | 引脚映射 | other-sbc | 音频接口与采集：I2S 主从时钟与采样率 | NVIDIA Jetson 引脚映射速查表：I2S 主从时钟与采样率（NVIDIA Jetson Nano/Orin Nano · R08-002） |
| [r08-other-sbc-pinout-003.md](./r08-other-sbc-pinout-003.md) | 引脚映射 | other-sbc | 摄像头采集与接口：SPI/UART 摄像头模块时序 | Orange Pi/NanoPi 引脚映射速查表：SPI/UART 摄像头模块时序（Orange Pi Zero 3/Orange Pi 3B · R08-003） |
| [r08-other-sbc-pinout-004.md](./r08-other-sbc-pinout-004.md) | 引脚映射 | other-sbc | 显示接口与图形：小尺寸 SPI 屏行场同步 | Orange Pi/NanoPi 引脚映射速查表：小尺寸 SPI 屏行场同步（NanoPi NEO3/R6S · R08-004） |
| [r08-other-sbc-pinout-005.md](./r08-other-sbc-pinout-005.md) | 引脚映射 | other-sbc | 边缘 AI 推理与加速：TinyML 模型量化 int8 | Lichee RV（D1） 引脚映射速查表：TinyML 模型量化 int8（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-005） |
| [r08-other-sbc-pinout-006.md](./r08-other-sbc-pinout-006.md) | 引脚映射 | other-sbc | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | BeagleBone Black 引脚映射速查表：SPI 时钟频率与刷新率（BeagleBone Black（AM335x） · R08-006） |
| [r08-other-sbc-pinout-007.md](./r08-other-sbc-pinout-007.md) | 引脚映射 | other-sbc | 音频接口与采集：I2S 位深与帧格式 | NVIDIA Jetson 引脚映射速查表：I2S 位深与帧格式（NVIDIA Jetson Nano/Orin Nano · R08-007） |
| [r08-other-sbc-pinout-008.md](./r08-other-sbc-pinout-008.md) | 引脚映射 | other-sbc | 摄像头采集与接口：摄像头串口链路 通道与速率 | Orange Pi/NanoPi 引脚映射速查表：摄像头串口链路 通道与速率（Orange Pi Zero 3/Orange Pi 3B · R08-008） |
| [r08-other-sbc-pinout-009.md](./r08-other-sbc-pinout-009.md) | 引脚映射 | other-sbc | 显示接口与图形：SPI 屏初始化与通道核对 | Orange Pi/NanoPi 引脚映射速查表：SPI 屏初始化与通道核对（NanoPi NEO3/R6S · R08-009） |
| [r08-other-sbc-pinout-010.md](./r08-other-sbc-pinout-010.md) | 引脚映射 | other-sbc | 边缘 AI 推理与加速：模型算子与内存规划 | Lichee RV（D1） 引脚映射速查表：模型算子与内存规划（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-010） |
| [r08-other-sbc-pinout-011.md](./r08-other-sbc-pinout-011.md) | 引脚映射 | other-sbc | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | BeagleBone Black 引脚映射速查表：I2C OLED 地址与页刷新（BeagleBone Black（AM335x） · R08-011） |
| [r08-other-sbc-pinout-012.md](./r08-other-sbc-pinout-012.md) | 引脚映射 | other-sbc | 音频接口与采集：I2S DMA 循环缓冲 | NVIDIA Jetson 引脚映射速查表：I2S DMA 循环缓冲（NVIDIA Jetson Nano/Orin Nano · R08-012） |
| [r08-other-sbc-pinout-013.md](./r08-other-sbc-pinout-013.md) | 引脚映射 | other-sbc | 摄像头采集与接口：摄像头 I2C 配置寄存器 | Orange Pi/NanoPi 引脚映射速查表：摄像头 I2C 配置寄存器（Orange Pi Zero 3/Orange Pi 3B · R08-013） |
| [r08-other-sbc-pinout-014.md](./r08-other-sbc-pinout-014.md) | 引脚映射 | other-sbc | 显示接口与图形：SPI 屏与排线 | Orange Pi/NanoPi 引脚映射速查表：SPI 屏与排线（NanoPi NEO3/R6S · R08-014） |
| [r08-other-sbc-pinout-015.md](./r08-other-sbc-pinout-015.md) | 引脚映射 | other-sbc | 边缘 AI 推理与加速：Tensor Arena 大小估算 | Lichee RV（D1） 引脚映射速查表：Tensor Arena 大小估算（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-015） |
| [r08-other-sbc-pinout-016.md](./r08-other-sbc-pinout-016.md) | 引脚映射 | other-sbc | SPI/I2C 屏与触摸：字库与位图存储布局 | BeagleBone Black 引脚映射速查表：字库与位图存储布局（BeagleBone Black（AM335x） · R08-016） |
| [r08-other-sbc-pinout-017.md](./r08-other-sbc-pinout-017.md) | 引脚映射 | other-sbc | 音频接口与采集：数字麦克风 I2S 采集 | NVIDIA Jetson 引脚映射速查表：数字麦克风 I2S 采集（NVIDIA Jetson Nano/Orin Nano · R08-017） |
| [r08-other-sbc-pinout-018.md](./r08-other-sbc-pinout-018.md) | 引脚映射 | other-sbc | 摄像头采集与接口：摄像头模块时钟与帧同步 | Orange Pi/NanoPi 引脚映射速查表：摄像头模块时钟与帧同步（Orange Pi Zero 3/Orange Pi 3B · R08-018） |
| [r08-other-sbc-pinout-019.md](./r08-other-sbc-pinout-019.md) | 引脚映射 | other-sbc | 显示接口与图形：小屏显示输出配置 | Orange Pi/NanoPi 引脚映射速查表：小屏显示输出配置（NanoPi NEO3/R6S · R08-019） |
| [r08-other-sbc-pinout-020.md](./r08-other-sbc-pinout-020.md) | 引脚映射 | other-sbc | 边缘 AI 推理与加速：推理时延测量 | Lichee RV（D1） 引脚映射速查表：推理时延测量（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-020） |
| [r08-other-sbc-pinout-021.md](./r08-other-sbc-pinout-021.md) | 引脚映射 | other-sbc | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | BeagleBone Black 引脚映射速查表：LVGL 缓冲与刷新区域（BeagleBone Black（AM335x） · R08-021） |
| [r08-other-sbc-pinout-022.md](./r08-other-sbc-pinout-022.md) | 引脚映射 | other-sbc | 音频接口与采集：I2S 与 I2S 接口差异 | NVIDIA Jetson 引脚映射速查表：I2S 与 I2S 接口差异（NVIDIA Jetson Nano/Orin Nano · R08-022） |
| [r08-other-sbc-periph-001.md](./r08-other-sbc-periph-001.md) | 外设/寄存器 | other-sbc | 摄像头采集与接口：摄像头模块时钟与帧同步 | NVIDIA Jetson 外设/寄存器速查表：摄像头模块时钟与帧同步（NVIDIA Jetson Nano/Orin Nano · R08-001） |
| [r08-other-sbc-periph-002.md](./r08-other-sbc-periph-002.md) | 外设/寄存器 | other-sbc | 显示接口与图形：小屏显示输出配置 | Orange Pi/NanoPi 外设/寄存器速查表：小屏显示输出配置（Orange Pi Zero 3/Orange Pi 3B · R08-002） |
| [r08-other-sbc-periph-003.md](./r08-other-sbc-periph-003.md) | 外设/寄存器 | other-sbc | 边缘 AI 推理与加速：推理时延测量 | Orange Pi/NanoPi 外设/寄存器速查表：推理时延测量（NanoPi NEO3/R6S · R08-003） |
| [r08-other-sbc-periph-004.md](./r08-other-sbc-periph-004.md) | 外设/寄存器 | other-sbc | SPI/I2C 屏与触摸：字库与位图存储布局 | Lichee RV（D1） 外设/寄存器速查表：字库与位图存储布局（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-004） |
| [r08-other-sbc-periph-005.md](./r08-other-sbc-periph-005.md) | 外设/寄存器 | other-sbc | 音频接口与采集：数字麦克风 I2S 采集 | BeagleBone Black 外设/寄存器速查表：数字麦克风 I2S 采集（BeagleBone Black（AM335x） · R08-005） |
| [r08-other-sbc-periph-006.md](./r08-other-sbc-periph-006.md) | 外设/寄存器 | other-sbc | 摄像头采集与接口：帧缓冲与 DMA 采集 | NVIDIA Jetson 外设/寄存器速查表：帧缓冲与 DMA 采集（NVIDIA Jetson Nano/Orin Nano · R08-006） |
| [r08-other-sbc-periph-007.md](./r08-other-sbc-periph-007.md) | 外设/寄存器 | other-sbc | 显示接口与图形：显示图层与窗口裁剪 | Orange Pi/NanoPi 外设/寄存器速查表：显示图层与窗口裁剪（Orange Pi Zero 3/Orange Pi 3B · R08-007） |
| [r08-other-sbc-periph-008.md](./r08-other-sbc-periph-008.md) | 外设/寄存器 | other-sbc | 边缘 AI 推理与加速：摄像头推理流水线 | Orange Pi/NanoPi 外设/寄存器速查表：摄像头推理流水线（NanoPi NEO3/R6S · R08-008） |
| [r08-other-sbc-periph-009.md](./r08-other-sbc-periph-009.md) | 外设/寄存器 | other-sbc | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | Lichee RV（D1） 外设/寄存器速查表：LVGL 缓冲与刷新区域（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-009） |
| [r08-other-sbc-periph-010.md](./r08-other-sbc-periph-010.md) | 外设/寄存器 | other-sbc | 音频接口与采集：I2S 与 I2S 接口差异 | BeagleBone Black 外设/寄存器速查表：I2S 与 I2S 接口差异（BeagleBone Black（AM335x） · R08-010） |
| [r08-other-sbc-periph-011.md](./r08-other-sbc-periph-011.md) | 外设/寄存器 | other-sbc | 摄像头采集与接口：JPEG 帧获取与解码 | NVIDIA Jetson 外设/寄存器速查表：JPEG 帧获取与解码（NVIDIA Jetson Nano/Orin Nano · R08-011） |
| [r08-other-sbc-periph-012.md](./r08-other-sbc-periph-012.md) | 外设/寄存器 | other-sbc | 显示接口与图形：DMA/CPU 图形填充 | Orange Pi/NanoPi 外设/寄存器速查表：DMA/CPU 图形填充（Orange Pi Zero 3/Orange Pi 3B · R08-012） |
| [r08-other-sbc-periph-013.md](./r08-other-sbc-periph-013.md) | 外设/寄存器 | other-sbc | 边缘 AI 推理与加速：TinyML 算子适配 | Orange Pi/NanoPi 外设/寄存器速查表：TinyML 算子适配（NanoPi NEO3/R6S · R08-013） |
| [r08-other-sbc-periph-014.md](./r08-other-sbc-periph-014.md) | 外设/寄存器 | other-sbc | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | Lichee RV（D1） 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-014） |
| [r08-other-sbc-periph-015.md](./r08-other-sbc-periph-015.md) | 外设/寄存器 | other-sbc | 音频接口与采集：PWM 音频与低通滤波 | BeagleBone Black 外设/寄存器速查表：PWM 音频与低通滤波（BeagleBone Black（AM335x） · R08-015） |
| [r08-other-sbc-periph-016.md](./r08-other-sbc-periph-016.md) | 外设/寄存器 | other-sbc | 摄像头采集与接口：自动曝光与白平衡 | NVIDIA Jetson 外设/寄存器速查表：自动曝光与白平衡（NVIDIA Jetson Nano/Orin Nano · R08-016） |
| [r08-other-sbc-wiring-001.md](./r08-other-sbc-wiring-001.md) | 模块接线 | other-sbc | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | Orange Pi/NanoPi 模块接线速查表：GPU 推理与 GPU 推理运行时（Orange Pi Zero 3/Orange Pi 3B · R08-001） |
| [r08-other-sbc-wiring-002.md](./r08-other-sbc-wiring-002.md) | 模块接线 | other-sbc | SPI/I2C 屏与触摸：背光 PWM 调光频率 | Orange Pi/NanoPi 模块接线速查表：背光 PWM 调光频率（NanoPi NEO3/R6S · R08-002） |
| [r08-other-sbc-wiring-003.md](./r08-other-sbc-wiring-003.md) | 模块接线 | other-sbc | 音频接口与采集：ADC 麦克风采样与偏置 | Lichee RV（D1） 模块接线速查表：ADC 麦克风采样与偏置（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-003） |
| [r08-other-sbc-wiring-004.md](./r08-other-sbc-wiring-004.md) | 模块接线 | other-sbc | 摄像头采集与接口：自动曝光与白平衡 | BeagleBone Black 模块接线速查表：自动曝光与白平衡（BeagleBone Black（AM335x） · R08-004） |
| [r08-other-sbc-wiring-005.md](./r08-other-sbc-wiring-005.md) | 模块接线 | other-sbc | 显示接口与图形：帧缓冲双缓冲与撕裂 | NVIDIA Jetson 模块接线速查表：帧缓冲双缓冲与撕裂（NVIDIA Jetson Nano/Orin Nano · R08-005） |
| [r08-other-sbc-wiring-006.md](./r08-other-sbc-wiring-006.md) | 模块接线 | other-sbc | 边缘 AI 推理与加速：模型转换与校准集 | Orange Pi/NanoPi 模块接线速查表：模型转换与校准集（Orange Pi Zero 3/Orange Pi 3B · R08-006） |
| [r08-other-sbc-wiring-007.md](./r08-other-sbc-wiring-007.md) | 模块接线 | other-sbc | SPI/I2C 屏与触摸：SPI 屏初始化序列 | Orange Pi/NanoPi 模块接线速查表：SPI 屏初始化序列（NanoPi NEO3/R6S · R08-007） |
| [r08-other-sbc-wiring-008.md](./r08-other-sbc-wiring-008.md) | 模块接线 | other-sbc | 音频接口与采集：DAC 与功放使能时序 | Lichee RV（D1） 模块接线速查表：DAC 与功放使能时序（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-008） |
| [r08-other-sbc-wiring-009.md](./r08-other-sbc-wiring-009.md) | 模块接线 | other-sbc | 摄像头采集与接口：摄像头分辨率与帧率 | BeagleBone Black 模块接线速查表：摄像头分辨率与帧率（BeagleBone Black（AM335x） · R08-009） |
| [r08-other-sbc-wiring-010.md](./r08-other-sbc-wiring-010.md) | 模块接线 | other-sbc | 显示接口与图形：SPI 时钟与刷新率 | NVIDIA Jetson 模块接线速查表：SPI 时钟与刷新率（NVIDIA Jetson Nano/Orin Nano · R08-010） |
| [r08-other-sbc-wiring-011.md](./r08-other-sbc-wiring-011.md) | 模块接线 | other-sbc | 边缘 AI 推理与加速：NMS 后处理 | Orange Pi/NanoPi 模块接线速查表：NMS 后处理（Orange Pi Zero 3/Orange Pi 3B · R08-011） |
| [r08-other-sbc-toolchain-001.md](./r08-other-sbc-toolchain-001.md) | 工具链命令 | other-sbc | 音频接口与采集：音频采样率换算 | Orange Pi/NanoPi 工具链命令速查表：音频采样率换算（NanoPi NEO3/R6S · R08-001） |
| [r08-other-sbc-toolchain-002.md](./r08-other-sbc-toolchain-002.md) | 工具链命令 | other-sbc | 摄像头采集与接口：摄像头供电与去耦 | Lichee RV（D1） 工具链命令速查表：摄像头供电与去耦（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-002） |
| [r08-other-sbc-toolchain-003.md](./r08-other-sbc-toolchain-003.md) | 工具链命令 | other-sbc | 显示接口与图形：显示电源上电时序 | BeagleBone Black 工具链命令速查表：显示电源上电时序（BeagleBone Black（AM335x） · R08-003） |
| [r08-other-sbc-toolchain-004.md](./r08-other-sbc-toolchain-004.md) | 工具链命令 | other-sbc | 边缘 AI 推理与加速：关键词唤醒 KWS | NVIDIA Jetson 工具链命令速查表：关键词唤醒 KWS（NVIDIA Jetson Nano/Orin Nano · R08-004） |
| [r08-other-sbc-toolchain-005.md](./r08-other-sbc-toolchain-005.md) | 工具链命令 | other-sbc | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | Orange Pi/NanoPi 工具链命令速查表：SPI 屏 DMA 刷新（Orange Pi Zero 3/Orange Pi 3B · R08-005） |
| [r08-other-sbc-toolchain-006.md](./r08-other-sbc-toolchain-006.md) | 工具链命令 | other-sbc | 音频接口与采集：音频缓冲欠载处理 | Orange Pi/NanoPi 工具链命令速查表：音频缓冲欠载处理（NanoPi NEO3/R6S · R08-006） |
| [r08-other-sbc-toolchain-007.md](./r08-other-sbc-toolchain-007.md) | 工具链命令 | other-sbc | 摄像头采集与接口：排线长度与信号完整性 | Lichee RV（D1） 工具链命令速查表：排线长度与信号完整性（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-007） |
| [r08-other-sbc-toolchain-008.md](./r08-other-sbc-toolchain-008.md) | 工具链命令 | other-sbc | 显示接口与图形：屏初始化命令序列 | BeagleBone Black 工具链命令速查表：屏初始化命令序列（BeagleBone Black（AM335x） · R08-008） |
| [r08-other-sbc-toolchain-009.md](./r08-other-sbc-toolchain-009.md) | 工具链命令 | other-sbc | 边缘 AI 推理与加速：视觉唤醒词 | NVIDIA Jetson 工具链命令速查表：视觉唤醒词（NVIDIA Jetson Nano/Orin Nano · R08-009） |
| [r08-other-sbc-toolchain-010.md](./r08-other-sbc-toolchain-010.md) | 工具链命令 | other-sbc | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | Orange Pi/NanoPi 工具链命令速查表：显示屏排线与电平匹配（Orange Pi Zero 3/Orange Pi 3B · R08-010） |
| [r08-other-sbc-toolchain-011.md](./r08-other-sbc-toolchain-011.md) | 工具链命令 | other-sbc | 音频接口与采集：音量调节与限幅 | Orange Pi/NanoPi 工具链命令速查表：音量调节与限幅（NanoPi NEO3/R6S · R08-011） |
| [r08-other-sbc-toolchain-012.md](./r08-other-sbc-toolchain-012.md) | 工具链命令 | other-sbc | 摄像头采集与接口：串口/SPI 帧协议解析 | Lichee RV（D1） 工具链命令速查表：串口/SPI 帧协议解析（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-012） |
| [r08-other-sbc-toolchain-013.md](./r08-other-sbc-toolchain-013.md) | 工具链命令 | other-sbc | 显示接口与图形：显示旋转与镜像 | BeagleBone Black 工具链命令速查表：显示旋转与镜像（BeagleBone Black（AM335x） · R08-013） |
| [r08-other-sbc-toolchain-014.md](./r08-other-sbc-toolchain-014.md) | 工具链命令 | other-sbc | 边缘 AI 推理与加速：模型剪枝与蒸馏 | NVIDIA Jetson 工具链命令速查表：模型剪枝与蒸馏（NVIDIA Jetson Nano/Orin Nano · R08-014） |
| [r08-other-sbc-toolchain-015.md](./r08-other-sbc-toolchain-015.md) | 工具链命令 | other-sbc | SPI/I2C 屏与触摸：屏幕供电与去耦 | Orange Pi/NanoPi 工具链命令速查表：屏幕供电与去耦（Orange Pi Zero 3/Orange Pi 3B · R08-015） |
| [r08-other-sbc-toolchain-016.md](./r08-other-sbc-toolchain-016.md) | 工具链命令 | other-sbc | 音频接口与采集：音频回环测试方法 | Orange Pi/NanoPi 工具链命令速查表：音频回环测试方法（NanoPi NEO3/R6S · R08-016） |
| [r08-other-sbc-error-001.md](./r08-other-sbc-error-001.md) | 错误码 | other-sbc | 显示接口与图形：窗口叠加与透明色 | Lichee RV（D1） 错误码速查表：窗口叠加与透明色（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-001） |
| [r08-other-sbc-error-002.md](./r08-other-sbc-error-002.md) | 错误码 | other-sbc | 边缘 AI 推理与加速：内存带宽与推理 | BeagleBone Black 错误码速查表：内存带宽与推理（BeagleBone Black（AM335x） · R08-002） |
| [r08-other-sbc-error-003.md](./r08-other-sbc-error-003.md) | 错误码 | other-sbc | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | NVIDIA Jetson 错误码速查表：RGB565 颜色格式转换（NVIDIA Jetson Nano/Orin Nano · R08-003） |
| [r08-other-sbc-error-004.md](./r08-other-sbc-error-004.md) | 错误码 | other-sbc | 音频接口与采集：音频回环测试方法 | Orange Pi/NanoPi 错误码速查表：音频回环测试方法（Orange Pi Zero 3/Orange Pi 3B · R08-004） |
| [r08-other-sbc-error-005.md](./r08-other-sbc-error-005.md) | 错误码 | other-sbc | 摄像头采集与接口：摄像头帧丢弃排查 | Orange Pi/NanoPi 错误码速查表：摄像头帧丢弃排查（NanoPi NEO3/R6S · R08-005） |
| [r08-other-sbc-error-006.md](./r08-other-sbc-error-006.md) | 错误码 | other-sbc | 显示接口与图形：显示色彩格式与色深 | Lichee RV（D1） 错误码速查表：显示色彩格式与色深（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-006） |
| [r08-other-sbc-error-007.md](./r08-other-sbc-error-007.md) | 错误码 | other-sbc | 边缘 AI 推理与加速：双缓冲采集推理 | BeagleBone Black 错误码速查表：双缓冲采集推理（BeagleBone Black（AM335x） · R08-007） |
| [r08-other-sbc-error-008.md](./r08-other-sbc-error-008.md) | 错误码 | other-sbc | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | NVIDIA Jetson 错误码速查表：SPI 屏双缓冲与撕裂（NVIDIA Jetson Nano/Orin Nano · R08-008） |
| [r08-other-sbc-error-009.md](./r08-other-sbc-error-009.md) | 错误码 | other-sbc | 音频接口与采集：I2S 引脚复用核对 | Orange Pi/NanoPi 错误码速查表：I2S 引脚复用核对（Orange Pi Zero 3/Orange Pi 3B · R08-009） |
| [r08-other-sbc-error-010.md](./r08-other-sbc-error-010.md) | 错误码 | other-sbc | 摄像头采集与接口：图像旋转与裁剪 | Orange Pi/NanoPi 错误码速查表：图像旋转与裁剪（NanoPi NEO3/R6S · R08-010） |
| [r08-other-sbc-error-011.md](./r08-other-sbc-error-011.md) | 错误码 | other-sbc | 显示接口与图形：帧缓冲内存预算 | Lichee RV（D1） 错误码速查表：帧缓冲内存预算（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-011） |
| [r08-other-sbc-error-012.md](./r08-other-sbc-error-012.md) | 错误码 | other-sbc | 边缘 AI 推理与加速：模型版本与校验 | BeagleBone Black 错误码速查表：模型版本与校验（BeagleBone Black（AM335x） · R08-012） |
| [r08-other-sbc-api-001.md](./r08-other-sbc-api-001.md) | API 对照 | other-sbc | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | BeagleBone Black API 对照速查表：OLED 对比度与偏压设置（BeagleBone Black（AM335x） · R08-001） |
| [r08-other-sbc-api-002.md](./r08-other-sbc-api-002.md) | API 对照 | other-sbc | 音频接口与采集：麦克风增益与高通滤波 | NVIDIA Jetson API 对照速查表：麦克风增益与高通滤波（NVIDIA Jetson Nano/Orin Nano · R08-002） |
| [r08-other-sbc-api-003.md](./r08-other-sbc-api-003.md) | API 对照 | other-sbc | 摄像头采集与接口：摄像头时钟干扰 | Orange Pi/NanoPi API 对照速查表：摄像头时钟干扰（Orange Pi Zero 3/Orange Pi 3B · R08-003） |
| [r08-other-sbc-api-004.md](./r08-other-sbc-api-004.md) | API 对照 | other-sbc | 显示接口与图形：图形显示管线 | Orange Pi/NanoPi API 对照速查表：图形显示管线（NanoPi NEO3/R6S · R08-004） |
| [r08-other-sbc-api-005.md](./r08-other-sbc-api-005.md) | API 对照 | other-sbc | 边缘 AI 推理与加速：推理功耗与散热 | Lichee RV（D1） API 对照速查表：推理功耗与散热（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-005） |
| [r08-other-sbc-api-006.md](./r08-other-sbc-api-006.md) | API 对照 | other-sbc | SPI/I2C 屏与触摸：TFT 复位与上电时序 | BeagleBone Black API 对照速查表：TFT 复位与上电时序（BeagleBone Black（AM335x） · R08-006） |
| [r08-other-sbc-api-007.md](./r08-other-sbc-api-007.md) | API 对照 | other-sbc | 音频接口与采集：麦克风偏置与隔直电容 | NVIDIA Jetson API 对照速查表：麦克风偏置与隔直电容（NVIDIA Jetson Nano/Orin Nano · R08-007） |
| [r08-other-sbc-api-008.md](./r08-other-sbc-api-008.md) | API 对照 | other-sbc | 摄像头采集与接口：图像格式 RGB/YUV | Orange Pi/NanoPi API 对照速查表：图像格式 RGB/YUV（Orange Pi Zero 3/Orange Pi 3B · R08-008） |
| [r08-other-sbc-api-009.md](./r08-other-sbc-api-009.md) | API 对照 | other-sbc | 显示接口与图形：显示图案与刷新调试 | Orange Pi/NanoPi API 对照速查表：显示图案与刷新调试（NanoPi NEO3/R6S · R08-009） |
| [r08-other-sbc-api-010.md](./r08-other-sbc-api-010.md) | API 对照 | other-sbc | 边缘 AI 推理与加速：量化误差评估 | Lichee RV（D1） API 对照速查表：量化误差评估（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-010） |
| [r08-other-sbc-api-011.md](./r08-other-sbc-api-011.md) | API 对照 | other-sbc | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | BeagleBone Black API 对照速查表：SPI 屏窗口裁剪（BeagleBone Black（AM335x） · R08-011） |
| [r08-other-sbc-api-012.md](./r08-other-sbc-api-012.md) | API 对照 | other-sbc | 音频接口与采集：扬声器功率与阻抗匹配 | NVIDIA Jetson API 对照速查表：扬声器功率与阻抗匹配（NVIDIA Jetson Nano/Orin Nano · R08-012） |
| [r08-other-sbc-api-013.md](./r08-other-sbc-api-013.md) | API 对照 | other-sbc | 摄像头采集与接口：低照度与补光 | Orange Pi/NanoPi API 对照速查表：低照度与补光（Orange Pi Zero 3/Orange Pi 3B · R08-013） |
| [r08-other-sbc-porting-001.md](./r08-other-sbc-porting-001.md) | 移植/验证 | other-sbc | 摄像头采集与接口：摄像头待机功耗 | NVIDIA Jetson 移植/验证速查表：从 树莓派 5 迁到 NVIDIA Jetson——摄像头待机功耗（树莓派 5 → NVIDIA Jetson · R08-001） |
| [r08-other-sbc-porting-002.md](./r08-other-sbc-porting-002.md) | 移植/验证 | other-sbc | 显示接口与图形：显示撕裂与刷新同步 | Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——显示撕裂与刷新同步（全志 H3 → Orange Pi/NanoPi · R08-002） |
| [r08-other-sbc-porting-003.md](./r08-other-sbc-porting-003.md) | 移植/验证 | other-sbc | 边缘 AI 推理与加速：边缘模型存储与加载 | Orange Pi/NanoPi 移植/验证速查表：从 ESP32-S3 迁到 Orange Pi/NanoPi——边缘模型存储与加载（ESP32-S3 → Orange Pi/NanoPi · R08-003） |
| [r08-other-sbc-porting-004.md](./r08-other-sbc-porting-004.md) | 移植/验证 | other-sbc | SPI/I2C 屏与触摸：低功耗显示刷新策略 | Lichee RV（D1） 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Lichee RV（D1）——低功耗显示刷新策略（Linux pinmux/设备树/工具 → Lichee RV（D1） · R08-004） |
| [r08-other-sbc-porting-005.md](./r08-other-sbc-porting-005.md) | 移植/验证 | other-sbc | 音频接口与采集：音频 THD 测量 | BeagleBone Black 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 BeagleBone Black——音频 THD 测量（Linux pinmux/设备树/工具 → BeagleBone Black · R08-005） |
| [r08-other-sbc-porting-006.md](./r08-other-sbc-porting-006.md) | 移植/验证 | other-sbc | 摄像头采集与接口：图像校验与坏帧 | NVIDIA Jetson 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 NVIDIA Jetson——图像校验与坏帧（Linux pinmux/设备树/工具 → NVIDIA Jetson · R08-006） |
| [r08-other-sbc-porting-007.md](./r08-other-sbc-porting-007.md) | 移植/验证 | other-sbc | 显示接口与图形：屏初始化参数读取 | Orange Pi/NanoPi 移植/验证速查表：从 RK3568 迁到 Orange Pi/NanoPi——屏初始化参数读取（RK3568 → Orange Pi/NanoPi · R08-007） |
| [r08-other-sbc-porting-008.md](./r08-other-sbc-porting-008.md) | 移植/验证 | other-sbc | 边缘 AI 推理与加速：外部推理模块调用 | Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——外部推理模块调用（全志 H3 → Orange Pi/NanoPi · R08-008） |
| [r08-other-sbc-porting-009.md](./r08-other-sbc-porting-009.md) | 移植/验证 | other-sbc | SPI/I2C 屏与触摸：显示内容 CRC 校验 | Lichee RV（D1） 移植/验证速查表：从 全志 H3 迁到 Lichee RV（D1）——显示内容 CRC 校验（全志 H3 → Lichee RV（D1） · R08-009） |
| [r08-other-sbc-porting-010.md](./r08-other-sbc-porting-010.md) | 移植/验证 | other-sbc | 音频接口与采集：音频 DMA 半传输中断 | BeagleBone Black 移植/验证速查表：从 全志 H3 迁到 BeagleBone Black——音频 DMA 半传输中断（全志 H3 → BeagleBone Black · R08-010） |
| [r08-rockchip-pinout-001.md](./r08-rockchip-pinout-001.md) | 引脚映射 | rockchip | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | RK3568 引脚映射速查表：SPI 屏片选与 DC 时序（RK3568（Rock 3A / 泰山派） · R08-001） |
| [r08-rockchip-pinout-002.md](./r08-rockchip-pinout-002.md) | 引脚映射 | rockchip | 音频接口与采集：I2S 主从时钟与采样率 | RK3566 引脚映射速查表：I2S 主从时钟与采样率（RK3566（Orange Pi 3B / Zero 3） · R08-002） |
| [r08-rockchip-pinout-003.md](./r08-rockchip-pinout-003.md) | 引脚映射 | rockchip | 摄像头采集与接口：SPI/UART 摄像头模块时序 | RK3588/RK3588S 引脚映射速查表：SPI/UART 摄像头模块时序（RK3588（Rock 5B / Orange Pi 5） · R08-003） |
| [r08-rockchip-pinout-004.md](./r08-rockchip-pinout-004.md) | 引脚映射 | rockchip | 显示接口与图形：并口 RGB 屏行场同步 | RK3588/RK3588S 引脚映射速查表：并口 RGB 屏行场同步（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-004） |
| [r08-rockchip-pinout-005.md](./r08-rockchip-pinout-005.md) | 引脚映射 | rockchip | 边缘 AI 推理与加速：TinyML 模型量化 int8 | RK3568 引脚映射速查表：TinyML 模型量化 int8（RK3568 EVB · R08-005） |
| [r08-rockchip-pinout-006.md](./r08-rockchip-pinout-006.md) | 引脚映射 | rockchip | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | RK3568 引脚映射速查表：SPI 时钟频率与刷新率（RK3568（Rock 3A / 泰山派） · R08-006） |
| [r08-rockchip-pinout-007.md](./r08-rockchip-pinout-007.md) | 引脚映射 | rockchip | 音频接口与采集：I2S 位深与帧格式 | RK3566 引脚映射速查表：I2S 位深与帧格式（RK3566（Orange Pi 3B / Zero 3） · R08-007） |
| [r08-rockchip-pinout-008.md](./r08-rockchip-pinout-008.md) | 引脚映射 | rockchip | 摄像头采集与接口：摄像头串口帧传输速率 | RK3588/RK3588S 引脚映射速查表：摄像头串口帧传输速率（RK3588（Rock 5B / Orange Pi 5） · R08-008） |
| [r08-rockchip-pinout-009.md](./r08-rockchip-pinout-009.md) | 引脚映射 | rockchip | 显示接口与图形：MIPI DSI 通道初始化 | RK3588/RK3588S 引脚映射速查表：MIPI DSI 通道初始化（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-009） |
| [r08-rockchip-pinout-010.md](./r08-rockchip-pinout-010.md) | 引脚映射 | rockchip | 边缘 AI 推理与加速：模型算子与内存规划 | RK3568 引脚映射速查表：模型算子与内存规划（RK3568 EVB · R08-010） |
| [r08-rockchip-pinout-011.md](./r08-rockchip-pinout-011.md) | 引脚映射 | rockchip | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | RK3568 引脚映射速查表：I2C OLED 地址与页刷新（RK3568（Rock 3A / 泰山派） · R08-011） |
| [r08-rockchip-pinout-012.md](./r08-rockchip-pinout-012.md) | 引脚映射 | rockchip | 音频接口与采集：I2S DMA 循环缓冲 | RK3566 引脚映射速查表：I2S DMA 循环缓冲（RK3566（Orange Pi 3B / Zero 3） · R08-012） |
| [r08-rockchip-pinout-013.md](./r08-rockchip-pinout-013.md) | 引脚映射 | rockchip | 摄像头采集与接口：摄像头 I2C 配置寄存器 | RK3588/RK3588S 引脚映射速查表：摄像头 I2C 配置寄存器（RK3588（Rock 5B / Orange Pi 5） · R08-013） |
| [r08-rockchip-pinout-014.md](./r08-rockchip-pinout-014.md) | 引脚映射 | rockchip | 显示接口与图形：LVDS 屏与串行器 | RK3588/RK3588S 引脚映射速查表：LVDS 屏与串行器（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-014） |
| [r08-rockchip-pinout-015.md](./r08-rockchip-pinout-015.md) | 引脚映射 | rockchip | 边缘 AI 推理与加速：Tensor Arena 大小估算 | RK3568 引脚映射速查表：Tensor Arena 大小估算（RK3568 EVB · R08-015） |
| [r08-rockchip-pinout-016.md](./r08-rockchip-pinout-016.md) | 引脚映射 | rockchip | SPI/I2C 屏与触摸：字库与位图存储布局 | RK3568 引脚映射速查表：字库与位图存储布局（RK3568（Rock 3A / 泰山派） · R08-016） |
| [r08-rockchip-pinout-017.md](./r08-rockchip-pinout-017.md) | 引脚映射 | rockchip | 音频接口与采集：数字麦克风 I2S 采集 | RK3566 引脚映射速查表：数字麦克风 I2S 采集（RK3566（Orange Pi 3B / Zero 3） · R08-017） |
| [r08-rockchip-pinout-018.md](./r08-rockchip-pinout-018.md) | 引脚映射 | rockchip | 摄像头采集与接口：摄像头模块时钟与帧同步 | RK3588/RK3588S 引脚映射速查表：摄像头模块时钟与帧同步（RK3588（Rock 5B / Orange Pi 5） · R08-018） |
| [r08-rockchip-pinout-019.md](./r08-rockchip-pinout-019.md) | 引脚映射 | rockchip | 显示接口与图形：eDP/HDMI 输出配置 | RK3588/RK3588S 引脚映射速查表：eDP/HDMI 输出配置（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-019） |
| [r08-rockchip-pinout-020.md](./r08-rockchip-pinout-020.md) | 引脚映射 | rockchip | 边缘 AI 推理与加速：推理时延测量 | RK3568 引脚映射速查表：推理时延测量（RK3568 EVB · R08-020） |
| [r08-rockchip-pinout-021.md](./r08-rockchip-pinout-021.md) | 引脚映射 | rockchip | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | RK3568 引脚映射速查表：LVGL 缓冲与刷新区域（RK3568（Rock 3A / 泰山派） · R08-021） |
| [r08-rockchip-pinout-022.md](./r08-rockchip-pinout-022.md) | 引脚映射 | rockchip | 音频接口与采集：I2S 与 I2S 接口差异 | RK3566 引脚映射速查表：I2S 与 I2S 接口差异（RK3566（Orange Pi 3B / Zero 3） · R08-022） |
| [r08-rockchip-pinout-023.md](./r08-rockchip-pinout-023.md) | 引脚映射 | rockchip | 摄像头采集与接口：帧缓冲与 DMA 采集 | RK3588/RK3588S 引脚映射速查表：帧缓冲与 DMA 采集（RK3588（Rock 5B / Orange Pi 5） · R08-023） |
| [r08-rockchip-pinout-024.md](./r08-rockchip-pinout-024.md) | 引脚映射 | rockchip | 显示接口与图形：显示控制器图层叠加 | RK3588/RK3588S 引脚映射速查表：显示控制器图层叠加（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-024） |
| [r08-rockchip-periph-001.md](./r08-rockchip-periph-001.md) | 外设/寄存器 | rockchip | 摄像头采集与接口：摄像头模块时钟与帧同步 | RK3566 外设/寄存器速查表：摄像头模块时钟与帧同步（RK3566（Orange Pi 3B / Zero 3） · R08-001） |
| [r08-rockchip-periph-002.md](./r08-rockchip-periph-002.md) | 外设/寄存器 | rockchip | 显示接口与图形：eDP/HDMI 输出配置 | RK3588/RK3588S 外设/寄存器速查表：eDP/HDMI 输出配置（RK3588（Rock 5B / Orange Pi 5） · R08-002） |
| [r08-rockchip-periph-003.md](./r08-rockchip-periph-003.md) | 外设/寄存器 | rockchip | 边缘 AI 推理与加速：推理时延测量 | RK3588/RK3588S 外设/寄存器速查表：推理时延测量（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-003） |
| [r08-rockchip-periph-004.md](./r08-rockchip-periph-004.md) | 外设/寄存器 | rockchip | SPI/I2C 屏与触摸：字库与位图存储布局 | RK3568 外设/寄存器速查表：字库与位图存储布局（RK3568 EVB · R08-004） |
| [r08-rockchip-periph-005.md](./r08-rockchip-periph-005.md) | 外设/寄存器 | rockchip | 音频接口与采集：数字麦克风 I2S 采集 | RK3568 外设/寄存器速查表：数字麦克风 I2S 采集（RK3568（Rock 3A / 泰山派） · R08-005） |
| [r08-rockchip-periph-006.md](./r08-rockchip-periph-006.md) | 外设/寄存器 | rockchip | 摄像头采集与接口：帧缓冲与 DMA 采集 | RK3566 外设/寄存器速查表：帧缓冲与 DMA 采集（RK3566（Orange Pi 3B / Zero 3） · R08-006） |
| [r08-rockchip-periph-007.md](./r08-rockchip-periph-007.md) | 外设/寄存器 | rockchip | 显示接口与图形：显示控制器图层叠加 | RK3588/RK3588S 外设/寄存器速查表：显示控制器图层叠加（RK3588（Rock 5B / Orange Pi 5） · R08-007） |
| [r08-rockchip-periph-008.md](./r08-rockchip-periph-008.md) | 外设/寄存器 | rockchip | 边缘 AI 推理与加速：摄像头推理流水线 | RK3588/RK3588S 外设/寄存器速查表：摄像头推理流水线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-008） |
| [r08-rockchip-periph-009.md](./r08-rockchip-periph-009.md) | 外设/寄存器 | rockchip | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | RK3568 外设/寄存器速查表：LVGL 缓冲与刷新区域（RK3568 EVB · R08-009） |
| [r08-rockchip-periph-010.md](./r08-rockchip-periph-010.md) | 外设/寄存器 | rockchip | 音频接口与采集：I2S 与 I2S 接口差异 | RK3568 外设/寄存器速查表：I2S 与 I2S 接口差异（RK3568（Rock 3A / 泰山派） · R08-010） |
| [r08-rockchip-periph-011.md](./r08-rockchip-periph-011.md) | 外设/寄存器 | rockchip | 摄像头采集与接口：JPEG 帧获取与解码 | RK3566 外设/寄存器速查表：JPEG 帧获取与解码（RK3566（Orange Pi 3B / Zero 3） · R08-011） |
| [r08-rockchip-periph-012.md](./r08-rockchip-periph-012.md) | 外设/寄存器 | rockchip | 显示接口与图形：DMA 图形填充 图形加速 | RK3588/RK3588S 外设/寄存器速查表：DMA 图形填充 图形加速（RK3588（Rock 5B / Orange Pi 5） · R08-012） |
| [r08-rockchip-periph-013.md](./r08-rockchip-periph-013.md) | 外设/寄存器 | rockchip | 边缘 AI 推理与加速：NPU 算子适配 | RK3588/RK3588S 外设/寄存器速查表：NPU 算子适配（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-013） |
| [r08-rockchip-periph-014.md](./r08-rockchip-periph-014.md) | 外设/寄存器 | rockchip | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | RK3568 外设/寄存器速查表：触摸 I2C 读取与坐标校准（RK3568 EVB · R08-014） |
| [r08-rockchip-periph-015.md](./r08-rockchip-periph-015.md) | 外设/寄存器 | rockchip | 音频接口与采集：PWM 音频与低通滤波 | RK3568 外设/寄存器速查表：PWM 音频与低通滤波（RK3568（Rock 3A / 泰山派） · R08-015） |
| [r08-rockchip-periph-016.md](./r08-rockchip-periph-016.md) | 外设/寄存器 | rockchip | 摄像头采集与接口：自动曝光与白平衡 | RK3566 外设/寄存器速查表：自动曝光与白平衡（RK3566（Orange Pi 3B / Zero 3） · R08-016） |
| [r08-rockchip-periph-017.md](./r08-rockchip-periph-017.md) | 外设/寄存器 | rockchip | 显示接口与图形：帧缓冲双缓冲与撕裂 | RK3588/RK3588S 外设/寄存器速查表：帧缓冲双缓冲与撕裂（RK3588（Rock 5B / Orange Pi 5） · R08-017） |
| [r08-rockchip-periph-018.md](./r08-rockchip-periph-018.md) | 外设/寄存器 | rockchip | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | RK3588/RK3588S 外设/寄存器速查表：GPU 推理与 GPU 推理运行时（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-018） |
| [r08-rockchip-wiring-001.md](./r08-rockchip-wiring-001.md) | 模块接线 | rockchip | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | RK3588/RK3588S 模块接线速查表：GPU 推理与 GPU 推理运行时（RK3588（Rock 5B / Orange Pi 5） · R08-001） |
| [r08-rockchip-wiring-002.md](./r08-rockchip-wiring-002.md) | 模块接线 | rockchip | SPI/I2C 屏与触摸：背光 PWM 调光频率 | RK3588/RK3588S 模块接线速查表：背光 PWM 调光频率（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-002） |
| [r08-rockchip-wiring-003.md](./r08-rockchip-wiring-003.md) | 模块接线 | rockchip | 音频接口与采集：ADC 麦克风采样与偏置 | RK3568 模块接线速查表：ADC 麦克风采样与偏置（RK3568 EVB · R08-003） |
| [r08-rockchip-wiring-004.md](./r08-rockchip-wiring-004.md) | 模块接线 | rockchip | 摄像头采集与接口：自动曝光与白平衡 | RK3568 模块接线速查表：自动曝光与白平衡（RK3568（Rock 3A / 泰山派） · R08-004） |
| [r08-rockchip-wiring-005.md](./r08-rockchip-wiring-005.md) | 模块接线 | rockchip | 显示接口与图形：帧缓冲双缓冲与撕裂 | RK3566 模块接线速查表：帧缓冲双缓冲与撕裂（RK3566（Orange Pi 3B / Zero 3） · R08-005） |
| [r08-rockchip-wiring-006.md](./r08-rockchip-wiring-006.md) | 模块接线 | rockchip | 边缘 AI 推理与加速：模型转换与校准集 | RK3588/RK3588S 模块接线速查表：模型转换与校准集（RK3588（Rock 5B / Orange Pi 5） · R08-006） |
| [r08-rockchip-wiring-007.md](./r08-rockchip-wiring-007.md) | 模块接线 | rockchip | SPI/I2C 屏与触摸：SPI 屏初始化序列 | RK3588/RK3588S 模块接线速查表：SPI 屏初始化序列（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-007） |
| [r08-rockchip-wiring-008.md](./r08-rockchip-wiring-008.md) | 模块接线 | rockchip | 音频接口与采集：DAC 与功放使能时序 | RK3568 模块接线速查表：DAC 与功放使能时序（RK3568 EVB · R08-008） |
| [r08-rockchip-wiring-009.md](./r08-rockchip-wiring-009.md) | 模块接线 | rockchip | 摄像头采集与接口：摄像头分辨率与帧率 | RK3568 模块接线速查表：摄像头分辨率与帧率（RK3568（Rock 3A / 泰山派） · R08-009） |
| [r08-rockchip-wiring-010.md](./r08-rockchip-wiring-010.md) | 模块接线 | rockchip | 显示接口与图形：像素时钟与刷新率 | RK3566 模块接线速查表：像素时钟与刷新率（RK3566（Orange Pi 3B / Zero 3） · R08-010） |
| [r08-rockchip-wiring-011.md](./r08-rockchip-wiring-011.md) | 模块接线 | rockchip | 边缘 AI 推理与加速：NMS 后处理 | RK3588/RK3588S 模块接线速查表：NMS 后处理（RK3588（Rock 5B / Orange Pi 5） · R08-011） |
| [r08-rockchip-wiring-012.md](./r08-rockchip-wiring-012.md) | 模块接线 | rockchip | SPI/I2C 屏与触摸：局部刷新与全屏刷新取舍 | RK3588/RK3588S 模块接线速查表：局部刷新与全屏刷新取舍（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-012） |
| [r08-rockchip-toolchain-001.md](./r08-rockchip-toolchain-001.md) | 工具链命令 | rockchip | 音频接口与采集：音频采样率换算 | RK3588/RK3588S 工具链命令速查表：音频采样率换算（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-001） |
| [r08-rockchip-toolchain-002.md](./r08-rockchip-toolchain-002.md) | 工具链命令 | rockchip | 摄像头采集与接口：摄像头供电与去耦 | RK3568 工具链命令速查表：摄像头供电与去耦（RK3568 EVB · R08-002） |
| [r08-rockchip-toolchain-003.md](./r08-rockchip-toolchain-003.md) | 工具链命令 | rockchip | 显示接口与图形：显示电源上电时序 | RK3568 工具链命令速查表：显示电源上电时序（RK3568（Rock 3A / 泰山派） · R08-003） |
| [r08-rockchip-toolchain-004.md](./r08-rockchip-toolchain-004.md) | 工具链命令 | rockchip | 边缘 AI 推理与加速：关键词唤醒 KWS | RK3566 工具链命令速查表：关键词唤醒 KWS（RK3566（Orange Pi 3B / Zero 3） · R08-004） |
| [r08-rockchip-toolchain-005.md](./r08-rockchip-toolchain-005.md) | 工具链命令 | rockchip | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | RK3588/RK3588S 工具链命令速查表：SPI 屏 DMA 刷新（RK3588（Rock 5B / Orange Pi 5） · R08-005） |
| [r08-rockchip-toolchain-006.md](./r08-rockchip-toolchain-006.md) | 工具链命令 | rockchip | 音频接口与采集：音频缓冲欠载处理 | RK3588/RK3588S 工具链命令速查表：音频缓冲欠载处理（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-006） |
| [r08-rockchip-toolchain-007.md](./r08-rockchip-toolchain-007.md) | 工具链命令 | rockchip | 摄像头采集与接口：排线长度与信号完整性 | RK3568 工具链命令速查表：排线长度与信号完整性（RK3568 EVB · R08-007） |
| [r08-rockchip-toolchain-008.md](./r08-rockchip-toolchain-008.md) | 工具链命令 | rockchip | 显示接口与图形：DSI 命令与 DCS | RK3568 工具链命令速查表：DSI 命令与 DCS（RK3568（Rock 3A / 泰山派） · R08-008） |
| [r08-rockchip-toolchain-009.md](./r08-rockchip-toolchain-009.md) | 工具链命令 | rockchip | 边缘 AI 推理与加速：视觉唤醒词 | RK3566 工具链命令速查表：视觉唤醒词（RK3566（Orange Pi 3B / Zero 3） · R08-009） |
| [r08-rockchip-toolchain-010.md](./r08-rockchip-toolchain-010.md) | 工具链命令 | rockchip | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | RK3588/RK3588S 工具链命令速查表：显示屏排线与电平匹配（RK3588（Rock 5B / Orange Pi 5） · R08-010） |
| [r08-rockchip-toolchain-011.md](./r08-rockchip-toolchain-011.md) | 工具链命令 | rockchip | 音频接口与采集：音量调节与限幅 | RK3588/RK3588S 工具链命令速查表：音量调节与限幅（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-011） |
| [r08-rockchip-toolchain-012.md](./r08-rockchip-toolchain-012.md) | 工具链命令 | rockchip | 摄像头采集与接口：串口/SPI 帧协议解析 | RK3568 工具链命令速查表：串口/SPI 帧协议解析（RK3568 EVB · R08-012） |
| [r08-rockchip-toolchain-013.md](./r08-rockchip-toolchain-013.md) | 工具链命令 | rockchip | 显示接口与图形：显示旋转与镜像 | RK3568 工具链命令速查表：显示旋转与镜像（RK3568（Rock 3A / 泰山派） · R08-013） |
| [r08-rockchip-toolchain-014.md](./r08-rockchip-toolchain-014.md) | 工具链命令 | rockchip | 边缘 AI 推理与加速：模型剪枝与蒸馏 | RK3566 工具链命令速查表：模型剪枝与蒸馏（RK3566（Orange Pi 3B / Zero 3） · R08-014） |
| [r08-rockchip-toolchain-015.md](./r08-rockchip-toolchain-015.md) | 工具链命令 | rockchip | SPI/I2C 屏与触摸：屏幕供电与去耦 | RK3588/RK3588S 工具链命令速查表：屏幕供电与去耦（RK3588（Rock 5B / Orange Pi 5） · R08-015） |
| [r08-rockchip-toolchain-016.md](./r08-rockchip-toolchain-016.md) | 工具链命令 | rockchip | 音频接口与采集：音频回环测试方法 | RK3588/RK3588S 工具链命令速查表：音频回环测试方法（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-016） |
| [r08-rockchip-toolchain-017.md](./r08-rockchip-toolchain-017.md) | 工具链命令 | rockchip | 摄像头采集与接口：摄像头帧丢弃排查 | RK3568 工具链命令速查表：摄像头帧丢弃排查（RK3568 EVB · R08-017） |
| [r08-rockchip-toolchain-018.md](./r08-rockchip-toolchain-018.md) | 工具链命令 | rockchip | 显示接口与图形：多图层透明度混合 | RK3568 工具链命令速查表：多图层透明度混合（RK3568（Rock 3A / 泰山派） · R08-018） |
| [r08-rockchip-error-001.md](./r08-rockchip-error-001.md) | 错误码 | rockchip | 显示接口与图形：多图层透明度混合 | RK3568 错误码速查表：多图层透明度混合（RK3568 EVB · R08-001） |
| [r08-rockchip-error-002.md](./r08-rockchip-error-002.md) | 错误码 | rockchip | 边缘 AI 推理与加速：内存带宽与推理 | RK3568 错误码速查表：内存带宽与推理（RK3568（Rock 3A / 泰山派） · R08-002） |
| [r08-rockchip-error-003.md](./r08-rockchip-error-003.md) | 错误码 | rockchip | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | RK3566 错误码速查表：RGB565 颜色格式转换（RK3566（Orange Pi 3B / Zero 3） · R08-003） |
| [r08-rockchip-error-004.md](./r08-rockchip-error-004.md) | 错误码 | rockchip | 音频接口与采集：音频回环测试方法 | RK3588/RK3588S 错误码速查表：音频回环测试方法（RK3588（Rock 5B / Orange Pi 5） · R08-004） |
| [r08-rockchip-error-005.md](./r08-rockchip-error-005.md) | 错误码 | rockchip | 摄像头采集与接口：摄像头帧丢弃排查 | RK3588/RK3588S 错误码速查表：摄像头帧丢弃排查（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-005） |
| [r08-rockchip-error-006.md](./r08-rockchip-error-006.md) | 错误码 | rockchip | 显示接口与图形：显示色彩格式与色深 | RK3568 错误码速查表：显示色彩格式与色深（RK3568 EVB · R08-006） |
| [r08-rockchip-error-007.md](./r08-rockchip-error-007.md) | 错误码 | rockchip | 边缘 AI 推理与加速：双缓冲采集推理 | RK3568 错误码速查表：双缓冲采集推理（RK3568（Rock 3A / 泰山派） · R08-007） |
| [r08-rockchip-error-008.md](./r08-rockchip-error-008.md) | 错误码 | rockchip | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | RK3566 错误码速查表：SPI 屏双缓冲与撕裂（RK3566（Orange Pi 3B / Zero 3） · R08-008） |
| [r08-rockchip-error-009.md](./r08-rockchip-error-009.md) | 错误码 | rockchip | 音频接口与采集：I2S 引脚复用核对 | RK3588/RK3588S 错误码速查表：I2S 引脚复用核对（RK3588（Rock 5B / Orange Pi 5） · R08-009） |
| [r08-rockchip-error-010.md](./r08-rockchip-error-010.md) | 错误码 | rockchip | 摄像头采集与接口：图像旋转与裁剪 | RK3588/RK3588S 错误码速查表：图像旋转与裁剪（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-010） |
| [r08-rockchip-error-011.md](./r08-rockchip-error-011.md) | 错误码 | rockchip | 显示接口与图形：大屏帧缓冲内存预算 | RK3568 错误码速查表：大屏帧缓冲内存预算（RK3568 EVB · R08-011） |
| [r08-rockchip-error-012.md](./r08-rockchip-error-012.md) | 错误码 | rockchip | 边缘 AI 推理与加速：模型版本与校验 | RK3568 错误码速查表：模型版本与校验（RK3568（Rock 3A / 泰山派） · R08-012） |
| [r08-rockchip-error-013.md](./r08-rockchip-error-013.md) | 错误码 | rockchip | SPI/I2C 屏与触摸：触摸中断与去抖 | RK3566 错误码速查表：触摸中断与去抖（RK3566（Orange Pi 3B / Zero 3） · R08-013） |
| [r08-rockchip-api-001.md](./r08-rockchip-api-001.md) | API 对照 | rockchip | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | RK3568 API 对照速查表：OLED 对比度与偏压设置（RK3568（Rock 3A / 泰山派） · R08-001） |
| [r08-rockchip-api-002.md](./r08-rockchip-api-002.md) | API 对照 | rockchip | 音频接口与采集：麦克风增益与高通滤波 | RK3566 API 对照速查表：麦克风增益与高通滤波（RK3566（Orange Pi 3B / Zero 3） · R08-002） |
| [r08-rockchip-api-003.md](./r08-rockchip-api-003.md) | API 对照 | rockchip | 摄像头采集与接口：摄像头时钟干扰 | RK3588/RK3588S API 对照速查表：摄像头时钟干扰（RK3588（Rock 5B / Orange Pi 5） · R08-003） |
| [r08-rockchip-api-004.md](./r08-rockchip-api-004.md) | API 对照 | rockchip | 显示接口与图形：DRM/KMS 显示管线 | RK3588/RK3588S API 对照速查表：DRM/KMS 显示管线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-004） |
| [r08-rockchip-api-005.md](./r08-rockchip-api-005.md) | API 对照 | rockchip | 边缘 AI 推理与加速：推理功耗与散热 | RK3568 API 对照速查表：推理功耗与散热（RK3568 EVB · R08-005） |
| [r08-rockchip-api-006.md](./r08-rockchip-api-006.md) | API 对照 | rockchip | SPI/I2C 屏与触摸：TFT 复位与上电时序 | RK3568 API 对照速查表：TFT 复位与上电时序（RK3568（Rock 3A / 泰山派） · R08-006） |
| [r08-rockchip-api-007.md](./r08-rockchip-api-007.md) | API 对照 | rockchip | 音频接口与采集：麦克风偏置与隔直电容 | RK3566 API 对照速查表：麦克风偏置与隔直电容（RK3566（Orange Pi 3B / Zero 3） · R08-007） |
| [r08-rockchip-api-008.md](./r08-rockchip-api-008.md) | API 对照 | rockchip | 摄像头采集与接口：图像格式 RGB/YUV | RK3588/RK3588S API 对照速查表：图像格式 RGB/YUV（RK3588（Rock 5B / Orange Pi 5） · R08-008） |
| [r08-rockchip-api-009.md](./r08-rockchip-api-009.md) | API 对照 | rockchip | 显示接口与图形：modetest 与显示调试 | RK3588/RK3588S API 对照速查表：modetest 与显示调试（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-009） |
| [r08-rockchip-api-010.md](./r08-rockchip-api-010.md) | API 对照 | rockchip | 边缘 AI 推理与加速：量化误差评估 | RK3568 API 对照速查表：量化误差评估（RK3568 EVB · R08-010） |
| [r08-rockchip-api-011.md](./r08-rockchip-api-011.md) | API 对照 | rockchip | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | RK3568 API 对照速查表：SPI 屏窗口裁剪（RK3568（Rock 3A / 泰山派） · R08-011） |
| [r08-rockchip-api-012.md](./r08-rockchip-api-012.md) | API 对照 | rockchip | 音频接口与采集：扬声器功率与阻抗匹配 | RK3566 API 对照速查表：扬声器功率与阻抗匹配（RK3566（Orange Pi 3B / Zero 3） · R08-012） |
| [r08-rockchip-api-013.md](./r08-rockchip-api-013.md) | API 对照 | rockchip | 摄像头采集与接口：低照度与补光 | RK3588/RK3588S API 对照速查表：低照度与补光（RK3588（Rock 5B / Orange Pi 5） · R08-013） |
| [r08-rockchip-api-014.md](./r08-rockchip-api-014.md) | API 对照 | rockchip | 显示接口与图形：显示接口 EMC 与排线 | RK3588/RK3588S API 对照速查表：显示接口 EMC 与排线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-014） |
| [r08-rockchip-porting-001.md](./r08-rockchip-porting-001.md) | 移植/验证 | rockchip | 摄像头采集与接口：摄像头待机功耗 | RK3566 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3566——摄像头待机功耗（Linux pinmux/设备树/工具 → RK3566 · R08-001） |
| [r08-rockchip-porting-002.md](./r08-rockchip-porting-002.md) | 移植/验证 | rockchip | 显示接口与图形：显示撕裂与 VSYNC | RK3588/RK3588S 移植/验证速查表：从 STM32F4 迁到 RK3588/RK3588S——显示撕裂与 VSYNC（STM32F4 → RK3588/RK3588S · R08-002） |
| [r08-rockchip-porting-003.md](./r08-rockchip-porting-003.md) | 移植/验证 | rockchip | 边缘 AI 推理与加速：边缘模型存储与加载 | RK3588/RK3588S 移植/验证速查表：从 BeagleBone Black 迁到 RK3588/RK3588S——边缘模型存储与加载（BeagleBone Black → RK3588/RK3588S · R08-003） |
| [r08-rockchip-porting-004.md](./r08-rockchip-porting-004.md) | 移植/验证 | rockchip | SPI/I2C 屏与触摸：低功耗显示刷新策略 | RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——低功耗显示刷新策略（STM32F4 → RK3568 · R08-004） |
| [r08-rockchip-porting-005.md](./r08-rockchip-porting-005.md) | 移植/验证 | rockchip | 音频接口与采集：音频 THD 测量 | RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——音频 THD 测量（树莓派 5 → RK3568 · R08-005） |
| [r08-rockchip-porting-006.md](./r08-rockchip-porting-006.md) | 移植/验证 | rockchip | 摄像头采集与接口：图像校验与坏帧 | RK3566 移植/验证速查表：从 BeagleBone Black 迁到 RK3566——图像校验与坏帧（BeagleBone Black → RK3566 · R08-006） |
| [r08-rockchip-porting-007.md](./r08-rockchip-porting-007.md) | 移植/验证 | rockchip | 显示接口与图形：面板时序参数读取 | RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——面板时序参数读取（树莓派 5 → RK3588/RK3588S · R08-007） |
| [r08-rockchip-porting-008.md](./r08-rockchip-porting-008.md) | 移植/验证 | rockchip | 边缘 AI 推理与加速：AI 加速器调用 | RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——AI 加速器调用（树莓派 5 → RK3588/RK3588S · R08-008） |
| [r08-rockchip-porting-009.md](./r08-rockchip-porting-009.md) | 移植/验证 | rockchip | SPI/I2C 屏与触摸：显示内容 CRC 校验 | RK3568 移植/验证速查表：从 全志 H3 迁到 RK3568——显示内容 CRC 校验（全志 H3 → RK3568 · R08-009） |
| [r08-rockchip-porting-010.md](./r08-rockchip-porting-010.md) | 移植/验证 | rockchip | 音频接口与采集：音频 DMA 半传输中断 | RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——音频 DMA 半传输中断（树莓派 5 → RK3568 · R08-010） |
| [r08-rockchip-porting-011.md](./r08-rockchip-porting-011.md) | 移植/验证 | rockchip | 摄像头采集与接口：双摄像头切换 | RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——双摄像头切换（树莓派 5 → RK3566 · R08-011） |
| [r08-rpi-pinout-001.md](./r08-rpi-pinout-001.md) | 引脚映射 | rpi | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 树莓派 5 引脚映射速查表：SPI 屏片选与 DC 时序（Raspberry Pi 5 (8GB) · R08-001） |
| [r08-rpi-pinout-002.md](./r08-rpi-pinout-002.md) | 引脚映射 | rpi | 音频接口与采集：I2S 主从时钟与采样率 | 树莓派 4B/CM4 引脚映射速查表：I2S 主从时钟与采样率（Raspberry Pi 4B · R08-002） |
| [r08-rpi-pinout-003.md](./r08-rpi-pinout-003.md) | 引脚映射 | rpi | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 树莓派 3B+ 引脚映射速查表：SPI/UART 摄像头模块时序（Raspberry Pi 3B+ · R08-003） |
| [r08-rpi-pinout-004.md](./r08-rpi-pinout-004.md) | 引脚映射 | rpi | 显示接口与图形：并口 RGB 屏行场同步 | 树莓派 Zero 2 W 引脚映射速查表：并口 RGB 屏行场同步（Raspberry Pi Zero 2 W · R08-004） |
| [r08-rpi-pinout-005.md](./r08-rpi-pinout-005.md) | 引脚映射 | rpi | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 树莓派 4B/CM4 引脚映射速查表：TinyML 模型量化 int8（Raspberry Pi CM4 · R08-005） |
| [r08-rpi-pinout-006.md](./r08-rpi-pinout-006.md) | 引脚映射 | rpi | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 树莓派 5 引脚映射速查表：SPI 时钟频率与刷新率（Raspberry Pi 5 (8GB) · R08-006） |
| [r08-rpi-pinout-007.md](./r08-rpi-pinout-007.md) | 引脚映射 | rpi | 音频接口与采集：I2S 位深与帧格式 | 树莓派 4B/CM4 引脚映射速查表：I2S 位深与帧格式（Raspberry Pi 4B · R08-007） |
| [r08-rpi-pinout-008.md](./r08-rpi-pinout-008.md) | 引脚映射 | rpi | 摄像头采集与接口：摄像头串口帧传输速率 | 树莓派 3B+ 引脚映射速查表：摄像头串口帧传输速率（Raspberry Pi 3B+ · R08-008） |
| [r08-rpi-pinout-009.md](./r08-rpi-pinout-009.md) | 引脚映射 | rpi | 显示接口与图形：MIPI DSI 通道初始化 | 树莓派 Zero 2 W 引脚映射速查表：MIPI DSI 通道初始化（Raspberry Pi Zero 2 W · R08-009） |
| [r08-rpi-pinout-010.md](./r08-rpi-pinout-010.md) | 引脚映射 | rpi | 边缘 AI 推理与加速：模型算子与内存规划 | 树莓派 4B/CM4 引脚映射速查表：模型算子与内存规划（Raspberry Pi CM4 · R08-010） |
| [r08-rpi-pinout-011.md](./r08-rpi-pinout-011.md) | 引脚映射 | rpi | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 树莓派 5 引脚映射速查表：I2C OLED 地址与页刷新（Raspberry Pi 5 (8GB) · R08-011） |
| [r08-rpi-pinout-012.md](./r08-rpi-pinout-012.md) | 引脚映射 | rpi | 音频接口与采集：I2S DMA 循环缓冲 | 树莓派 4B/CM4 引脚映射速查表：I2S DMA 循环缓冲（Raspberry Pi 4B · R08-012） |
| [r08-rpi-pinout-013.md](./r08-rpi-pinout-013.md) | 引脚映射 | rpi | 摄像头采集与接口：摄像头 I2C 配置寄存器 | 树莓派 3B+ 引脚映射速查表：摄像头 I2C 配置寄存器（Raspberry Pi 3B+ · R08-013） |
| [r08-rpi-pinout-014.md](./r08-rpi-pinout-014.md) | 引脚映射 | rpi | 显示接口与图形：LVDS 屏与串行器 | 树莓派 Zero 2 W 引脚映射速查表：LVDS 屏与串行器（Raspberry Pi Zero 2 W · R08-014） |
| [r08-rpi-pinout-015.md](./r08-rpi-pinout-015.md) | 引脚映射 | rpi | 边缘 AI 推理与加速：Tensor Arena 大小估算 | 树莓派 4B/CM4 引脚映射速查表：Tensor Arena 大小估算（Raspberry Pi CM4 · R08-015） |
| [r08-rpi-pinout-016.md](./r08-rpi-pinout-016.md) | 引脚映射 | rpi | SPI/I2C 屏与触摸：字库与位图存储布局 | 树莓派 5 引脚映射速查表：字库与位图存储布局（Raspberry Pi 5 (8GB) · R08-016） |
| [r08-rpi-pinout-017.md](./r08-rpi-pinout-017.md) | 引脚映射 | rpi | 音频接口与采集：数字麦克风 I2S 采集 | 树莓派 4B/CM4 引脚映射速查表：数字麦克风 I2S 采集（Raspberry Pi 4B · R08-017） |
| [r08-rpi-pinout-018.md](./r08-rpi-pinout-018.md) | 引脚映射 | rpi | 摄像头采集与接口：摄像头模块时钟与帧同步 | 树莓派 3B+ 引脚映射速查表：摄像头模块时钟与帧同步（Raspberry Pi 3B+ · R08-018） |
| [r08-rpi-pinout-019.md](./r08-rpi-pinout-019.md) | 引脚映射 | rpi | 显示接口与图形：eDP/HDMI 输出配置 | 树莓派 Zero 2 W 引脚映射速查表：eDP/HDMI 输出配置（Raspberry Pi Zero 2 W · R08-019） |
| [r08-rpi-pinout-020.md](./r08-rpi-pinout-020.md) | 引脚映射 | rpi | 边缘 AI 推理与加速：推理时延测量 | 树莓派 4B/CM4 引脚映射速查表：推理时延测量（Raspberry Pi CM4 · R08-020） |
| [r08-rpi-pinout-021.md](./r08-rpi-pinout-021.md) | 引脚映射 | rpi | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 树莓派 5 引脚映射速查表：LVGL 缓冲与刷新区域（Raspberry Pi 5 (8GB) · R08-021） |
| [r08-rpi-pinout-022.md](./r08-rpi-pinout-022.md) | 引脚映射 | rpi | 音频接口与采集：I2S 与 I2S 接口差异 | 树莓派 4B/CM4 引脚映射速查表：I2S 与 I2S 接口差异（Raspberry Pi 4B · R08-022） |
| [r08-rpi-pinout-023.md](./r08-rpi-pinout-023.md) | 引脚映射 | rpi | 摄像头采集与接口：帧缓冲与 DMA 采集 | 树莓派 3B+ 引脚映射速查表：帧缓冲与 DMA 采集（Raspberry Pi 3B+ · R08-023） |
| [r08-rpi-pinout-024.md](./r08-rpi-pinout-024.md) | 引脚映射 | rpi | 显示接口与图形：显示控制器图层叠加 | 树莓派 Zero 2 W 引脚映射速查表：显示控制器图层叠加（Raspberry Pi Zero 2 W · R08-024） |
| [r08-rpi-pinout-025.md](./r08-rpi-pinout-025.md) | 引脚映射 | rpi | 边缘 AI 推理与加速：摄像头推理流水线 | 树莓派 4B/CM4 引脚映射速查表：摄像头推理流水线（Raspberry Pi CM4 · R08-025） |
| [r08-rpi-pinout-026.md](./r08-rpi-pinout-026.md) | 引脚映射 | rpi | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 树莓派 5 引脚映射速查表：触摸 I2C 读取与坐标校准（Raspberry Pi 5 (8GB) · R08-026） |
| [r08-rpi-pinout-027.md](./r08-rpi-pinout-027.md) | 引脚映射 | rpi | 音频接口与采集：PWM 音频与低通滤波 | 树莓派 4B/CM4 引脚映射速查表：PWM 音频与低通滤波（Raspberry Pi 4B · R08-027） |
| [r08-rpi-pinout-028.md](./r08-rpi-pinout-028.md) | 引脚映射 | rpi | 摄像头采集与接口：JPEG 帧获取与解码 | 树莓派 3B+ 引脚映射速查表：JPEG 帧获取与解码（Raspberry Pi 3B+ · R08-028） |
| [r08-rpi-pinout-029.md](./r08-rpi-pinout-029.md) | 引脚映射 | rpi | 显示接口与图形：DMA 图形填充 图形加速 | 树莓派 Zero 2 W 引脚映射速查表：DMA 图形填充 图形加速（Raspberry Pi Zero 2 W · R08-029） |
| [r08-rpi-pinout-030.md](./r08-rpi-pinout-030.md) | 引脚映射 | rpi | 边缘 AI 推理与加速：TinyML 算子适配 | 树莓派 4B/CM4 引脚映射速查表：TinyML 算子适配（Raspberry Pi CM4 · R08-030） |
| [r08-rpi-pinout-031.md](./r08-rpi-pinout-031.md) | 引脚映射 | rpi | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 树莓派 5 引脚映射速查表：背光 PWM 调光频率（Raspberry Pi 5 (8GB) · R08-031） |
| [r08-rpi-pinout-032.md](./r08-rpi-pinout-032.md) | 引脚映射 | rpi | 音频接口与采集：ADC 麦克风采样与偏置 | 树莓派 4B/CM4 引脚映射速查表：ADC 麦克风采样与偏置（Raspberry Pi 4B · R08-032） |
| [r08-rpi-pinout-033.md](./r08-rpi-pinout-033.md) | 引脚映射 | rpi | 摄像头采集与接口：自动曝光与白平衡 | 树莓派 3B+ 引脚映射速查表：自动曝光与白平衡（Raspberry Pi 3B+ · R08-033） |
| [r08-rpi-periph-001.md](./r08-rpi-periph-001.md) | 外设/寄存器 | rpi | 摄像头采集与接口：摄像头模块时钟与帧同步 | 树莓派 4B/CM4 外设/寄存器速查表：摄像头模块时钟与帧同步（Raspberry Pi 4B · R08-001） |
| [r08-rpi-periph-002.md](./r08-rpi-periph-002.md) | 外设/寄存器 | rpi | 显示接口与图形：eDP/HDMI 输出配置 | 树莓派 3B+ 外设/寄存器速查表：eDP/HDMI 输出配置（Raspberry Pi 3B+ · R08-002） |
| [r08-rpi-periph-003.md](./r08-rpi-periph-003.md) | 外设/寄存器 | rpi | 边缘 AI 推理与加速：推理时延测量 | 树莓派 Zero 2 W 外设/寄存器速查表：推理时延测量（Raspberry Pi Zero 2 W · R08-003） |
| [r08-rpi-periph-004.md](./r08-rpi-periph-004.md) | 外设/寄存器 | rpi | SPI/I2C 屏与触摸：字库与位图存储布局 | 树莓派 4B/CM4 外设/寄存器速查表：字库与位图存储布局（Raspberry Pi CM4 · R08-004） |
| [r08-rpi-periph-005.md](./r08-rpi-periph-005.md) | 外设/寄存器 | rpi | 音频接口与采集：数字麦克风 I2S 采集 | 树莓派 5 外设/寄存器速查表：数字麦克风 I2S 采集（Raspberry Pi 5 (8GB) · R08-005） |
| [r08-rpi-periph-006.md](./r08-rpi-periph-006.md) | 外设/寄存器 | rpi | 摄像头采集与接口：帧缓冲与 DMA 采集 | 树莓派 4B/CM4 外设/寄存器速查表：帧缓冲与 DMA 采集（Raspberry Pi 4B · R08-006） |
| [r08-rpi-periph-007.md](./r08-rpi-periph-007.md) | 外设/寄存器 | rpi | 显示接口与图形：显示控制器图层叠加 | 树莓派 3B+ 外设/寄存器速查表：显示控制器图层叠加（Raspberry Pi 3B+ · R08-007） |
| [r08-rpi-periph-008.md](./r08-rpi-periph-008.md) | 外设/寄存器 | rpi | 边缘 AI 推理与加速：摄像头推理流水线 | 树莓派 Zero 2 W 外设/寄存器速查表：摄像头推理流水线（Raspberry Pi Zero 2 W · R08-008） |
| [r08-rpi-periph-009.md](./r08-rpi-periph-009.md) | 外设/寄存器 | rpi | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 树莓派 4B/CM4 外设/寄存器速查表：LVGL 缓冲与刷新区域（Raspberry Pi CM4 · R08-009） |
| [r08-rpi-periph-010.md](./r08-rpi-periph-010.md) | 外设/寄存器 | rpi | 音频接口与采集：I2S 与 I2S 接口差异 | 树莓派 5 外设/寄存器速查表：I2S 与 I2S 接口差异（Raspberry Pi 5 (8GB) · R08-010） |
| [r08-rpi-periph-011.md](./r08-rpi-periph-011.md) | 外设/寄存器 | rpi | 摄像头采集与接口：JPEG 帧获取与解码 | 树莓派 4B/CM4 外设/寄存器速查表：JPEG 帧获取与解码（Raspberry Pi 4B · R08-011） |
| [r08-rpi-periph-012.md](./r08-rpi-periph-012.md) | 外设/寄存器 | rpi | 显示接口与图形：DMA 图形填充 图形加速 | 树莓派 3B+ 外设/寄存器速查表：DMA 图形填充 图形加速（Raspberry Pi 3B+ · R08-012） |
| [r08-rpi-periph-013.md](./r08-rpi-periph-013.md) | 外设/寄存器 | rpi | 边缘 AI 推理与加速：TinyML 算子适配 | 树莓派 Zero 2 W 外设/寄存器速查表：TinyML 算子适配（Raspberry Pi Zero 2 W · R08-013） |
| [r08-rpi-periph-014.md](./r08-rpi-periph-014.md) | 外设/寄存器 | rpi | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 树莓派 4B/CM4 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Raspberry Pi CM4 · R08-014） |
| [r08-rpi-periph-015.md](./r08-rpi-periph-015.md) | 外设/寄存器 | rpi | 音频接口与采集：PWM 音频与低通滤波 | 树莓派 5 外设/寄存器速查表：PWM 音频与低通滤波（Raspberry Pi 5 (8GB) · R08-015） |
| [r08-rpi-periph-016.md](./r08-rpi-periph-016.md) | 外设/寄存器 | rpi | 摄像头采集与接口：自动曝光与白平衡 | 树莓派 4B/CM4 外设/寄存器速查表：自动曝光与白平衡（Raspberry Pi 4B · R08-016） |
| [r08-rpi-periph-017.md](./r08-rpi-periph-017.md) | 外设/寄存器 | rpi | 显示接口与图形：帧缓冲双缓冲与撕裂 | 树莓派 3B+ 外设/寄存器速查表：帧缓冲双缓冲与撕裂（Raspberry Pi 3B+ · R08-017） |
| [r08-rpi-periph-018.md](./r08-rpi-periph-018.md) | 外设/寄存器 | rpi | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | 树莓派 Zero 2 W 外设/寄存器速查表：GPU 推理与 GPU 推理运行时（Raspberry Pi Zero 2 W · R08-018） |
| [r08-rpi-periph-019.md](./r08-rpi-periph-019.md) | 外设/寄存器 | rpi | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 树莓派 4B/CM4 外设/寄存器速查表：背光 PWM 调光频率（Raspberry Pi CM4 · R08-019） |
| [r08-rpi-periph-020.md](./r08-rpi-periph-020.md) | 外设/寄存器 | rpi | 音频接口与采集：ADC 麦克风采样与偏置 | 树莓派 5 外设/寄存器速查表：ADC 麦克风采样与偏置（Raspberry Pi 5 (8GB) · R08-020） |
| [r08-rpi-periph-021.md](./r08-rpi-periph-021.md) | 外设/寄存器 | rpi | 摄像头采集与接口：摄像头分辨率与帧率 | 树莓派 4B/CM4 外设/寄存器速查表：摄像头分辨率与帧率（Raspberry Pi 4B · R08-021） |
| [r08-rpi-periph-022.md](./r08-rpi-periph-022.md) | 外设/寄存器 | rpi | 显示接口与图形：像素时钟与刷新率 | 树莓派 3B+ 外设/寄存器速查表：像素时钟与刷新率（Raspberry Pi 3B+ · R08-022） |
| [r08-rpi-periph-023.md](./r08-rpi-periph-023.md) | 外设/寄存器 | rpi | 边缘 AI 推理与加速：模型转换与校准集 | 树莓派 Zero 2 W 外设/寄存器速查表：模型转换与校准集（Raspberry Pi Zero 2 W · R08-023） |
| [r08-rpi-periph-024.md](./r08-rpi-periph-024.md) | 外设/寄存器 | rpi | SPI/I2C 屏与触摸：SPI 屏初始化序列 | 树莓派 4B/CM4 外设/寄存器速查表：SPI 屏初始化序列（Raspberry Pi CM4 · R08-024） |
| [r08-rpi-wiring-001.md](./r08-rpi-wiring-001.md) | 模块接线 | rpi | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | 树莓派 3B+ 模块接线速查表：GPU 推理与 GPU 推理运行时（Raspberry Pi 3B+ · R08-001） |
| [r08-rpi-wiring-002.md](./r08-rpi-wiring-002.md) | 模块接线 | rpi | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 树莓派 Zero 2 W 模块接线速查表：背光 PWM 调光频率（Raspberry Pi Zero 2 W · R08-002） |
| [r08-rpi-wiring-003.md](./r08-rpi-wiring-003.md) | 模块接线 | rpi | 音频接口与采集：ADC 麦克风采样与偏置 | 树莓派 4B/CM4 模块接线速查表：ADC 麦克风采样与偏置（Raspberry Pi CM4 · R08-003） |
| [r08-rpi-wiring-004.md](./r08-rpi-wiring-004.md) | 模块接线 | rpi | 摄像头采集与接口：自动曝光与白平衡 | 树莓派 5 模块接线速查表：自动曝光与白平衡（Raspberry Pi 5 (8GB) · R08-004） |
| [r08-rpi-wiring-005.md](./r08-rpi-wiring-005.md) | 模块接线 | rpi | 显示接口与图形：帧缓冲双缓冲与撕裂 | 树莓派 4B/CM4 模块接线速查表：帧缓冲双缓冲与撕裂（Raspberry Pi 4B · R08-005） |
| [r08-rpi-wiring-006.md](./r08-rpi-wiring-006.md) | 模块接线 | rpi | 边缘 AI 推理与加速：模型转换与校准集 | 树莓派 3B+ 模块接线速查表：模型转换与校准集（Raspberry Pi 3B+ · R08-006） |
| [r08-rpi-wiring-007.md](./r08-rpi-wiring-007.md) | 模块接线 | rpi | SPI/I2C 屏与触摸：SPI 屏初始化序列 | 树莓派 Zero 2 W 模块接线速查表：SPI 屏初始化序列（Raspberry Pi Zero 2 W · R08-007） |
| [r08-rpi-wiring-008.md](./r08-rpi-wiring-008.md) | 模块接线 | rpi | 音频接口与采集：DAC 与功放使能时序 | 树莓派 4B/CM4 模块接线速查表：DAC 与功放使能时序（Raspberry Pi CM4 · R08-008） |
| [r08-rpi-wiring-009.md](./r08-rpi-wiring-009.md) | 模块接线 | rpi | 摄像头采集与接口：摄像头分辨率与帧率 | 树莓派 5 模块接线速查表：摄像头分辨率与帧率（Raspberry Pi 5 (8GB) · R08-009） |
| [r08-rpi-wiring-010.md](./r08-rpi-wiring-010.md) | 模块接线 | rpi | 显示接口与图形：像素时钟与刷新率 | 树莓派 4B/CM4 模块接线速查表：像素时钟与刷新率（Raspberry Pi 4B · R08-010） |
| [r08-rpi-wiring-011.md](./r08-rpi-wiring-011.md) | 模块接线 | rpi | 边缘 AI 推理与加速：NMS 后处理 | 树莓派 3B+ 模块接线速查表：NMS 后处理（Raspberry Pi 3B+ · R08-011） |
| [r08-rpi-wiring-012.md](./r08-rpi-wiring-012.md) | 模块接线 | rpi | SPI/I2C 屏与触摸：局部刷新与全屏刷新取舍 | 树莓派 Zero 2 W 模块接线速查表：局部刷新与全屏刷新取舍（Raspberry Pi Zero 2 W · R08-012） |
| [r08-rpi-wiring-013.md](./r08-rpi-wiring-013.md) | 模块接线 | rpi | 音频接口与采集：D 类功放底噪与布局 | 树莓派 4B/CM4 模块接线速查表：D 类功放底噪与布局（Raspberry Pi CM4 · R08-013） |
| [r08-rpi-wiring-014.md](./r08-rpi-wiring-014.md) | 模块接线 | rpi | 摄像头采集与接口：镜头对焦与 IR-CUT | 树莓派 5 模块接线速查表：镜头对焦与 IR-CUT（Raspberry Pi 5 (8GB) · R08-014） |
| [r08-rpi-wiring-015.md](./r08-rpi-wiring-015.md) | 模块接线 | rpi | 显示接口与图形：背光升压与恒流 | 树莓派 4B/CM4 模块接线速查表：背光升压与恒流（Raspberry Pi 4B · R08-015） |
| [r08-rpi-wiring-016.md](./r08-rpi-wiring-016.md) | 模块接线 | rpi | 边缘 AI 推理与加速：关键词唤醒 KWS | 树莓派 3B+ 模块接线速查表：关键词唤醒 KWS（Raspberry Pi 3B+ · R08-016） |
| [r08-rpi-toolchain-001.md](./r08-rpi-toolchain-001.md) | 工具链命令 | rpi | 音频接口与采集：音频采样率换算 | 树莓派 Zero 2 W 工具链命令速查表：音频采样率换算（Raspberry Pi Zero 2 W · R08-001） |
| [r08-rpi-toolchain-002.md](./r08-rpi-toolchain-002.md) | 工具链命令 | rpi | 摄像头采集与接口：摄像头供电与去耦 | 树莓派 4B/CM4 工具链命令速查表：摄像头供电与去耦（Raspberry Pi CM4 · R08-002） |
| [r08-rpi-toolchain-003.md](./r08-rpi-toolchain-003.md) | 工具链命令 | rpi | 显示接口与图形：显示电源上电时序 | 树莓派 5 工具链命令速查表：显示电源上电时序（Raspberry Pi 5 (8GB) · R08-003） |
| [r08-rpi-toolchain-004.md](./r08-rpi-toolchain-004.md) | 工具链命令 | rpi | 边缘 AI 推理与加速：关键词唤醒 KWS | 树莓派 4B/CM4 工具链命令速查表：关键词唤醒 KWS（Raspberry Pi 4B · R08-004） |
| [r08-rpi-toolchain-005.md](./r08-rpi-toolchain-005.md) | 工具链命令 | rpi | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 树莓派 3B+ 工具链命令速查表：SPI 屏 DMA 刷新（Raspberry Pi 3B+ · R08-005） |
| [r08-rpi-toolchain-006.md](./r08-rpi-toolchain-006.md) | 工具链命令 | rpi | 音频接口与采集：音频缓冲欠载处理 | 树莓派 Zero 2 W 工具链命令速查表：音频缓冲欠载处理（Raspberry Pi Zero 2 W · R08-006） |
| [r08-rpi-toolchain-007.md](./r08-rpi-toolchain-007.md) | 工具链命令 | rpi | 摄像头采集与接口：排线长度与信号完整性 | 树莓派 4B/CM4 工具链命令速查表：排线长度与信号完整性（Raspberry Pi CM4 · R08-007） |
| [r08-rpi-toolchain-008.md](./r08-rpi-toolchain-008.md) | 工具链命令 | rpi | 显示接口与图形：DSI 命令与 DCS | 树莓派 5 工具链命令速查表：DSI 命令与 DCS（Raspberry Pi 5 (8GB) · R08-008） |
| [r08-rpi-toolchain-009.md](./r08-rpi-toolchain-009.md) | 工具链命令 | rpi | 边缘 AI 推理与加速：视觉唤醒词 | 树莓派 4B/CM4 工具链命令速查表：视觉唤醒词（Raspberry Pi 4B · R08-009） |
| [r08-rpi-toolchain-010.md](./r08-rpi-toolchain-010.md) | 工具链命令 | rpi | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | 树莓派 3B+ 工具链命令速查表：显示屏排线与电平匹配（Raspberry Pi 3B+ · R08-010） |
| [r08-rpi-toolchain-011.md](./r08-rpi-toolchain-011.md) | 工具链命令 | rpi | 音频接口与采集：音量调节与限幅 | 树莓派 Zero 2 W 工具链命令速查表：音量调节与限幅（Raspberry Pi Zero 2 W · R08-011） |
| [r08-rpi-toolchain-012.md](./r08-rpi-toolchain-012.md) | 工具链命令 | rpi | 摄像头采集与接口：串口/SPI 帧协议解析 | 树莓派 4B/CM4 工具链命令速查表：串口/SPI 帧协议解析（Raspberry Pi CM4 · R08-012） |
| [r08-rpi-toolchain-013.md](./r08-rpi-toolchain-013.md) | 工具链命令 | rpi | 显示接口与图形：显示旋转与镜像 | 树莓派 5 工具链命令速查表：显示旋转与镜像（Raspberry Pi 5 (8GB) · R08-013） |
| [r08-rpi-toolchain-014.md](./r08-rpi-toolchain-014.md) | 工具链命令 | rpi | 边缘 AI 推理与加速：模型剪枝与蒸馏 | 树莓派 4B/CM4 工具链命令速查表：模型剪枝与蒸馏（Raspberry Pi 4B · R08-014） |
| [r08-rpi-toolchain-015.md](./r08-rpi-toolchain-015.md) | 工具链命令 | rpi | SPI/I2C 屏与触摸：屏幕供电与去耦 | 树莓派 3B+ 工具链命令速查表：屏幕供电与去耦（Raspberry Pi 3B+ · R08-015） |
| [r08-rpi-toolchain-016.md](./r08-rpi-toolchain-016.md) | 工具链命令 | rpi | 音频接口与采集：音频回环测试方法 | 树莓派 Zero 2 W 工具链命令速查表：音频回环测试方法（Raspberry Pi Zero 2 W · R08-016） |
| [r08-rpi-toolchain-017.md](./r08-rpi-toolchain-017.md) | 工具链命令 | rpi | 摄像头采集与接口：摄像头帧丢弃排查 | 树莓派 4B/CM4 工具链命令速查表：摄像头帧丢弃排查（Raspberry Pi CM4 · R08-017） |
| [r08-rpi-toolchain-018.md](./r08-rpi-toolchain-018.md) | 工具链命令 | rpi | 显示接口与图形：多图层透明度混合 | 树莓派 5 工具链命令速查表：多图层透明度混合（Raspberry Pi 5 (8GB) · R08-018） |
| [r08-rpi-toolchain-019.md](./r08-rpi-toolchain-019.md) | 工具链命令 | rpi | 边缘 AI 推理与加速：内存带宽与推理 | 树莓派 4B/CM4 工具链命令速查表：内存带宽与推理（Raspberry Pi 4B · R08-019） |
| [r08-rpi-toolchain-020.md](./r08-rpi-toolchain-020.md) | 工具链命令 | rpi | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 树莓派 3B+ 工具链命令速查表：RGB565 颜色格式转换（Raspberry Pi 3B+ · R08-020） |
| [r08-rpi-toolchain-021.md](./r08-rpi-toolchain-021.md) | 工具链命令 | rpi | 音频接口与采集：I2S 引脚复用核对 | 树莓派 Zero 2 W 工具链命令速查表：I2S 引脚复用核对（Raspberry Pi Zero 2 W · R08-021） |
| [r08-rpi-toolchain-022.md](./r08-rpi-toolchain-022.md) | 工具链命令 | rpi | 摄像头采集与接口：图像旋转与裁剪 | 树莓派 4B/CM4 工具链命令速查表：图像旋转与裁剪（Raspberry Pi CM4 · R08-022） |
| [r08-rpi-toolchain-023.md](./r08-rpi-toolchain-023.md) | 工具链命令 | rpi | 显示接口与图形：显示色彩格式与色深 | 树莓派 5 工具链命令速查表：显示色彩格式与色深（Raspberry Pi 5 (8GB) · R08-023） |
| [r08-rpi-toolchain-024.md](./r08-rpi-toolchain-024.md) | 工具链命令 | rpi | 边缘 AI 推理与加速：双缓冲采集推理 | 树莓派 4B/CM4 工具链命令速查表：双缓冲采集推理（Raspberry Pi 4B · R08-024） |
| [r08-rpi-error-001.md](./r08-rpi-error-001.md) | 错误码 | rpi | 显示接口与图形：多图层透明度混合 | 树莓派 4B/CM4 错误码速查表：多图层透明度混合（Raspberry Pi CM4 · R08-001） |
| [r08-rpi-error-002.md](./r08-rpi-error-002.md) | 错误码 | rpi | 边缘 AI 推理与加速：内存带宽与推理 | 树莓派 5 错误码速查表：内存带宽与推理（Raspberry Pi 5 (8GB) · R08-002） |
| [r08-rpi-error-003.md](./r08-rpi-error-003.md) | 错误码 | rpi | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 树莓派 4B/CM4 错误码速查表：RGB565 颜色格式转换（Raspberry Pi 4B · R08-003） |
| [r08-rpi-error-004.md](./r08-rpi-error-004.md) | 错误码 | rpi | 音频接口与采集：音频回环测试方法 | 树莓派 3B+ 错误码速查表：音频回环测试方法（Raspberry Pi 3B+ · R08-004） |
| [r08-rpi-error-005.md](./r08-rpi-error-005.md) | 错误码 | rpi | 摄像头采集与接口：摄像头帧丢弃排查 | 树莓派 Zero 2 W 错误码速查表：摄像头帧丢弃排查（Raspberry Pi Zero 2 W · R08-005） |
| [r08-rpi-error-006.md](./r08-rpi-error-006.md) | 错误码 | rpi | 显示接口与图形：显示色彩格式与色深 | 树莓派 4B/CM4 错误码速查表：显示色彩格式与色深（Raspberry Pi CM4 · R08-006） |
| [r08-rpi-error-007.md](./r08-rpi-error-007.md) | 错误码 | rpi | 边缘 AI 推理与加速：双缓冲采集推理 | 树莓派 5 错误码速查表：双缓冲采集推理（Raspberry Pi 5 (8GB) · R08-007） |
| [r08-rpi-error-008.md](./r08-rpi-error-008.md) | 错误码 | rpi | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | 树莓派 4B/CM4 错误码速查表：SPI 屏双缓冲与撕裂（Raspberry Pi 4B · R08-008） |
| [r08-rpi-error-009.md](./r08-rpi-error-009.md) | 错误码 | rpi | 音频接口与采集：I2S 引脚复用核对 | 树莓派 3B+ 错误码速查表：I2S 引脚复用核对（Raspberry Pi 3B+ · R08-009） |
| [r08-rpi-error-010.md](./r08-rpi-error-010.md) | 错误码 | rpi | 摄像头采集与接口：图像旋转与裁剪 | 树莓派 Zero 2 W 错误码速查表：图像旋转与裁剪（Raspberry Pi Zero 2 W · R08-010） |
| [r08-rpi-error-011.md](./r08-rpi-error-011.md) | 错误码 | rpi | 显示接口与图形：大屏帧缓冲内存预算 | 树莓派 4B/CM4 错误码速查表：大屏帧缓冲内存预算（Raspberry Pi CM4 · R08-011） |
| [r08-rpi-error-012.md](./r08-rpi-error-012.md) | 错误码 | rpi | 边缘 AI 推理与加速：模型版本与校验 | 树莓派 5 错误码速查表：模型版本与校验（Raspberry Pi 5 (8GB) · R08-012） |
| [r08-rpi-error-013.md](./r08-rpi-error-013.md) | 错误码 | rpi | SPI/I2C 屏与触摸：触摸中断与去抖 | 树莓派 4B/CM4 错误码速查表：触摸中断与去抖（Raspberry Pi 4B · R08-013） |
| [r08-rpi-error-014.md](./r08-rpi-error-014.md) | 错误码 | rpi | 音频接口与采集：MCLK/BCLK 时钟配置 | 树莓派 3B+ 错误码速查表：MCLK/BCLK 时钟配置（Raspberry Pi 3B+ · R08-014） |
| [r08-rpi-error-015.md](./r08-rpi-error-015.md) | 错误码 | rpi | 摄像头采集与接口：摄像头多路复用 | 树莓派 Zero 2 W 错误码速查表：摄像头多路复用（Raspberry Pi Zero 2 W · R08-015） |
| [r08-rpi-error-016.md](./r08-rpi-error-016.md) | 错误码 | rpi | 显示接口与图形：DRM/KMS 显示管线 | 树莓派 4B/CM4 错误码速查表：DRM/KMS 显示管线（Raspberry Pi CM4 · R08-016） |
| [r08-rpi-error-017.md](./r08-rpi-error-017.md) | 错误码 | rpi | 边缘 AI 推理与加速：推理功耗与散热 | 树莓派 5 错误码速查表：推理功耗与散热（Raspberry Pi 5 (8GB) · R08-017） |
| [r08-rpi-error-018.md](./r08-rpi-error-018.md) | 错误码 | rpi | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 树莓派 4B/CM4 错误码速查表：OLED 对比度与偏压设置（Raspberry Pi 4B · R08-018） |
| [r08-rpi-api-001.md](./r08-rpi-api-001.md) | API 对照 | rpi | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 树莓派 5 API 对照速查表：OLED 对比度与偏压设置（Raspberry Pi 5 (8GB) · R08-001） |
| [r08-rpi-api-002.md](./r08-rpi-api-002.md) | API 对照 | rpi | 音频接口与采集：麦克风增益与高通滤波 | 树莓派 4B/CM4 API 对照速查表：麦克风增益与高通滤波（Raspberry Pi 4B · R08-002） |
| [r08-rpi-api-003.md](./r08-rpi-api-003.md) | API 对照 | rpi | 摄像头采集与接口：摄像头时钟干扰 | 树莓派 3B+ API 对照速查表：摄像头时钟干扰（Raspberry Pi 3B+ · R08-003） |
| [r08-rpi-api-004.md](./r08-rpi-api-004.md) | API 对照 | rpi | 显示接口与图形：DRM/KMS 显示管线 | 树莓派 Zero 2 W API 对照速查表：DRM/KMS 显示管线（Raspberry Pi Zero 2 W · R08-004） |
| [r08-rpi-api-005.md](./r08-rpi-api-005.md) | API 对照 | rpi | 边缘 AI 推理与加速：推理功耗与散热 | 树莓派 4B/CM4 API 对照速查表：推理功耗与散热（Raspberry Pi CM4 · R08-005） |
| [r08-rpi-api-006.md](./r08-rpi-api-006.md) | API 对照 | rpi | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 树莓派 5 API 对照速查表：TFT 复位与上电时序（Raspberry Pi 5 (8GB) · R08-006） |
| [r08-rpi-api-007.md](./r08-rpi-api-007.md) | API 对照 | rpi | 音频接口与采集：麦克风偏置与隔直电容 | 树莓派 4B/CM4 API 对照速查表：麦克风偏置与隔直电容（Raspberry Pi 4B · R08-007） |
| [r08-rpi-api-008.md](./r08-rpi-api-008.md) | API 对照 | rpi | 摄像头采集与接口：图像格式 RGB/YUV | 树莓派 3B+ API 对照速查表：图像格式 RGB/YUV（Raspberry Pi 3B+ · R08-008） |
| [r08-rpi-api-009.md](./r08-rpi-api-009.md) | API 对照 | rpi | 显示接口与图形：modetest 与显示调试 | 树莓派 Zero 2 W API 对照速查表：modetest 与显示调试（Raspberry Pi Zero 2 W · R08-009） |
| [r08-rpi-api-010.md](./r08-rpi-api-010.md) | API 对照 | rpi | 边缘 AI 推理与加速：量化误差评估 | 树莓派 4B/CM4 API 对照速查表：量化误差评估（Raspberry Pi CM4 · R08-010） |
| [r08-rpi-api-011.md](./r08-rpi-api-011.md) | API 对照 | rpi | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | 树莓派 5 API 对照速查表：SPI 屏窗口裁剪（Raspberry Pi 5 (8GB) · R08-011） |
| [r08-rpi-api-012.md](./r08-rpi-api-012.md) | API 对照 | rpi | 音频接口与采集：扬声器功率与阻抗匹配 | 树莓派 4B/CM4 API 对照速查表：扬声器功率与阻抗匹配（Raspberry Pi 4B · R08-012） |
| [r08-rpi-api-013.md](./r08-rpi-api-013.md) | API 对照 | rpi | 摄像头采集与接口：低照度与补光 | 树莓派 3B+ API 对照速查表：低照度与补光（Raspberry Pi 3B+ · R08-013） |
| [r08-rpi-api-014.md](./r08-rpi-api-014.md) | API 对照 | rpi | 显示接口与图形：显示接口 EMC 与排线 | 树莓派 Zero 2 W API 对照速查表：显示接口 EMC 与排线（Raspberry Pi Zero 2 W · R08-014） |
| [r08-rpi-api-015.md](./r08-rpi-api-015.md) | API 对照 | rpi | 边缘 AI 推理与加速：推理批处理与并发 | 树莓派 4B/CM4 API 对照速查表：推理批处理与并发（Raspberry Pi CM4 · R08-015） |
| [r08-rpi-api-016.md](./r08-rpi-api-016.md) | API 对照 | rpi | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 树莓派 5 API 对照速查表：低功耗显示刷新策略（Raspberry Pi 5 (8GB) · R08-016） |
| [r08-rpi-api-017.md](./r08-rpi-api-017.md) | API 对照 | rpi | 音频接口与采集：音频 THD 测量 | 树莓派 4B/CM4 API 对照速查表：音频 THD 测量（Raspberry Pi 4B · R08-017） |
| [r08-rpi-api-018.md](./r08-rpi-api-018.md) | API 对照 | rpi | 摄像头采集与接口：摄像头待机功耗 | 树莓派 3B+ API 对照速查表：摄像头待机功耗（Raspberry Pi 3B+ · R08-018） |
| [r08-rpi-api-019.md](./r08-rpi-api-019.md) | API 对照 | rpi | 显示接口与图形：显示撕裂与 VSYNC | 树莓派 Zero 2 W API 对照速查表：显示撕裂与 VSYNC（Raspberry Pi Zero 2 W · R08-019） |
| [r08-rpi-api-020.md](./r08-rpi-api-020.md) | API 对照 | rpi | 边缘 AI 推理与加速：边缘模型存储与加载 | 树莓派 4B/CM4 API 对照速查表：边缘模型存储与加载（Raspberry Pi CM4 · R08-020） |
| [r08-rpi-porting-001.md](./r08-rpi-porting-001.md) | 移植/验证 | rpi | 摄像头采集与接口：摄像头待机功耗 | 树莓派 4B/CM4 移植/验证速查表：从 ESP32-S3 迁到 树莓派 4B/CM4——摄像头待机功耗（ESP32-S3 → 树莓派 4B/CM4 · R08-001） |
| [r08-rpi-porting-002.md](./r08-rpi-porting-002.md) | 移植/验证 | rpi | 显示接口与图形：显示撕裂与 VSYNC | 树莓派 3B+ 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 3B+——显示撕裂与 VSYNC（BeagleBone Black → 树莓派 3B+ · R08-002） |
| [r08-rpi-porting-003.md](./r08-rpi-porting-003.md) | 移植/验证 | rpi | 边缘 AI 推理与加速：边缘模型存储与加载 | 树莓派 Zero 2 W 移植/验证速查表：从 RK3568 迁到 树莓派 Zero 2 W——边缘模型存储与加载（RK3568 → 树莓派 Zero 2 W · R08-003） |
| [r08-rpi-porting-004.md](./r08-rpi-porting-004.md) | 移植/验证 | rpi | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——低功耗显示刷新策略（全志 H3 → 树莓派 4B/CM4 · R08-004） |
| [r08-rpi-porting-005.md](./r08-rpi-porting-005.md) | 移植/验证 | rpi | 音频接口与采集：音频 THD 测量 | 树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——音频 THD 测量（ESP32-S3 → 树莓派 5 · R08-005） |
| [r08-rpi-porting-006.md](./r08-rpi-porting-006.md) | 移植/验证 | rpi | 摄像头采集与接口：图像校验与坏帧 | 树莓派 4B/CM4 移植/验证速查表：从 RK3568 迁到 树莓派 4B/CM4——图像校验与坏帧（RK3568 → 树莓派 4B/CM4 · R08-006） |
| [r08-rpi-porting-007.md](./r08-rpi-porting-007.md) | 移植/验证 | rpi | 显示接口与图形：面板时序参数读取 | 树莓派 3B+ 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 3B+——面板时序参数读取（Linux pinmux/设备树/工具 → 树莓派 3B+ · R08-007） |
| [r08-rpi-porting-008.md](./r08-rpi-porting-008.md) | 移植/验证 | rpi | 边缘 AI 推理与加速：外部推理模块调用 | 树莓派 Zero 2 W 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 Zero 2 W——外部推理模块调用（Linux pinmux/设备树/工具 → 树莓派 Zero 2 W · R08-008） |
| [r08-rpi-porting-009.md](./r08-rpi-porting-009.md) | 移植/验证 | rpi | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 树莓派 4B/CM4 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 4B/CM4——显示内容 CRC 校验（Linux pinmux/设备树/工具 → 树莓派 4B/CM4 · R08-009） |
| [r08-rpi-porting-010.md](./r08-rpi-porting-010.md) | 移植/验证 | rpi | 音频接口与采集：音频 DMA 半传输中断 | 树莓派 5 移植/验证速查表：从 RK3568 迁到 树莓派 5——音频 DMA 半传输中断（RK3568 → 树莓派 5 · R08-010） |
| [r08-rpi-porting-011.md](./r08-rpi-porting-011.md) | 移植/验证 | rpi | 摄像头采集与接口：双摄像头切换 | 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——双摄像头切换（BeagleBone Black → 树莓派 4B/CM4 · R08-011） |
| [r08-rpi-porting-012.md](./r08-rpi-porting-012.md) | 移植/验证 | rpi | 显示接口与图形：EDID 与显示识别 | 树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——EDID 与显示识别（STM32F4 → 树莓派 3B+ · R08-012） |
| [r08-rpi-porting-013.md](./r08-rpi-porting-013.md) | 移植/验证 | rpi | 边缘 AI 推理与加速：推理结果平滑滤波 | 树莓派 Zero 2 W 移植/验证速查表：从 全志 H3 迁到 树莓派 Zero 2 W——推理结果平滑滤波（全志 H3 → 树莓派 Zero 2 W · R08-013） |
| [r08-rpi-porting-014.md](./r08-rpi-porting-014.md) | 移植/验证 | rpi | SPI/I2C 屏与触摸：LVGL 字体裁剪与内存 | 树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——LVGL 字体裁剪与内存（全志 H3 → 树莓派 4B/CM4 · R08-014） |
| [r08-rpi-porting-015.md](./r08-rpi-porting-015.md) | 移植/验证 | rpi | 音频接口与采集：双麦与立体声采集 | 树莓派 5 移植/验证速查表：从 RK3568 迁到 树莓派 5——双麦与立体声采集（RK3568 → 树莓派 5 · R08-015） |

## 相关入口

- [R08 平台总览](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)

<!-- R08-INDEX-END -->
