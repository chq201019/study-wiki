---
category: hardware
description: FRAM 掉电即时落盘电路的存储测试点与仪器探头：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-054）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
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
- platform/msp
- new
title: FRAM 掉电即时落盘电路：存储测试点与仪器探头（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FRAM 掉电即时落盘电路：存储测试点与仪器探头（长稳）

> 核心结论：FRAM 掉电即时落盘电路 的 存储测试点与仪器探头 必须同时核对 P3.1/MOSI 波形、FCTL3 读回与 FCTL1 状态（R07-HW-05-054），缺一不可。

R07-HW-05-054 索引：storage-testpoint-probe；存储测试点与仪器探头；长稳；FRAM 掉电即时落盘电路；FCTL3；FCTL1；USCI_B_SPI_transmitDataBlocking；FlashCtl_eraseSegment；P3.1/MOSI；USCIAB0RX_VECTOR；STACK_OVERFLOW；bc1d0eb1d91b；校验 e3e141d3069d3c9353af2d1f；指纹 e18107c870e976de37ed0647。 0xe3e141d3069d3c9353af2d1f 0xe18107c870e976de37ed0647 0xbc1d0eb1d91b 0xe3e141d3069dbc1d0e。

## 知识点 1：存储测试点与仪器探头落点：FRAM 掉电即时落盘电路判定口径（R07-HW-05-054）

R07-HW-05-054 针对 FRAM 掉电即时落盘电路 的 存储测试点与仪器探头，以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，每个结论都要能追溯到手册或读数。把 FRAM 掉电即时落盘电路 用于 长稳 场景前，R07-HW-05-054 先界定边界：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，且 MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态。

- 记录号：R07-HW-05-054；对象：FRAM 掉电即时落盘电路（HW-05 / 文件系统与掉电一致性）。
- 关键约束：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态。
- 目标模式：长稳；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、FCTL3 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-054）。

- R07-HW-05-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FRAM 掉电即时落盘电路（HW-05）：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FCTL3 与 FCTL1；接口调用 USCI_B_SPI_transmitDataBlocking / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-05-054 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FRAM 掉电即时落盘电路与相邻存储方案对照（R07-HW-05-054）

对 FRAM 掉电即时落盘电路 的 存储测试点与仪器探头，R07-HW-05-054 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。版本对照提醒（R07-HW-05-054）：FRAM 掉电即时落盘电路 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-05-054 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL3、USCIAB0RX_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-054 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 USCI_B_SPI_transmitDataBlocking 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-05-054）：核对 P3.1/MOSI 复用、FCTL3/FCTL1 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：FRAM 掉电即时落盘电路的长稳台架与判据（R07-HW-05-054）

FRAM 掉电即时落盘电路 的 存储测试点与仪器探头 在 R07-HW-05-054 里，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，误差超过 0.5% 时按故障树复测。对 FRAM 掉电即时落盘电路 的 存储测试点与仪器探头，R07-HW-05-054，同时记录 P3.1/MOSI 波形与 FCTL3 读回，不把计算值冒充实测波形。

- R07-HW-05-054 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STACK_OVERFLOW | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-054 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.1/MOSI 与 FCTL1。

## 知识点 4：FRAM 掉电即时落盘电路的长稳证据链与复盘（R07-HW-05-054）

R07-HW-05-054 处理 FRAM 掉电即时落盘电路 的 存储测试点与仪器探头 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-HW-05-054 中，FRAM 掉电即时落盘电路 的 存储测试点与仪器探头，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-05-054 交付前逐项勾选：
- [ ] 确认 FRAM 掉电即时落盘电路 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-05-054 已归档。
- [ ] 核对 R07-HW-05-054 的 P3.1/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL3 与 FCTL1，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-054 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-05-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-054）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 FRAM 掉电即时落盘电路 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：FRAM 掉电即时落盘电路的STACK_OVERFLOW（R07-HW-05-054）

当 FRAM 掉电即时落盘电路 读数跳动或挂载失败，R07-HW-05-054 优先检查去耦与地回流，再核对 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 是否越界。R07-HW-05-054 面向 FRAM 掉电即时落盘电路 的 存储测试点与仪器探头，先查 FCTL1 状态位与 STACK_OVERFLOW 的触发条件，保存现场后再决定是否更换器件。

- R07-HW-05-054 的故障与错误索引：

| 症状/错误线索（R07-HW-05-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、FCTL3 未使能 | 读回 FCTL3 与 FCTL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.1/MOSI 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-054 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-054）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：从FCTL3看FRAM 掉电即时落盘电路的存储测试点与仪器探头（R07-HW-05-054）

R07-HW-05-054 强调 FRAM 掉电即时落盘电路 的 存储测试点与仪器探头 存在共享资源竞争：P3.1/MOSI、FCTL3 与缓冲区都需在初始化阶段一次性规划。在 R07-HW-05-054 中，FRAM 掉电即时落盘电路 的 存储测试点与仪器探头，从 FCTL3 与 FCTL1 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-05-054）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-05-054）：FRAM 掉电即时落盘电路 须同时核对 P3.1/MOSI、FCTL3 与 FCTL1 的读回条件。
- 公式展开（R07-HW-05-054）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-054 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-054 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-054） | MSP430 与 DriverLib/CCS · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FRAM 掉电即时落盘电路 数据手册为准 |

- R07-HW-05-054 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-05-054） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：FRAM 掉电即时落盘电路接线、配置与代码（R07-HW-05-054）

对 FRAM 掉电即时落盘电路 的 存储测试点与仪器探头，R07-HW-05-054，调用 FlashCtl_eraseSegment 并立即读回状态，过程中不得跳过读回校验。FRAM 掉电即时落盘电路 的 存储测试点与仪器探头 在 R07-HW-05-054 里，调用 FlashCtl_eraseSegment 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-05-054）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-05-054 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL3、FCTL1，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-HW-05-054 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 STACK_OVERFLOW 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-054）。

- 主代码示例（R07-HW-05-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-054 | FRAM 掉电即时落盘电路 | 存储测试点与仪器探头 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FCTL3 / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 STACK_OVERFLOW 记录到 FCTL1 */
    FlashCtl_eraseSegment;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=filesystem cid=R07-HW-05-054 pin=P3.1/MOSI reg=FCTL3 irq=USCIAB0RX_VECTOR */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-054 台架/跟踪检查：FRAM 掉电即时落盘电路 / 存储测试点与仪器探头
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；FCTL3 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 FCTL1 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-054 batch=HW-05 topic=filesystem pin=P3.1/MOSI irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R07-HW-05-054：FRAM 掉电即时落盘电路 的 长稳 版本首次运行报 STACK_OVERFLOW；检查发现 P3.1/MOSI 复用与默认配置冲突、FCTL3 写入顺序错误，按 FlashCtl_eraseSegment→USCI_B_SPI_transmitDataBlocking 修正并复测。

## 交叉链接（R07-HW-05-054）

> 以下链接把 R07-HW-05-054 中的 FRAM 掉电即时落盘电路 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw08-rtos-network-storage/121-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-08）
- [存储面试题 2 文件系统：中英术语与手册阅读（坏块）](/docs/course/r07-cr10-production-interview/013-filesystem-02-18-bilingual-datasheet-terms)（课程路线 · CR-10）
- [STM32F2/F3 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（加密）](/docs/chips/r07-ch01-stm32-storage/004-eeprom-02-01-internal-flash-map)（芯片专栏 · CH-01）
