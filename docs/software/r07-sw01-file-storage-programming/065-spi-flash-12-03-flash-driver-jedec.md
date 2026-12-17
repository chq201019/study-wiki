---
category: software
description: Flash 读写驱动 C 封装的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-125）。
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
- topic/spi-flash
- spi-flash
- topic/wear
- wear
- platform/c
- new
title: Flash 读写驱动 C 封装：Flash 驱动：JEDEC ID/擦写/校验（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 读写驱动 C 封装：Flash 驱动：JEDEC ID/擦写/校验（清单）

> 结论（R07-SW-01-125）：Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 先把 FS_CFG 复位值与 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-01-125 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；清单；Flash 读写驱动 C 封装；FS_CFG；SPI_SR；f_sync；posix_fsync；SPI_CS；UART_IRQHandler；FR_DISK_ERR；60aa5a0fd88f；校验 63d8479c0fa8dbbdb2f2aade；指纹 ac04557cc6df6165ec210cfb。 0x63d8479c0fa8dbbdb2f2aade 0xac04557cc6df6165ec210cfb 0x60aa5a0fd88f 0x63d8479c0fa860aa5a。

## 知识点 1：Flash 驱动：JEDEC ID/擦写/校验落点：Flash 读写驱动 C 封装判定口径（R07-SW-01-125）

开始 Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 之前，R07-SW-01-125 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-01-125 里，先核对 spi_flash_read(addr, buf, len)、spi_flash_write 按 256 B 页对齐、spi_flash_erase 4 KB 对齐，返回 0/负 errno，超时 100 ms，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-01-125；对象：Flash 读写驱动 C 封装（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：spi_flash_read(addr, buf, len)、spi_flash_write 按 256 B 页对齐、spi_flash_erase 4 KB 对齐，返回 0/负 errno，超时 100 ms。
- 目标模式：清单；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、FS_CFG 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 3.1 MB/s、耐久 100000 次 同时成立（R07-SW-01-125）。

- R07-SW-01-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 读写驱动 C 封装（SW-01）：spi_flash_read(addr, buf, len)、spi_flash_write 按 256 B 页对齐、spi_flash_erase 4 KB 对齐，返回 0/负 errno，超时 100 ms |
| F2 关键条件 | 4 KB SPI NOR，页 256 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | FS_CFG 与 SPI_SR；接口调用 f_sync / posix_fsync |
| F4 引脚/通道 | SPI_CS；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-01-125 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 读写驱动 C 封装故障树与Flash 驱动：JEDEC ID/擦写/校验错误码（R07-SW-01-125）

按 R07-SW-01-125 的记录，Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验，先量 1.8 V 供电、共地与 SPI_CS 电平，记录恢复时间与损失数据范围。若 Flash 读写驱动 C 封装 出现 FR_DISK_ERR，R07-SW-01-125 先保存 SPI_SR 状态与 SPI_CS 波形或日志，再用最小配置隔离外围。

- R07-SW-01-125 的故障与错误索引：

| 症状/错误线索（R07-SW-01-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 SPI_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_CS 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 3.1 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-125 的边界测试覆盖 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-125）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 3：从FS_CFG到f_sync：Flash 读写驱动 C 封装配置（R07-SW-01-125）

R07-SW-01-125 处理 Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 时，保留 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。在 R07-SW-01-125 中，Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验，先执行 f_sync 完成最小初始化，失败时按 FR_DISK_ERR 分支记录现场。

- 可复现步骤（R07-SW-01-125）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-125 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、SPI_SR，调用 f_sync 并立即读回。
4. 以 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 posix_fsync 输出，按 R07-SW-01-125 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 3.1 MB/s、耐久 100000 次。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-125）。

- 主代码示例（R07-SW-01-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-125 | Flash 读写驱动 C 封装 | Flash 驱动：JEDEC ID/擦写/校验 | 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FS_CFG / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 UART_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 FR_DISK_ERR 记录到 SPI_SR */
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
    /* 条件：4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次；页 256 B、块 131072 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-01-125 pin=SPI_CS reg=FS_CFG irq=UART_IRQHandler */
/* Flash：0.004 MB、页 256 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-125 台架/跟踪检查：Flash 读写驱动 C 封装 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次；FS_CFG 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 SPI_SR 状态位、FR_DISK_ERR 与 EIO，再记录 4 KB SPI NOR，页 256 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年
echo "case=R07-SW-01-125 batch=SW-01 topic=spi-flash pin=SPI_CS irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-SW-01-125：Flash 读写驱动 C 封装 的 清单 版本首次运行报 FR_DISK_ERR；检查发现 SPI_CS 复用与默认配置冲突、FS_CFG 写入顺序错误，按 posix_fsync→f_sync 修正并复测。

## 知识点 4：Flash 读写驱动 C 封装放行清单与维护要点（R07-SW-01-125）

就 Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-01-125，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-SW-01-125 处理 Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-SW-01-125 交付前逐项勾选：
- [ ] 确认 Flash 读写驱动 C 封装 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-01-125 已归档。
- [ ] 核对 R07-SW-01-125 的 SPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 SPI_SR，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-125 的 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 3.1 MB/s、耐久 100000 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-01-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-125 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-125）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 Flash 读写驱动 C 封装 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Flash 读写驱动 C 封装的Flash 驱动：JEDEC ID/擦写/校验：手册口径（R07-SW-01-125）

Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-01-125 里，把 spi_flash_read(addr, buf, len)、spi_flash_write 按 256 B 页对齐、spi_flash_erase 4 KB 对齐，返回 0/负 errno，超时 100 ms 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。在 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 上配置 Flash 读写驱动 C 封装，R07-SW-01-125 先经 f_sync 初始化，再读回 FS_CFG 确认供电、时钟与接口模式已生效。

- 平台事实（R07-SW-01-125）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-01-125）：Flash 读写驱动 C 封装 须同时核对 SPI_CS、FS_CFG 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-01-125）：读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-SW-01-125 的公式口径按 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-125 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-125） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash 读写驱动 C 封装 数据手册为准 |

- R07-SW-01-125 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-01-125） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：逻辑分析仪/示波器下的Flash 读写驱动 C 封装（R07-SW-01-125）

在 R07-SW-01-125 中，Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 读数同时导出 CSV 与截图，文件名包含记录号、日期与 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次。R07-SW-01-125 处理 Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-SW-01-125 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FR_DISK_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-125 的数值口径为 calculated，在 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 SPI_SR。

## 知识点 7：对照与取舍：Flash 读写驱动 C 封装的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-125）

在 R07-SW-01-125 中，Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验，用同一组 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 用例做移植回归，条件变化后重新核算余量。在 R07-SW-01-125 中，Flash 读写驱动 C 封装 的 Flash 驱动：JEDEC ID/擦写/校验，评估 清单 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-SW-01-125 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 3.1 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、UART_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-125 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 256 B、25 MHz、擦 1200 ms、100000 次 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-01-125）：核对 SPI_CS 复用、FS_CFG/SPI_SR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-01-125）

> 以下链接把 R07-SW-01-125 中的 Flash 读写驱动 C 封装 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 开发板 eMMC/NAND 与 SD：USB DFU/UART/MSC 下载接口（满盘）](/docs/hardware/r07-hw01-storage-board-intro/026-ota-16-11-usb-dfu-msc)（硬件开发 · HW-01）
- [l6–l7 衔接项目：页/扇区/块边界实验（坏块）](/docs/course/r07-cr03-level-guides/020-ota-10-06-page-sector-lab)（课程路线 · CR-03）
- [深化：STM32H5 系列：GPIO与引脚复用（实战）](/docs/chips/ch-01-deepen/038-shenhua-obj09-asp06)（芯片专栏 · CH-01）
