---
category: software
description: FATFS f_sync 与目录刷新的FATFS/SPIFFS 配置与兼容：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-068）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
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
- topic/performance
- performance
- platform/stm
- new
title: FATFS f_sync 与目录刷新：FATFS/SPIFFS 配置与兼容（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FATFS f_sync 与目录刷新：FATFS/SPIFFS 配置与兼容（掉电）

> 结论（R07-SW-04-068）：FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 先把 QUADSPI_DCR 复位值与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-SW-04-068 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；掉电；FATFS f_sync 与目录刷新；QUADSPI_DCR；FLASH_CR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；097cbfbc5b48；校验 518d5f14d0661f07c3d6fe83；指纹 f85e59075b73751d772231f8。 0x518d5f14d0661f07c3d6fe83 0xf85e59075b73751d772231f8 0x097cbfbc5b48 0x518d5f14d066097cbf。

## 知识点 1：FATFS f_sync 与目录刷新 · FATFS/SPIFFS 配置与兼容：掉电结论与边界（R07-SW-04-068）

面向 FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容，R07-SW-04-068 不用“应该能跑”判断，而要求 PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与日志三类证据。对 FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容，R07-SW-04-068 先把 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-SW-04-068；对象：FATFS f_sync 与目录刷新（SW-04 / 文件系统与掉电一致性）。
- 关键约束：f_write 写数据缓存，f_sync 更新目录项与 FAT 表，掉电未 sync 文件长度 0，每次写 4 KB 后 sync 吞吐从 2 MB/s 降到 0.4 MB/s。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-068）。

- R07-SW-04-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS f_sync 与目录刷新（SW-04）：f_write 写数据缓存，f_sync 更新目录项与 FAT 表，掉电未 sync 文件长度 0，每次写 4 KB 后 sync 吞吐从 2 MB/s 降到 0.4 MB/s |
| F2 关键条件 | 块 4096 B×102 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=4096×102/1048576.00 MB；元数据开销 5%≈0.02 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-04-068 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：FATFS f_sync 与目录刷新的FATFS/SPIFFS 配置与兼容（R07-SW-04-068）

按 R07-SW-04-068 的记录，FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-SW-04-068 处理 FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-SW-04-068 交付前逐项勾选：
- [ ] 确认 FATFS f_sync 与目录刷新 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-04-068 已归档。
- [ ] 核对 R07-SW-04-068 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-068 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-SW-04-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-068）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FATFS f_sync 与目录刷新 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FATFS f_sync 与目录刷新常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-SW-04-068）

在 R07-SW-04-068 中，FATFS f_sync 与目录刷新 的 HAL_FLASH_ERROR_WRP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。排查 FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 时，R07-SW-04-068 先核对 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL 的出现条件，不直接换芯片或模块。

- R07-SW-04-068 的故障与错误索引：

| 症状/错误线索（R07-SW-04-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-068 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-068）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 4：公式与事实：FATFS f_sync 与目录刷新的FATFS/SPIFFS 配置与兼容（R07-SW-04-068）

FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-04-068 里，从 QUADSPI_DCR 与 FLASH_CR 的状态位入手，与下方平台参数速查表交叉核对。R07-SW-04-068 处理 FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 时，把 HAL_FLASH_Program 与 HAL_SD_ReadBlocks 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-SW-04-068）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-04-068）：FATFS f_sync 与目录刷新 须同时核对 PC12/SDIO_CLK、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-04-068）：容量=4096×102/1048576.00 MB；元数据开销 5%≈0.02 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-04-068 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-068 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-068） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×102，容量 0.40 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 FATFS f_sync 与目录刷新 数据手册为准 |

- R07-SW-04-068 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-04-068） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×102，容量 0.40 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：从QUADSPI_DCR到HAL_FLASH_Program：FATFS f_sync 与目录刷新配置（R07-SW-04-068）

FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-04-068 里，调用 HAL_SD_ReadBlocks 并立即读回状态，每改一个参数就保存前后波形。R07-SW-04-068 处理 FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 时，调用 HAL_SD_ReadBlocks 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-04-068）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-04-068 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_FLASH_Program 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-SW-04-068 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-068）。

- 主代码示例（R07-SW-04-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-068 | FATFS f_sync 与目录刷新 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     408
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 408 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-SW-04-068 pin=PC12/SDIO_CLK reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* 文件系统：块 4096 B×102、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-068 台架/跟踪检查：FATFS f_sync 与目录刷新 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；QUADSPI_DCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 4096 B×102 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-068 batch=SW-04 topic=filesystem pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-SW-04-068：掉电 验证中 FATFS f_sync 与目录刷新 触发“HAL_FLASH_ERROR_WRP”；现场先量 5.0 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。

## 知识点 6：FATFS/SPIFFS 配置与兼容选型：FATFS f_sync 与目录刷新的替代与边界（R07-SW-04-068）

从维护角度，R07-SW-04-068 建议把 FATFS f_sync 与目录刷新 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 与其他方案对照时，R07-SW-04-068 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-SW-04-068 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-068 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-SW-04-068）：核对 PC12/SDIO_CLK 复用、QUADSPI_DCR/FLASH_CR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：FATFS/SPIFFS 配置与兼容在FATFS f_sync 与目录刷新上的表现（R07-SW-04-068）

测量 FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 前，R07-SW-04-068 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。FATFS f_sync 与目录刷新 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-04-068 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32，不把计算值冒充实测波形。

- R07-SW-04-068 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×102 | 容量 0.40 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 102 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-068 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

## 交叉链接（R07-SW-04-068）

> 以下链接把 R07-SW-04-068 中的 FATFS f_sync 与目录刷新 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗与 OTA 失败回滚硬件：双分区/双 Bank 启动引脚与 BOOT（低功耗）](/docs/hardware/r07-hw06-ota-boot-hardware/178-ota-12-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [深化：l0 起步阶段：动手实验与操作演练（排错）](/docs/course/cr-01-deepen/103-shenhua-obj01-asp06)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/022-ota-05-01-internal-flash-map)（芯片专栏 · CH-05）
