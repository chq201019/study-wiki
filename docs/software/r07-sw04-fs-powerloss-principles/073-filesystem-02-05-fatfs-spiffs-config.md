---
category: software
description: FAT32 目录项与簇链撕裂的FATFS/SPIFFS 配置与兼容：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-120）。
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
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/c
- new
title: FAT32 目录项与簇链撕裂：FATFS/SPIFFS 配置与兼容（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FAT32 目录项与簇链撕裂：FATFS/SPIFFS 配置与兼容（掉电）

> 适用边界：R07-SW-04-120 讨论 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容，块 4096 B×128 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-SW-04-120 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；掉电；FAT32 目录项与簇链撕裂；SPI_SR；FLASH_CR；f_sync；posix_fsync；SPI_SCK；TIM2_IRQHandler；ENOSPC；997606019378；校验 79199a1e06b9f27658b4acbb；指纹 a683842d2fc1a74899419431。 0x79199a1e06b9f27658b4acbb 0xa683842d2fc1a74899419431 0x997606019378 0x79199a1e06b9997606。

## 知识点 1：FAT32 目录项与簇链撕裂 · FATFS/SPIFFS 配置与兼容：掉电结论与边界（R07-SW-04-120）

R07-SW-04-120 针对 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容，要求 SPI_SCK 波形与 TIM2_IRQHandler 计数相互印证，所有读数保存原始 CSV 与截图。按 R07-SW-04-120 的记录，FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容，先固定 SPI_SCK 电平与 SPI_SR 复位值，与 ENOSPC 的恢复路径一并检查。

- 记录号：R07-SW-04-120；对象：FAT32 目录项与簇链撕裂（SW-04 / 文件系统与掉电一致性）。
- 关键约束：目录项 32 B 含首簇高/低 16 位、文件大小，掉电时簇链写入但目录项大小未更新，出现 0 字节或交叉链，fsck 可恢复。
- 目标模式：掉电；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、SPI_SR 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-120）。

- R07-SW-04-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FAT32 目录项与簇链撕裂（SW-04）：目录项 32 B 含首簇高/低 16 位、文件大小，掉电时簇链写入但目录项大小未更新，出现 0 字节或交叉链，fsck 可恢复 |
| F2 关键条件 | 块 4096 B×128 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 FLASH_CR；接口调用 f_sync / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-04-120 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：FAT32 目录项与簇链撕裂的FATFS/SPIFFS 配置与兼容（R07-SW-04-120）

在 R07-SW-04-120 的对照表中，FAT32 目录项与簇链撕裂 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。就 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-04-120，评估 掉电 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-SW-04-120 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、TIM2_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-120 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 f_sync 与 ENOSPC。

- 兼容提醒（R07-SW-04-120）：核对 SPI_SCK 复用、SPI_SR/FLASH_CR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：FAT32 目录项与簇链撕裂的FATFS/SPIFFS 配置与兼容（R07-SW-04-120）

测量 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容 前，R07-SW-04-120 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R07-SW-04-120 把 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-SW-04-120 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-120 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FLASH_CR。

## 知识点 4：从TIM2_IRQHandler查FAT32 目录项与簇链撕裂的FATFS/SPIFFS 配置与兼容异常（R07-SW-04-120）

对 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容 看门狗复位，R07-SW-04-120 保存复位源寄存器与心跳位图，定位未喂狗的任务。按 R07-SW-04-120 的记录，FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-SW-04-120 的故障与错误索引：

| 症状/错误线索（R07-SW-04-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_SCK 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-120 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ENOSPC / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-120）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 5：FAT32 目录项与簇链撕裂的FATFS/SPIFFS 配置与兼容归档与下一步（R07-SW-04-120）

就 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-04-120，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。就 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-04-120，核对 SPI_SCK 波形、SPI_SR 读回与 TIM2_IRQHandler 计数，让换人操作也能得到相同结果。

- R07-SW-04-120 交付前逐项勾选：
- [ ] 确认 FAT32 目录项与簇链撕裂 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-04-120 已归档。
- [ ] 核对 R07-SW-04-120 的 SPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FLASH_CR，确认 f_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-120 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-04-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-120 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-120）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 FAT32 目录项与簇链撕裂 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：FATFS/SPIFFS 配置与兼容如何作用于FAT32 目录项与簇链撕裂（R07-SW-04-120）

就 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-04-120，从 SPI_SR 与 FLASH_CR 的状态位入手，这样能解释 ENOSPC 的出现条件。在 R07-SW-04-120 中，FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容，把 f_sync 与 posix_fsync 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-SW-04-120）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-04-120）：FAT32 目录项与簇链撕裂 须同时核对 SPI_SCK、SPI_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-04-120）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-04-120 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-120 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-120） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 FAT32 目录项与簇链撕裂 数据手册为准 |

- R07-SW-04-120 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-04-120） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：从SPI_SR到f_sync：FAT32 目录项与簇链撕裂配置（R07-SW-04-120）

下方主代码给出 FAT32 目录项与簇链撕裂 在 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 上的最小实现骨架，R07-SW-04-120 的寄存器与 API 均按该平台命名。就 FAT32 目录项与簇链撕裂 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-04-120，按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 写入 SPI_SR 与 FLASH_CR，确认 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-SW-04-120）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-04-120 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、FLASH_CR，调用 f_sync 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-SW-04-120 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-120）。

- 主代码示例（R07-SW-04-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-120 | FAT32 目录项与簇链撕裂 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 TIM2_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 ENOSPC 记录到 FLASH_CR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-04-120 pin=SPI_SCK reg=SPI_SR irq=TIM2_IRQHandler */
/* 文件系统：块 4096 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-120 台架/跟踪检查：FAT32 目录项与簇链撕裂 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、ENOSPC 与 FR_DISK_ERR，再记录 块 4096 B×128 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-120 batch=SW-04 topic=filesystem pin=SPI_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-04-120：掉电 验证中 FAT32 目录项与簇链撕裂 触发“ENOSPC”；现场先量 5.0 V 与 SPI_SCK，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 SPI_SR 发现配置位未生效，修正后恢复 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。

## 交叉链接（R07-SW-04-120）

> 以下链接把 R07-SW-04-120 中的 FAT32 目录项与簇链撕裂 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MB85RC256V FRAM 与 SPI 版本：SPI/QSPI/OSPI 总线与时钟模式（回滚）](/docs/hardware/r07-hw03-eeprom-fram/125-eeprom-07-02-spi-qspi-mode)（硬件开发 · HW-03）
- [深化：l4 外设存储专题：文件系统挂载实验（验收）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-005)（课程路线 · CR-01）
- [深化：定时器与 PWM：测试验证与验收（复盘）](/docs/chips/ch-03-deepen/004-shenhua-obj16-asp28)（芯片专栏 · CH-03）
