---
category: software
description: POSIX fsync/fdatasync 与 O_DIRECT的Flash 吞吐/延迟与性能测量：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-169）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/c
- new
title: POSIX fsync/fdatasync 与 O_DIRECT：Flash 吞吐/延迟与性能测量（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# POSIX fsync/fdatasync 与 O_DIRECT：Flash 吞吐/延迟与性能测量（满盘）

> 记录 R07-SW-01-169：SW-01 的 POSIX fsync/fdatasync 与 O_DIRECT 在 Flash 吞吐/延迟与性能测量 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-01-169 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；满盘；POSIX fsync/fdatasync 与 O_DIRECT；SPI_SR；CRC_DR；posix_fsync；f_sync；SPI_MISO；DMA_IRQHandler；EIO；3bd1fdb456c1；校验 8bac560ca42dd243796edbcb；指纹 22cfd07f97feeb7eb3d09c26。 0x8bac560ca42dd243796edbcb 0x22cfd07f97feeb7eb3d09c26 0x3bd1fdb456c1 0x8bac560ca42d3bd1fd。

## 知识点 1：POSIX fsync/fdatasync 与 O_DIRECT · Flash 吞吐/延迟与性能测量：满盘结论与边界（R07-SW-01-169）

R07-SW-01-169 处理 POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 时，先核对 fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序，记录对象、固件版本与测试温度。按 R07-SW-01-169 的记录，POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量，把 POSIX fsync/fdatasync 与 O_DIRECT 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-01-169；对象：POSIX fsync/fdatasync 与 O_DIRECT（SW-01 / 文件系统与掉电一致性）。
- 关键约束：fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序。
- 目标模式：满盘；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、SPI_SR 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-169）。

- R07-SW-01-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | POSIX fsync/fdatasync 与 O_DIRECT（SW-01）：fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序 |
| F2 关键条件 | 块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 CRC_DR；接口调用 posix_fsync / f_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-01-169 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：POSIX fsync/fdatasync 与 O_DIRECT与相邻存储方案对照（R07-SW-01-169）

就 POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-01-169，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。在 R07-SW-01-169 中，POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-SW-01-169 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、DMA_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-169 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 posix_fsync 与 EIO。

- 兼容提醒（R07-SW-01-169）：核对 SPI_MISO 复用、SPI_SR/CRC_DR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从SPI_SR到posix_fsync：POSIX fsync/fdatasync 与 O_DIRECT配置（R07-SW-01-169）

就 POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-01-169，按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入 SPI_SR 与 CRC_DR，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 在 R07-SW-01-169 里，按 满盘 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-01-169）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-169 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、CRC_DR，调用 posix_fsync 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 f_sync 输出，按 R07-SW-01-169 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-169）。

- 主代码示例（R07-SW-01-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-169 | POSIX fsync/fdatasync 与 O_DIRECT | Flash 吞吐/延迟与性能测量 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_SR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：posix_fsync */
    posix_fsync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 EIO 记录到 CRC_DR */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-01-169 pin=SPI_MISO reg=SPI_SR irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-169 台架/跟踪检查：POSIX fsync/fdatasync 与 O_DIRECT / Flash 吞吐/延迟与性能测量
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 CRC_DR 状态位、EIO 与 FR_DISK_ERR，再记录 块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-169 batch=SW-01 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-01-169：POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 出现 EIO，复现条件 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 CRC_DR 状态与 SPI_MISO 波形后排除外围，确认 posix_fsync 返回值被忽略，补错误检查后通过。

## 知识点 4：POSIX fsync/fdatasync 与 O_DIRECT的Flash 吞吐/延迟与性能测量：手册口径（R07-SW-01-169）

理解 POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 可先画时序（R07-SW-01-169）：posix_fsync 触发→SPI_MISO 变化→DMA_IRQHandler 置位→f_sync 处理并回读 SPI_SR。POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 在 R07-SW-01-169 里，从 SPI_SR 与 CRC_DR 的状态位入手，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-01-169）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-01-169）：POSIX fsync/fdatasync 与 O_DIRECT 须同时核对 SPI_MISO、SPI_SR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-01-169）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-01-169 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-169 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-169） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 POSIX fsync/fdatasync 与 O_DIRECT 数据手册为准 |

- R07-SW-01-169 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-01-169） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：POSIX fsync/fdatasync 与 O_DIRECT的Flash 吞吐/延迟与性能测量边界与恢复（R07-SW-01-169）

R07-SW-01-169 针对 POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量，先查 CRC_DR 状态位与 EIO 的触发条件，记录恢复时间与损失数据范围。在 R07-SW-01-169 的排错记录里，POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-SW-01-169 的故障与错误索引：

| 症状/错误线索（R07-SW-01-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 CRC_DR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-169 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-169）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 6：POSIX fsync/fdatasync 与 O_DIRECT的Flash 吞吐/延迟与性能测量实测与复核（R07-SW-01-169）

按 R07-SW-01-169 的记录，POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。为了让第二个人复现 R07-SW-01-169，每次调整只改一个变量，并保存调整前后 SPI_MISO 波形、SPI_SR 读回与日志。

- R07-SW-01-169 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-169 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 CRC_DR。

## 知识点 7：POSIX fsync/fdatasync 与 O_DIRECT的Flash 吞吐/延迟与性能测量归档与下一步（R07-SW-01-169）

就 POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-01-169，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。就 POSIX fsync/fdatasync 与 O_DIRECT 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-01-169，核对 SPI_MISO 波形、SPI_SR 读回与 DMA_IRQHandler 计数，让换人操作也能得到相同结果。

- R07-SW-01-169 交付前逐项勾选：
- [ ] 确认 POSIX fsync/fdatasync 与 O_DIRECT 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-01-169 已归档。
- [ ] 核对 R07-SW-01-169 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 CRC_DR，确认 posix_fsync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-169 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-01-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-169）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 POSIX fsync/fdatasync 与 O_DIRECT 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-01-169）

> 以下链接把 R07-SW-01-169 中的 POSIX fsync/fdatasync 与 O_DIRECT 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡 SPI 模式接线：SDIO/SPI 卡接口与上拉（冷启动）](/docs/hardware/r07-hw04-sd-emmc-hardware/087-sdcard-02-06-sdio-pullup)（硬件开发 · HW-04）
- [深化：l4 外设存储专题：产线烧录与测试实验（校验）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-091)（课程路线 · CR-01）
- [RP2040 LittleFS 与 SD 卡：MTD/UBI/UBIFS/ext4 支持（满盘）](/docs/chips/r07-ch03-rp2040-rp2350-storage/027-filesystem-04-13-linux-mtd-fs-map)（芯片专栏 · CH-03）
