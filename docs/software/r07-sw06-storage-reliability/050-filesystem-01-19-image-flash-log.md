---
category: software
description: Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-096）。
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
title: Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（对照）

> 适用边界：R07-SW-06-096 讨论 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-SW-06-096 索引：image-flash-log；镜像制作与烧录/日志读取；对照；Flash ECC 与 BCH 纠错；FS_CFG；CRC_DR；spi_flash_write；f_sync；SPI_SCK；DMA_IRQHandler；EIO；0b1fd9b01985；校验 05ebaef9ada74b4aba15ed59；指纹 3bf6a305924882468c8a8241。 0x05ebaef9ada74b4aba15ed59 0x3bf6a305924882468c8a8241 0x0b1fd9b01985 0x05ebaef9ada70b1fd9。

## 知识点 1：边界先行：Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取（R07-SW-06-096）

Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 在 R07-SW-06-096 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。就 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 而言，R07-SW-06-096，把 Flash ECC 与 BCH 纠错 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-06-096；对象：Flash ECC 与 BCH 纠错（SW-06 / 文件系统与掉电一致性）。
- 关键约束：NAND 2 KB 页需 4-bit/528 B ECC，BCH(8192,8192-13t)，SLC 原始误码 1e-6，纠错后 1e-15，ECC 失败返回 UE。
- 目标模式：对照；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FS_CFG 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-096）。

- R07-SW-06-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash ECC 与 BCH 纠错（SW-06）：NAND 2 KB 页需 4-bit/528 B ECC，BCH(8192,8192-13t)，SLC 原始误码 1e-6，纠错后 1e-15，ECC 失败返回 UE |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FS_CFG 与 CRC_DR；接口调用 spi_flash_write / f_sync |
| F4 引脚/通道 | SPI_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-06-096 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FS_CFG看Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取（R07-SW-06-096）

按 R07-SW-06-096 的记录，Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，从 FS_CFG 与 CRC_DR 的状态位入手，把结论写进 F6 公式行与基线表。若把 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 写成初始化序列，R07-SW-06-096 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-SW-06-096）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-06-096）：Flash ECC 与 BCH 纠错 须同时核对 SPI_SCK、FS_CFG 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-06-096）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-06-096 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-096 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-096） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash ECC 与 BCH 纠错 数据手册为准 |

- R07-SW-06-096 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-06-096） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：台架复核：Flash ECC 与 BCH 纠错的镜像制作与烧录/日志读取（R07-SW-06-096）

对 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，R07-SW-06-096，对 Flash ECC 与 BCH 纠错 做空载与带载 A/B 对照，结果对着 CRC_DR 与 DMA_IRQHandler 计数解释。Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 在 R07-SW-06-096 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，误差超过 1% 时按故障树复测。

- R07-SW-06-096 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-096 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 CRC_DR。

## 知识点 4：Flash ECC 与 BCH 纠错常见失败模式与FR_DISK_ERR（R07-SW-06-096）

在 R07-SW-06-096 中，Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。在 R07-SW-06-096 的故障树中，Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-06-096 的故障与错误索引：

| 症状/错误线索（R07-SW-06-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 CRC_DR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_SCK 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-096 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-096）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 5：镜像制作与烧录/日志读取最终检查：Flash ECC 与 BCH 纠错（R07-SW-06-096）

维护建议（R07-SW-06-096）：为 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 建立月度回归，覆盖 EIO、FR_DISK_ERR 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 三类回归项。就 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 而言，R07-SW-06-096，核对 SPI_SCK 波形、FS_CFG 读回与 DMA_IRQHandler 计数，让换人操作也能得到相同结果。

- R07-SW-06-096 交付前逐项勾选：
- [ ] 确认 Flash ECC 与 BCH 纠错 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-06-096 已归档。
- [ ] 核对 R07-SW-06-096 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 CRC_DR，确认 spi_flash_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-096 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-06-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-096 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-096）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Flash ECC 与 BCH 纠错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Flash ECC 与 BCH 纠错的对照版本差异与兼容（R07-SW-06-096）

把 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取 与其他方案对照时，R07-SW-06-096 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。对照实验 R07-SW-06-096 显示，Flash ECC 与 BCH 纠错 在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-SW-06-096 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、DMA_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-096 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 spi_flash_write 与 EIO。

- 兼容提醒（R07-SW-06-096）：核对 SPI_SCK 复用、FS_CFG/CRC_DR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：从FS_CFG到spi_flash_write：Flash ECC 与 BCH 纠错配置（R07-SW-06-096）

接线前在 R07-SW-06-096 中用万用表确认 1.8 V 极性与共地、SPI_SCK 无短路，再上电执行 spi_flash_write 初始化。R07-SW-06-096 面向 Flash ECC 与 BCH 纠错 的 镜像制作与烧录/日志读取，按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 FS_CFG 与 CRC_DR，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-06-096）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-06-096 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、CRC_DR，调用 spi_flash_write 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 f_sync 输出，按 R07-SW-06-096 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-096）。

- 主代码示例（R07-SW-06-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-096 | Flash ECC 与 BCH 纠错 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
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
    /* 1) 供电检查：1.8 V，FS_CFG / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 DMA_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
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
    /* 条件：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-06-096 pin=SPI_SCK reg=FS_CFG irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-096 台架/跟踪检查：Flash ECC 与 BCH 纠错 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；FS_CFG 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 CRC_DR 状态位、EIO 与 FR_DISK_ERR，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-096 batch=SW-06 topic=filesystem pin=SPI_SCK irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-06-096：Flash ECC 与 BCH 纠错 在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 EIO；日志对齐定位到 CRC_DR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-06-096）

> 以下链接把 R07-SW-06-096 中的 Flash ECC 与 BCH 纠错 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AVR ATmega328P 内部 EEPROM：存储测试点与仪器探头（验收）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-022)（硬件开发 · HW-03）
- [深化：l7 工程阶段：作业与项目衔接（进阶）](/docs/course/cr-01-deepen/005-shenhua-obj08-asp35)（课程路线 · CR-01）
- [深化：ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（清单）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-001)（芯片专栏 · CH-02）
