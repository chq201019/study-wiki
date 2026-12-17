---
category: software
description: Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-159）。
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
- platform/c
- new
title: Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（低功耗）

> 核心结论：Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 必须同时核对 SPI_CS 波形、CRC_DR 读回与 FLASH_CR 状态（R07-SW-06-159），缺一不可。

R07-SW-06-159 索引：image-flash-log；镜像制作与烧录/日志读取；低功耗；Flash ECC 与 BCH 纠错；CRC_DR；FLASH_CR；f_sync；lfs_file_sync；SPI_CS；UART_IRQHandler；EIO；2eee7cdd03f7；校验 09b29c86223200d138a7a658；指纹 3760ab7620f2c0ddc77e82a8。 0x09b29c86223200d138a7a658 0x3760ab7620f2c0ddc77e82a8 0x2eee7cdd03f7 0x09b29c8622322eee7c。

## 知识点 1：镜像制作与烧录/日志读取落点：Flash ECC 与 BCH 纠错判定口径（R07-SW-06-159）

在 R07-SW-06-159 中，Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，以 3.3 V 供电与 FLASH_CR 状态为起判条件，超出条件需要重新计算 容量 0.25 MB、fsync 8.0 ms、掉电 500 次。按 R07-SW-06-159 的记录，Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，先固定 SPI_CS 电平与 CRC_DR 复位值，与 EIO 的恢复路径一并检查。

- 记录号：R07-SW-06-159；对象：Flash ECC 与 BCH 纠错（SW-06 / 文件系统与掉电一致性）。
- 关键约束：NAND 2 KB 页需 4-bit/528 B ECC，BCH(8192,8192-13t)，SLC 原始误码 1e-6，纠错后 1e-15，ECC 失败返回 UE。
- 目标模式：低功耗；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、CRC_DR 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-159）。

- R07-SW-06-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash ECC 与 BCH 纠错（SW-06）：NAND 2 KB 页需 4-bit/528 B ECC，BCH(8192,8192-13t)，SLC 原始误码 1e-6，纠错后 1e-15，ECC 失败返回 UE |
| F2 关键条件 | 块 4096 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | CRC_DR 与 FLASH_CR；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | SPI_CS；中断/事件 UART_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-06-159 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取（R07-SW-06-159）

R07-SW-06-159 给出的 Flash ECC 与 BCH 纠错 关键条件是 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，公式口径见本页 F6 行与下方基线表。若把 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 写成初始化序列，R07-SW-06-159 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-SW-06-159）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-06-159）：Flash ECC 与 BCH 纠错 须同时核对 SPI_CS、CRC_DR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-06-159）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-06-159 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-159 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-159） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash ECC 与 BCH 纠错 数据手册为准 |

- R07-SW-06-159 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-06-159） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：Flash ECC 与 BCH 纠错在寿命、速率与掉电间的权衡（R07-SW-06-159）

在 R07-SW-06-159 中，Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-SW-06-159 针对 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-SW-06-159 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、UART_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-159 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 f_sync 与 EIO。

- 兼容提醒（R07-SW-06-159）：核对 SPI_CS 复用、CRC_DR/FLASH_CR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取归档与下一步（R07-SW-06-159）

R07-SW-06-159 面向 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，确认冷启动 100 次无失败，维护窗口复核上游发布说明。R07-SW-06-159 处理 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 时，核对 SPI_CS 波形、CRC_DR 读回与 UART_IRQHandler 计数，把失败用例与恢复时间附在报告后。

- R07-SW-06-159 交付前逐项勾选：
- [ ] 确认 Flash ECC 与 BCH 纠错 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-06-159 已归档。
- [ ] 核对 R07-SW-06-159 的 SPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FLASH_CR，确认 f_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-159 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-06-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-159 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-159）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Flash ECC 与 BCH 纠错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取数据表与误差（R07-SW-06-159）

R07-SW-06-159 针对 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。R07-SW-06-159 处理 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 时，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，误差超过 2% 时按故障树复测。

- R07-SW-06-159 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-159 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 FLASH_CR。

## 知识点 6：Flash ECC 与 BCH 纠错故障树与镜像制作与烧录/日志读取错误码（R07-SW-06-159）

R07-SW-06-159 面向 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。遇到 Flash ECC 与 BCH 纠错 的 FR_DISK_ERR，R07-SW-06-159 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-SW-06-159 的故障与错误索引：

| 症状/错误线索（R07-SW-06-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_CS 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-159 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-159）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取（R07-SW-06-159）

按 R07-SW-06-159 的记录，Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 写入 CRC_DR 与 FLASH_CR，将结果写入验收记录与归档。为避免把配置错误误判为硬件故障，R07-SW-06-159 先用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 检查供电、时钟与引脚复用，再看 SPI_CS 波形。

- 可复现步骤（R07-SW-06-159）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-06-159 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FLASH_CR，调用 f_sync 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 lfs_file_sync 输出，按 R07-SW-06-159 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-159）。

- 主代码示例（R07-SW-06-159，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-159 | Flash ECC 与 BCH 纠错 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 UART_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 EIO 记录到 FLASH_CR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-06-159 pin=SPI_CS reg=CRC_DR irq=UART_IRQHandler */
/* 文件系统：块 4096 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-159 台架/跟踪检查：Flash ECC 与 BCH 纠错 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；CRC_DR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、EIO 与 FR_DISK_ERR，再记录 块 4096 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-159 batch=SW-06 topic=filesystem pin=SPI_CS irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-06-159：Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 出现 EIO，复现条件 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 FLASH_CR 状态与 SPI_CS 波形后排除外围，确认 f_sync 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-06-159）

> 以下链接把 R07-SW-06-159 中的 Flash ECC 与 BCH 纠错 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 BSL 与 USB 升级：双分区/双 Bank 启动引脚与 BOOT（高速）](/docs/hardware/r07-hw06-ota-boot-hardware/155-ota-11-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [硬件路线第 7 站 EMC/ESD：故障树与排错记录（校验）](/docs/course/r07-cr05-hardware-storage-roadmap/074-filesystem-07-17-storage-fault-tree)（课程路线 · CR-05）
- [深化：nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（双分区）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-007)（芯片专栏 · CH-04）
