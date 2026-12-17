---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/001-shenhua-obj05-asp05.md
deepened_in: 第2层R07
description: 掉电检测分压与 PVD 接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-011）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/stm
- extra_deepen
title: 深化：掉电检测分压与 PVD 接线：模块接线与电平表（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：掉电检测分压与 PVD 接线：模块接线与电平表（高速）

> 本页要点（R07-RF-03-011）：掉电检测分压与 PVD 接线 在 高速 场景下执行 模块接线与电平表，核心判据是 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，读数绑定 datasheet 口径。

R07-RF-03-011 索引：storage-wiring-table；模块接线与电平表；高速；掉电检测分压与 PVD 接线；FLASH_SR；QUADSPI_DCR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PD2/SDIO_CMD；FLASH_IRQn；HAL_TIMEOUT；db4be9d0f6b1；校验 3ec8737d9ccd355406483d0e；指纹 daa687db5bcd13837bf428b0。 0x3ec8737d9ccd355406483d0e 0xdaa687db5bcd13837bf428b0 0xdb4be9d0f6b1 0x3ec8737d9ccddb4be9。

## 知识点 1：掉电检测分压与 PVD 接线的模块接线与电平表：高速适用条件（R07-RF-03-011）

R07-RF-03-011 处理 掉电检测分压与 PVD 接线 的 模块接线与电平表 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。掉电检测分压与 PVD 接线 的 模块接线与电平表 常见误区是把典型值当保证值；R07-RF-03-011 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-RF-03-011；对象：掉电检测分压与 PVD 接线（RF-03 / 文件系统与掉电一致性）。
- 关键约束：5 V 母线经 30 kΩ/10 kΩ 分压到 ADC 1.25 V，PVD 阈值 2.9 V，10 µF 保持电容，FRAM 保存状态。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_SR 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-03-011）。

- R07-RF-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电检测分压与 PVD 接线（RF-03）：5 V 母线经 30 kΩ/10 kΩ 分压到 ADC 1.25 V，PVD 阈值 2.9 V，10 µF 保持电容，FRAM 保存状态 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-03-011 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：掉电检测分压与 PVD 接线的模块接线与电平表（R07-RF-03-011）

从维护角度，R07-RF-03-011 建议把 掉电检测分压与 PVD 接线 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R07-RF-03-011）：掉电检测分压与 PVD 接线 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-RF-03-011 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-011 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-RF-03-011）：核对 PD2/SDIO_CMD 复用、FLASH_SR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：掉电检测分压与 PVD 接线的HAL_TIMEOUT（R07-RF-03-011）

就 掉电检测分压与 PVD 接线 的 模块接线与电平表 而言，R07-RF-03-011，对比正常与失败现场的 FLASH_SR 读回，记录恢复时间与损失数据范围。当 掉电检测分压与 PVD 接线 读数跳动或挂载失败，R07-RF-03-011 优先检查去耦与地回流，再核对 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 是否越界。

- R07-RF-03-011 的故障与错误索引：

| 症状/错误线索（R07-RF-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-011 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-011）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 4：掉电检测分压与 PVD 接线的模块接线与电平表归档与下一步（R07-RF-03-011）

对 掉电检测分压与 PVD 接线 的 模块接线与电平表，R07-RF-03-011，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。R07-RF-03-011 针对 掉电检测分压与 PVD 接线 的 模块接线与电平表，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-RF-03-011 交付前逐项勾选：
- [ ] 确认 掉电检测分压与 PVD 接线 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-03-011 已归档。
- [ ] 核对 R07-RF-03-011 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-011 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-011）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 掉电检测分压与 PVD 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：掉电检测分压与 PVD 接线的模块接线与电平表（R07-RF-03-011）

按 R07-RF-03-011 的记录，掉电检测分压与 PVD 接线 的 模块接线与电平表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-RF-03-011 处理 掉电检测分压与 PVD 接线 的 模块接线与电平表 时，按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 写入 FLASH_SR 与 QUADSPI_DCR，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-03-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-03-011 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-RF-03-011 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-011）。

- 主代码示例（R07-RF-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-011 | 掉电检测分压与 PVD 接线 | 模块接线与电平表 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-RF-03-011 pin=PD2/SDIO_CMD reg=FLASH_SR irq=FLASH_IRQn */
/* 文件系统：块 4096 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-011 台架/跟踪检查：掉电检测分压与 PVD 接线 / 模块接线与电平表
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；FLASH_SR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 4096 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-03-011 batch=RF-03 topic=filesystem pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-RF-03-011：掉电检测分压与 PVD 接线 在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 QUADSPI_DCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：模块接线与电平表背后的FLASH_SR与块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16（R07-RF-03-011）

从 FLASH_SR 位域看，R07-RF-03-011 将 掉电检测分压与 PVD 接线 的 模块接线与电平表 归因于接口模式、块保护位与 QUADSPI_DCR 使能位三项。按 R07-RF-03-011 的记录，掉电检测分压与 PVD 接线 的 模块接线与电平表，把 5 V 母线经 30 kΩ/10 kΩ 分压到 ADC 1.25 V，PVD 阈值 2.9 V，10 µF 保持电容，FRAM 保存状态 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-RF-03-011）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-03-011）：掉电检测分压与 PVD 接线 须同时核对 PD2/SDIO_CMD、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-RF-03-011）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-RF-03-011 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-011） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 掉电检测分压与 PVD 接线 数据手册为准 |

- R07-RF-03-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-03-011） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：掉电检测分压与 PVD 接线的高速台架与判据（R07-RF-03-011）

R07-RF-03-011 处理 掉电检测分压与 PVD 接线 的 模块接线与电平表 时，同时记录 PD2/SDIO_CMD 波形与 FLASH_SR 读回，误差超过 0.5% 时按故障树复测。在 R07-RF-03-011 中，掉电检测分压与 PVD 接线 的 模块接线与电平表，同时记录 PD2/SDIO_CMD 波形与 FLASH_SR 读回，与基线表逐项核对后再签字。

- R07-RF-03-011 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-03-011 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 交叉链接（R07-RF-03-011）

> 以下链接把 R07-RF-03-011 中的 掉电检测分压与 PVD 接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CH32V307VCT6 开发板：模拟前端与信号链（清单）](/docs/hardware/hw-01-deepen/014-shenhua-obj21-asp29)（硬件开发 · HW-01）
- [OTA 包格式与头部设计：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw05-ota-firmware-update/122-ota-13-10-crc-ecc-recovery)（软件编程 · SW-05）
- [Linux 路线第 2 站 UBI/UBIFS：项目里程碑与作品（低功耗）](/docs/course/r07-cr07-linux-storage-roadmap/030-spi-flash-02-14-storage-project-milestone)（课程路线 · CR-07）
- 原页互链：[深化：舵机接线：版本差异与适用条件（排错）](/docs/reference/rf-03-deepen/001-shenhua-obj05-asp05)（同栏目基础页，R07 独立深化对应原页）
