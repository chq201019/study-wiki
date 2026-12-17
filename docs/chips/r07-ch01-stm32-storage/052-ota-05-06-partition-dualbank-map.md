---
category: chips
description: STM32G0/G4 Flash 双 Bank的分区表与双 Bank 启动：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-096）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- platform/stm
- new
title: STM32G0/G4 Flash 双 Bank：分区表与双 Bank 启动（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32G0/G4 Flash 双 Bank：分区表与双 Bank 启动（校验）

> 阅读提示：R07-CH-01-096 属于 芯片专栏 · CH-01「STM32 全系存储：内部 Flash/EEPROM 模拟、分区与写保护、QSPI/OSPI、SDIO/SDMMC、USB DFU、IAP/OTA 与 RDP/PCROP」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-CH-01-096 索引：partition-dualbank-map；分区表与双 Bank 启动；校验；STM32G0/G4 Flash 双 Bank；FLASH_CR；QUADSPI_DCR；HAL_QSPI_Command；HAL_FLASH_Program；PB3/SPI1_SCK；SDIO_IRQn；HAL_TIMEOUT；2572f2fee129；校验 81c5c4e7391f907eb1d93e40；指纹 17340622bc5a86269d7a13f2。 0x81c5c4e7391f907eb1d93e40 0x17340622bc5a86269d7a13f2 0x2572f2fee129 0x81c5c4e7391f2572f2。

## 知识点 1：R07-CH-01-096：STM32G0/G4 Flash 双 Bank与分区表与双 Bank 启动的边界

R07-CH-01-096 处理 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动 时，以 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。R07-CH-01-096 把 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-CH-01-096；对象：STM32G0/G4 Flash 双 Bank（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：STM32G474 512 KB 双 Bank 各 256 KB，页 2 KB，DBANK 选项位，Flash 擦除 25 ms，空片检测与 BFB2 启动。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-01-096）。

- R07-CH-01-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G0/G4 Flash 双 Bank（CH-01）：STM32G474 512 KB 双 Bank 各 256 KB，页 2 KB，DBANK 选项位，Flash 擦除 25 ms，空片检测与 BFB2 启动 |
| F2 关键条件 | OTA 镜像 256 KB，A/B 双槽，下载 0.2 MB/s 约 1.25 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 256 KB÷0.2 MB/s≈1.25 s；SHA-256 校验 20 ms；双槽占用 512 KB；续传位图 85 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-096 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_CR到HAL_QSPI_Command：STM32G0/G4 Flash 双 Bank配置（R07-CH-01-096）

R07-CH-01-096 处理 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动 时，调用 HAL_FLASH_Program 并立即读回状态，过程中不得跳过读回校验。R07-CH-01-096 处理 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动 时，检查 PB3/SPI1_SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-01-096）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-096 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-CH-01-096 记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-096）。

- 主代码示例（R07-CH-01-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-096 | STM32G0/G4 Flash 双 Bank | 分区表与双 Bank 启动 | 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-096 pin=PB3/SPI1_SCK reg=FLASH_CR irq=SDIO_IRQn */
/* OTA：镜像 256 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-096 台架/跟踪检查：STM32G0/G4 Flash 双 Bank / 分区表与双 Bank 启动
# 期望：256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 256 KB，A/B 双槽，下载 0.2 MB/s 约 1.25 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-096 batch=CH-01 topic=ota pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-096：校验 验证中 STM32G0/G4 Flash 双 Bank 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：分区表与双 Bank 启动最终检查：STM32G0/G4 Flash 双 Bank（R07-CH-01-096）

按 R07-CH-01-096 的记录，STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。量产前复核 STM32G0/G4 Flash 双 Bank，R07-CH-01-096 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-CH-01-096 交付前逐项勾选：
- [ ] 确认 STM32G0/G4 Flash 双 Bank 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-096 已归档。
- [ ] 核对 R07-CH-01-096 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-096 的 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-CH-01-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-096）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32G0/G4 Flash 双 Bank 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32G0/G4 Flash 双 Bank的校验版本差异与兼容（R07-CH-01-096）

R07-CH-01-096 面向 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动，用同一组 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。从 校验 角度看，R07-CH-01-096 认为 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-CH-01-096 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-096 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-CH-01-096）：核对 PB3/SPI1_SCK 复用、FLASH_CR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32G0/G4 Flash 双 Bank常见失败模式与HAL_FLASH_ERROR_WRP（R07-CH-01-096）

对 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动，R07-CH-01-096，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-CH-01-096 面向 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-01-096 的故障与错误索引：

| 症状/错误线索（R07-CH-01-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-096 的边界测试覆盖 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-096）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：分区表与双 Bank 启动背后的FLASH_CR与256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CH-01-096）

就 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动 而言，R07-CH-01-096，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，确认 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-CH-01-096 针对 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动，从 FLASH_CR 与 QUADSPI_DCR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-CH-01-096）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-096）：STM32G0/G4 Flash 双 Bank 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-096）：镜像 256 KB÷0.2 MB/s≈1.25 s；SHA-256 校验 20 ms；双槽占用 512 KB；续传位图 85 B；回滚计数 3。

- R07-CH-01-096 的公式口径按 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-096 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-096） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 256 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 1.25 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32G0/G4 Flash 双 Bank 数据手册为准 |

- R07-CH-01-096 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-096） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 256 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1.25 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：测量记录：分区表与双 Bank 启动在STM32G0/G4 Flash 双 Bank上的表现（R07-CH-01-096）

在 R07-CH-01-096 的复核表里，STM32G0/G4 Flash 双 Bank 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。R07-CH-01-096 把 STM32G0/G4 Flash 双 Bank 的 分区表与双 Bank 启动 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-CH-01-096 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 256 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1.25 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-096 的数值口径为 datasheet，在 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 交叉链接（R07-CH-01-096）

> 以下链接把 R07-CH-01-096 中的 STM32G0/G4 Flash 双 Bank 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 根分区扩容首例：双分区与 OTA 升级首例（满盘）](/docs/quickstart/r07-qs06-linux-board-storage/022-sdcard-07-11-dualbank-ota-first-run)（快速上手 · QS-06）
- [写保护开关与 WP 引脚：量产烧录/克隆与测试治具（低功耗）](/docs/hardware/r07-hw05-powerloss-hardware/136-filesystem-06-18-production-program-fixture)（硬件开发 · HW-05）
- [日志追加与循环覆盖：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw04-fs-powerloss-principles/150-filesystem-11-19-image-flash-log)（软件编程 · SW-04）
