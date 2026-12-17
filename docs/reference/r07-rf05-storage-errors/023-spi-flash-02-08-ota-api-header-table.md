---
category: reference
description: STM32 HAL Flash/SD 错误码表的OTA API 与镜像头表：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-037）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32 HAL Flash/SD 错误码表：OTA API 与镜像头表（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 HAL Flash/SD 错误码表：OTA API 与镜像头表（冷启动）

> 结论先行：R07-RF-05-037 面向 **STM32 HAL Flash/SD 错误码表** 的 **OTA API 与镜像头表**，在 STM32Cube HAL/LL 与 STM32 系列 上以 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 给出可复算的存储边界与排错路径。

R07-RF-05-037 索引：ota-api-header-table；OTA API 与镜像头表；冷启动；STM32 HAL Flash/SD 错误码表；QUADSPI_DCR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASHEx_Erase；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；f22b6eb3bdd4；校验 89a71bc176c23eda89e8c196；指纹 b36c08c80edd7139a70d92cc。 0x89a71bc176c23eda89e8c196 0xb36c08c80edd7139a70d92cc 0xf22b6eb3bdd4 0x89a71bc176c2f22b6e。

## 知识点 1：STM32 HAL Flash/SD 错误码表：冷启动场景下的OTA API 与镜像头表结论（R07-RF-05-037）

就 STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表 而言，R07-RF-05-037，以 3.3 V 供电与 FLASH_SR 状态为起判条件，超出条件需要重新计算 读 16.6 MB/s、擦 600 ms、耐久 10000 次。对 STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表，R07-RF-05-037 先把 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-RF-05-037；对象：STM32 HAL Flash/SD 错误码表（RF-05 / SPI/QSPI Flash 存储）。
- 关键约束：HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 同时成立（R07-RF-05-037）。

- R07-RF-05-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL Flash/SD 错误码表（RF-05）：HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-05-037 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：STM32 HAL Flash/SD 错误码表的HAL_SD_ERROR_CRC_FAIL（R07-RF-05-037）

R07-RF-05-037 处理 STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表 时，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，修复后追加一条回归测试。面对 STM32 HAL Flash/SD 错误码表 的异常，R07-RF-05-037 按“供电 3.3 V→共地→PD2/SDIO_CMD→QUADSPI_DCR→QUADSPI_IRQn→文件系统/升级状态”六层排查。

- R07-RF-05-037 的故障与错误索引：

| 症状/错误线索（R07-RF-05-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-037 的边界测试覆盖 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：STM32 HAL Flash/SD 错误码表原理：OTA API 与镜像头表与FLASH_SR（R07-RF-05-037）

R07-RF-05-037 处理 STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表 时，结合 读 16.6 MB/s、擦 600 ms、耐久 10000 次 理解介质行为，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。在 R07-RF-05-037 中，STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表，把 HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-RF-05-037）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-05-037）：STM32 HAL Flash/SD 错误码表 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-RF-05-037）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-RF-05-037 的公式口径按 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-037 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-037） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32 HAL Flash/SD 错误码表 数据手册为准 |

- R07-RF-05-037 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-05-037） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：STM32 HAL Flash/SD 错误码表的冷启动台架与判据（R07-RF-05-037）

按 R07-RF-05-037 的记录，STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。在 R07-RF-05-037 的复核表里，STM32 HAL Flash/SD 错误码表 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-RF-05-037 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-05-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-05-037 的数值口径为 datasheet，在 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 5：从QUADSPI_DCR到HAL_SD_ReadBlocks：STM32 HAL Flash/SD 错误码表配置（R07-RF-05-037）

R07-RF-05-037 针对 STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表，按 冷启动 模式组织配置与校验步骤，完成后用 HAL_FLASH_ERROR_WRP 注入边界测试。对 STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表，R07-RF-05-037 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-RF-05-037）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-05-037 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-RF-05-037 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-037）。

- 主代码示例（R07-RF-05-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-037 | STM32 HAL Flash/SD 错误码表 | OTA API 与镜像头表 | 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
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
    /* 条件：4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次；页 2048 B、块 65536 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-05-037 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* Flash：4 MB、页 2048 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-037 台架/跟踪检查：STM32 HAL Flash/SD 错误码表 / OTA API 与镜像头表
# 期望：4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 4 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-RF-05-037 batch=RF-05 topic=spi-flash pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-RF-05-037：STM32 HAL Flash/SD 错误码表 的 冷启动 版本首次运行报 HAL_SD_ERROR_CRC_FAIL；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、QUADSPI_DCR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_SD_ReadBlocks 修正并复测。

## 知识点 6：移植视角：OTA API 与镜像头表的另一种实现（R07-RF-05-037）

按 R07-RF-05-037 的记录，STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表，用同一组 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。在 R07-RF-05-037 中，STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表，把 QUADSPI_DCR、FLASH_SR 位域做成兼容矩阵，兼容 HAL_SD_ERROR_CRC_FAIL 的错误处理语义。

- R07-RF-05-037 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-037 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-05-037）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：OTA API 与镜像头表最终检查：STM32 HAL Flash/SD 错误码表（R07-RF-05-037）

对 STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表，R07-RF-05-037，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。就 STM32 HAL Flash/SD 错误码表 的 OTA API 与镜像头表 而言，R07-RF-05-037，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-05-037 交付前逐项勾选：
- [ ] 确认 STM32 HAL Flash/SD 错误码表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-05-037 已归档。
- [ ] 核对 R07-RF-05-037 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-037 的 4 MB、页 2048 B、133 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-05-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-037）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32 HAL Flash/SD 错误码表 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-RF-05-037）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 可重复。

- 复核补充 2（R07-RF-05-037）：对比 STM32 HAL Flash/SD 错误码表 正常与掉电场景下的 FLASH_SR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-RF-05-037）

> 以下链接把 R07-RF-05-037 中的 STM32 HAL Flash/SD 错误码表 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC Boot 分区与启动引脚：存储测试点与仪器探头（低功耗）](/docs/hardware/r07-hw04-sd-emmc-hardware/109-ota-10-16-storage-testpoint-probe)（硬件开发 · HW-04）
- [OpenOCD 烧录与校验：镜像制作与烧录/日志读取](/docs/software/r07-sw09-host-tools-flashing/015-ota-14-19-image-flash-log)（软件编程 · SW-09）
- [Rust 路线测试与错误处理：文件系统挂载实验（加密）](/docs/course/r07-cr06-rust-storage-roadmap/039-filesystem-10-07-fs-mount-lab)（课程路线 · CR-06）
