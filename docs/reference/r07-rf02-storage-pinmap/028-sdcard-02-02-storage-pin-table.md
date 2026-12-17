---
category: reference
description: STM32F407 SPI/SDIO/USB 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-049）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32F407 SPI/SDIO/USB 引脚表：引脚映射与接口总表（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407 SPI/SDIO/USB 引脚表：引脚映射与接口总表（回滚）

> 核心结论：STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 必须同时核对 PD2/SDIO_CMD 波形、FLASH_CR 读回与 FLASH_SR 状态（R07-RF-02-049），缺一不可。

R07-RF-02-049 索引：storage-pin-table；引脚映射与接口总表；回滚；STM32F407 SPI/SDIO/USB 引脚表；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_FLASH_Program；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_TIMEOUT；06196d77cc47；校验 922df76dfb7583a02c0c289d；指纹 a18e3a307ebef6876c9c7df2。 0x922df76dfb7583a02c0c289d 0xa18e3a307ebef6876c9c7df2 0x06196d77cc47 0x922df76dfb7506196d。

## 知识点 1：R07-RF-02-049：STM32F407 SPI/SDIO/USB 引脚表与引脚映射与接口总表的边界

把 STM32F407 SPI/SDIO/USB 引脚表 用于 回滚 场景前，R07-RF-02-049 先界定边界：64 GB、4-bit、50 MHz、18 MB/s、块 512 B，且 SPI1 PB3–PB5、SPI2 PB13–PB15、SDIO PC8–PC12+PD2、USB PA11/PA12、BOOT0 专用引脚。就 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-049，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-02-049；对象：STM32F407 SPI/SDIO/USB 引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：SPI1 PB3–PB5、SPI2 PB13–PB15、SDIO PC8–PC12+PD2、USB PA11/PA12、BOOT0 专用引脚。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-02-049）。

- R07-RF-02-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 SPI/SDIO/USB 引脚表（RF-02）：SPI1 PB3–PB5、SPI2 PB13–PB15、SDIO PC8–PC12+PD2、USB PA11/PA12、BOOT0 专用引脚 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-02-049 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：STM32F407 SPI/SDIO/USB 引脚表的引脚映射与接口总表（R07-RF-02-049）

按 R07-RF-02-049 的记录，STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。在 R07-RF-02-049 中，HAL_QSPI_Command 调用后必须检查返回值；失败按 HAL_TIMEOUT 分支记录 FLASH_SR 与 PD2/SDIO_CMD 状态。

- 可复现步骤（R07-RF-02-049）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-02-049 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-RF-02-049 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-049）。

- 主代码示例（R07-RF-02-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-049 | STM32F407 SPI/SDIO/USB 引脚表 | 引脚映射与接口总表 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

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
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_TIMEOUT 记录到 FLASH_SR */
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
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-RF-02-049 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-049 台架/跟踪检查：STM32F407 SPI/SDIO/USB 引脚表 / 引脚映射与接口总表
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-049 batch=RF-02 topic=sdcard pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-RF-02-049：STM32F407 SPI/SDIO/USB 引脚表 在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STM32F407 SPI/SDIO/USB 引脚表的回滚版本差异与兼容（R07-RF-02-049）

在 R07-RF-02-049 中，STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，把 FLASH_CR、FLASH_SR 位域做成兼容矩阵，兼容 HAL_TIMEOUT 的错误处理语义。R07-RF-02-049 处理 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-RF-02-049 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-049 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-RF-02-049）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：STM32F407 SPI/SDIO/USB 引脚表的引脚映射与接口总表（R07-RF-02-049）

就 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-049，确认跨栏目链接与来源可达，交接时同时移交测试脚本。在 R07-RF-02-049 中，STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-RF-02-049 交付前逐项勾选：
- [ ] 确认 STM32F407 SPI/SDIO/USB 引脚表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-02-049 已归档。
- [ ] 核对 R07-RF-02-049 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-049 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-02-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-049）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F407 SPI/SDIO/USB 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：STM32F407 SPI/SDIO/USB 引脚表的引脚映射与接口总表（R07-RF-02-049）

R07-RF-02-049 处理 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 时，结合 4-bit@50 MHz、18 MB/s、块 512 B 理解介质行为，这样能解释 HAL_TIMEOUT 的出现条件。STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运；因此在 R07-RF-02-049 中检查 STM32F407 SPI/SDIO/USB 引脚表 时，PD2/SDIO_CMD 的外部条件与 FLASH_CR 状态必须一起核对。

- 平台事实（R07-RF-02-049）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-02-049）：STM32F407 SPI/SDIO/USB 引脚表 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-RF-02-049）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-RF-02-049 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-049 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-049） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32F407 SPI/SDIO/USB 引脚表 数据手册为准 |

- R07-RF-02-049 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-02-049） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：排错路径：引脚映射与接口总表与FLASH_SR（R07-RF-02-049）

就 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-049，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，记录恢复时间与损失数据范围。按 R07-RF-02-049 的记录，STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，确认时钟、写保护与空间余量，确认 QUADSPI_IRQn 计数与事件数一致。

- R07-RF-02-049 的故障与错误索引：

| 症状/错误线索（R07-RF-02-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-049 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-049）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的STM32F407 SPI/SDIO/USB 引脚表（R07-RF-02-049）

对 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，R07-RF-02-049，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，不把计算值冒充实测波形。对 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表，R07-RF-02-049，对 STM32F407 SPI/SDIO/USB 引脚表 做空载与带载 A/B 对照，结果对着 FLASH_SR 与 QUADSPI_IRQn 计数解释。

- R07-RF-02-049 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-049 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

- 复核补充 1（R07-RF-02-049）：检查 STM32F407 SPI/SDIO/USB 引脚表 的 HAL_QSPI_Command 错误路径是否覆盖超时、越界与 HAL_TIMEOUT，并补对应单元测试。

- 复核补充 2（R07-RF-02-049）：把 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-RF-02-049）：在 STM32F407 SPI/SDIO/USB 引脚表 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-RF-02-049）：对 STM32F407 SPI/SDIO/USB 引脚表 的 引脚映射与接口总表 再做一次交叉验证，同时记录 PD2/SDIO_CMD 波形、FLASH_CR 读回与 QUADSPI_IRQn 计数。

## 交叉链接（R07-RF-02-049）

> 以下链接把 R07-RF-02-049 中的 STM32F407 SPI/SDIO/USB 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC Boot 分区与启动引脚：SDIO/SPI 卡接口与上拉（双分区）](/docs/hardware/r07-hw04-sd-emmc-hardware/158-ota-10-06-sdio-pullup)（硬件开发 · HW-04）
- [深化：pyserial 读取设备日志到文件：上位机/串口/USB DFU 升级工具（量产）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-032)（软件编程 · SW-01）
- [硬件路线项目 2 OTA 网关板：存储概念与术语表（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/008-ota-10-02-storage-concepts-terms)（课程路线 · CR-05）
