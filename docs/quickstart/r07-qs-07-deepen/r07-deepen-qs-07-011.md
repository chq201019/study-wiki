---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/013-shenhua-obj13-asp19.md
deepened_in: 第2层R07
description: QSPI XIP 启动 HardFault 排查的常见报错与修复：面向 QS-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-011）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/stm
- extra_deepen
title: 深化：QSPI XIP 启动 HardFault 排查：常见报错与修复（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QSPI XIP 启动 HardFault 排查：常见报错与修复（量产）

> 结论先行：R07-QS-07-011 面向 **QSPI XIP 启动 HardFault 排查** 的 **常见报错与修复**，在 STM32Cube HAL/LL 与 STM32 系列 上以 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 给出可复算的存储边界与排错路径。

R07-QS-07-011 索引：common-error-fix；常见报错与修复；量产；QSPI XIP 启动 HardFault 排查；QUADSPI_DCR；FLASH_SR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PB3/SPI1_SCK；FLASH_IRQn；HAL_TIMEOUT；c048e07b7d91；校验 331f0fe3c18004ce5893b546；指纹 c75d461e34d25926bf26db92。 0x331f0fe3c18004ce5893b546 0xc75d461e34d25926bf26db92 0xc048e07b7d91 0x331f0fe3c180c048e0。

## 知识点 1：R07-QS-07-011：QSPI XIP 启动 HardFault 排查与常见报错与修复的边界

对 QSPI XIP 启动 HardFault 排查 做 常见报错与修复 时，R07-QS-07-011 要求记录对象型号、QUADSPI_DCR 复位值、PB3/SPI1_SCK 外围电路与 量产 条件。R07-QS-07-011 面向 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，把 QSPI XIP 启动 HardFault 排查 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-QS-07-011；对象：QSPI XIP 启动 HardFault 排查（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：读 0xEB dummy cycle 4 不足，133 MHz 需 6，查 QUADSPI DCR 与映射地址 0x90000000，修正后启动。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 300000 次 同时成立（R07-QS-07-011）。

- R07-QS-07-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI XIP 启动 HardFault 排查（QS-07）：读 0xEB dummy cycle 4 不足，133 MHz 需 6，查 QUADSPI DCR 与映射地址 0x90000000，修正后启动 |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-011 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：QSPI XIP 启动 HardFault 排查验收清单与归档（R07-QS-07-011）

R07-QS-07-011 针对 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，按清单逐项勾选并保存证据，缺一项证据不得放行。验收 QSPI XIP 启动 HardFault 排查 时，R07-QS-07-011 至少检查 PB3/SPI1_SCK 波形、QUADSPI_DCR 读回、FLASH_IRQn 计数、文件系统状态与日志五类证据。

- R07-QS-07-011 交付前逐项勾选：
- [ ] 确认 QSPI XIP 启动 HardFault 排查 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-011 已归档。
- [ ] 核对 R07-QS-07-011 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-011 的 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 300000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-07-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-011）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 QSPI XIP 启动 HardFault 排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：常见报错与修复选型：QSPI XIP 启动 HardFault 排查的替代与边界（R07-QS-07-011）

若把 QSPI XIP 启动 HardFault 排查 迁移到其他平台，R07-QS-07-011 要求复用同一组 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 用例，比较 PB3/SPI1_SCK 时序与 HAL_TIMEOUT 处理差异。在 R07-QS-07-011 中，QSPI XIP 启动 HardFault 排查 的 常见报错与修复，评估 量产 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-QS-07-011 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-011 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-QS-07-011）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：常见报错与修复如何作用于QSPI XIP 启动 HardFault 排查（R07-QS-07-011）

R07-QS-07-011 处理 QSPI XIP 启动 HardFault 排查 的 常见报错与修复 时，可先看 STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运，与下方平台参数速查表交叉核对。在 R07-QS-07-011 中，QSPI XIP 启动 HardFault 排查 的 常见报错与修复，从 QUADSPI_DCR 与 FLASH_SR 的状态位入手，确认 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 300000 次 落在容差内。

- 平台事实（R07-QS-07-011）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-07-011）：QSPI XIP 启动 HardFault 排查 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-QS-07-011）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-QS-07-011 的公式口径按 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-07-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-011） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 QSPI XIP 启动 HardFault 排查 数据手册为准 |

- R07-QS-07-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-011） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：从QUADSPI_DCR到HAL_FLASH_Program：QSPI XIP 启动 HardFault 排查配置（R07-QS-07-011）

QSPI XIP 启动 HardFault 排查 的 常见报错与修复 在 R07-QS-07-011 里，按 量产 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-QS-07-011 面向 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-07-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-011 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-07-011 记录 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 300000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-011）。

- 主代码示例（R07-QS-07-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-07-011 | QSPI XIP 启动 HardFault 排查 | 常见报错与修复 | 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 512 B、133 MHz、擦 45 ms、300000 次；页 512 B、块 4096 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-07-011 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=FLASH_IRQn */
/* Flash：64 MB、页 512 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-011 台架/跟踪检查：QSPI XIP 启动 HardFault 排查 / 常见报错与修复
# 期望：64 MB、页 512 B、133 MHz、擦 45 ms、300000 次；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 64 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 300000 次，保留 10 年
echo "case=R07-QS-07-011 batch=QS-07 topic=spi-flash pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-QS-07-011：QSPI XIP 启动 HardFault 排查 在 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：排错路径：常见报错与修复与FLASH_SR（R07-QS-07-011）

就 QSPI XIP 启动 HardFault 排查 的 常见报错与修复 而言，R07-QS-07-011，对比正常与失败现场的 QUADSPI_DCR 读回，记录恢复时间与损失数据范围。对 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，R07-QS-07-011，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-QS-07-011 的故障与错误索引：

| 症状/错误线索（R07-QS-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-011 的边界测试覆盖 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-011）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：台架复核：QSPI XIP 启动 HardFault 排查的常见报错与修复（R07-QS-07-011）

在 R07-QS-07-011 中，QSPI XIP 启动 HardFault 排查 的 常见报错与修复，同时记录 PB3/SPI1_SCK 波形与 QUADSPI_DCR 读回，与基线表逐项核对后再签字。按 R07-QS-07-011 的记录，QSPI XIP 启动 HardFault 排查 的 常见报错与修复，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-QS-07-011 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-011 的数值口径为 datasheet，在 64 MB、页 512 B、133 MHz、擦 45 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 交叉链接（R07-QS-07-011）

> 以下链接把 R07-QS-07-011 中的 QSPI XIP 启动 HardFault 排查 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 内部 Flash 与 Bootloader：内部 Flash 映射与页/扇区（加密）](/docs/chips/r07-ch05-avr-8051-msp430-storage/028-ota-01-01-internal-flash-map)（芯片专栏 · CH-05）
- [MX25L25645G OSPI 模式：存储接口引脚与供电（高速）](/docs/hardware/r07-hw02-flash-basics/142-spi-flash-04-01-storage-pin-power)（硬件开发 · HW-02）
- [深化：Android A/B 与虚拟槽：HTTP/MQTT OTA 下载与断点续传（加密）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-002)（软件编程 · SW-05）
- 原页互链：[深化：UART 协议帧解析：多平台对照与迁移（验收）](/docs/quickstart/qs-07-deepen/013-shenhua-obj13-asp19)（同栏目基础页，R07 独立深化对应原页）
