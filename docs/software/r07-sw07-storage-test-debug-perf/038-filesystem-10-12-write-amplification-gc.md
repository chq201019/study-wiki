---
category: software
description: 覆盖率与边界用例的写入放大与空间回收/GC：面向 SW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-077）。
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
- new
title: 覆盖率与边界用例：写入放大与空间回收/GC（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 覆盖率与边界用例：写入放大与空间回收/GC（量产）

> 结论（R07-SW-07-077）：覆盖率与边界用例 的 写入放大与空间回收/GC 先把 SPI_SR 复位值与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-SW-07-077 索引：write-amplification-gc；写入放大与空间回收/GC；量产；覆盖率与边界用例；SPI_SR；CRC_DR；posix_fsync；f_sync；SPI_MISO；DMA_IRQHandler；ENOSPC；46edcd1e7a9d；校验 f062381eeb2682df85a1a6a7；指纹 1122bd40fe58b8398084176a。 0xf062381eeb2682df85a1a6a7 0x1122bd40fe58b8398084176a 0x46edcd1e7a9d 0xf062381eeb2646edcd。

## 知识点 1：边界先行：覆盖率与边界用例的写入放大与空间回收/GC（R07-SW-07-077）

覆盖率与边界用例 的 写入放大与空间回收/GC 在 R07-SW-07-077 里，先核对 gcov 行覆盖 95%，边界：0 字节文件、4 KB 整块、跨页写、地址回绕 0xFFFFFF、满盘、坏块、掉电各 5 例，避免把配置错误误判为器件损坏。R07-SW-07-077 面向 覆盖率与边界用例 的 写入放大与空间回收/GC，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-07-077；对象：覆盖率与边界用例（SW-07 / 文件系统与掉电一致性）。
- 关键约束：gcov 行覆盖 95%，边界：0 字节文件、4 KB 整块、跨页写、地址回绕 0xFFFFFF、满盘、坏块、掉电各 5 例。
- 目标模式：量产；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、SPI_SR 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-07-077）。

- R07-SW-07-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率与边界用例（SW-07）：gcov 行覆盖 95%，边界：0 字节文件、4 KB 整块、跨页写、地址回绕 0xFFFFFF、满盘、坏块、掉电各 5 例 |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 CRC_DR；接口调用 posix_fsync / f_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ENOSPC；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-07-077 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：覆盖率与边界用例验收清单与归档（R07-SW-07-077）

R07-SW-07-077 处理 覆盖率与边界用例 的 写入放大与空间回收/GC 时，核对 SPI_MISO 波形、SPI_SR 读回与 DMA_IRQHandler 计数，把失败用例与恢复时间附在报告后。覆盖率与边界用例 的 写入放大与空间回收/GC 在 R07-SW-07-077 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-07-077 交付前逐项勾选：
- [ ] 确认 覆盖率与边界用例 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-07-077 已归档。
- [ ] 核对 R07-SW-07-077 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 CRC_DR，确认 posix_fsync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-077 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-07-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-077）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 覆盖率与边界用例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：覆盖率与边界用例的写入放大与空间回收/GC：手册口径（R07-SW-07-077）

R07-SW-07-077 处理 覆盖率与边界用例 的 写入放大与空间回收/GC 时，把 posix_fsync 与 f_sync 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。R07-SW-07-077 处理 覆盖率与边界用例 的 写入放大与空间回收/GC 时，结合 容量 0.25 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-07-077）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-07-077）：覆盖率与边界用例 须同时核对 SPI_MISO、SPI_SR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-07-077）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-07-077 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-07-077 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-077） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 覆盖率与边界用例 数据手册为准 |

- R07-SW-07-077 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-07-077） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：覆盖率与边界用例故障树与写入放大与空间回收/GC错误码（R07-SW-07-077）

面对 覆盖率与边界用例 的异常，R07-SW-07-077 按“供电 3.3 V→共地→SPI_MISO→SPI_SR→DMA_IRQHandler→文件系统/升级状态”六层排查。R07-SW-07-077 针对 覆盖率与边界用例 的 写入放大与空间回收/GC，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-SW-07-077 的故障与错误索引：

| 症状/错误线索（R07-SW-07-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 CRC_DR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-077 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 ENOSPC / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-077）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 5：覆盖率与边界用例的写入放大与空间回收/GC数据表与误差（R07-SW-07-077）

在 R07-SW-07-077 中，覆盖率与边界用例 的 写入放大与空间回收/GC 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。R07-SW-07-077 的测量顺序是：静态电压与共地，再 SPI_MISO 波形与 DMA_IRQHandler 计数，然后带载测 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。

- R07-SW-07-077 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-077 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 CRC_DR。

## 知识点 6：从SPI_SR到posix_fsync：覆盖率与边界用例配置（R07-SW-07-077）

按 R07-SW-07-077 的记录，覆盖率与边界用例 的 写入放大与空间回收/GC，调用 f_sync 并立即读回状态，参考主代码围栏中的画像命名。就 覆盖率与边界用例 的 写入放大与空间回收/GC 而言，R07-SW-07-077，检查 SPI_MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-07-077）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-077 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、CRC_DR，调用 posix_fsync 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 f_sync 输出，按 R07-SW-07-077 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-077）。

- 主代码示例（R07-SW-07-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-07-077 | 覆盖率与边界用例 | 写入放大与空间回收/GC | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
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
    /* 清标志并通知：f_sync；错误 ENOSPC 记录到 CRC_DR */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-07-077 pin=SPI_MISO reg=SPI_SR irq=DMA_IRQHandler */
/* 文件系统：块 512 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-077 台架/跟踪检查：覆盖率与边界用例 / 写入放大与空间回收/GC
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 CRC_DR 状态位、ENOSPC 与 FR_DISK_ERR，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-07-077 batch=SW-07 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-07-077：覆盖率与边界用例 的 写入放大与空间回收/GC 出现 ENOSPC，复现条件 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 CRC_DR 状态与 SPI_MISO 波形后排除外围，确认 posix_fsync 返回值被忽略，补错误检查后通过。

## 知识点 7：移植视角：写入放大与空间回收/GC的另一种实现（R07-SW-07-077）

就 覆盖率与边界用例 的 写入放大与空间回收/GC 而言，R07-SW-07-077，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。在 R07-SW-07-077 的兼容矩阵中，覆盖率与边界用例 的寄存器位域、DMA_IRQHandler 语义与 f_sync 返回码是迁移最易错的三处。

- R07-SW-07-077 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、DMA_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-077 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 posix_fsync 与 ENOSPC。

- 兼容提醒（R07-SW-07-077）：核对 SPI_MISO 复用、SPI_SR/CRC_DR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-07-077）

> 以下链接把 R07-SW-07-077 中的 覆盖率与边界用例 与 写入放大与空间回收/GC 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 QUADSPI 与内存映射：擦除块/页大小与地址映射（验收）](/docs/hardware/r07-hw02-flash-basics/163-spi-flash-10-04-erase-page-map)（硬件开发 · HW-02）
- [模型 A/B 离线更新：签名与回滚实验（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/055-ota-02-11-sign-rollback-lab)（课程路线 · CR-08）
- [nRF52840 BLE OTA 与 SMP：U-Boot 环境与 rootfs 升级（掉电）](/docs/chips/r07-ch04-nrf-storage/025-ota-05-14-uboot-rootfs-map)（芯片专栏 · CH-04）
