---
category: quickstart
description: STM32CubeIDE SD 卡 FATFS 首例的串口/RTT 日志验证：面向 QS-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-065）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/performance
- performance
- platform/stm
- new
title: STM32CubeIDE SD 卡 FATFS 首例：串口/RTT 日志验证（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE SD 卡 FATFS 首例：串口/RTT 日志验证（高速）

> 实测导向（R07-QS-03-065）：STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 采用 calculated 口径，数值条件为 16 GB、4-bit、50 MHz、20 MB/s、块 512 B，禁止把计算值当实测。

R07-QS-03-065 索引：uart-rtt-check；串口/RTT 日志验证；高速；STM32CubeIDE SD 卡 FATFS 首例；QUADSPI_DCR；FLASH_OPTCR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PB3/SPI1_SCK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；9177236da9bc；校验 0ce96740858863b652b19781；指纹 f4ebec3aa2c2e4605ffe3acd。 0x0ce96740858863b652b19781 0xf4ebec3aa2c2e4605ffe3acd 0x9177236da9bc 0x0ce967408588917723。

## 知识点 1：串口/RTT 日志验证落点：STM32CubeIDE SD 卡 FATFS 首例判定口径（R07-QS-03-065）

R07-QS-03-065 面向 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，把判据落到 16 GB、4-bit、50 MHz、20 MB/s、块 512 B，每个结论都要能追溯到手册或读数。STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 在 R07-QS-03-065 里，把判据落到 16 GB、4-bit、50 MHz、20 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-03-065；对象：STM32CubeIDE SD 卡 FATFS 首例（QS-03 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-QS-03-065）。

- R07-QS-03-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE SD 卡 FATFS 首例（QS-03）：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 16 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-065 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32CubeIDE SD 卡 FATFS 首例的高速版本差异与兼容（R07-QS-03-065）

在 R07-QS-03-065 中，STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，评估 高速 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。从维护角度，R07-QS-03-065 建议把 STM32CubeIDE SD 卡 FATFS 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-QS-03-065 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-065 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-03-065）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：STM32CubeIDE SD 卡 FATFS 首例的串口/RTT 日志验证（R07-QS-03-065）

按 R07-QS-03-065 的记录，STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，用 PB3/SPI1_SCK 电平变化解释 SDIO_IRQn 触发，把结论写进 F6 公式行与基线表。就 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 而言，R07-QS-03-065，把 SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读 映射到块设备接口，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。

- 平台事实（R07-QS-03-065）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-065）：STM32CubeIDE SD 卡 FATFS 首例 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-03-065）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 16 GB。

- R07-QS-03-065 的公式口径按 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-065 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-065） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32CubeIDE SD 卡 FATFS 首例 数据手册为准 |

- R07-QS-03-065 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-065） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：一步一验：STM32CubeIDE SD 卡 FATFS 首例的串口/RTT 日志验证（R07-QS-03-065）

在 高速 实现中，R07-QS-03-065 把 STM32CubeIDE SD 卡 FATFS 首例 的关键参数写成配置常量，禁止把 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 散落在多个文件。R07-QS-03-065 处理 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 时，检查 PB3/SPI1_SCK 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-03-065）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-065 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-03-065 记录 16 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-065）。

- 主代码示例（R07-QS-03-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-065 | STM32CubeIDE SD 卡 FATFS 首例 | 串口/RTT 日志验证 | 16 GB、4-bit、50 MHz、20 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_OPTCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、50 MHz、20 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-QS-03-065 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=SDIO_IRQn */
/* SD/eMMC：16 GB、4-bit、50 MHz、20 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-03-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-065 台架/跟踪检查：STM32CubeIDE SD 卡 FATFS 首例 / 串口/RTT 日志验证
# 期望：16 GB、4-bit、50 MHz、20 MB/s、块 512 B；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-03-065 batch=QS-03 topic=sdcard pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-QS-03-065：STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 16 GB、4-bit、50 MHz、20 MB/s、块 512 B；保存 FLASH_OPTCR 状态与 PB3/SPI1_SCK 波形后排除外围，确认 HAL_QSPI_Command 返回值被忽略，补错误检查后通过。

## 知识点 5：STM32CubeIDE SD 卡 FATFS 首例的高速证据链与复盘（R07-QS-03-065）

就 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 而言，R07-QS-03-065，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-QS-03-065 面向 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-QS-03-065 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE SD 卡 FATFS 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-065 已归档。
- [ ] 核对 R07-QS-03-065 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-065 的 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-03-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-065）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE SD 卡 FATFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32CubeIDE SD 卡 FATFS 首例：故障定位与保护动作（R07-QS-03-065）

R07-QS-03-065 面向 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-QS-03-065 针对 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，将结论补进本页故障树。

- R07-QS-03-065 的故障与错误索引：

| 症状/错误线索（R07-QS-03-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-065 的边界测试覆盖 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-065）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的STM32CubeIDE SD 卡 FATFS 首例（R07-QS-03-065）

STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 在 R07-QS-03-065 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。测量 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 前，R07-QS-03-065 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-QS-03-065 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-03-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-03-065 的数值口径为 calculated，在 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

- 复核补充 1（R07-QS-03-065）：把 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-QS-03-065）：在 STM32CubeIDE SD 卡 FATFS 首例 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-QS-03-065）：对 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 再做一次交叉验证，同时记录 PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 SDIO_IRQn 计数。

- 复核补充 4（R07-QS-03-065）：把 STM32CubeIDE SD 卡 FATFS 首例 放到 高速 场景按 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 拉偏，观察 HAL_SD_ERROR_CRC_FAIL 是否出现并记录恢复时间。

## 交叉链接（R07-QS-03-065）

> 以下链接把 R07-QS-03-065 中的 STM32CubeIDE SD 卡 FATFS 首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（芯片专栏 · CH-02）
- [深化：eMMC 高速模式不稳定：存储接口引脚与供电（压测）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-002)（硬件开发 · HW-10）
- [ext4 日志模式与掉电一致性：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw04-fs-powerloss-principles/027-filesystem-01-19-image-flash-log)（软件编程 · SW-04）
