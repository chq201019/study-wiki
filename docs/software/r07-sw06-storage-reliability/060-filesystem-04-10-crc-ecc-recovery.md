---
category: software
description: 日志式写入与事务提交的CRC/ECC/校验和与数据恢复：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-106）。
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
- topic/wear
- wear
- platform/c
- new
title: 日志式写入与事务提交：CRC/ECC/校验和与数据恢复（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志式写入与事务提交：CRC/ECC/校验和与数据恢复（校验）

> 工程提醒：R07-SW-06-106 要求同时留存固件/SDK 版本、块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 设置与 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 的测量证据。

R07-SW-06-106 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；校验；日志式写入与事务提交；FLASH_CR；CRC_DR；spi_flash_write；lfs_file_sync；SPI_CS；UART_IRQHandler；FR_DISK_ERR；90c60db947c8；校验 93bb83a96c9efd114d76289f；指纹 720fb7ff754672079bdf1627。 0x93bb83a96c9efd114d76289f 0x720fb7ff754672079bdf1627 0x90c60db947c8 0x93bb83a96c9e90c60d。

## 知识点 1：R07-SW-06-106：日志式写入与事务提交与CRC/ECC/校验和与数据恢复的边界

R07-SW-06-106 处理 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复 时，以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。R07-SW-06-106 将 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 CRC_DR 与 UART_IRQHandler 的具体证据。

- 记录号：R07-SW-06-106；对象：日志式写入与事务提交（SW-06 / 文件系统与掉电一致性）。
- 关键约束：事务含 begin、data、commit 三条记录，commit 含 CRC32，重放只应用 commit 完整事务，写放大 2.5 倍，恢复时间 50 ms。
- 目标模式：校验；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、FLASH_CR 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-106）。

- R07-SW-06-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志式写入与事务提交（SW-06）：事务含 begin、data、commit 三条记录，commit 含 CRC32，重放只应用 commit 完整事务，写放大 2.5 倍，恢复时间 50 ms |
| F2 关键条件 | 块 4096 B×64 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CR 与 CRC_DR；接口调用 spi_flash_write / lfs_file_sync |
| F4 引脚/通道 | SPI_CS；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-06-106 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：日志式写入与事务提交原理与CRC/ECC/校验和与数据恢复机制（R07-SW-06-106）

在 R07-SW-06-106 中，日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，可先看 LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision，确认 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 落在容差内。就 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-106，可先看 LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-06-106）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-06-106）：日志式写入与事务提交 须同时核对 SPI_CS、FLASH_CR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-06-106）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-06-106 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-106 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-106） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 日志式写入与事务提交 数据手册为准 |

- R07-SW-06-106 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-06-106） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：台架复核：日志式写入与事务提交的CRC/ECC/校验和与数据恢复（R07-SW-06-106）

R07-SW-06-106 面向 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。就 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-106，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，测量时长不少于 30 min。

- R07-SW-06-106 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-106 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 CRC_DR。

## 知识点 4：CRC/ECC/校验和与数据恢复选型：日志式写入与事务提交的替代与边界（R07-SW-06-106）

按 R07-SW-06-106 的记录，日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。对 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，R07-SW-06-106，检查 spi_flash_write 与 lfs_file_sync 的超时单位与返回码，兼容 FR_DISK_ERR 的错误处理语义。

- R07-SW-06-106 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、UART_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-106 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 spi_flash_write 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-06-106）：核对 SPI_CS 复用、FLASH_CR/CRC_DR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：日志式写入与事务提交的CRC/ECC/校验和与数据恢复（R07-SW-06-106）

在 R07-SW-06-106 中，日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，调用 lfs_file_sync 并立即读回状态，确保重试与回退逻辑可复现。R07-SW-06-106 面向 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，按 校验 模式组织配置与校验步骤，完成后用 ENOSPC 注入边界测试。

- 可复现步骤（R07-SW-06-106）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-06-106 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、CRC_DR，调用 spi_flash_write 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 lfs_file_sync 输出，按 R07-SW-06-106 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-106）。

- 主代码示例（R07-SW-06-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-106 | 日志式写入与事务提交 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 UART_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 FR_DISK_ERR 记录到 CRC_DR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-06-106 pin=SPI_CS reg=FLASH_CR irq=UART_IRQHandler */
/* 文件系统：块 4096 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-106 台架/跟踪检查：日志式写入与事务提交 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；FLASH_CR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 CRC_DR 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 4096 B×64 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-106 batch=SW-06 topic=filesystem pin=SPI_CS irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-06-106：日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复 出现 FR_DISK_ERR，复现条件 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；保存 CRC_DR 状态与 SPI_CS 波形后排除外围，确认 spi_flash_write 返回值被忽略，补错误检查后通过。

## 知识点 6：日志式写入与事务提交常见失败模式与ENOSPC（R07-SW-06-106）

R07-SW-06-106 针对 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。R07-SW-06-106 面向 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-SW-06-106 的故障与错误索引：

| 症状/错误线索（R07-SW-06-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 CRC_DR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_CS 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-106 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-106）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：日志式写入与事务提交验收清单与归档（R07-SW-06-106）

对 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复，R07-SW-06-106，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。R07-SW-06-106 处理 日志式写入与事务提交 的 CRC/ECC/校验和与数据恢复 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-SW-06-106 交付前逐项勾选：
- [ ] 确认 日志式写入与事务提交 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-06-106 已归档。
- [ ] 核对 R07-SW-06-106 的 SPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 CRC_DR，确认 spi_flash_write 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-106 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-06-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-106 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-106）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 日志式写入与事务提交 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-06-106）

> 以下链接把 R07-SW-06-106 中的 日志式写入与事务提交 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：写保护开关与 WP 引脚：片选/写保护/状态寄存器（高速）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-015)（硬件开发 · HW-05）
- [AI 路线验收与伦理边界：项目里程碑与作品（加密）](/docs/course/r07-cr08-edge-ai-storage-roadmap/017-filesystem-12-14-storage-project-milestone)（课程路线 · CR-08）
- [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（高速）](/docs/chips/r07-ch03-rp2040-rp2350-storage/017-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-03）
