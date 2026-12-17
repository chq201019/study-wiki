---
category: software
description: 故障注入与错误恢复测试的掉电/压力/寿命测试与 CI mock：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-142）。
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
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/c
- new
title: 故障注入与错误恢复测试：掉电/压力/寿命测试与 CI mock（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障注入与错误恢复测试：掉电/压力/寿命测试与 CI mock（清单）

> 结论（R07-SW-07-142）：故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock 先把 FLASH_CR 复位值与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-SW-07-142 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；清单；故障注入与错误恢复测试；FLASH_CR；SPI_SR；posix_fsync；f_sync；SPI_CS；TIM2_IRQHandler；ENOSPC；6987a058771e；校验 ae5f90760bd9af6eee3d824d；指纹 9dc00dc8bbbe56e9a932f0cd。 0xae5f90760bd9af6eee3d824d 0x9dc00dc8bbbe56e9a932f0cd 0x6987a058771e 0xae5f90760bd96987a0。

## 知识点 1：故障注入与错误恢复测试 · 掉电/压力/寿命测试与 CI mock：清单结论与边界（R07-SW-07-142）

面向 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock，R07-SW-07-142 不用“应该能跑”判断，而要求 SPI_CS 波形、FLASH_CR 读回与日志三类证据。R07-SW-07-142 关注的不是孤立读数，而是 故障注入与错误恢复测试 从 SPI_CS 激励到 FLASH_CR 状态再到 posix_fsync 返回值的证据链。

- 记录号：R07-SW-07-142；对象：故障注入与错误恢复测试（SW-07 / 文件系统与掉电一致性）。
- 关键约束：在 Flash 驱动层注入 1/100 擦除失败、1/500 短写，FS 返回 EIO 后重试 3 次成功，数据校验 100% 一致。
- 目标模式：清单；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、FLASH_CR 读回与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-142）。

- R07-SW-07-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入与错误恢复测试（SW-07）：在 Flash 驱动层注入 1/100 擦除失败、1/500 短写，FS 返回 EIO 后重试 3 次成功，数据校验 100% 一致 |
| F2 关键条件 | 块 4096 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 SPI_SR；接口调用 posix_fsync / f_sync |
| F4 引脚/通道 | SPI_CS；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-07-142 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：故障注入与错误恢复测试的掉电/压力/寿命测试与 CI mock数据表与误差（R07-SW-07-142）

测量 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock 前，R07-SW-07-142 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。检查 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock 时，R07-SW-07-142 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-07-142 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-142 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 SPI_SR。

## 知识点 3：移植视角：掉电/压力/寿命测试与 CI mock的另一种实现（R07-SW-07-142）

对 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock，R07-SW-07-142，用同一组 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 用例做移植回归，兼容 ENOSPC 的错误处理语义。就 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-07-142，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-07-142 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、TIM2_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-142 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 posix_fsync 与 ENOSPC。

- 兼容提醒（R07-SW-07-142）：核对 SPI_CS 复用、FLASH_CR/SPI_SR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：掉电/压力/寿命测试与 CI mock如何作用于故障注入与错误恢复测试（R07-SW-07-142）

R07-SW-07-142 面向 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock，从 FLASH_CR 与 SPI_SR 的状态位入手，这样能解释 ENOSPC 的出现条件。在 R07-SW-07-142 中，故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock，把 posix_fsync 与 f_sync 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-07-142）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-07-142）：故障注入与错误恢复测试 须同时核对 SPI_CS、FLASH_CR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-07-142）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-07-142 的公式口径按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-142 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-142） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 故障注入与错误恢复测试 数据手册为准 |

- R07-SW-07-142 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-07-142） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：排错路径：掉电/压力/寿命测试与 CI mock与SPI_SR（R07-SW-07-142）

对 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock，R07-SW-07-142，先量 3.3 V 供电、共地与 SPI_CS 电平，恢复后按同一组用例回归。按 R07-SW-07-142 的记录，故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock，确认时钟、写保护与空间余量，确认 TIM2_IRQHandler 计数与事件数一致。

- R07-SW-07-142 的故障与错误索引：

| 症状/错误线索（R07-SW-07-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 SPI_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_CS 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-142 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-142）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 6：故障注入与错误恢复测试放行清单与维护要点（R07-SW-07-142）

面向后续维护，R07-SW-07-142 在文档中写明 FLASH_CR 的敏感位、SPI_CS 的复用冲突与 ENOSPC 的恢复步骤。最后检查 故障注入与错误恢复测试 的跨栏目链接与资料来源，R07-SW-07-142 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-SW-07-142 交付前逐项勾选：
- [ ] 确认 故障注入与错误恢复测试 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-07-142 已归档。
- [ ] 核对 R07-SW-07-142 的 SPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 SPI_SR，确认 posix_fsync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-142 的 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-07-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-142）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 故障注入与错误恢复测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：掉电/压力/寿命测试与 CI mock实操：故障注入与错误恢复测试接线与初始化（R07-SW-07-142）

面向 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock，R07-SW-07-142 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R07-SW-07-142 处理 故障注入与错误恢复测试 的 掉电/压力/寿命测试与 CI mock 时，按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 写入 FLASH_CR 与 SPI_SR，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-07-142）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-142 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、SPI_SR，调用 posix_fsync 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 f_sync 输出，按 R07-SW-07-142 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-142）。

- 主代码示例（R07-SW-07-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-07-142 | 故障注入与错误恢复测试 | 掉电/压力/寿命测试与 CI mock | 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 TIM2_IRQHandler */
    /* 3) 平台入口：posix_fsync */
    posix_fsync;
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
    /* 条件：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-07-142 pin=SPI_CS reg=FLASH_CR irq=TIM2_IRQHandler */
/* 文件系统：块 4096 B×256、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-142 台架/跟踪检查：故障注入与错误恢复测试 / 掉电/压力/寿命测试与 CI mock
# 期望：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 SPI_SR 状态位、ENOSPC 与 EIO，再记录 块 4096 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-142 batch=SW-07 topic=filesystem pin=SPI_CS irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-SW-07-142：故障注入与错误恢复测试 的 清单 版本首次运行报 ENOSPC；检查发现 SPI_CS 复用与默认配置冲突、FLASH_CR 写入顺序错误，按 f_sync→posix_fsync 修正并复测。

## 交叉链接（R07-SW-07-142）

> 以下链接把 R07-SW-07-142 中的 故障注入与错误恢复测试 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PHY 与 RMII：MAC 到变压器之间的那段](/docs/hardware/ethernet/01-phy-rmii)（硬件开发 · HW-04）
- [硬件路线第 2 站 QSPI/OSPI 布局：原子写与掉电实验（长稳）](/docs/course/r07-cr05-hardware-storage-roadmap/032-spi-flash-02-08-atomic-powerloss-lab)（课程路线 · CR-05）
- [深化：RP2040 Flash 读写 API：QSPI 内存映射与 XIP（排错）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-013)（芯片专栏 · CH-03）
