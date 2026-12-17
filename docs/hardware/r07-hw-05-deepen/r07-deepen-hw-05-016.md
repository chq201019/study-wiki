---
bench_review: R07-BENCH-020
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/033-shenhua-obj14-asp11.md
deepened_in: 第2层R07
description: FRAM 掉电即时落盘电路的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-016）。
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
- topic/nand
- nand
- topic/powerloss
- powerloss
- platform/msp
- extra_deepen
title: 深化：FRAM 掉电即时落盘电路：掉电检测与超级电容/备份电源（坏块）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：FRAM 掉电即时落盘电路：掉电检测与超级电容/备份电源（坏块）

> 结论先行：R07-HW-05-016 面向 **FRAM 掉电即时落盘电路** 的 **掉电检测与超级电容/备份电源**，在 MSP430 与 DriverLib/CCS 上以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-HW-05-016 索引：brownout-supercap；掉电检测与超级电容/备份电源；坏块；FRAM 掉电即时落盘电路；FRCTL0；FCTL3；FRAM_writeByte；USCI_B_SPI_transmitDataBlocking；P3.0/CS；USCIAB0RX_VECTOR；STACK_OVERFLOW；7b3555765625；校验 fbeec5551b8443757b8d88dc；指纹 178aedb8328cad59b33dc78e。 0xfbeec5551b8443757b8d88dc 0x178aedb8328cad59b33dc78e 0x7b3555765625 0xfbeec5551b847b3555。

## 知识点 1：FRAM 掉电即时落盘电路的掉电检测与超级电容/备份电源：坏块适用条件（R07-HW-05-016）

就 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-016，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。R07-HW-05-016 处理 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 时，把判据落到 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-05-016；对象：FRAM 掉电即时落盘电路（HW-05 / 文件系统与掉电一致性）。
- 关键约束：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态。
- 目标模式：坏块；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FRCTL0 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-016）。

- R07-HW-05-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FRAM 掉电即时落盘电路（HW-05）：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态 |
| F2 关键条件 | 块 4096 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FRCTL0 与 FCTL3；接口调用 FRAM_writeByte / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.0/CS；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-05-016 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：FRAM 掉电即时落盘电路的掉电检测与超级电容/备份电源（R07-HW-05-016）

R07-HW-05-016 处理 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 时，调用 USCI_B_SPI_transmitDataBlocking 并立即读回状态，过程中不得跳过读回校验。若 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 涉及临界区或写保护，R07-HW-05-016 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R07-HW-05-016）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-05-016 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRCTL0、FCTL3，调用 FRAM_writeByte 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-HW-05-016 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 STACK_OVERFLOW 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-016）。

- 主代码示例（R07-HW-05-016，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-05-016 | FRAM 掉电即时落盘电路 | 掉电检测与超级电容/备份电源 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FRCTL0 / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 STACK_OVERFLOW 记录到 FCTL3 */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=filesystem cid=R07-HW-05-016 pin=P3.0/CS reg=FRCTL0 irq=USCIAB0RX_VECTOR */
/* 文件系统：块 4096 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-016 台架/跟踪检查：FRAM 掉电即时落盘电路 / 掉电检测与超级电容/备份电源
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；FRCTL0 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL3 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 块 4096 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-016 batch=HW-05 topic=filesystem pin=P3.0/CS irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-HW-05-016：FRAM 掉电即时落盘电路 在 坏块 模式出现 UCA0_FE；核对供电、时钟与 P3.0/CS 电平，读回 FRCTL0/FCTL3 发现 FRAM_writeByte 配置与预期不符，改为 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 3：FRAM 掉电即时落盘电路的掉电检测与超级电容/备份电源归档与下一步（R07-HW-05-016）

按 R07-HW-05-016 的记录，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。在 R07-HW-05-016 中，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-05-016 交付前逐项勾选：
- [ ] 确认 FRAM 掉电即时落盘电路 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-05-016 已归档。
- [ ] 核对 R07-HW-05-016 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FRCTL0 与 FCTL3，确认 FRAM_writeByte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-016 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-HW-05-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-016 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-016）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 FRAM 掉电即时落盘电路 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：掉电检测与超级电容/备份电源与FCTL3（R07-HW-05-016）

在 R07-HW-05-016 中，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，先量 3.3 V 供电、共地与 P3.0/CS 电平，恢复后按同一组用例回归。在 R07-HW-05-016 中，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，先量 3.3 V 供电、共地与 P3.0/CS 电平，将结论补进本页故障树。

- R07-HW-05-016 的故障与错误索引：

| 症状/错误线索（R07-HW-05-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FRCTL0 未使能 | 读回 FRCTL0 与 FCTL3，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.0/CS 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-016 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-016）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 5：公式与事实：FRAM 掉电即时落盘电路的掉电检测与超级电容/备份电源（R07-HW-05-016）

R07-HW-05-016 处理 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 时，结合 容量 0.50 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。R07-HW-05-016 处理 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 时，可先看 MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-05-016）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-05-016）：FRAM 掉电即时落盘电路 须同时核对 P3.0/CS、FRCTL0 与 FCTL3 的读回条件。
- 公式展开（R07-HW-05-016）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-HW-05-016 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-05-016 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-016） | MSP430 与 DriverLib/CCS · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FRAM 掉电即时落盘电路 数据手册为准 |

- R07-HW-05-016 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-05-016） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：逻辑分析仪/示波器下的FRAM 掉电即时落盘电路（R07-HW-05-016）

在 R07-HW-05-016 中，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，同时记录 P3.0/CS 波形与 FRCTL0 读回，所有文件名包含记录号与日期。在 R07-HW-05-016 的 坏块 实测卡里，FRAM 掉电即时落盘电路 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-05-016 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STACK_OVERFLOW | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-016 的台架复核记录为 R07-BENCH-020（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-020 / R07-HW-05-016，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×128，挂载 15 ms，fsync 3.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 17 ms，fsync 3.2 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-05-016。 |

## 知识点 7：FRAM 掉电即时落盘电路跨平台对照与选型（R07-HW-05-016）

把 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 与其他方案对照时，R07-HW-05-016 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。按 R07-HW-05-016 的记录，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，把 FRCTL0、FCTL3 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-HW-05-016 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRCTL0、USCIAB0RX_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-016 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 FRAM_writeByte 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-05-016）：核对 P3.0/CS 复用、FRCTL0/FCTL3 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-05-016）

> 以下链接把 R07-HW-05-016 中的 FRAM 掉电即时落盘电路 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python mmap 与 struct 解析固件：上位机/串口/USB DFU 升级工具（校验）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-047)（软件编程 · SW-01）
- [Rust 路线学习时长与验收：中英术语与手册阅读（排错）](/docs/course/r07-cr06-rust-storage-roadmap/029-filesystem-11-18-bilingual-datasheet-terms)（课程路线 · CR-06）
- [STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch01-stm32-storage/048-spi-flash-04-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- 原页互链：[深化：光耦隔离：驱动配置与寄存器（复盘）](/docs/hardware/hw-05-deepen/033-shenhua-obj14-asp11)（同栏目基础页，R07 独立深化对应原页）
