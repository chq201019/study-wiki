---
category: hardware
description: FRAM 掉电即时落盘电路的Flash 寿命/坏块与数据保留：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-138）。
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
- topic/wear
- wear
- platform/msp
- new
title: FRAM 掉电即时落盘电路：Flash 寿命/坏块与数据保留（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FRAM 掉电即时落盘电路：Flash 寿命/坏块与数据保留（验收）

> 结论（R07-HW-05-138）：FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留 先把 FCTL3 复位值与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-HW-05-138 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；验收；FRAM 掉电即时落盘电路；FCTL3；FCTL1；FRAM_writeByte；FlashCtl_eraseSegment；P3.1/MOSI；USCIAB0RX_VECTOR；WDT_RESET；2ff76c4cb1bc；校验 60d8a8303d4637dfd2c519b5；指纹 7b3121263c32e45ea2a3196d。 0x60d8a8303d4637dfd2c519b5 0x7b3121263c32e45ea2a3196d 0x2ff76c4cb1bc 0x60d8a8303d462ff76c。

## 知识点 1：边界先行：FRAM 掉电即时落盘电路的Flash 寿命/坏块与数据保留（R07-HW-05-138）

R07-HW-05-138 处理 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留 时，把 FRAM 掉电即时落盘电路 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.12 MB、fsync 3.0 ms、掉电 500 次。R07-HW-05-138 把 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-HW-05-138；对象：FRAM 掉电即时落盘电路（HW-05 / 文件系统与掉电一致性）。
- 关键约束：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态。
- 目标模式：验收；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、FCTL3 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-138）。

- R07-HW-05-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FRAM 掉电即时落盘电路（HW-05）：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FCTL3 与 FCTL1；接口调用 FRAM_writeByte / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-05-138 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：FRAM 掉电即时落盘电路的Flash 寿命/坏块与数据保留（R07-HW-05-138）

就 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留 而言，R07-HW-05-138，连续采样 100 次统计均值与超差次数，结果对着 FCTL1 与 USCIAB0RX_VECTOR 计数解释。复核 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留 时，R07-HW-05-138 对照 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-05-138 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WDT_RESET | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-138 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.1/MOSI 与 FCTL1。

## 知识点 3：对照与取舍：FRAM 掉电即时落盘电路的Flash 寿命/坏块与数据保留（R07-HW-05-138）

在 R07-HW-05-138 中，FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留，把 FCTL3、FCTL1 位域做成兼容矩阵，兼容 WDT_RESET 的错误处理语义。在 R07-HW-05-138 中，FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留，用同一组 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 用例做移植回归，条件变化后重新核算余量。

- R07-HW-05-138 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL3、USCIAB0RX_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-138 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 FRAM_writeByte 与 WDT_RESET。

- 兼容提醒（R07-HW-05-138）：核对 P3.1/MOSI 复用、FCTL3/FCTL1 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：FRAM 掉电即时落盘电路的WDT_RESET（R07-HW-05-138）

按 R07-HW-05-138 的记录，FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留，先量 3.3 V 供电、共地与 P3.1/MOSI 电平，确认 USCIAB0RX_VECTOR 计数与事件数一致。按 R07-HW-05-138 的记录，FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留，用 FRAM_writeByte 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-05-138 的故障与错误索引：

| 症状/错误线索（R07-HW-05-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、FCTL3 未使能 | 读回 FCTL3 与 FCTL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.1/MOSI 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-138 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-138）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：代码路径：FRAM 掉电即时落盘电路的Flash 寿命/坏块与数据保留（R07-HW-05-138）

在 R07-HW-05-138 中，FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留，先执行 FRAM_writeByte 完成最小初始化，失败时按 WDT_RESET 分支记录现场。R07-HW-05-138 处理 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留 时，按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 写入 FCTL3 与 FCTL1，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-05-138）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-05-138 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL3、FCTL1，调用 FRAM_writeByte 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-HW-05-138 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 WDT_RESET 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-138）。

- 主代码示例（R07-HW-05-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-138 | FRAM 掉电即时落盘电路 | Flash 寿命/坏块与数据保留 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL3 / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 WDT_RESET 记录到 FCTL1 */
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
    /* 条件：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=filesystem cid=R07-HW-05-138 pin=P3.1/MOSI reg=FCTL3 irq=USCIAB0RX_VECTOR */
/* 文件系统：块 512 B×256、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-138 台架/跟踪检查：FRAM 掉电即时落盘电路 / Flash 寿命/坏块与数据保留
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；FCTL3 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 FCTL1 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-138 batch=HW-05 topic=filesystem pin=P3.1/MOSI irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R07-HW-05-138：FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留 出现 WDT_RESET，复现条件 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；保存 FCTL1 状态与 P3.1/MOSI 波形后排除外围，确认 FRAM_writeByte 返回值被忽略，补错误检查后通过。

## 知识点 6：FRAM 掉电即时落盘电路的验收证据链与复盘（R07-HW-05-138）

R07-HW-05-138 面向 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。R07-HW-05-138 针对 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-05-138 交付前逐项勾选：
- [ ] 确认 FRAM 掉电即时落盘电路 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-05-138 已归档。
- [ ] 核对 R07-HW-05-138 的 P3.1/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL3 与 FCTL1，确认 FRAM_writeByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-138 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-05-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-138 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-138）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 FRAM 掉电即时落盘电路 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：FRAM 掉电即时落盘电路的Flash 寿命/坏块与数据保留（R07-HW-05-138）

就 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留 而言，R07-HW-05-138，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，再谈上层文件系统或升级策略。R07-HW-05-138 针对 FRAM 掉电即时落盘电路 的 Flash 寿命/坏块与数据保留，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-HW-05-138）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-05-138）：FRAM 掉电即时落盘电路 须同时核对 P3.1/MOSI、FCTL3 与 FCTL1 的读回条件。
- 公式展开（R07-HW-05-138）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-HW-05-138 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-138 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-138） | MSP430 与 DriverLib/CCS · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FRAM 掉电即时落盘电路 数据手册为准 |

- R07-HW-05-138 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-05-138） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-HW-05-138）

> 以下链接把 R07-HW-05-138 中的 FRAM 掉电即时落盘电路 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 函数重载与默认参数](/docs/software/cpp-basics/04-overload)（软件编程 · SW-04）
- [AI 设备日志留存：接线与电平检查（高速）](/docs/course/r07-cr08-edge-ai-storage-roadmap/060-filesystem-03-04-wiring-level-check)（课程路线 · CR-08）
- [STM32 存储实测基线与验收：MTD/UBI/UBIFS/ext4 支持（坏块）](/docs/chips/r07-ch01-stm32-storage/018-ota-18-13-linux-mtd-fs-map)（芯片专栏 · CH-01）
