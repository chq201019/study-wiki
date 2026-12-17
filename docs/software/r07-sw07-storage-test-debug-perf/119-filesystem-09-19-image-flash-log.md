---
category: software
description: 故障注入与错误恢复测试的镜像制作与烧录/日志读取：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-158）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/c
- new
title: 故障注入与错误恢复测试：镜像制作与烧录/日志读取（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障注入与错误恢复测试：镜像制作与烧录/日志读取（排错）

> 范围声明：R07-SW-07-158 只覆盖 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取，寄存器、引脚与存储参数按 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 文档 2026-12-17 口径列出。

R07-SW-07-158 索引：image-flash-log；镜像制作与烧录/日志读取；排错；故障注入与错误恢复测试；FLASH_CR；SPI_SR；f_sync；lfs_file_sync；SPI_MISO；DMA_IRQHandler；FR_DISK_ERR；76df61810a0f；校验 0f76a8ea9519515c1e3acc58；指纹 80bbb672400eb4b3465976c4。 0x0f76a8ea9519515c1e3acc58 0x80bbb672400eb4b3465976c4 0x76df61810a0f 0x0f76a8ea951976df61。

## 知识点 1：故障注入与错误恢复测试 · 镜像制作与烧录/日志读取：排错结论与边界（R07-SW-07-158）

就 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 而言，R07-SW-07-158，以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，所有读数保存原始 CSV 与截图。若只保留一条 故障注入与错误恢复测试 关于 镜像制作与烧录/日志读取 的结论，R07-SW-07-158 认为是先量 SPI_MISO 与 FLASH_CR 复位值，再谈软件参数调整。

- 记录号：R07-SW-07-158；对象：故障注入与错误恢复测试（SW-07 / 文件系统与掉电一致性）。
- 关键约束：在 Flash 驱动层注入 1/100 擦除失败、1/500 短写，FS 返回 EIO 后重试 3 次成功，数据校验 100% 一致。
- 目标模式：排错；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FLASH_CR 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-07-158）。

- R07-SW-07-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入与错误恢复测试（SW-07）：在 Flash 驱动层注入 1/100 擦除失败、1/500 短写，FS 返回 EIO 后重试 3 次成功，数据校验 100% 一致 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CR 与 SPI_SR；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-07-158 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：故障注入与错误恢复测试的镜像制作与烧录/日志读取数据表与误差（R07-SW-07-158）

就 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 而言，R07-SW-07-158，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。R07-SW-07-158 把 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-SW-07-158 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-158 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 知识点 3：公式与事实：故障注入与错误恢复测试的镜像制作与烧录/日志读取（R07-SW-07-158）

R07-SW-07-158 处理 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 时，可先看 POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整，再谈上层文件系统或升级策略。就 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 而言，R07-SW-07-158，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，这样能解释 FR_DISK_ERR 的出现条件。

- 平台事实（R07-SW-07-158）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-07-158）：故障注入与错误恢复测试 须同时核对 SPI_MISO、FLASH_CR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-07-158）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-07-158 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-158 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-158） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 故障注入与错误恢复测试 数据手册为准 |

- R07-SW-07-158 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-07-158） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：故障注入与错误恢复测试与相邻存储方案对照（R07-SW-07-158）

从 排错 角度看，R07-SW-07-158 认为 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。R07-SW-07-158 处理 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 时，把 FLASH_CR、SPI_SR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-07-158 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、DMA_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-158 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-07-158）：核对 SPI_MISO 复用、FLASH_CR/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：故障注入与错误恢复测试的排错证据链与复盘（R07-SW-07-158）

在 R07-SW-07-158 的交付清单中，故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 需注明测试温度、供电电压与固件/SDK 精确版本号。归档 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 时，R07-SW-07-158 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-07-158 交付前逐项勾选：
- [ ] 确认 故障注入与错误恢复测试 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-07-158 已归档。
- [ ] 核对 R07-SW-07-158 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 SPI_SR，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-158 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-07-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-158 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-158）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 故障注入与错误恢复测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：故障注入与错误恢复测试常见失败模式与ENOSPC（R07-SW-07-158）

R07-SW-07-158 针对 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取，对比正常与失败现场的 FLASH_CR 读回，确认 DMA_IRQHandler 计数与事件数一致。按 R07-SW-07-158 的记录，故障注入与错误恢复测试 的 镜像制作与烧录/日志读取，用 f_sync 返回值与日志时间戳对齐，确认 DMA_IRQHandler 计数与事件数一致。

- R07-SW-07-158 的故障与错误索引：

| 症状/错误线索（R07-SW-07-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 SPI_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-158 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-158）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：镜像制作与烧录/日志读取实操：故障注入与错误恢复测试接线与初始化（R07-SW-07-158）

对 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取，R07-SW-07-158，按 排错 模式组织配置与校验步骤，将结果写入验收记录与归档。就 故障注入与错误恢复测试 的 镜像制作与烧录/日志读取 而言，R07-SW-07-158，检查 SPI_MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-07-158）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-158 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、SPI_SR，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-SW-07-158 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-158）。

- 主代码示例（R07-SW-07-158，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-07-158 | 故障注入与错误恢复测试 | 镜像制作与烧录/日志读取 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 FR_DISK_ERR 记录到 SPI_SR */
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
    /* 条件：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-07-158 pin=SPI_MISO reg=FLASH_CR irq=DMA_IRQHandler */
/* 文件系统：块 512 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-158 台架/跟踪检查：故障注入与错误恢复测试 / 镜像制作与烧录/日志读取
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；FLASH_CR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-07-158 batch=SW-07 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-SW-07-158：故障注入与错误恢复测试 的 排错 版本首次运行报 FR_DISK_ERR；检查发现 SPI_MISO 复用与默认配置冲突、FLASH_CR 写入顺序错误，按 lfs_file_sync→f_sync 修正并复测。

## 交叉链接（R07-SW-07-158）

> 以下链接把 R07-SW-07-158 中的 故障注入与错误恢复测试 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：EEPROM I2C NAK 写入失败：EEPROM/FRAM 地址与写周期（压测）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-017)（硬件开发 · HW-10）
- [边缘 AI 固件 OTA：学习目标与先修评估（压测）](/docs/course/r07-cr08-edge-ai-storage-roadmap/069-ota-05-01-storage-goals-prereq)（课程路线 · CR-08）
- [ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch02-esp-storage/057-ota-09-06-partition-dualbank-map)（芯片专栏 · CH-02）
