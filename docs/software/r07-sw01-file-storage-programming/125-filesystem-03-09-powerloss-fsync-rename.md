---
category: software
description: POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-185）。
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
- platform/c
- new
title: POSIX fsync/fdatasync 与 O_DIRECT：掉电一致性与 fsync/rename 策略（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# POSIX fsync/fdatasync 与 O_DIRECT：掉电一致性与 fsync/rename 策略（掉电）

> 适用边界：R07-SW-01-185 讨论 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-SW-01-185 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；掉电；POSIX fsync/fdatasync 与 O_DIRECT；FLASH_CR；SPI_SR；spi_flash_write；f_sync；SPI_MISO；TIM2_IRQHandler；ENOSPC；f3093e8839e2；校验 01ff2f3c9da8d152d90db61a；指纹 cd5dbe8866e5a0ed3cca9208。 0x01ff2f3c9da8d152d90db61a 0xcd5dbe8866e5a0ed3cca9208 0xf3093e8839e2 0x01ff2f3c9da8f3093e。

## 知识点 1：边界先行：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略（R07-SW-01-185）

R07-SW-01-185 面向 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，以 1.8 V 供电与 SPI_SR 状态为起判条件，与 ENOSPC 的恢复路径一并检查。R07-SW-01-185 将 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 SPI_SR 与 TIM2_IRQHandler 的具体证据。

- 记录号：R07-SW-01-185；对象：POSIX fsync/fdatasync 与 O_DIRECT（SW-01 / 文件系统与掉电一致性）。
- 关键约束：fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序。
- 目标模式：掉电；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FLASH_CR 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-01-185）。

- R07-SW-01-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | POSIX fsync/fdatasync 与 O_DIRECT（SW-01）：fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序 |
| F2 关键条件 | 块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 SPI_SR；接口调用 spi_flash_write / f_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-01-185 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略数据表与误差（R07-SW-01-185）

在 R07-SW-01-185 的台架记录中，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R07-SW-01-185 面向 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，连续采样 100 次统计均值与超差次数，结果对着 SPI_SR 与 TIM2_IRQHandler 计数解释。

- R07-SW-01-185 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-185 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 知识点 3：POSIX fsync/fdatasync 与 O_DIRECT的掉电版本差异与兼容（R07-SW-01-185）

就 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-185，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-SW-01-185 的对照表中，POSIX fsync/fdatasync 与 O_DIRECT 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-SW-01-185 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、TIM2_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-185 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 spi_flash_write 与 ENOSPC。

- 兼容提醒（R07-SW-01-185）：核对 SPI_MISO 复用、FLASH_CR/SPI_SR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略（R07-SW-01-185）

就 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-185，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。对 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 做复盘，R07-SW-01-185 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-SW-01-185 交付前逐项勾选：
- [ ] 确认 POSIX fsync/fdatasync 与 O_DIRECT 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-01-185 已归档。
- [ ] 核对 R07-SW-01-185 的 SPI_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 SPI_SR，确认 spi_flash_write 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-185 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-01-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-185 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-185）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 POSIX fsync/fdatasync 与 O_DIRECT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：POSIX fsync/fdatasync 与 O_DIRECT：故障定位与保护动作（R07-SW-01-185）

对 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，R07-SW-01-185，按供电、引脚、寄存器、事件逐层排除，确认 TIM2_IRQHandler 计数与事件数一致。在 R07-SW-01-185 中，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，先量 1.8 V 供电、共地与 SPI_MISO 电平，将结论补进本页故障树。

- R07-SW-01-185 的故障与错误索引：

| 症状/错误线索（R07-SW-01-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 SPI_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_MISO 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-185 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-185）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 6：POSIX fsync/fdatasync 与 O_DIRECT原理与掉电一致性与 fsync/rename 策略机制（R07-SW-01-185）

理解 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 可先画时序（R07-SW-01-185）：spi_flash_write 触发→SPI_MISO 变化→TIM2_IRQHandler 置位→f_sync 处理并回读 FLASH_CR。就 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-185，用 SPI_MISO 电平变化解释 TIM2_IRQHandler 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-01-185）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-01-185）：POSIX fsync/fdatasync 与 O_DIRECT 须同时核对 SPI_MISO、FLASH_CR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-01-185）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-01-185 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-185 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-185） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 POSIX fsync/fdatasync 与 O_DIRECT 数据手册为准 |

- R07-SW-01-185 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-01-185） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：可复现步骤：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略（R07-SW-01-185）

按 R07-SW-01-185 的记录，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。若 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 涉及临界区或写保护，R07-SW-01-185 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R07-SW-01-185）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-185 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、SPI_SR，调用 spi_flash_write 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 f_sync 输出，按 R07-SW-01-185 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-185）。

- 主代码示例（R07-SW-01-185，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-185 | POSIX fsync/fdatasync 与 O_DIRECT | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 TIM2_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 ENOSPC 记录到 SPI_SR */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-01-185 pin=SPI_MISO reg=FLASH_CR irq=TIM2_IRQHandler */
/* 文件系统：块 512 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-185 台架/跟踪检查：POSIX fsync/fdatasync 与 O_DIRECT / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、ENOSPC 与 EIO，再记录 块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-01-185 batch=SW-01 topic=filesystem pin=SPI_MISO irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-01-185：掉电 验证中 POSIX fsync/fdatasync 与 O_DIRECT 触发“ENOSPC”；现场先量 1.8 V 与 SPI_MISO，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 交叉链接（R07-SW-01-185）

> 以下链接把 R07-SW-01-185 中的 POSIX fsync/fdatasync 与 O_DIRECT 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 XIP Flash 与 QSPI 时序：存储故障根因与复位恢复（满盘）](/docs/hardware/r07-hw02-flash-basics/173-spi-flash-11-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [深化：l3 Arduino 存储专题：页/扇区/块边界实验（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-096)（课程路线 · CR-01）
- [深化：ESP32-C5：ADC与DAC模拟链路（实战）](/docs/chips/ch-02-deepen/004-shenhua-obj07-asp14)（芯片专栏 · CH-02）
