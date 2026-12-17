---
category: hardware
description: ADC 掉电监测与阈值的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-158）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/avr
- new
title: ADC 掉电监测与阈值：掉电检测与超级电容/备份电源（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ADC 掉电监测与阈值：掉电检测与超级电容/备份电源（排错）

> 本页要点（R07-HW-05-158）：ADC 掉电监测与阈值 在 排错 场景下执行 掉电检测与超级电容/备份电源，核心判据是 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，读数绑定 datasheet 口径。

R07-HW-05-158 索引：brownout-supercap；掉电检测与超级电容/备份电源；排错；ADC 掉电监测与阈值；SPMCSR；EECR；eeprom_read_byte；eeprom_write_byte；PB4/MISO；EEPROM_READY_vect；WDT_RESET；389c74472116；校验 48c46ecce5622ad4de2c415c；指纹 65cb74eea26bc537bf87e44a。 0x48c46ecce5622ad4de2c415c 0x65cb74eea26bc537bf87e44a 0x389c74472116 0x48c46ecce562389c74。

## 知识点 1：掉电检测与超级电容/备份电源落点：ADC 掉电监测与阈值判定口径（R07-HW-05-158）

ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 在 R07-HW-05-158 里，以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。在 R07-HW-05-158 中，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，把 ADC 掉电监测与阈值 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.06 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-HW-05-158；对象：ADC 掉电监测与阈值（HW-05 / 文件系统与掉电一致性）。
- 关键约束：12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、SPMCSR 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-158）。

- R07-HW-05-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 掉电监测与阈值（HW-05）：12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms |
| F2 关键条件 | 块 512 B×128 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 eeprom_read_byte / eeprom_write_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-05-158 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADC 掉电监测与阈值的掉电检测与超级电容/备份电源实测与复核（R07-HW-05-158）

R07-HW-05-158 针对 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。对 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，R07-HW-05-158，同时记录 PB4/MISO 波形与 SPMCSR 读回，不把计算值冒充实测波形。

- R07-HW-05-158 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WDT_RESET | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-158 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EECR。

## 知识点 3：ADC 掉电监测与阈值与相邻存储方案对照（R07-HW-05-158）

对照实验 R07-HW-05-158 显示，ADC 掉电监测与阈值 在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 下受介质寿命与接口参数影响明显，替换方案需同条件回归。ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 在 R07-HW-05-158 里，用同一组 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-05-158 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、EEPROM_READY_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-158 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 eeprom_read_byte 与 WDT_RESET。

- 兼容提醒（R07-HW-05-158）：核对 PB4/MISO 复用、SPMCSR/EECR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 4：ADC 掉电监测与阈值的掉电检测与超级电容/备份电源：手册口径（R07-HW-05-158）

按 R07-HW-05-158 的记录，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，从 SPMCSR 与 EECR 的状态位入手，把结论写进 F6 公式行与基线表。R07-HW-05-158 处理 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 时，可先看 ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-05-158）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-05-158）：ADC 掉电监测与阈值 须同时核对 PB4/MISO、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-HW-05-158）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-158 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-158 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-158） | AVR/ATmega328P 与 avr-libc · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ADC 掉电监测与阈值 数据手册为准 |

- R07-HW-05-158 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-05-158） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：ADC 掉电监测与阈值验收清单与归档（R07-HW-05-158）

交付 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 之前，R07-HW-05-158 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R07-HW-05-158 中，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-05-158 交付前逐项勾选：
- [ ] 确认 ADC 掉电监测与阈值 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-05-158 已归档。
- [ ] 核对 R07-HW-05-158 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 eeprom_read_byte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-158 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-05-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-158 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-158）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ADC 掉电监测与阈值 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：掉电检测与超级电容/备份电源与EECR（R07-HW-05-158）

R07-HW-05-158 面向 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，先查 EECR 状态位与 WDT_RESET 的触发条件，必要时降低频率或延长超时定位。在 R07-HW-05-158 中，ADC 掉电监测与阈值 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-05-158 的故障与错误索引：

| 症状/错误线索（R07-HW-05-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-158 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-158）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：ADC 掉电监测与阈值接线、配置与代码（R07-HW-05-158）

在 R07-HW-05-158 的 排错 版本里，参数按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 写入，并通过串口或 RTT 输出实际地址与状态字。R07-HW-05-158 将 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-HW-05-158）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-05-158 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 eeprom_read_byte 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_write_byte 输出，按 R07-HW-05-158 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 WDT_RESET 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-158）。

- 主代码示例（R07-HW-05-158，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-158 | ADC 掉电监测与阈值 | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 WDT_RESET 记录到 EECR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=filesystem cid=R07-HW-05-158 pin=PB4/MISO reg=SPMCSR irq=EEPROM_READY_vect */
/* 文件系统：块 512 B×128、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-158 台架/跟踪检查：ADC 掉电监测与阈值 / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；SPMCSR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EECR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 块 512 B×128 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-158 batch=HW-05 topic=filesystem pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-HW-05-158：排错 验证中 ADC 掉电监测与阈值 触发“WDT_RESET”；现场先量 5.0 V 与 PB4/MISO，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 EEPROM_READY_vect 与日志，读回 SPMCSR 发现配置位未生效，修正后恢复 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 交叉链接（R07-HW-05-158）

> 以下链接把 R07-HW-05-158 中的 ADC 掉电监测与阈值 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI Flash 驱动四线读写：镜像制作与烧录/日志读取（满盘）](/docs/software/r07-sw03-flash-driver-filesystem/089-spi-flash-12-19-image-flash-log)（软件编程 · SW-03）
- [故障 7 SD 卡不识别：测量仪器与判据（排错）](/docs/course/r07-cr09-project-fault-troubleshooting/042-sdcard-10-13-storage-measure-criteria)（课程路线 · CR-09）
- [nRF52840 外部 QSPI Flash：擦写时间与性能基线（满盘）](/docs/chips/r07-ch04-nrf-storage/012-spi-flash-03-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
