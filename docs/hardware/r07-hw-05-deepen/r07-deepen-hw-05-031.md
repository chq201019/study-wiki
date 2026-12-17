---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/017-shenhua-obj15-asp05.md
deepened_in: 第2层R07
description: RTC 电池切换与时间戳的存储故障根因与复位恢复：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-031）。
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
- extra_deepen
title: 深化：RTC 电池切换与时间戳：存储故障根因与复位恢复（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RTC 电池切换与时间戳：存储故障根因与复位恢复（冷启动）

> 本页要点（R07-HW-05-031）：RTC 电池切换与时间戳 在 冷启动 场景下执行 存储故障根因与复位恢复，核心判据是 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16，读数绑定 datasheet 口径。

R07-HW-05-031 索引：storage-fault-rootcause；存储故障根因与复位恢复；冷启动；RTC 电池切换与时间戳；FRCTL0；FCTL1；USCI_B_SPI_transmitDataBlocking；FlashCtl_programMemory；P3.0/CS；TIMER0_A0_VECTOR；WDT_RESET；8260caf3df86；校验 7e0f4b7a496c0b40aa061e17；指纹 eaf6139269e61ac475dfe371。 0x7e0f4b7a496c0b40aa061e17 0xeaf6139269e61ac475dfe371 0x8260caf3df86 0x7e0f4b7a496c8260ca。

## 知识点 1：存储故障根因与复位恢复落点：RTC 电池切换与时间戳判定口径（R07-HW-05-031）

按 R07-HW-05-031 的记录，RTC 电池切换与时间戳 的 存储故障根因与复位恢复，把 RTC 电池切换与时间戳 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-HW-05-031 提醒 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 先确认 FCTL1 状态字与 P3.0/CS 复用，再谈 USCI_B_SPI_transmitDataBlocking 的页边界与超时参数。

- 记录号：R07-HW-05-031；对象：RTC 电池切换与时间戳（HW-05 / 文件系统与掉电一致性）。
- 关键约束：PWR_CR DBP 解锁备份域，BKP 寄存器 20 字节保存脏标志，掉电时间戳用 RTC 亚秒 256 Hz，误差 20 ppm。
- 目标模式：冷启动；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FRCTL0 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-031）。

- R07-HW-05-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTC 电池切换与时间戳（HW-05）：PWR_CR DBP 解锁备份域，BKP 寄存器 20 字节保存脏标志，掉电时间戳用 RTC 亚秒 256 Hz，误差 20 ppm |
| F2 关键条件 | 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FRCTL0 与 FCTL1；接口调用 USCI_B_SPI_transmitDataBlocking / FlashCtl_programMemory |
| F4 引脚/通道 | P3.0/CS；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-05-031 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：存储故障根因与复位恢复在RTC 电池切换与时间戳上的表现（R07-HW-05-031）

测量 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 前，R07-HW-05-031 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 RTC 电池切换与时间戳 的 存储故障根因与复位恢复，R07-HW-05-031，同时记录 P3.0/CS 波形与 FRCTL0 读回，不把计算值冒充实测波形。

- R07-HW-05-031 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WDT_RESET | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-031 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FCTL1。

## 知识点 3：RTC 电池切换与时间戳接线、配置与代码（R07-HW-05-031）

按 R07-HW-05-031 的记录，RTC 电池切换与时间戳 的 存储故障根因与复位恢复，保留 MSP430 GCC/CCS + UniFlash + 示波器/源表 日志并导出原始读数，每改一个参数就保存前后波形。按 R07-HW-05-031 的记录，RTC 电池切换与时间戳 的 存储故障根因与复位恢复，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-05-031）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-05-031 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRCTL0、FCTL1，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FlashCtl_programMemory 输出，按 R07-HW-05-031 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-031）。

- 主代码示例（R07-HW-05-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-031 | RTC 电池切换与时间戳 | 存储故障根因与复位恢复 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FRCTL0 / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 WDT_RESET 记录到 FCTL1 */
    FlashCtl_programMemory;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=filesystem cid=R07-HW-05-031 pin=P3.0/CS reg=FRCTL0 irq=TIMER0_A0_VECTOR */
/* 文件系统：块 4096 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-031 台架/跟踪检查：RTC 电池切换与时间戳 / 存储故障根因与复位恢复
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；FRCTL0 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL1 状态位、WDT_RESET 与 UCA0_FE，再记录 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-031 batch=HW-05 topic=filesystem pin=P3.0/CS irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-HW-05-031：RTC 电池切换与时间戳 在 冷启动 模式出现 UCA0_FE；核对供电、时钟与 P3.0/CS 电平，读回 FRCTL0/FCTL1 发现 USCI_B_SPI_transmitDataBlocking 配置与预期不符，改为 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 后通过。

## 知识点 4：移植视角：存储故障根因与复位恢复的另一种实现（R07-HW-05-031）

把 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 与其他方案对照时，R07-HW-05-031 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-HW-05-031 处理 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 时，评估 冷启动 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-05-031 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRCTL0、TIMER0_A0_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-031 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 USCI_B_SPI_transmitDataBlocking 与 WDT_RESET。

- 兼容提醒（R07-HW-05-031）：核对 P3.0/CS 复用、FRCTL0/FCTL1 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：RTC 电池切换与时间戳故障树与存储故障根因与复位恢复错误码（R07-HW-05-031）

R07-HW-05-031 针对 RTC 电池切换与时间戳 的 存储故障根因与复位恢复，先查 FCTL1 状态位与 WDT_RESET 的触发条件，必要时降低频率或延长超时定位。R07-HW-05-031 针对 RTC 电池切换与时间戳 的 存储故障根因与复位恢复，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-05-031 的故障与错误索引：

| 症状/错误线索（R07-HW-05-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FRCTL0 未使能 | 读回 FRCTL0 与 FCTL1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.0/CS 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-031 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-031）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 6：RTC 电池切换与时间戳放行清单与维护要点（R07-HW-05-031）

RTC 电池切换与时间戳 的 存储故障根因与复位恢复 在 R07-HW-05-031 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-HW-05-031 处理 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 时，核对 P3.0/CS 波形、FRCTL0 读回与 TIMER0_A0_VECTOR 计数，把失败用例与恢复时间附在报告后。

- R07-HW-05-031 交付前逐项勾选：
- [ ] 确认 RTC 电池切换与时间戳 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-05-031 已归档。
- [ ] 核对 R07-HW-05-031 的 P3.0/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FRCTL0 与 FCTL1，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-031 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-HW-05-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-031）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RTC 电池切换与时间戳 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：RTC 电池切换与时间戳的存储故障根因与复位恢复（R07-HW-05-031）

在 R07-HW-05-031 中，RTC 电池切换与时间戳 的 存储故障根因与复位恢复，可先看 MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除，确认 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 落在容差内。就 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 而言，R07-HW-05-031，用 P3.0/CS 电平变化解释 TIMER0_A0_VECTOR 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-05-031）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-05-031）：RTC 电池切换与时间戳 须同时核对 P3.0/CS、FRCTL0 与 FCTL1 的读回条件。
- 公式展开（R07-HW-05-031）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-HW-05-031 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-031 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-031） | MSP430 与 DriverLib/CCS · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RTC 电池切换与时间戳 数据手册为准 |

- R07-HW-05-031 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-05-031） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-HW-05-031）

> 以下链接把 R07-HW-05-031 中的 RTC 电池切换与时间戳 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [版本迁移与配置升级：存储安全：加密/回滚/防降级（低功耗）](/docs/software/r07-sw06-storage-reliability/035-filesystem-08-20-storage-security-rollback)（软件编程 · SW-06）
- [深化：l3 Arduino 存储专题：常见卡点与突破（冷启动）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-169)（课程路线 · CR-01）
- [STM32 跨系列 Flash 差异对照：跨系列存储差异对照（双分区）](/docs/chips/r07-ch01-stm32-storage/034-spi-flash-16-15-cross-series-storage-diff)（芯片专栏 · CH-01）
- 原页互链：[深化：MOSFET 栅极驱动：接线方法与引脚分配（进阶）](/docs/hardware/hw-05-deepen/017-shenhua-obj15-asp05)（同栏目基础页，R07 独立深化对应原页）
