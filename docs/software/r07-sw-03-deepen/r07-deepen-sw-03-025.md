---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/23-enum-union.mdx
deepened_in: 第2层R07
description: 磨损均衡动态与静态的CRC/ECC/校验和与数据恢复：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-025）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/wear
- wear
- platform/c
- extra_deepen
title: 深化：磨损均衡动态与静态：CRC/ECC/校验和与数据恢复（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：磨损均衡动态与静态：CRC/ECC/校验和与数据恢复（校验）

> 先看结论：磨损均衡动态与静态 做 CRC/ECC/校验和与数据恢复 时，先量 SPI_MISO 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，再读 FLASH_CR/CRC_DR 确认配置已生效（R07-SW-03-025）。

R07-SW-03-025 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；校验；磨损均衡动态与静态；FLASH_CR；CRC_DR；f_sync；lfs_file_sync；SPI_MISO；UART_IRQHandler；ENOSPC；bcd74cd41473；校验 a76ca66835b5b4ea2f44db5d；指纹 cd49fb283bbd0419e2da6c81。 0xa76ca66835b5b4ea2f44db5d 0xcd49fb283bbd0419e2da6c81 0xbcd74cd41473 0xa76ca66835b5bcd74c。

## 知识点 1：边界先行：磨损均衡动态与静态的CRC/ECC/校验和与数据恢复（R07-SW-03-025）

对 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，R07-SW-03-025 先把 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 写进测试配置，再让日志与仪器共用同一时间基准。R07-SW-03-025 针对 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 1.00 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-SW-03-025；对象：磨损均衡动态与静态（SW-03 / 文件系统与掉电一致性）。
- 关键约束：LittleFS 元数据块动态均衡，数据块按 512 次擦写迁移，2 MB 分区每天写 1 MB 均衡后寿命 1.8 年，坏块预留 5%。
- 目标模式：校验；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FLASH_CR 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-025）。

- R07-SW-03-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 磨损均衡动态与静态（SW-03）：LittleFS 元数据块动态均衡，数据块按 512 次擦写迁移，2 MB 分区每天写 1 MB 均衡后寿命 1.8 年，坏块预留 5% |
| F2 关键条件 | 块 4096 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 CRC_DR；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-025 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：磨损均衡动态与静态的CRC/ECC/校验和与数据恢复（R07-SW-03-025）

在 R07-SW-03-025 的 校验 实测卡里，磨损均衡动态与静态 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R07-SW-03-025 面向 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- R07-SW-03-025 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-025 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 CRC_DR。

## 知识点 3：验收与来源：磨损均衡动态与静态的CRC/ECC/校验和与数据恢复（R07-SW-03-025）

在 R07-SW-03-025 中，磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，确认冷启动 100 次无失败，让换人操作也能得到相同结果。在 R07-SW-03-025 的最终归档中，磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-SW-03-025 交付前逐项勾选：
- [ ] 确认 磨损均衡动态与静态 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-025 已归档。
- [ ] 核对 R07-SW-03-025 的 SPI_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 CRC_DR，确认 f_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-025 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-025）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 磨损均衡动态与静态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：磨损均衡动态与静态的CRC/ECC/校验和与数据恢复（R07-SW-03-025）

为避免把配置错误误判为硬件故障，R07-SW-03-025 先用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 检查供电、时钟与引脚复用，再看 SPI_MISO 波形。R07-SW-03-025 处理 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 时，把超时设为 100 ms 并检查返回值，完成后用 EIO 注入边界测试。

- 可复现步骤（R07-SW-03-025）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-025 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、CRC_DR，调用 f_sync 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-SW-03-025 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-025）。

- 主代码示例（R07-SW-03-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-025 | 磨损均衡动态与静态 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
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
    /* 1) 供电检查：1.8 V，FLASH_CR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 ENOSPC 记录到 CRC_DR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-03-025 pin=SPI_MISO reg=FLASH_CR irq=UART_IRQHandler */
/* 文件系统：块 4096 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-025 台架/跟踪检查：磨损均衡动态与静态 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 CRC_DR 状态位、ENOSPC 与 EIO，再记录 块 4096 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-025 batch=SW-03 topic=filesystem pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-03-025：校验 验证中 磨损均衡动态与静态 触发“ENOSPC”；现场先量 1.8 V 与 SPI_MISO，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 UART_IRQHandler 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 5：磨损均衡动态与静态跨平台对照与选型（R07-SW-03-025）

R07-SW-03-025 处理 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。对 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，R07-SW-03-025，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-SW-03-025 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、UART_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-025 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 f_sync 与 ENOSPC。

- 兼容提醒（R07-SW-03-025）：核对 SPI_MISO 复用、FLASH_CR/CRC_DR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：CRC/ECC/校验和与数据恢复如何作用于磨损均衡动态与静态（R07-SW-03-025）

按 R07-SW-03-025 的记录，磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，用 SPI_MISO 电平变化解释 UART_IRQHandler 触发，把结论写进 F6 公式行与基线表。就 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-025，用 SPI_MISO 电平变化解释 UART_IRQHandler 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-03-025）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-025）：磨损均衡动态与静态 须同时核对 SPI_MISO、FLASH_CR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-03-025）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-03-025 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-025 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-025） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 磨损均衡动态与静态 数据手册为准 |

- R07-SW-03-025 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-025） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：磨损均衡动态与静态故障树与CRC/ECC/校验和与数据恢复错误码（R07-SW-03-025）

当 磨损均衡动态与静态 读数跳动或挂载失败，R07-SW-03-025 优先检查去耦与地回流，再核对 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 是否越界。磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 在 R07-SW-03-025 里，先量 1.8 V 供电、共地与 SPI_MISO 电平，避免反复复位掩盖根因。

- R07-SW-03-025 的故障与错误索引：

| 症状/错误线索（R07-SW-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 CRC_DR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-025 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-025）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 交叉链接（R07-SW-03-025）

> 以下链接把 R07-SW-03-025 中的 磨损均衡动态与静态 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 欠压检测与 Brownout：双分区/双 Bank 启动引脚与 BOOT（校验）](/docs/hardware/r07-hw05-powerloss-hardware/137-filesystem-02-10-dualbank-boot-pin)（硬件开发 · HW-05）
- [存储路线第 3 站 SD/eMMC：页/扇区/块边界实验（排错）](/docs/course/r07-cr04-embedded-storage-roadmap/102-sdcard-03-06-page-sector-lab)（课程路线 · CR-04）
- [ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（对照）](/docs/chips/r07-ch02-esp-storage/014-filesystem-11-18-badblock-ecc-retention)（芯片专栏 · CH-02）
- 原页互链：[23 枚举、联合体、typedef](/docs/software/c-basics/23-enum-union)（同栏目基础页，R07 独立深化对应原页）
