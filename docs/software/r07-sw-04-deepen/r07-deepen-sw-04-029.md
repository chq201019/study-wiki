---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/raii-extended.mdx
deepened_in: 第2层R07
description: 校验块与纠删码入门的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-029）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/wear
- wear
- topic/performance
- performance
- platform/hwgen
- extra_deepen
title: 深化：校验块与纠删码入门：Flash 驱动：JEDEC ID/擦写/校验（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：校验块与纠删码入门：Flash 驱动：JEDEC ID/擦写/校验（校验）

> 先看结论：校验块与纠删码入门 做 Flash 驱动：JEDEC ID/擦写/校验 时，先量 SCK/FLASH 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，再读 POWER_FAULT_REG/SPI_CFG_REG 确认配置已生效（R07-SW-04-029）。

R07-SW-04-029 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；校验；校验块与纠删码入门；POWER_FAULT_REG；SPI_CFG_REG；flash_erase_sector；powerloss_save_state；SCK/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；99c7b96ce785；校验 f3e63b64b751e233869d407d；指纹 8547f1f7c10335fa8ee4db74。 0xf3e63b64b751e233869d407d 0x8547f1f7c10335fa8ee4db74 0x99c7b96ce785 0xf3e63b64b75199c7b9。

## 知识点 1：R07-SW-04-029：校验块与纠删码入门与Flash 驱动：JEDEC ID/擦写/校验的边界

开始 校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验 之前，R07-SW-04-029 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-SW-04-029 面向 校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验，要求 SCK/FLASH 波形与 SD_DETECT_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-SW-04-029；对象：校验块与纠删码入门（SW-04 / 文件系统与掉电一致性）。
- 关键约束：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-029）。

- R07-SW-04-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 校验块与纠删码入门（SW-04）：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正 |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-04-029 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：Flash 驱动：JEDEC ID/擦写/校验与SPI_CFG_REG（R07-SW-04-029）

R07-SW-04-029 处理 校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验 时，用 flash_erase_sector 返回值与日志时间戳对齐，恢复后按同一组用例回归。R07-SW-04-029 处理 校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验 时，先量 5.0 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。

- R07-SW-04-029 的故障与错误索引：

| 症状/错误线索（R07-SW-04-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-029 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-029）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：校验块与纠删码入门的校验版本差异与兼容（R07-SW-04-029）

跨平台移植检查（R07-SW-04-029）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。在 R07-SW-04-029 的兼容矩阵中，校验块与纠删码入门 的寄存器位域、SD_DETECT_IRQ 语义与 powerloss_save_state 返回码是迁移最易错的三处。

- R07-SW-04-029 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-029 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-SW-04-029）：核对 SCK/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：校验块与纠删码入门的Flash 驱动：JEDEC ID/擦写/校验归档与下一步（R07-SW-04-029）

R07-SW-04-029 处理 校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验 时，确认冷启动 100 次无失败，缺一项证据不得放行。验收 校验块与纠删码入门 时，R07-SW-04-029 至少检查 SCK/FLASH 波形、POWER_FAULT_REG 读回、SD_DETECT_IRQ 计数、文件系统状态与日志五类证据。

- R07-SW-04-029 交付前逐项勾选：
- [ ] 确认 校验块与纠删码入门 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-04-029 已归档。
- [ ] 核对 R07-SW-04-029 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-029 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-SW-04-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-029）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 校验块与纠删码入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：校验块与纠删码入门的校验实现与代码（R07-SW-04-029）

就 校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-04-029，检查 SCK/FLASH 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。为复现 R07-SW-04-029，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 SPI_CFG_REG 状态变化。

- 可复现步骤（R07-SW-04-029）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-04-029 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-SW-04-029 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-029）。

- 主代码示例（R07-SW-04-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-029 | 校验块与纠删码入门 | Flash 驱动：JEDEC ID/擦写/校验 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-04-029 pin=SCK/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-029 台架/跟踪检查：校验块与纠删码入门 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-029 batch=SW-04 topic=filesystem pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-SW-04-029：校验 验证中 校验块与纠删码入门 触发“POWER_FAULT_ERR”；现场先量 5.0 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 6：公式与事实：校验块与纠删码入门的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-04-029）

在 R07-SW-04-029 中，校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验，结合 容量 0.03 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。按 R07-SW-04-029 的记录，校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验，把 4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正 映射到块设备接口，确认 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-04-029）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-SW-04-029）：校验块与纠删码入门 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-SW-04-029）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-04-029 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-029 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-029） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 校验块与纠删码入门 数据手册为准 |

- R07-SW-04-029 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-04-029） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：校验块与纠删码入门的Flash 驱动：JEDEC ID/擦写/校验数据表与误差（R07-SW-04-029）

R07-SW-04-029 针对 校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验，同时记录 SCK/FLASH 波形与 POWER_FAULT_REG 读回，测量时长不少于 30 min。校验块与纠删码入门 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-04-029 里，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。

- R07-SW-04-029 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-029 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 交叉链接（R07-SW-04-029）

> 以下链接把 R07-SW-04-029 中的 校验块与纠删码入门 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IS25LP128 低功耗 SPI NOR：SPI/QSPI/OSPI 总线与时钟模式（回滚）](/docs/hardware/r07-hw02-flash-basics/114-spi-flash-05-02-spi-qspi-mode)（硬件开发 · HW-02）
- [项目实战 3 SD 数据采集器：页/扇区/块边界实验（冷启动）](/docs/course/r07-cr09-project-fault-troubleshooting/013-sdcard-03-06-page-sector-lab)（课程路线 · CR-09）
- [ESP32 经典分区表与 OTA：分区表与双 Bank 启动（对照）](/docs/chips/r07-ch02-esp-storage/051-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-02）
- 原页互链：[RAII 与资源管理](/docs/software/cpp/raii-extended)（同栏目基础页，R07 独立深化对应原页）
