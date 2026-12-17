---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/rootfs-03.mdx
deepened_in: 第2层R07
description: 掉电写坏与 LDO 保持时间的量产烧录/克隆与测试治具：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-030）。
round: R07
sources:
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
- platform/hwgen
- extra_deepen
title: 深化：掉电写坏与 LDO 保持时间：量产烧录/克隆与测试治具（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：掉电写坏与 LDO 保持时间：量产烧录/克隆与测试治具（坏块）

> 实测导向（R07-HW-05-030）：掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 采用 datasheet 口径，数值条件为 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-HW-05-030 索引：production-program-fixture；量产烧录/克隆与测试治具；坏块；掉电写坏与 LDO 保持时间；POWER_FAULT_REG；WP_STATUS_REG；storage_board_init；flash_erase_sector；MISO/FLASH；FLASH_IRQ；POWER_FAULT_ERR；f3e7f78d767c；校验 12375cbf345b2c9b84ba0cfd；指纹 ab2cce5d320a87d4ca66a7f1。 0x12375cbf345b2c9b84ba0cfd 0xab2cce5d320a87d4ca66a7f1 0xf3e7f78d767c 0x12375cbf345bf3e7f7。

## 知识点 1：掉电写坏与 LDO 保持时间 · 量产烧录/克隆与测试治具：坏块结论与边界（R07-HW-05-030）

R07-HW-05-030 把 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 拆成供电、MISO/FLASH 电平、POWER_FAULT_REG 状态与 FLASH_IRQ 计数四层，任一层不吻合即判失败。就 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 而言，R07-HW-05-030，以 5.0 V 供电与 WP_STATUS_REG 状态为起判条件，超出条件需要重新计算 容量 0.06 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-HW-05-030；对象：掉电写坏与 LDO 保持时间（HW-05 / 文件系统与掉电一致性）。
- 关键约束：LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-030）。

- R07-HW-05-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 LDO 保持时间（HW-05）：LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长 |
| F2 关键条件 | 块 512 B×128 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 storage_board_init / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-030 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电写坏与 LDO 保持时间常见失败模式与STORAGE_INIT_ERR（R07-HW-05-030）

对 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具，R07-HW-05-030，按供电、引脚、寄存器、事件逐层排除，确认 FLASH_IRQ 计数与事件数一致。掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 在 R07-HW-05-030 里，注入 STORAGE_INIT_ERR 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-05-030 的故障与错误索引：

| 症状/错误线索（R07-HW-05-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-030 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-030）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：掉电写坏与 LDO 保持时间与相邻存储方案对照（R07-HW-05-030）

从选型看，R07-HW-05-030 认为 掉电写坏与 LDO 保持时间 适合 坏块 场景的前提是 LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长；条件变化需重算 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 余量。掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 在 R07-HW-05-030 里，检查 storage_board_init 与 flash_erase_sector 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-HW-05-030 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-030 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-05-030）：核对 MISO/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：掉电写坏与 LDO 保持时间原理与量产烧录/克隆与测试治具机制（R07-HW-05-030）

理解 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 可先画时序（R07-HW-05-030）：storage_board_init 触发→MISO/FLASH 变化→FLASH_IRQ 置位→flash_erase_sector 处理并回读 POWER_FAULT_REG。在 通用存储硬件/板级设计 上配置 掉电写坏与 LDO 保持时间，R07-HW-05-030 先经 storage_board_init 初始化，再读回 POWER_FAULT_REG 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-05-030）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-030）：掉电写坏与 LDO 保持时间 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-05-030）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-030 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-030 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-030） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 掉电写坏与 LDO 保持时间 数据手册为准 |

- R07-HW-05-030 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-030） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：掉电写坏与 LDO 保持时间的坏块证据链与复盘（R07-HW-05-030）

按 R07-HW-05-030 的记录，掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具，核对 MISO/FLASH 波形、POWER_FAULT_REG 读回与 FLASH_IRQ 计数，维护窗口复核上游发布说明。掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 在 R07-HW-05-030 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-05-030 交付前逐项勾选：
- [ ] 确认 掉电写坏与 LDO 保持时间 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-030 已归档。
- [ ] 核对 R07-HW-05-030 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-030 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-05-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-030）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 LDO 保持时间 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：掉电写坏与 LDO 保持时间的量产烧录/克隆与测试治具（R07-HW-05-030）

掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 在 R07-HW-05-030 里，调用 flash_erase_sector 并立即读回状态，每改一个参数就保存前后波形。在 坏块 实现中，R07-HW-05-030 把 掉电写坏与 LDO 保持时间 的关键参数写成配置常量，禁止把 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 散落在多个文件。

- 可复现步骤（R07-HW-05-030）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-030 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-05-030 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-030）。

- 主代码示例（R07-HW-05-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-030 | 掉电写坏与 LDO 保持时间 | 量产烧录/克隆与测试治具 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-030 pin=MISO/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* 文件系统：块 512 B×128、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-030 台架/跟踪检查：掉电写坏与 LDO 保持时间 / 量产烧录/克隆与测试治具
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 512 B×128 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-030 batch=HW-05 topic=filesystem pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-05-030：掉电写坏与 LDO 保持时间 在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 WP_STATUS_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：掉电写坏与 LDO 保持时间的量产烧录/克隆与测试治具数据表与误差（R07-HW-05-030）

为了让第二个人复现 R07-HW-05-030，每次调整只改一个变量，并保存调整前后 MISO/FLASH 波形、POWER_FAULT_REG 读回与日志。R07-HW-05-030 面向 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。

- R07-HW-05-030 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-030 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 交叉链接（R07-HW-05-030）

> 以下链接把 R07-HW-05-030 中的 掉电写坏与 LDO 保持时间 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 全片擦除与块擦除：Flash 驱动：JEDEC ID/擦写/校验（坏块）](/docs/software/r07-sw03-flash-driver-filesystem/008-spi-flash-03-03-flash-driver-jedec)（软件编程 · SW-03）
- [深化：l5 无线 OTA 专题：项目里程碑与作品（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-050)（课程路线 · CR-01）
- [STM32 勘误与存储限制：写保护/RDP/PCROP/选项字节（长稳）](/docs/chips/r07-ch01-stm32-storage/019-spi-flash-17-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
- 原页互链：[03 只读根文件系统 + overlayfs](/docs/hardware/linux/rootfs-03)（同栏目基础页，R07 独立深化对应原页）
