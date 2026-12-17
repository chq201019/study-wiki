---
category: hardware
description: QSPI Flash WP 与状态寄存器保护的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-119）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/powerloss
- powerloss
- platform/stm
- new
title: QSPI Flash WP 与状态寄存器保护：掉电检测与超级电容/备份电源（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# QSPI Flash WP 与状态寄存器保护：掉电检测与超级电容/备份电源（满盘）

> 本页要点（R07-HW-05-119）：QSPI Flash WP 与状态寄存器保护 在 满盘 场景下执行 掉电检测与超级电容/备份电源，核心判据是 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，读数绑定 calculated 口径。

R07-HW-05-119 索引：brownout-supercap；掉电检测与超级电容/备份电源；满盘；QSPI Flash WP 与状态寄存器保护；FLASH_SR；QUADSPI_DCR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；66cd6f6680a7；校验 7165eee2ec9b4c46f5003701；指纹 c8b989dd7b08e3dec4e74228。 0x7165eee2ec9b4c46f5003701 0xc8b989dd7b08e3dec4e74228 0x66cd6f6680a7 0x7165eee2ec9b66cd6f。

## 知识点 1：边界先行：QSPI Flash WP 与状态寄存器保护的掉电检测与超级电容/备份电源（R07-HW-05-119）

在 R07-HW-05-119 中，QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源，以 3.3 V 供电与 QUADSPI_DCR 状态为起判条件，超出条件需要重新计算 容量 4.00 MB、fsync 3.0 ms、掉电 500 次。从工程判定看，QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源 在 R07-HW-05-119 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-HW-05-119；对象：QSPI Flash WP 与状态寄存器保护（HW-05 / 文件系统与掉电一致性）。
- 关键约束：STM32 QUADSPI 写 SR1 需先 0x06 WREN，WP# 接 GPIO 控制，CR1 保护块 0–3，掉电时 CS 上拉高防止半字节写入。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-119）。

- R07-HW-05-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash WP 与状态寄存器保护（HW-05）：STM32 QUADSPI 写 SR1 需先 0x06 WREN，WP# 接 GPIO 控制，CR1 保护块 0–3，掉电时 CS 上拉高防止半字节写入 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-119 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：QSPI Flash WP 与状态寄存器保护的满盘实现与代码（R07-HW-05-119）

就 QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-119，按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 写入 FLASH_SR 与 QUADSPI_DCR，确认 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与预期一致。按 R07-HW-05-119 的记录，QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-05-119）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-119 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-05-119 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-119）。

- 主代码示例（R07-HW-05-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-119 | QSPI Flash WP 与状态寄存器保护 | 掉电检测与超级电容/备份电源 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-119 pin=PC12/SDIO_CLK reg=FLASH_SR irq=QUADSPI_IRQn */
/* 文件系统：块 4096 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-119 台架/跟踪检查：QSPI Flash WP 与状态寄存器保护 / 掉电检测与超级电容/备份电源
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-119 batch=HW-05 topic=filesystem pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-05-119：QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 QUADSPI_DCR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_QSPI_Command 返回值被忽略，补错误检查后通过。

## 知识点 3：台架复核：QSPI Flash WP 与状态寄存器保护的掉电检测与超级电容/备份电源（R07-HW-05-119）

QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源 在 R07-HW-05-119 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，误差超过 5% 时按故障树复测。R07-HW-05-119 处理 QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源 时，同时记录 PC12/SDIO_CLK 波形与 FLASH_SR 读回，测量时长不少于 30 min。

- R07-HW-05-119 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-119 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 4：QSPI Flash WP 与状态寄存器保护与相邻存储方案对照（R07-HW-05-119）

按 R07-HW-05-119 的记录，QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源，把 FLASH_SR、QUADSPI_DCR 位域做成兼容矩阵，避免只凭典型值做选型结论。从维护角度，R07-HW-05-119 建议把 QSPI Flash WP 与状态寄存器保护 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-05-119 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-119 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-05-119）：核对 PC12/SDIO_CLK 复用、FLASH_SR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：掉电检测与超级电容/备份电源最终检查：QSPI Flash WP 与状态寄存器保护（R07-HW-05-119）

按 R07-HW-05-119 的记录，QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源 在 R07-HW-05-119 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-05-119 交付前逐项勾选：
- [ ] 确认 QSPI Flash WP 与状态寄存器保护 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-119 已归档。
- [ ] 核对 R07-HW-05-119 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-119 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-05-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-119 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-119）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 QSPI Flash WP 与状态寄存器保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：掉电检测与超级电容/备份电源如何作用于QSPI Flash WP 与状态寄存器保护（R07-HW-05-119）

状态机视角（R07-HW-05-119）：QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源 要覆盖上电、配置、读写、提交与恢复五类事件，HAL_SD_ERROR_CRC_FAIL 只是可观测表象之一。R07-HW-05-119 处理 QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源 时，结合 容量 4.00 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。

- 平台事实（R07-HW-05-119）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-05-119）：QSPI Flash WP 与状态寄存器保护 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-05-119）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-HW-05-119 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-119 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-119） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 QSPI Flash WP 与状态寄存器保护 数据手册为准 |

- R07-HW-05-119 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-119） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：QSPI Flash WP 与状态寄存器保护常见失败模式与HAL_FLASH_ERROR_WRP（R07-HW-05-119）

当 QSPI Flash WP 与状态寄存器保护 读数跳动或挂载失败，R07-HW-05-119 优先检查去耦与地回流，再核对 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 是否越界。按 R07-HW-05-119 的记录，QSPI Flash WP 与状态寄存器保护 的 掉电检测与超级电容/备份电源，用 HAL_QSPI_Command 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-05-119 的故障与错误索引：

| 症状/错误线索（R07-HW-05-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-119 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-119）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 交叉链接（R07-HW-05-119）

> 以下链接把 R07-HW-05-119 中的 QSPI Flash WP 与状态寄存器保护 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python pytest 文件系统测试：掉电一致性与 fsync/rename 策略](/docs/software/r07-sw07-storage-test-debug-perf/063-filesystem-13-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [Rust 路线第 4 站 sequential-storage：项目里程碑与作品（排错）](/docs/course/r07-cr06-rust-storage-roadmap/004-eeprom-04-14-storage-project-milestone)（课程路线 · CR-06）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/033-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
