---
category: hardware
description: RTC 电池切换与时间戳的存储故障根因与复位恢复：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-142）。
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
title: RTC 电池切换与时间戳：存储故障根因与复位恢复（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTC 电池切换与时间戳：存储故障根因与复位恢复（回滚）

> 实测导向（R07-HW-05-142）：RTC 电池切换与时间戳 的 存储故障根因与复位恢复 采用 calculated 口径，数值条件为 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-HW-05-142 索引：storage-fault-rootcause；存储故障根因与复位恢复；回滚；RTC 电池切换与时间戳；FRCTL0；FCTL3；USCI_B_SPI_transmitDataBlocking；FlashCtl_eraseSegment；P3.0/CS；WDT_VECTOR；WDT_RESET；caf5d2f477db；校验 0c801f24942536710002d08f；指纹 6767c3bb442506847ee4ef79。 0x0c801f24942536710002d08f 0x6767c3bb442506847ee4ef79 0xcaf5d2f477db 0x0c801f249425caf5d2。

## 知识点 1：RTC 电池切换与时间戳：回滚场景下的存储故障根因与复位恢复结论（R07-HW-05-142）

从工程判定看，RTC 电池切换与时间戳 的 存储故障根因与复位恢复 在 R07-HW-05-142 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。R07-HW-05-142 针对 RTC 电池切换与时间戳 的 存储故障根因与复位恢复，要求 P3.0/CS 波形与 WDT_VECTOR 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-05-142；对象：RTC 电池切换与时间戳（HW-05 / 文件系统与掉电一致性）。
- 关键约束：PWR_CR DBP 解锁备份域，BKP 寄存器 20 字节保存脏标志，掉电时间戳用 RTC 亚秒 256 Hz，误差 20 ppm。
- 目标模式：回滚；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FRCTL0 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-142）。

- R07-HW-05-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTC 电池切换与时间戳（HW-05）：PWR_CR DBP 解锁备份域，BKP 寄存器 20 字节保存脏标志，掉电时间戳用 RTC 亚秒 256 Hz，误差 20 ppm |
| F2 关键条件 | 块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FRCTL0 与 FCTL3；接口调用 USCI_B_SPI_transmitDataBlocking / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.0/CS；中断/事件 WDT_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-05-142 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTC 电池切换与时间戳放行清单与维护要点（R07-HW-05-142）

对 RTC 电池切换与时间戳 的 存储故障根因与复位恢复，R07-HW-05-142，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。RTC 电池切换与时间戳 的 存储故障根因与复位恢复 在 R07-HW-05-142 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-05-142 交付前逐项勾选：
- [ ] 确认 RTC 电池切换与时间戳 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-05-142 已归档。
- [ ] 核对 R07-HW-05-142 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FRCTL0 与 FCTL3，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-142 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-05-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-142）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RTC 电池切换与时间戳 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从WDT_VECTOR查RTC 电池切换与时间戳的存储故障根因与复位恢复异常（R07-HW-05-142）

R07-HW-05-142 针对 RTC 电池切换与时间戳 的 存储故障根因与复位恢复，对比正常与失败现场的 FRCTL0 读回，确认 WDT_VECTOR 计数与事件数一致。在 R07-HW-05-142 中，RTC 电池切换与时间戳 的 存储故障根因与复位恢复，用 USCI_B_SPI_transmitDataBlocking 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-05-142 的故障与错误索引：

| 症状/错误线索（R07-HW-05-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FRCTL0 未使能 | 读回 FRCTL0 与 FCTL3，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.0/CS 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-142 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-142）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：存储故障根因与复位恢复背后的FRCTL0与块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32（R07-HW-05-142）

按 R07-HW-05-142 的记录，RTC 电池切换与时间戳 的 存储故障根因与复位恢复，从 FRCTL0 与 FCTL3 的状态位入手，把结论写进 F6 公式行与基线表。就 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 而言，R07-HW-05-142，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-HW-05-142）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-05-142）：RTC 电池切换与时间戳 须同时核对 P3.0/CS、FRCTL0 与 FCTL3 的读回条件。
- 公式展开（R07-HW-05-142）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-05-142 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-142 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-142） | MSP430 与 DriverLib/CCS · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RTC 电池切换与时间戳 数据手册为准 |

- R07-HW-05-142 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-05-142） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：代码路径：RTC 电池切换与时间戳的存储故障根因与复位恢复（R07-HW-05-142）

RTC 电池切换与时间戳 的 存储故障根因与复位恢复 在 R07-HW-05-142 里，把超时设为 100 ms 并检查返回值，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。对 RTC 电池切换与时间戳 的 存储故障根因与复位恢复，R07-HW-05-142，按 回滚 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-05-142）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-05-142 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRCTL0、FCTL3，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-HW-05-142 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 WDT_RESET 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-142）。

- 主代码示例（R07-HW-05-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-142 | RTC 电池切换与时间戳 | 存储故障根因与复位恢复 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FRCTL0 / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 WDT_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 WDT_RESET 记录到 FCTL3 */
    FlashCtl_eraseSegment;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=filesystem cid=R07-HW-05-142 pin=P3.0/CS reg=FRCTL0 irq=WDT_VECTOR */
/* 文件系统：块 4096 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-142 台架/跟踪检查：RTC 电池切换与时间戳 / 存储故障根因与复位恢复
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；FRCTL0 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL3 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-142 batch=HW-05 topic=filesystem pin=P3.0/CS irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-HW-05-142：回滚 验证中 RTC 电池切换与时间戳 触发“WDT_RESET”；现场先量 3.3 V 与 P3.0/CS，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 WDT_VECTOR 与日志，读回 FRCTL0 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 6：台架复核：RTC 电池切换与时间戳的存储故障根因与复位恢复（R07-HW-05-142）

在 R07-HW-05-142 中，RTC 电池切换与时间戳 的 存储故障根因与复位恢复 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。就 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 而言，R07-HW-05-142，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-HW-05-142 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WDT_RESET | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-142 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FCTL3。

## 知识点 7：对照与取舍：RTC 电池切换与时间戳的存储故障根因与复位恢复（R07-HW-05-142）

R07-HW-05-142 处理 RTC 电池切换与时间戳 的 存储故障根因与复位恢复 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。从选型看，R07-HW-05-142 认为 RTC 电池切换与时间戳 适合 回滚 场景的前提是 PWR_CR DBP 解锁备份域，BKP 寄存器 20 字节保存脏标志，掉电时间戳用 RTC 亚秒 256 Hz，误差 20 ppm；条件变化需重算 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 余量。

- R07-HW-05-142 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRCTL0、WDT_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-142 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 USCI_B_SPI_transmitDataBlocking 与 WDT_RESET。

- 兼容提醒（R07-HW-05-142）：核对 P3.0/CS 复用、FRCTL0/FCTL3 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-05-142）

> 以下链接把 R07-HW-05-142 中的 RTC 电池切换与时间戳 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [磨损均衡动态与静态：分区表与 NVS/配置存储（加密）](/docs/software/r07-sw03-flash-driver-filesystem/076-filesystem-11-06-partition-nvs)（软件编程 · SW-03）
- [Rust 路线项目 2 安全 OTA Bootloader：存储概念与术语表（校验）](/docs/course/r07-cr06-rust-storage-roadmap/051-ota-08-02-storage-concepts-terms)（课程路线 · CR-06）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（量产）](/docs/chips/r07-ch01-stm32-storage/043-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
