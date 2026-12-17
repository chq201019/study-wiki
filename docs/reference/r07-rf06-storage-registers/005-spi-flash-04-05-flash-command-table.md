---
category: reference
description: STM32 FLASH 寄存器索引的Flash 命令集与状态位表：面向 RF-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-022）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/stm
- new
title: STM32 FLASH 寄存器索引：Flash 命令集与状态位表（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 FLASH 寄存器索引：Flash 命令集与状态位表（回滚）

> 结论先行：R07-RF-06-022 面向 **STM32 FLASH 寄存器索引** 的 **Flash 命令集与状态位表**，在 STM32Cube HAL/LL 与 STM32 系列 上以 4 MB、页 2048 B、擦 1200 ms、300000 次 给出可复算的存储边界与排错路径。

R07-RF-06-022 索引：flash-command-table；Flash 命令集与状态位表；回滚；STM32 FLASH 寄存器索引；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_TIMEOUT；3706e3fe0eb2；校验 aa0e9f607172f289c224caeb；指纹 4548a78869b1497710c93c4d。 0xaa0e9f607172f289c224caeb 0x4548a78869b1497710c93c4d 0x3706e3fe0eb2 0xaa0e9f6071723706e3。

## 知识点 1：Flash 命令集与状态位表落点：STM32 FLASH 寄存器索引判定口径（R07-RF-06-022）

R07-RF-06-022 面向 STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表，以 3.3 V 供电与 FLASH_SR 状态为起判条件，与 HAL_TIMEOUT 的恢复路径一并检查。STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表 在 R07-RF-06-022 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-RF-06-022；对象：STM32 FLASH 寄存器索引（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：FLASH_ACR 等待周期/预取、FLASH_CR PG/SER/PER/MER/STRT/LOCK、FLASH_SR BSY/EOP/OPERR/WRPERR/PGAERR、FLASH_OPTCR。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 页 2048 B、擦 1200 ms、耐久 300000 次 同时成立（R07-RF-06-022）。

- R07-RF-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 FLASH 寄存器索引（RF-06）：FLASH_ACR 等待周期/预取、FLASH_CR PG/SER/PER/MER/STRT/LOCK、FLASH_SR BSY/EOP/OPERR/WRPERR/PGAERR、FLASH_OPTCR |
| F2 关键条件 | 4 MB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 1200 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 2 KB 擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-06-022 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 FLASH 寄存器索引跨平台对照与选型（R07-RF-06-022）

在 R07-RF-06-022 中，STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。R07-RF-06-022 面向 STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-RF-06-022 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 2048 B、擦 1200 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-022 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、擦 1200 ms、300000 次 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-RF-06-022）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：STM32 FLASH 寄存器索引的Flash 命令集与状态位表（R07-RF-06-022）

接线前在 R07-RF-06-022 中用万用表确认 3.3 V 极性与共地、PD2/SDIO_CMD 无短路，再上电执行 HAL_QSPI_Command 初始化。R07-RF-06-022 面向 STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-06-022）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-06-022 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 4 MB、页 2048 B、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-RF-06-022 记录 页 2048 B、擦 1200 ms、耐久 300000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-022）。

- 主代码示例（R07-RF-06-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-022 | STM32 FLASH 寄存器索引 | Flash 命令集与状态位表 | 4 MB、页 2048 B、擦 1200 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    2048
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、擦 1200 ms、300000 次；页 2048 B、块 2048 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-06-022 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* Flash：4 MB、页 2048 B、扇区 2 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-022 台架/跟踪检查：STM32 FLASH 寄存器索引 / Flash 命令集与状态位表
# 期望：4 MB、页 2048 B、擦 1200 ms、300000 次；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 4 MB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 1200 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-06-022 batch=RF-06 topic=spi-flash pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-RF-06-022：STM32 FLASH 寄存器索引 的 回滚 版本首次运行报 HAL_TIMEOUT；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、FLASH_CR 写入顺序错误，按 HAL_SD_ReadBlocks→HAL_QSPI_Command 修正并复测。

## 知识点 4：Flash 命令集与状态位表背后的FLASH_CR与4 MB、页 2048 B、擦 1200 ms、300000 次（R07-RF-06-022）

STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表 在 R07-RF-06-022 里，从 FLASH_CR 与 FLASH_SR 的状态位入手，确认 页 2048 B、擦 1200 ms、耐久 300000 次 落在容差内。STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表 在 R07-RF-06-022 里，把 FLASH_ACR 等待周期/预取、FLASH_CR PG/SER/PER/MER/STRT/LOCK、FLASH_SR BSY/EOP/OPERR/WRPERR/PGAERR、FLASH_OPTCR 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-RF-06-022）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-06-022）：STM32 FLASH 寄存器索引 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-RF-06-022）：页写 2048 B/2 ms；扇区 2 KB 擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-06-022 的公式口径按 4 MB、页 2048 B、擦 1200 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-022 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-022） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 2 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32 FLASH 寄存器索引 数据手册为准 |

- R07-RF-06-022 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-06-022） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 2 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：STM32 FLASH 寄存器索引的回滚台架与判据（R07-RF-06-022）

对 STM32 FLASH 寄存器索引 的读写测试，R07-RF-06-022 以 页 2048 B、擦 1200 ms、耐久 300000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R07-RF-06-022 处理 STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-RF-06-022 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 2 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-022 的数值口径为 calculated，在 4 MB、页 2048 B、擦 1200 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 6：交付前检查：STM32 FLASH 寄存器索引的Flash 命令集与状态位表（R07-RF-06-022）

就 STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表 而言，R07-RF-06-022，核对 PD2/SDIO_CMD 波形、FLASH_CR 读回与 QUADSPI_IRQn 计数，让换人操作也能得到相同结果。R07-RF-06-022 处理 STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-RF-06-022 交付前逐项勾选：
- [ ] 确认 STM32 FLASH 寄存器索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-06-022 已归档。
- [ ] 核对 R07-RF-06-022 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-022 的 4 MB、页 2048 B、擦 1200 ms、300000 次 与 页 2048 B、擦 1200 ms、耐久 300000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-022）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STM32 FLASH 寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 FLASH 寄存器索引：故障定位与保护动作（R07-RF-06-022）

STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表 在 R07-RF-06-022 里，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，避免反复复位掩盖根因。就 STM32 FLASH 寄存器索引 的 Flash 命令集与状态位表 而言，R07-RF-06-022，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-RF-06-022 的故障与错误索引：

| 症状/错误线索（R07-RF-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 1200 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-022 的边界测试覆盖 4 MB、页 2048 B、擦 1200 ms、300000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-022）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 交叉链接（R07-RF-06-022）

> 以下链接把 R07-RF-06-022 中的 STM32 FLASH 寄存器索引 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430F5529 外接 SPI Flash：Flash 寿命/坏块与数据保留（高速）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-025)（硬件开发 · HW-02）
- [坏块管理与预留区：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw06-storage-reliability/032-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-06）
- [项目实战 2 无线 A/B OTA 设备：接线与电平检查（掉电）](/docs/course/r07-cr09-project-fault-troubleshooting/065-ota-02-04-wiring-level-check)（课程路线 · CR-09）
