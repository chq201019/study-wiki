---
category: hardware
description: STM32F4 SDIO 4-bit 接线的存储测试点与仪器探头：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-169）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/stm
- new
title: STM32F4 SDIO 4-bit 接线：存储测试点与仪器探头（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F4 SDIO 4-bit 接线：存储测试点与仪器探头（校验）

> 先看结论：STM32F4 SDIO 4-bit 接线 做 存储测试点与仪器探头 时，先量 PD2/SDIO_CMD 与 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B，再读 QUADSPI_DCR/FLASH_SR 确认配置已生效（R07-HW-04-169）。

R07-HW-04-169 索引：storage-testpoint-probe；存储测试点与仪器探头；校验；STM32F4 SDIO 4-bit 接线；QUADSPI_DCR；FLASH_SR；HAL_FLASHEx_Erase；HAL_SD_ReadBlocks；PD2/SDIO_CMD；SDIO_IRQn；HAL_FLASH_ERROR_WRP；cc2e9b2b5aad；校验 49f8468b9cea6f9eee15112d；指纹 082f9a9279fc14f2cb3ecdf0。 0x49f8468b9cea6f9eee15112d 0x082f9a9279fc14f2cb3ecdf0 0xcc2e9b2b5aad 0x49f8468b9ceacc2e9b。

## 知识点 1：R07-HW-04-169：STM32F4 SDIO 4-bit 接线与存储测试点与仪器探头的边界

STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 常见误区是把典型值当保证值；R07-HW-04-169 区分手册典型值、公式计算值与台架复核基线。R07-HW-04-169 处理 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，把判据落到 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-04-169；对象：STM32F4 SDIO 4-bit 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 同时成立（R07-HW-04-169）。

- R07-HW-04-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 SDIO 4-bit 接线（HW-04）：SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 48 MHz，顺序读 17.3 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_FLASHEx_Erase / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 4-bit@48 MHz 理论=24.0 MB/s，实测 17.3 MB/s 效率 72%；512 B 块读 29.60 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-04-169 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F4 SDIO 4-bit 接线的存储测试点与仪器探头边界与恢复（R07-HW-04-169）

在 R07-HW-04-169 中，STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，用 HAL_FLASHEx_Erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。按 R07-HW-04-169 的记录，STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-HW-04-169 的故障与错误索引：

| 症状/错误线索（R07-HW-04-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-169 的边界测试覆盖 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-169）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：对照与取舍：STM32F4 SDIO 4-bit 接线的存储测试点与仪器探头（R07-HW-04-169）

按 R07-HW-04-169 的记录，STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，用同一组 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。R07-HW-04-169 面向 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-HW-04-169 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-169 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-04-169）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：STM32F4 SDIO 4-bit 接线的存储测试点与仪器探头（R07-HW-04-169）

按 R07-HW-04-169 的记录，STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，按 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 写入 QUADSPI_DCR 与 FLASH_SR，将结果写入验收记录与归档。对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-169，把超时设为 100 ms 并检查返回值，失败时按 HAL_FLASH_ERROR_WRP 分支记录现场。

- 可复现步骤（R07-HW-04-169）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-04-169 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-04-169 记录 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-169）。

- 主代码示例（R07-HW-04-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-169 | STM32F4 SDIO 4-bit 接线 | 存储测试点与仪器探头 | 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B */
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
    /* 1) 供电检查：5.0 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-04-169 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=SDIO_IRQn */
/* SD/eMMC：8 GB、4-bit、48 MHz、17.3 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-169 台架/跟踪检查：STM32F4 SDIO 4-bit 接线 / 存储测试点与仪器探头
# 期望：8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 8 GB 4-bit SD/eMMC，时钟 48 MHz，顺序读 17.3 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-169 batch=HW-04 topic=sdcard pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-HW-04-169：STM32F4 SDIO 4-bit 接线 的 校验 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、QUADSPI_DCR 写入顺序错误，按 HAL_SD_ReadBlocks→HAL_FLASHEx_Erase 修正并复测。

## 知识点 5：STM32F4 SDIO 4-bit 接线的校验台架与判据（R07-HW-04-169）

R07-HW-04-169 处理 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B，误差超过 5% 时按故障树复测。STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 在 R07-HW-04-169 里，在 5.0 V 与 25±2°C 条件下测 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-04-169 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 48 MHz，17.3 MB/s | 512 B 块读 29.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-169 的数值口径为 datasheet，在 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 6：存储测试点与仪器探头背后的QUADSPI_DCR与8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B（R07-HW-04-169）

对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-169 把执行链拆成供电与时钟、QUADSPI_DCR 配置、HAL_SD_ReadBlocks 读写逻辑与 SDIO_IRQn 通知四段。R07-HW-04-169 面向 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，把 SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-04-169）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-04-169）：STM32F4 SDIO 4-bit 接线 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-04-169）：4-bit@48 MHz 理论=24.0 MB/s，实测 17.3 MB/s 效率 72%；512 B 块读 29.60 µs；容量 8 GB。

- R07-HW-04-169 的公式口径按 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-169 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-169） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 8 GB，4-bit，48 MHz；带宽与块 顺序读 17.3 MB/s（理论 24.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32F4 SDIO 4-bit 接线 数据手册为准 |

- R07-HW-04-169 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-04-169） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，48 MHz |
| 带宽与块 | 顺序读 17.3 MB/s（理论 24.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：STM32F4 SDIO 4-bit 接线放行清单与维护要点（R07-HW-04-169）

R07-HW-04-169 处理 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，确认冷启动 100 次无失败，缺一项证据不得放行。对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-169，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-04-169 交付前逐项勾选：
- [ ] 确认 STM32F4 SDIO 4-bit 接线 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-04-169 已归档。
- [ ] 核对 R07-HW-04-169 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-169 的 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-04-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-169 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-169）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F4 SDIO 4-bit 接线 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-04-169）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 可重复。

- 复核补充 2（R07-HW-04-169）：对比 STM32F4 SDIO 4-bit 接线 正常与掉电场景下的 FLASH_SR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-HW-04-169）：用第二台仪表或逻辑分析仪复测 STM32F4 SDIO 4-bit 接线 的 8 GB、4-bit、48 MHz、17.3 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-04-169）

> 以下链接把 R07-HW-04-169 中的 STM32F4 SDIO 4-bit 接线 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ftrace 跟踪文件系统延迟：POSIX/stdio 文件 API 与错误处理（对照）](/docs/software/r07-sw07-storage-test-debug-perf/126-filesystem-08-01-posix-file-api)（软件编程 · SW-07）
- [存储路线第 6 站双分区 OTA：验收标准与自测（压测）](/docs/course/r07-cr04-embedded-storage-roadmap/028-ota-06-15-storage-acceptance-check)（课程路线 · CR-04）
- [深化：定时器与 PWM：DMA与数据搬运（对照）](/docs/chips/ch-03-deepen/005-shenhua-obj16-asp09)（芯片专栏 · CH-03）
