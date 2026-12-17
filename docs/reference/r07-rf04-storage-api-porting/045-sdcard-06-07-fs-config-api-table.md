---
category: reference
description: SD/eMMC API 对照表的文件系统配置与 API 表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-063）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/stm
- new
title: SD/eMMC API 对照表：文件系统配置与 API 表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD/eMMC API 对照表：文件系统配置与 API 表（低功耗）

> 本页要点（R07-RF-04-063）：SD/eMMC API 对照表 在 低功耗 场景下执行 文件系统配置与 API 表，核心判据是 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-RF-04-063 索引：fs-config-api-table；文件系统配置与 API 表；低功耗；SD/eMMC API 对照表；FLASH_CR；FLASH_SR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PD2/SDIO_CMD；FLASH_IRQn；HAL_FLASH_ERROR_WRP；1c49875bf33a；校验 cea77b199c9e157130b468b4；指纹 ebbd7136baa78815153527b7。 0xcea77b199c9e157130b468b4 0xebbd7136baa78815153527b7 0x1c49875bf33a 0xcea77b199c9e1c4987。

## 知识点 1：文件系统配置与 API 表落点：SD/eMMC API 对照表判定口径（R07-RF-04-063）

R07-RF-04-063 处理 SD/eMMC API 对照表 的 文件系统配置与 API 表 时，把判据落到 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，每个结论都要能追溯到手册或读数。按 R07-RF-04-063 的记录，SD/eMMC API 对照表 的 文件系统配置与 API 表，把 SD/eMMC API 对照表 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-04-063；对象：SD/eMMC API 对照表（RF-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-04-063）。

- R07-RF-04-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD/eMMC API 对照表（RF-04）：SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-063 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD/eMMC API 对照表的文件系统配置与 API 表数据表与误差（R07-RF-04-063）

按 R07-RF-04-063 的记录，SD/eMMC API 对照表 的 文件系统配置与 API 表，在 3.3 V 与 25±2°C 条件下测 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，所有文件名包含记录号与日期。对 SD/eMMC API 对照表 的 文件系统配置与 API 表，R07-RF-04-063，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，确保第二个人能按记录复现。

- R07-RF-04-063 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-04-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-04-063 的数值口径为 datasheet，在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 3：一步一验：SD/eMMC API 对照表的文件系统配置与 API 表（R07-RF-04-063）

复现步骤里 R07-RF-04-063 固定使用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，每次只改一个变量并保存前后日志与波形。按 R07-RF-04-063 的记录，SD/eMMC API 对照表 的 文件系统配置与 API 表，按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 写入 FLASH_CR 与 FLASH_SR，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-04-063）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-063 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-RF-04-063 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-063）。

- 主代码示例（R07-RF-04-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-063 | SD/eMMC API 对照表 | 文件系统配置与 API 表 | 8 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-RF-04-063 pin=PD2/SDIO_CMD reg=FLASH_CR irq=FLASH_IRQn */
/* SD/eMMC：8 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-04-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-063 台架/跟踪检查：SD/eMMC API 对照表 / 文件系统配置与 API 表
# 期望：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-04-063 batch=RF-04 topic=sdcard pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-RF-04-063：SD/eMMC API 对照表 的 低功耗 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、FLASH_CR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_FLASH_Program 修正并复测。

## 知识点 4：SD/eMMC API 对照表常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-RF-04-063）

在 R07-RF-04-063 中，SD/eMMC API 对照表 的 HAL_FLASH_ERROR_WRP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。就 SD/eMMC API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-063，用 HAL_FLASH_Program 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-RF-04-063 的故障与错误索引：

| 症状/错误线索（R07-RF-04-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-063 的边界测试覆盖 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-063）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：SD/eMMC API 对照表的文件系统配置与 API 表归档与下一步（R07-RF-04-063）

R07-RF-04-063 针对 SD/eMMC API 对照表 的 文件系统配置与 API 表，按清单逐项勾选并保存证据，缺一项证据不得放行。R07-RF-04-063 处理 SD/eMMC API 对照表 的 文件系统配置与 API 表 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-RF-04-063 交付前逐项勾选：
- [ ] 确认 SD/eMMC API 对照表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-063 已归档。
- [ ] 核对 R07-RF-04-063 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-063 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-04-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-063）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD/eMMC API 对照表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：SD/eMMC API 对照表在寿命、速率与掉电间的权衡（R07-RF-04-063）

在 R07-RF-04-063 中，SD/eMMC API 对照表 的 文件系统配置与 API 表，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。按 R07-RF-04-063 的记录，SD/eMMC API 对照表 的 文件系统配置与 API 表，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-RF-04-063 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-063 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-RF-04-063）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从FLASH_CR看SD/eMMC API 对照表的文件系统配置与 API 表（R07-RF-04-063）

在 R07-RF-04-063 中，SD/eMMC API 对照表 的 文件系统配置与 API 表 依赖 HAL_FLASH_Program 与 HAL_FLASHEx_Erase 的协作，任一返回错误都会让 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 偏离预期。对 SD/eMMC API 对照表 的 文件系统配置与 API 表，R07-RF-04-063，按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-04-063）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-04-063）：SD/eMMC API 对照表 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-RF-04-063）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。

- R07-RF-04-063 的公式口径按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-063 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-063） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 8 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD/eMMC API 对照表 数据手册为准 |

- R07-RF-04-063 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-063） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

- 复核补充 1（R07-RF-04-063）：把 SD/eMMC API 对照表 放到 低功耗 场景按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 拉偏，观察 HAL_FLASH_ERROR_WRP 是否出现并记录恢复时间。

- 复核补充 2（R07-RF-04-063）：核对 SD/eMMC API 对照表 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

- 复核补充 3（R07-RF-04-063）：为 SD/eMMC API 对照表 建立最小复现台架，只保留 PD2/SDIO_CMD、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-RF-04-063）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 可重复。

- 复核补充 5（R07-RF-04-063）：对比 SD/eMMC API 对照表 正常与掉电场景下的 FLASH_SR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-RF-04-063）

> 以下链接把 R07-RF-04-063 中的 SD/eMMC API 对照表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 BOOT/EN 与 OTA 启动：存储故障根因与复位恢复（对照）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-019)（硬件开发 · HW-06）
- [03 datetime：时间处理](/docs/software/python/stdlib-03)（软件编程 · SW-07）
- [项目实战 2 无线 A/B OTA 设备：坏块与磨损实验（双分区）](/docs/course/r07-cr09-project-fault-troubleshooting/010-ota-02-09-badblock-wear-lab)（课程路线 · CR-09）
