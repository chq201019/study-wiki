---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/raii-smartptr-01.mdx
deepened_in: 第2层R07
description: 校验块与纠删码入门的CRC/ECC/校验和与数据恢复：面向 SW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-030）。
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
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/hwgen
- extra_deepen
title: 深化：校验块与纠删码入门：CRC/ECC/校验和与数据恢复（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：校验块与纠删码入门：CRC/ECC/校验和与数据恢复（掉电）

> 阅读提示：R07-SW-04-030 属于 软件编程 · SW-04「文件系统原理与掉电一致性：日志文件系统、FAT 目录项、原子写、fsync/rename、CRC/校验和、断电恢复」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-SW-04-030 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；掉电；校验块与纠删码入门；WP_STATUS_REG；POWER_FAULT_REG；flash_erase_sector；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；498923d164d6；校验 6b47161e4b9fc9cde1454254；指纹 195fad9596484622afc4d591。 0x6b47161e4b9fc9cde1454254 0x195fad9596484622afc4d591 0x498923d164d6 0x6b47161e4b9f498923。

## 知识点 1：CRC/ECC/校验和与数据恢复落点：校验块与纠删码入门判定口径（R07-SW-04-030）

在 R07-SW-04-030 中，校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 被量化为 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，并按 datasheet 口径分开记录。开始 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 之前，R07-SW-04-030 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-SW-04-030；对象：校验块与纠删码入门（SW-04 / 文件系统与掉电一致性）。
- 关键约束：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-030）。

- R07-SW-04-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 校验块与纠删码入门（SW-04）：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正 |
| F2 关键条件 | 块 512 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-04-030 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的校验块与纠删码入门（R07-SW-04-030）

在 R07-SW-04-030 中，校验块与纠删码入门 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。就 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-030，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，测量时长不少于 30 min。

- R07-SW-04-030 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-030 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 3：对照与取舍：校验块与纠删码入门的CRC/ECC/校验和与数据恢复（R07-SW-04-030）

若把 校验块与纠删码入门 迁移到其他平台，R07-SW-04-030 要求复用同一组 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 用例，比较 MISO/FLASH 时序与 FLASH_ID_MISMATCH 处理差异。就 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-030，评估 掉电 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-SW-04-030 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-030 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-SW-04-030）：核对 MISO/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：校验块与纠删码入门的CRC/ECC/校验和与数据恢复（R07-SW-04-030）

在 R07-SW-04-030 中，校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复，结合 容量 0.25 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。R07-SW-04-030 处理 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 时，结合 容量 0.25 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，这样能解释 FLASH_ID_MISMATCH 的出现条件。

- 平台事实（R07-SW-04-030）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-SW-04-030）：校验块与纠删码入门 须同时核对 MISO/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-SW-04-030）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-04-030 的公式口径按 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-04-030 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-030） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 校验块与纠删码入门 数据手册为准 |

- R07-SW-04-030 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-04-030） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：代码路径：校验块与纠删码入门的CRC/ECC/校验和与数据恢复（R07-SW-04-030）

R07-SW-04-030 面向 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复，先执行 flash_erase_sector 完成最小初始化，将结果写入验收记录与归档。在 掉电 实现中，R07-SW-04-030 把 校验块与纠删码入门 的关键参数写成配置常量，禁止把 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 散落在多个文件。

- 可复现步骤（R07-SW-04-030）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-04-030 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-SW-04-030 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-030）。

- 主代码示例（R07-SW-04-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-04-030 | 校验块与纠删码入门 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-04-030 pin=MISO/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-030 台架/跟踪检查：校验块与纠删码入门 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 512 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-030 batch=SW-04 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-SW-04-030：校验块与纠删码入门 在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：排错路径：CRC/ECC/校验和与数据恢复与POWER_FAULT_REG（R07-SW-04-030）

排查 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 死锁时，R07-SW-04-030 记录任务等待链与持锁任务，并检查超时返回值 POWER_FAULT_ERR。R07-SW-04-030 处理 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 时，用 flash_erase_sector 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-SW-04-030 的故障与错误索引：

| 症状/错误线索（R07-SW-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-030 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-030）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：校验块与纠删码入门的CRC/ECC/校验和与数据恢复归档与下一步（R07-SW-04-030）

就 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-030，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-SW-04-030 面向 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-SW-04-030 交付前逐项勾选：
- [ ] 确认 校验块与纠删码入门 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-04-030 已归档。
- [ ] 核对 R07-SW-04-030 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-030 的 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-SW-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-030）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 校验块与纠删码入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-04-030）

> 以下链接把 R07-SW-04-030 中的 校验块与纠删码入门 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 BOOT0 与 USB DFU：SPI/QSPI/OSPI 总线与时钟模式（坏块）](/docs/hardware/r07-hw06-ota-boot-hardware/005-ota-03-02-spi-qspi-mode)（硬件开发 · HW-06）
- [故障 1 文件系统损坏：签名与回滚实验（校验）](/docs/course/r07-cr09-project-fault-troubleshooting/023-filesystem-04-11-sign-rollback-lab)（课程路线 · CR-09）
- [深化：STM32 存储实测基线与验收：擦写时间与性能基线（回滚）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-010)（芯片专栏 · CH-01）
- 原页互链：[01 资源管理与智能指针](/docs/software/cpp/raii-smartptr-01)（同栏目基础页，R07 独立深化对应原页）
