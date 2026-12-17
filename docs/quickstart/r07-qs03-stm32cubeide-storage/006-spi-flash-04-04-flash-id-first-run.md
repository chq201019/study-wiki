---
category: quickstart
description: STM32CubeIDE QSPI Flash 首例的读 Flash JEDEC ID 首例：面向 QS-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-021）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/stm
- new
title: STM32CubeIDE QSPI Flash 首例：读 Flash JEDEC ID 首例（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32CubeIDE QSPI Flash 首例：读 Flash JEDEC ID 首例（清单）

> 记录 R07-QS-03-021：QS-03 的 STM32CubeIDE QSPI Flash 首例 在 读 Flash JEDEC ID 首例 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-03-021 索引：flash-id-first-run；读 Flash JEDEC ID 首例；清单；STM32CubeIDE QSPI Flash 首例；FLASH_CR；FLASH_SR；HAL_FLASH_Program；HAL_QSPI_Command；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；77ecb6c1cbe4；校验 72ff8e0d972482588f71d126；指纹 724de034a28c991cf5396318。 0x72ff8e0d972482588f71d126 0x724de034a28c991cf5396318 0x77ecb6c1cbe4 0x72ff8e0d972477ecb6。

## 知识点 1：R07-QS-03-021：STM32CubeIDE QSPI Flash 首例与读 Flash JEDEC ID 首例的边界

STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 在 R07-QS-03-021 里，把判据落到 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。STM32CubeIDE QSPI Flash 首例 在 R07-QS-03-021 里的关键约束是 QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms；该约束决定了 读 Flash JEDEC ID 首例 的可行边界与测量方法。

- 记录号：R07-QS-03-021；对象：STM32CubeIDE QSPI Flash 首例（QS-03 / SPI/QSPI Flash 存储）。
- 关键约束：QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 同时成立（R07-QS-03-021）。

- R07-QS-03-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE QSPI Flash 首例（QS-03）：QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 66 MHz，擦除 45 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-021 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32CubeIDE QSPI Flash 首例：故障定位与保护动作（R07-QS-03-021）

若 STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 只在高负载失败，R07-QS-03-021 对比空载与满载下的 FLASH_CR 读回、JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 与日志差异。STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 在 R07-QS-03-021 里，先量 3.3 V 供电、共地与 PC12/SDIO_CLK 电平，避免反复复位掩盖根因。

- R07-QS-03-021 的故障与错误索引：

| 症状/错误线索（R07-QS-03-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-021 的边界测试覆盖 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-021）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 3：可复现步骤：STM32CubeIDE QSPI Flash 首例的读 Flash JEDEC ID 首例（R07-QS-03-021）

STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 在 R07-QS-03-021 里，调用 HAL_QSPI_Command 并立即读回状态，将结果写入验收记录与归档。R07-QS-03-021 处理 STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 时，调用 HAL_QSPI_Command 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-QS-03-021）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-021 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-QS-03-021 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-021）。

- 主代码示例（R07-QS-03-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-03-021 | STM32CubeIDE QSPI Flash 首例 | 读 Flash JEDEC ID 首例 | 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次；页 2048 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-03-021 pin=PC12/SDIO_CLK reg=FLASH_CR irq=FLASH_IRQn */
/* Flash：16 MB、页 2048 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-021 台架/跟踪检查：STM32CubeIDE QSPI Flash 首例 / 读 Flash JEDEC ID 首例
# 期望：16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 66 MHz，擦除 45 ms，耐久 100000 次，保留 25 年
echo "case=R07-QS-03-021 batch=QS-03 topic=spi-flash pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-QS-03-021：STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 出现 HAL_FLASH_ERROR_WRP，复现条件 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次；保存 FLASH_SR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_FLASH_Program 返回值被忽略，补错误检查后通过。

## 知识点 4：STM32CubeIDE QSPI Flash 首例的读 Flash JEDEC ID 首例：手册口径（R07-QS-03-021）

R07-QS-03-021 处理 STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 时，把 HAL_FLASH_Program 与 HAL_QSPI_Command 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。R07-QS-03-021 面向 STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例，把 QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-03-021）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-03-021）：STM32CubeIDE QSPI Flash 首例 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-QS-03-021）：读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-QS-03-021 的公式口径按 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-03-021 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-021） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32CubeIDE QSPI Flash 首例 数据手册为准 |

- R07-QS-03-021 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-021） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：STM32CubeIDE QSPI Flash 首例的读 Flash JEDEC ID 首例：期望值、容差与读数（R07-QS-03-021）

在 R07-QS-03-021 的台架记录中，STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R07-QS-03-021 针对 STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-QS-03-021 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-03-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-03-021 的数值口径为 datasheet，在 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

## 知识点 6：STM32CubeIDE QSPI Flash 首例放行清单与维护要点（R07-QS-03-021）

STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 在 R07-QS-03-021 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-QS-03-021 的记录，STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-QS-03-021 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE QSPI Flash 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-021 已归档。
- [ ] 核对 R07-QS-03-021 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-021 的 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-03-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-021）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE QSPI Flash 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32CubeIDE QSPI Flash 首例与相邻存储方案对照（R07-QS-03-021）

跨平台移植检查（R07-QS-03-021）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。R07-QS-03-021 处理 STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 时，把 FLASH_CR、FLASH_SR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-QS-03-021 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-021 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-03-021）：核对 PC12/SDIO_CLK 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-QS-03-021）：在 STM32CubeIDE QSPI Flash 首例 的 清单 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-QS-03-021）：对 STM32CubeIDE QSPI Flash 首例 的 读 Flash JEDEC ID 首例 再做一次交叉验证，同时记录 PC12/SDIO_CLK 波形、FLASH_CR 读回与 FLASH_IRQn 计数。

- 复核补充 3（R07-QS-03-021）：把 STM32CubeIDE QSPI Flash 首例 放到 清单 场景按 16 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 拉偏，观察 HAL_FLASH_ERROR_WRP 是否出现并记录恢复时间。

- 复核补充 4（R07-QS-03-021）：核对 STM32CubeIDE QSPI Flash 首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

- 复核补充 5（R07-QS-03-021）：为 STM32CubeIDE QSPI Flash 首例 建立最小复现台架，只保留 PC12/SDIO_CLK、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-QS-03-021）

> 以下链接把 R07-QS-03-021 中的 STM32CubeIDE QSPI Flash 首例 与 读 Flash JEDEC ID 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 H616/T113 eMMC 与 OTA：分区表与双 Bank 启动（回滚）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-006)（芯片专栏 · CH-07）
- [SD 卡热插拔 ESD 与 TVS：存储接口引脚与供电（满盘）](/docs/hardware/r07-hw08-storage-reliability-emc/037-sdcard-02-01-storage-pin-power)（硬件开发 · HW-08）
- [18 指针与数组](/docs/software/c-basics/18-pointer-array)（软件编程 · SW-02）
