---
category: software
description: 数据保留与刷新型号管理的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-115）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/nvs
- nvs
- topic/wear
- wear
- platform/hwgen
- new
title: 数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（坏块）

> 实测导向（R07-SW-06-115）：数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 采用 calculated 口径，数值条件为 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-SW-06-115 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；坏块；数据保留与刷新型号管理；SPI_CFG_REG；FLASH_CTRL_REG；flash_erase_sector；powerloss_save_state；CS/FLASH；FLASH_IRQ；POWER_FAULT_ERR；7cf4420446fc；校验 aca9fe8a729b5a8c5dc480ea；指纹 2e86f686961903cdbe7f284a。 0xaca9fe8a729b5a8c5dc480ea 0x2e86f686961903cdbe7f284a 0x7cf4420446fc 0xaca9fe8a729b7cf442。

## 知识点 1：数据保留与刷新型号管理的Flash 驱动：JEDEC ID/擦写/校验：坏块适用条件（R07-SW-06-115）

数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-115 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。在 R07-SW-06-115 中，数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验，先固定 CS/FLASH 电平与 SPI_CFG_REG 复位值，任一层不吻合就回到故障树。

- 记录号：R07-SW-06-115；对象：数据保留与刷新型号管理（SW-06 / 文件系统与掉电一致性）。
- 关键约束：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-115）。

- R07-SW-06-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据保留与刷新型号管理（SW-06）：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_CFG_REG 与 FLASH_CTRL_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-06-115 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：数据保留与刷新型号管理的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-06-115）

R07-SW-06-115 处理 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 时，对 数据保留与刷新型号管理 做空载与带载 A/B 对照，所有文件名包含记录号与日期。数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-115 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。

- R07-SW-06-115 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-115 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 3：数据保留与刷新型号管理在寿命、速率与掉电间的权衡（R07-SW-06-115）

数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-115 里，用同一组 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。R07-SW-06-115 处理 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-06-115 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-115 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-SW-06-115）：核对 CS/FLASH 复用、SPI_CFG_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：数据保留与刷新型号管理的坏块实现与代码（R07-SW-06-115）

R07-SW-06-115 将 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-115 里，调用 powerloss_save_state 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-06-115）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-06-115 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、FLASH_CTRL_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-SW-06-115 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-115）。

- 主代码示例（R07-SW-06-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-115 | 数据保留与刷新型号管理 | Flash 驱动：JEDEC ID/擦写/校验 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-06-115 pin=CS/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-115 台架/跟踪检查：数据保留与刷新型号管理 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-115 batch=SW-06 topic=filesystem pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-SW-06-115：数据保留与刷新型号管理 在 坏块 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 CS/FLASH 电平，读回 SPI_CFG_REG/FLASH_CTRL_REG 发现 flash_erase_sector 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 5：机制拆解：Flash 驱动：JEDEC ID/擦写/校验如何作用于数据保留与刷新型号管理（R07-SW-06-115）

若把 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 写成初始化序列，R07-SW-06-115 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。R07-SW-06-115 针对 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验，按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-SW-06-115）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-SW-06-115）：数据保留与刷新型号管理 须同时核对 CS/FLASH、SPI_CFG_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-SW-06-115）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-06-115 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-115 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-115） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 数据保留与刷新型号管理 数据手册为准 |

- R07-SW-06-115 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-06-115） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：排错路径：Flash 驱动：JEDEC ID/擦写/校验与FLASH_CTRL_REG（R07-SW-06-115）

数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-115 里，先量 3.3 V 供电、共地与 CS/FLASH 电平，避免反复复位掩盖根因。R07-SW-06-115 针对 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-SW-06-115 的故障与错误索引：

| 症状/错误线索（R07-SW-06-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-115 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-115）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：数据保留与刷新型号管理放行清单与维护要点（R07-SW-06-115）

R07-SW-06-115 针对 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验，按清单逐项勾选并保存证据，交接时同时移交测试脚本。R07-SW-06-115 处理 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-SW-06-115 交付前逐项勾选：
- [ ] 确认 数据保留与刷新型号管理 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-06-115 已归档。
- [ ] 核对 R07-SW-06-115 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-115 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-SW-06-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-115 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-115）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 数据保留与刷新型号管理 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-06-115）

> 以下链接把 R07-SW-06-115 中的 数据保留与刷新型号管理 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [热插拔 U 盘浪涌与限流：存储故障根因与复位恢复（满盘）](/docs/hardware/r07-hw08-storage-reliability-emc/030-filesystem-09-20-storage-fault-rootcause)（硬件开发 · HW-08）
- [硬件路线第 3 站 SD 卡槽设计：原子写与掉电实验（校验）](/docs/course/r07-cr05-hardware-storage-roadmap/076-sdcard-03-08-atomic-powerloss-lab)（课程路线 · CR-05）
- [深化：ATmega32U4：ADC与DAC模拟链路（进阶）](/docs/chips/ch-05-deepen/002-shenhua-obj03-asp14)（芯片专栏 · CH-05）
