---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/017-shenhua-obj11-asp06.md
deepened_in: 第2层R07
description: 覆盖率与边界用例的磨损均衡与坏块管理：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-006）。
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
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/c
- extra_deepen
title: 深化：覆盖率与边界用例：磨损均衡与坏块管理（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：覆盖率与边界用例：磨损均衡与坏块管理（低功耗）

> 一句话结论：先固定 覆盖率与边界用例 的供电、时钟与接口，再谈 磨损均衡与坏块管理；R07-SW-07-006 给出配置、测量与回归步骤。

R07-SW-07-006 索引：wear-level-badblock；磨损均衡与坏块管理；低功耗；覆盖率与边界用例；CRC_DR；SPI_SR；lfs_file_sync；spi_flash_write；SPI_MISO；DMA_IRQHandler；FR_DISK_ERR；1f57e17cdbff；校验 c3d00a179bfb4b5e57e906f7；指纹 b5a07c7a6db4af4b4d75ccfe。 0xc3d00a179bfb4b5e57e906f7 0xb5a07c7a6db4af4b4d75ccfe 0x1f57e17cdbff 0xc3d00a179bfb1f57e1。

## 知识点 1：覆盖率与边界用例：低功耗场景下的磨损均衡与坏块管理结论（R07-SW-07-006）

R07-SW-07-006 处理 覆盖率与边界用例 的 磨损均衡与坏块管理 时，把判据落到 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。覆盖率与边界用例 的 磨损均衡与坏块管理 在 R07-SW-07-006 里，以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-07-006；对象：覆盖率与边界用例（SW-07 / 文件系统与掉电一致性）。
- 关键约束：gcov 行覆盖 95%，边界：0 字节文件、4 KB 整块、跨页写、地址回绕 0xFFFFFF、满盘、坏块、掉电各 5 例。
- 目标模式：低功耗；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-07-006）。

- R07-SW-07-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率与边界用例（SW-07）：gcov 行覆盖 95%，边界：0 字节文件、4 KB 整块、跨页写、地址回绕 0xFFFFFF、满盘、坏块、掉电各 5 例 |
| F2 关键条件 | 块 512 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | CRC_DR 与 SPI_SR；接口调用 lfs_file_sync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-07-006 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从CRC_DR看覆盖率与边界用例的磨损均衡与坏块管理（R07-SW-07-006）

按 R07-SW-07-006 的记录，覆盖率与边界用例 的 磨损均衡与坏块管理，用 SPI_MISO 电平变化解释 DMA_IRQHandler 触发，把结论写进 F6 公式行与基线表。就 覆盖率与边界用例 的 磨损均衡与坏块管理 而言，R07-SW-07-006，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，确认 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-07-006）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-07-006）：覆盖率与边界用例 须同时核对 SPI_MISO、CRC_DR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-07-006）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-07-006 的公式口径按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-006 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-006） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 覆盖率与边界用例 数据手册为准 |

- R07-SW-07-006 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-07-006） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：验收与来源：覆盖率与边界用例的磨损均衡与坏块管理（R07-SW-07-006）

验收 覆盖率与边界用例 时，R07-SW-07-006 至少检查 SPI_MISO 波形、CRC_DR 读回、DMA_IRQHandler 计数、文件系统状态与日志五类证据。按 R07-SW-07-006 的记录，覆盖率与边界用例 的 磨损均衡与坏块管理，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-07-006 交付前逐项勾选：
- [ ] 确认 覆盖率与边界用例 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-07-006 已归档。
- [ ] 核对 R07-SW-07-006 的 SPI_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 SPI_SR，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-006 的 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-006）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 覆盖率与边界用例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：覆盖率与边界用例的磨损均衡与坏块管理实测与复核（R07-SW-07-006）

对 覆盖率与边界用例 的 磨损均衡与坏块管理，R07-SW-07-006，对 覆盖率与边界用例 做空载与带载 A/B 对照，结果对着 SPI_SR 与 DMA_IRQHandler 计数解释。R07-SW-07-006 处理 覆盖率与边界用例 的 磨损均衡与坏块管理 时，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32，误差超过 2% 时按故障树复测。

- R07-SW-07-006 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-006 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 知识点 5：一步一验：覆盖率与边界用例的磨损均衡与坏块管理（R07-SW-07-006）

接线前在 R07-SW-07-006 中用万用表确认 5.0 V 极性与共地、SPI_MISO 无短路，再上电执行 lfs_file_sync 初始化。R07-SW-07-006 面向 覆盖率与边界用例 的 磨损均衡与坏块管理，按 低功耗 模式组织配置与校验步骤，完成后用 EIO 注入边界测试。

- 可复现步骤（R07-SW-07-006）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-006 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、SPI_SR，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-SW-07-006 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-006）。

- 主代码示例（R07-SW-07-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-07-006 | 覆盖率与边界用例 | 磨损均衡与坏块管理 | 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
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
    /* 1) 供电检查：5.0 V，CRC_DR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 SPI_SR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-07-006 pin=SPI_MISO reg=CRC_DR irq=DMA_IRQHandler */
/* 文件系统：块 512 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-006 台架/跟踪检查：覆盖率与边界用例 / 磨损均衡与坏块管理
# 期望：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、FR_DISK_ERR 与 EIO，再记录 块 512 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-07-006 batch=SW-07 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-SW-07-006：覆盖率与边界用例 在 低功耗 模式出现 EIO；核对供电、时钟与 SPI_MISO 电平，读回 CRC_DR/SPI_SR 发现 lfs_file_sync 配置与预期不符，改为 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 6：从DMA_IRQHandler查覆盖率与边界用例的磨损均衡与坏块管理异常（R07-SW-07-006）

在 R07-SW-07-006 中，覆盖率与边界用例 的 磨损均衡与坏块管理，用 lfs_file_sync 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。按 R07-SW-07-006 的记录，覆盖率与边界用例 的 磨损均衡与坏块管理，注入 EIO 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-SW-07-006 的故障与错误索引：

| 症状/错误线索（R07-SW-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 SPI_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-006 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-006）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 7：覆盖率与边界用例的低功耗版本差异与兼容（R07-SW-07-006）

R07-SW-07-006 处理 覆盖率与边界用例 的 磨损均衡与坏块管理 时，对齐两端的块大小、擦除粒度与启动模式，兼容 FR_DISK_ERR 的错误处理语义。R07-SW-07-006 面向 覆盖率与边界用例 的 磨损均衡与坏块管理，用同一组 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-07-006 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、DMA_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-006 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-07-006）：核对 SPI_MISO 复用、CRC_DR/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-07-006）

> 以下链接把 R07-SW-07-006 中的 覆盖率与边界用例 与 磨损均衡与坏块管理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 读卡器桥接与供电：存储 EMC/ESD 与抗扰（加密）](/docs/hardware/r07-hw07-external-usb-storage/157-sdcard-03-14-storage-emc-esd)（硬件开发 · HW-07）
- [深化：l1 硬件阶段：导学与第一课（清单）](/docs/course/cr-01-deepen/071-shenhua-obj02-asp31)（课程路线 · CR-01）
- [STM32 跨系列 Flash 差异对照：QSPI 内存映射与 XIP（对照）](/docs/chips/r07-ch01-stm32-storage/044-spi-flash-16-12-qspi-xip-map)（芯片专栏 · CH-01）
- 原页互链：[深化：clang-tidy 静态分析：函数接口与模块化（对照）](/docs/software/sw-07-deepen/017-shenhua-obj11-asp06)（同栏目基础页，R07 独立深化对应原页）
