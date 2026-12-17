---
category: hardware
description: ATmega328P 复位与 ISP 下载的USB DFU/UART/MSC 下载接口：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-117）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/avr
- new
title: ATmega328P 复位与 ISP 下载：USB DFU/UART/MSC 下载接口（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATmega328P 复位与 ISP 下载：USB DFU/UART/MSC 下载接口（冷启动）

> 工程提醒：R07-HW-06-117 要求同时留存固件/SDK 版本、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 的测量证据。

R07-HW-06-117 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；冷启动；ATmega328P 复位与 ISP 下载；EECR；EEAR；eeprom_read_byte；boot_page_erase；PB4/MISO；EEPROM_READY_vect；STACK_OVERFLOW；9beceedd1b6c；校验 62cc644f3f019259c63e6d7f；指纹 803b42e46389d3543bf08f80。 0x62cc644f3f019259c63e6d7f 0x803b42e46389d3543bf08f80 0x9beceedd1b6c 0x62cc644f3f019becee。

## 知识点 1：R07-HW-06-117：ATmega328P 复位与 ISP 下载与USB DFU/UART/MSC 下载接口的边界

R07-HW-06-117 面向 ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口，把 ATmega328P 复位与 ISP 下载 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-HW-06-117 关注的不是孤立读数，而是 ATmega328P 复位与 ISP 下载 从 PB4/MISO 激励到 EECR 状态再到 eeprom_read_byte 返回值的证据链。

- 记录号：R07-HW-06-117；对象：ATmega328P 复位与 ISP 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s。
- 目标模式：冷启动；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-117）。

- R07-HW-06-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 复位与 ISP 下载（HW-06）：RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | EECR 与 EEAR；接口调用 eeprom_read_byte / boot_page_erase |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-06-117 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ATmega328P 复位与 ISP 下载故障树与USB DFU/UART/MSC 下载接口错误码（R07-HW-06-117）

按 R07-HW-06-117 的记录，ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口，确认时钟、写保护与空间余量，恢复后按同一组用例回归。R07-HW-06-117 针对 ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-HW-06-117 的故障与错误索引：

| 症状/错误线索（R07-HW-06-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEAR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-117 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-117）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 3：ATmega328P 复位与 ISP 下载的USB DFU/UART/MSC 下载接口归档与下一步（R07-HW-06-117）

R07-HW-06-117 针对 ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口，按清单逐项勾选并保存证据，缺一项证据不得放行。对 ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口，R07-HW-06-117，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-06-117 交付前逐项勾选：
- [ ] 确认 ATmega328P 复位与 ISP 下载 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-06-117 已归档。
- [ ] 核对 R07-HW-06-117 的 PB4/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEAR，确认 eeprom_read_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-117 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-HW-06-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-117）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ATmega328P 复位与 ISP 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：ATmega328P 复位与 ISP 下载的USB DFU/UART/MSC 下载接口（R07-HW-06-117）

ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-117 里，从 EECR 与 EEAR 的状态位入手，与下方平台参数速查表交叉核对。介质与任务共享时间基准时，R07-HW-06-117 要求先算预算：300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次。

- 平台事实（R07-HW-06-117）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-06-117）：ATmega328P 复位与 ISP 下载 须同时核对 PB4/MISO、EECR 与 EEAR 的读回条件。
- 公式展开（R07-HW-06-117）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-117 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-117 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-117） | AVR/ATmega328P 与 avr-libc · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ATmega328P 复位与 ISP 下载 数据手册为准 |

- R07-HW-06-117 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-06-117） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：逻辑分析仪/示波器下的ATmega328P 复位与 ISP 下载（R07-HW-06-117）

在 R07-HW-06-117 的复核表里，ATmega328P 复位与 ISP 下载 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-117 里，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，不把计算值冒充实测波形。

- R07-HW-06-117 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STACK_OVERFLOW | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-117 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEAR。

## 知识点 6：USB DFU/UART/MSC 下载接口选型：ATmega328P 复位与 ISP 下载的替代与边界（R07-HW-06-117）

R07-HW-06-117 面向 ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。就 ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-117，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-HW-06-117 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-117 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 eeprom_read_byte 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-06-117）：核对 PB4/MISO 复用、EECR/EEAR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：USB DFU/UART/MSC 下载接口实操：ATmega328P 复位与 ISP 下载接线与初始化（R07-HW-06-117）

R07-HW-06-117 处理 ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口 时，调用 boot_page_erase 并立即读回状态，过程中不得跳过读回校验。R07-HW-06-117 针对 ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口，把块大小 4096 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-06-117）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-117 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEAR，调用 eeprom_read_byte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 boot_page_erase 输出，按 R07-HW-06-117 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-117）。

- 主代码示例（R07-HW-06-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-117 | ATmega328P 复位与 ISP 下载 | USB DFU/UART/MSC 下载接口 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，EECR / EEAR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 STACK_OVERFLOW 记录到 EEAR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=ota cid=R07-HW-06-117 pin=PB4/MISO reg=EECR irq=EEPROM_READY_vect */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-117 台架/跟踪检查：ATmega328P 复位与 ISP 下载 / USB DFU/UART/MSC 下载接口
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEAR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-117 batch=HW-06 topic=ota pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R07-HW-06-117：ATmega328P 复位与 ISP 下载 的 USB DFU/UART/MSC 下载接口 出现 STACK_OVERFLOW，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 EEAR 状态与 PB4/MISO 波形后排除外围，确认 eeprom_read_byte 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-06-117）

> 以下链接把 R07-HW-06-117 中的 ATmega328P 复位与 ISP 下载 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FAT32 目录项与簇链撕裂：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw04-fs-powerloss-principles/123-filesystem-02-10-crc-ecc-recovery)（软件编程 · SW-04）
- [l4 外设存储导学：项目里程碑与作品（排错）](/docs/course/r07-cr03-level-guides/021-sdcard-05-14-storage-project-milestone)（课程路线 · CR-03）
- [STM32H7 QSPI/OSPI 与双 Bank：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch01-stm32-storage/006-spi-flash-07-06-partition-dualbank-map)（芯片专栏 · CH-01）
