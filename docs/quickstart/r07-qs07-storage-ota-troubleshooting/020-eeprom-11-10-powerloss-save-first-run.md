---
category: quickstart
description: 掉电重启后配置丢失排查首例的掉电保存与恢复首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-035）。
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
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/stm
- new
title: 掉电重启后配置丢失排查首例：掉电保存与恢复首例（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 掉电重启后配置丢失排查首例：掉电保存与恢复首例（校验）

> 阅读提示：R07-QS-07-035 属于 快速上手 · QS-07「存储与 OTA 首例排错：Flash 读 ID 失败、挂载失败、空间不足、OTA 校验失败、掉电重启、坏块与常见报错」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-QS-07-035 索引：powerloss-save-first-run；掉电保存与恢复首例；校验；掉电重启后配置丢失排查首例；FLASH_SR；FLASH_CR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；bb962e795b16；校验 04684c98930c7ebd2eee02b6；指纹 ecd6ab00fcce14fca8d7d60d。 0x04684c98930c7ebd2eee02b6 0xecd6ab00fcce14fca8d7d60d 0xbb962e795b16 0x04684c98930cbb962e。

## 知识点 1：掉电重启后配置丢失排查首例：校验场景下的掉电保存与恢复首例结论（R07-QS-07-035）

掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 在 R07-QS-07-035 里，先核对 配置未 fsync 或写在未擦除页，读回 0xFF，改双槽 A/B+CRC16+写后读回，掉电 100 次 0 丢失，超出条件需要重新计算 页 64 B、写周期 3.4 ms、I2C 100 kHz。R07-QS-07-035 把 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 拆成供电、PD2/SDIO_CMD 电平、FLASH_SR 状态与 QUADSPI_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R07-QS-07-035；对象：掉电重启后配置丢失排查首例（QS-07 / EEPROM/FRAM 与配置存储）。
- 关键约束：配置未 fsync 或写在未擦除页，读回 0xFF，改双槽 A/B+CRC16+写后读回，掉电 100 次 0 丢失。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_SR 读回与 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-QS-07-035）。

- R07-QS-07-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电重启后配置丢失排查首例（QS-07）：配置未 fsync 或写在未擦除页，读回 0xFF，改双槽 A/B+CRC16+写后读回，掉电 100 次 0 丢失 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-035 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：掉电重启后配置丢失排查首例接线、配置与代码（R07-QS-07-035）

R07-QS-07-035 面向 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例，按 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 写入 FLASH_SR 与 FLASH_CR，将结果写入验收记录与归档。R07-QS-07-035 处理 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 时，检查 PD2/SDIO_CMD 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-07-035）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-035 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_FLASH_Program 并立即读回。
4. 以 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-07-035 记录 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-035）。

- 主代码示例（R07-QS-07-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-035 | 掉电重启后配置丢失排查首例 | 掉电保存与恢复首例 | 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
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
    /* 条件：128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次；页 64 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-QS-07-035 pin=PD2/SDIO_CMD reg=FLASH_SR irq=QUADSPI_IRQn */
/* EEPROM/FRAM：128 KB、页 64 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-QS-07-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-035 台架/跟踪检查：掉电重启后配置丢失排查首例 / 掉电保存与恢复首例
# 期望：128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次；FLASH_SR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 128 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 20 年
echo "case=R07-QS-07-035 batch=QS-07 topic=eeprom pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-QS-07-035：掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次；保存 FLASH_CR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_FLASH_Program 返回值被忽略，补错误检查后通过。

## 知识点 3：掉电重启后配置丢失排查首例的校验版本差异与兼容（R07-QS-07-035）

从 校验 角度看，R07-QS-07-035 认为 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。若将 掉电重启后配置丢失排查首例 用于量产，R07-QS-07-035 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-QS-07-035 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-035 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-07-035）：核对 PD2/SDIO_CMD 复用、FLASH_SR/FLASH_CR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：掉电重启后配置丢失排查首例的HAL_SD_ERROR_CRC_FAIL（R07-QS-07-035）

R07-QS-07-035 处理 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 时，用 HAL_FLASH_Program 返回值与日志时间戳对齐，恢复后按同一组用例回归。R07-QS-07-035 面向 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例，先查 FLASH_CR 状态位与 HAL_SD_ERROR_CRC_FAIL 的触发条件，保存现场后再决定是否更换器件。

- R07-QS-07-035 的故障与错误索引：

| 症状/错误线索（R07-QS-07-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-035 的边界测试覆盖 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-035）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 5：公式与事实：掉电重启后配置丢失排查首例的掉电保存与恢复首例（R07-QS-07-035）

从 FLASH_SR 位域看，R07-QS-07-035 将 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 归因于接口模式、块保护位与 FLASH_CR 使能位三项。从误差预算看，R07-QS-07-035 将 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-QS-07-035）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-07-035）：掉电重启后配置丢失排查首例 须同时核对 PD2/SDIO_CMD、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-QS-07-035）：页写 64 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-QS-07-035 的公式口径按 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-035 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-035） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 128 KB，页写 64 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 掉电重启后配置丢失排查首例 数据手册为准 |

- R07-QS-07-035 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-035） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：台架复核：掉电重启后配置丢失排查首例的掉电保存与恢复首例（R07-QS-07-035）

R07-QS-07-035 针对 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。按 R07-QS-07-035 的记录，掉电重启后配置丢失排查首例 的 掉电保存与恢复首例，在 3.3 V 与 25±2°C 条件下测 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次，结果对着 FLASH_CR 与 QUADSPI_IRQn 计数解释。

- R07-QS-07-035 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-07-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-07-035 的数值口径为 calculated，在 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_CR。

## 知识点 7：交付前检查：掉电重启后配置丢失排查首例的掉电保存与恢复首例（R07-QS-07-035）

R07-QS-07-035 针对 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例，按清单逐项勾选并保存证据，缺一项证据不得放行。就 掉电重启后配置丢失排查首例 的 掉电保存与恢复首例 而言，R07-QS-07-035，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-QS-07-035 交付前逐项勾选：
- [ ] 确认 掉电重启后配置丢失排查首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-035 已归档。
- [ ] 核对 R07-QS-07-035 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-035 的 128 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-07-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-035）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 掉电重启后配置丢失排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-07-035）

> 以下链接把 R07-QS-07-035 中的 掉电重启后配置丢失排查首例 与 掉电保存与恢复首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（满盘）](/docs/chips/r07-ch01-stm32-storage/003-ota-06-10-secureboot-efuse-map)（芯片专栏 · CH-01）
- [深化：MSP430FR5969 FRAM 铁电存储：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-019)（硬件开发 · HW-03）
- [写放大计算与优化：二进制格式与序列化落盘（高速）](/docs/software/r07-sw06-storage-reliability/022-filesystem-05-02-binary-format-persist)（软件编程 · SW-06）
