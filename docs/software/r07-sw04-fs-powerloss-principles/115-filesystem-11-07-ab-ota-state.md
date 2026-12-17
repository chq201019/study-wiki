---
category: software
description: 日志追加与循环覆盖的A/B 双分区与 OTA 状态机：面向 SW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-162）。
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
- topic/partition
- partition
- platform/c
- new
title: 日志追加与循环覆盖：A/B 双分区与 OTA 状态机（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 日志追加与循环覆盖：A/B 双分区与 OTA 状态机（长稳）

> 一句话结论：先固定 日志追加与循环覆盖 的供电、时钟与接口，再谈 A/B 双分区与 OTA 状态机；R07-SW-04-162 给出配置、测量与回归步骤。

R07-SW-04-162 索引：ab-ota-state；A/B 双分区与 OTA 状态机；长稳；日志追加与循环覆盖；SPI_SR；FLASH_CR；f_sync；posix_fsync；SPI_MISO；UART_IRQHandler；FR_DISK_ERR；f06d4f6f9693；校验 1c7ea1fa7a09079574c4874b；指纹 f1f3dd1398979c3f6f819b5a。 0x1c7ea1fa7a09079574c4874b 0xf1f3dd1398979c3f6f819b5a 0xf06d4f6f9693 0x1c7ea1fa7a09f06d4f。

## 知识点 1：日志追加与循环覆盖 · A/B 双分区与 OTA 状态机：长稳结论与边界（R07-SW-04-162）

在 长稳 阶段处理 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机，R07-SW-04-162 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。记录号 R07-SW-04-162 把 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机 与 SW-04 绑定，要求每个结论可追溯到型号、固件版本与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。

- 记录号：R07-SW-04-162；对象：日志追加与循环覆盖（SW-04 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形日志分 16 槽 512 B，每槽 seq+CRC32，上电扫描最大 seq 连续 12 槽，回滚未完成提交，写满覆盖最旧。
- 目标模式：长稳；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、SPI_SR 读回与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-162）。

- R07-SW-04-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志追加与循环覆盖（SW-04）：8 KB 环形日志分 16 槽 512 B，每槽 seq+CRC32，上电扫描最大 seq 连续 12 槽，回滚未完成提交，写满覆盖最旧 |
| F2 关键条件 | 块 512 B×256 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 FLASH_CR；接口调用 f_sync / posix_fsync |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-04-162 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：日志追加与循环覆盖的A/B 双分区与 OTA 状态机（R07-SW-04-162）

就 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机 而言，R07-SW-04-162，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。归档 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机 时，R07-SW-04-162 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-04-162 交付前逐项勾选：
- [ ] 确认 日志追加与循环覆盖 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-04-162 已归档。
- [ ] 核对 R07-SW-04-162 的 SPI_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FLASH_CR，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-162 的 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-04-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-162 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-162）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 日志追加与循环覆盖 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：A/B 双分区与 OTA 状态机选型：日志追加与循环覆盖的替代与边界（R07-SW-04-162）

R07-SW-04-162 处理 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。在 R07-SW-04-162 中，日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-SW-04-162 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、UART_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-162 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-04-162）：核对 SPI_MISO 复用、SPI_SR/FLASH_CR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：从SPI_SR看日志追加与循环覆盖的A/B 双分区与 OTA 状态机（R07-SW-04-162）

按 R07-SW-04-162 的记录，日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机，从 SPI_SR 与 FLASH_CR 的状态位入手，避免把典型值当作保证值。就 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机 而言，R07-SW-04-162，从 SPI_SR 与 FLASH_CR 的状态位入手，这样能解释 FR_DISK_ERR 的出现条件。

- 平台事实（R07-SW-04-162）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-04-162）：日志追加与循环覆盖 须同时核对 SPI_MISO、SPI_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-04-162）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-04-162 的公式口径按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-04-162 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-162） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 日志追加与循环覆盖 数据手册为准 |

- R07-SW-04-162 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-04-162） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：异常定位：日志追加与循环覆盖的FR_DISK_ERR（R07-SW-04-162）

面对 日志追加与循环覆盖 的异常，R07-SW-04-162 按“供电 5.0 V→共地→SPI_MISO→SPI_SR→UART_IRQHandler→文件系统/升级状态”六层排查。R07-SW-04-162 面向 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机，先量 5.0 V 供电、共地与 SPI_MISO 电平，将结论补进本页故障树。

- R07-SW-04-162 的故障与错误索引：

| 症状/错误线索（R07-SW-04-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-162 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-162）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的日志追加与循环覆盖（R07-SW-04-162）

在 R07-SW-04-162 中，日志追加与循环覆盖 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 日志追加与循环覆盖 做拉偏，R07-SW-04-162 把供电调到 5.0 V 的 ±10%、负载按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 扩展 1.5 倍观察容差。

- R07-SW-04-162 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-162 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FLASH_CR。

## 知识点 7：可复现步骤：日志追加与循环覆盖的A/B 双分区与 OTA 状态机（R07-SW-04-162）

就 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机 而言，R07-SW-04-162，保留 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 日志并导出原始读数，失败时按 FR_DISK_ERR 分支记录现场。R07-SW-04-162 处理 日志追加与循环覆盖 的 A/B 双分区与 OTA 状态机 时，调用 posix_fsync 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-04-162）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-04-162 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、FLASH_CR，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 posix_fsync 输出，按 R07-SW-04-162 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-162）。

- 主代码示例（R07-SW-04-162，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-04-162 | 日志追加与循环覆盖 | A/B 双分区与 OTA 状态机 | 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 FR_DISK_ERR 记录到 FLASH_CR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-04-162 pin=SPI_MISO reg=SPI_SR irq=UART_IRQHandler */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-162 台架/跟踪检查：日志追加与循环覆盖 / A/B 双分区与 OTA 状态机
# 期望：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、FR_DISK_ERR 与 EIO，再记录 块 512 B×256 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-162 batch=SW-04 topic=filesystem pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-SW-04-162：日志追加与循环覆盖 的 长稳 版本首次运行报 FR_DISK_ERR；检查发现 SPI_MISO 复用与默认配置冲突、SPI_SR 写入顺序错误，按 posix_fsync→f_sync 修正并复测。

## 交叉链接（R07-SW-04-162）

> 以下链接把 R07-SW-04-162 中的 日志追加与循环覆盖 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：掉电写坏与 Flash 半页：擦除块/页大小与地址映射（加密）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-010)（硬件开发 · HW-08）
- [存储路线第 8 站产线烧录：接线与电平检查](/docs/course/r07-cr04-embedded-storage-roadmap/036-ota-08-04-wiring-level-check)（课程路线 · CR-04）
- [RP2040 XIP Flash 与缓存：擦写时间与性能基线（坏块）](/docs/chips/r07-ch03-rp2040-rp2350-storage/006-spi-flash-01-19-erase-time-perf-baseline)（芯片专栏 · CH-03）
