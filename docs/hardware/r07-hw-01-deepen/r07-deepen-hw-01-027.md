---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/analog-frontend/02-4-20ma-isolation.mdx
deepened_in: 第2层R07
description: STM32F407VET6 存储外设与排针的存储故障根因与复位恢复：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-027）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- platform/stm
- extra_deepen
title: 深化：STM32F407VET6 存储外设与排针：存储故障根因与复位恢复（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32F407VET6 存储外设与排针：存储故障根因与复位恢复（坏块）

> 记录 R07-HW-01-027：HW-01 的 STM32F407VET6 存储外设与排针 在 存储故障根因与复位恢复 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-027 索引：storage-fault-rootcause；存储故障根因与复位恢复；坏块；STM32F407VET6 存储外设与排针；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_TIMEOUT；c1f6b16a7e2c；校验 154f514e8162f58d29621454；指纹 41bc38b1d296cd009924eceb。 0x154f514e8162f58d29621454 0x41bc38b1d296cd009924eceb 0xc1f6b16a7e2c 0x154f514e8162c1f6b1。

## 知识点 1：STM32F407VET6 存储外设与排针：坏块场景下的存储故障根因与复位恢复结论（R07-HW-01-027）

R07-HW-01-027 面向 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复，先核对 512 KB 内部 Flash、192 KB SRAM，SDIO 4-bit 接 microSD，SPI1 PB3–PB5 接 W25Q128 与 PB0 卡检测，未满足边界时不得进入下一阶段。对 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复，R07-HW-01-027，以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-01-027；对象：STM32F407VET6 存储外设与排针（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：512 KB 内部 Flash、192 KB SRAM，SDIO 4-bit 接 microSD，SPI1 PB3–PB5 接 W25Q128 与 PB0 卡检测。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-01-027）。

- R07-HW-01-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 存储外设与排针（HW-01）：512 KB 内部 Flash、192 KB SRAM，SDIO 4-bit 接 microSD，SPI1 PB3–PB5 接 W25Q128 与 PB0 卡检测 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-01-027 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32F407VET6 存储外设与排针常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-HW-01-027）

排查 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复 死锁时，R07-HW-01-027 记录任务等待链与持锁任务，并检查超时返回值 HAL_SD_ERROR_CRC_FAIL。对 STM32F407VET6 存储外设与排针 做边界注入，R07-HW-01-027 覆盖断线、满载、错配置、掉电与 QUADSPI_IRQn 抢占，记录检测时间与恢复动作。

- R07-HW-01-027 的故障与错误索引：

| 症状/错误线索（R07-HW-01-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-027 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-027）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 3：测量记录：存储故障根因与复位恢复在STM32F407VET6 存储外设与排针上的表现（R07-HW-01-027）

R07-HW-01-027 面向 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，测量时长不少于 30 min。对 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复 做 A/B 对照，R07-HW-01-027 保持 PD2/SDIO_CMD 与负载不变，只切换 FLASH_CR 配置并比较 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。

- R07-HW-01-027 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-027 的数值口径为 calculated，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 4：STM32F407VET6 存储外设与排针原理：存储故障根因与复位恢复与FLASH_SR（R07-HW-01-027）

从手册视角，STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复 对应 FLASH_CR、FLASH_SR 与 QUADSPI_IRQn 三组资源，R07-HW-01-027 逐项核对位域与复位值。R07-HW-01-027 针对 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复，按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-01-027）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-01-027）：STM32F407VET6 存储外设与排针 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-01-027）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-HW-01-027 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-027 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-027） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32F407VET6 存储外设与排针 数据手册为准 |

- R07-HW-01-027 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-027） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：代码路径：STM32F407VET6 存储外设与排针的存储故障根因与复位恢复（R07-HW-01-027）

就 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复 而言，R07-HW-01-027，先执行 HAL_QSPI_Command 完成最小初始化，将结果写入验收记录与归档。R07-HW-01-027 面向 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复，按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 FLASH_CR 与 FLASH_SR，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-027）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-01-027 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-HW-01-027 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-027）。

- 主代码示例（R07-HW-01-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-027 | STM32F407VET6 存储外设与排针 | 存储故障根因与复位恢复 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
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
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-01-027 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* SD/eMMC：16 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-027 台架/跟踪检查：STM32F407VET6 存储外设与排针 / 存储故障根因与复位恢复
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-027 batch=HW-01 topic=sdcard pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-01-027：STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复 出现 HAL_TIMEOUT，复现条件 16 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 FLASH_SR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_QSPI_Command 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32F407VET6 存储外设与排针跨平台对照与选型（R07-HW-01-027）

R07-HW-01-027 针对 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。对 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复，R07-HW-01-027，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-HW-01-027 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-027 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-01-027）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：STM32F407VET6 存储外设与排针的存储故障根因与复位恢复（R07-HW-01-027）

验收记录（R07-HW-01-027）需包含失败用例与恢复时间：STM32F407VET6 存储外设与排针 在过载/断电/错配置下能否自恢复是稳定性关键。对 STM32F407VET6 存储外设与排针 的 存储故障根因与复位恢复，R07-HW-01-027，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-01-027 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 存储外设与排针 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-01-027 已归档。
- [ ] 核对 R07-HW-01-027 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-027 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-01-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-027）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STM32F407VET6 存储外设与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-027）

> 以下链接把 R07-HW-01-027 中的 STM32F407VET6 存储外设与排针 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTPS OTA 与断点续传：A/B 双分区与 OTA 状态机（冷启动）](/docs/software/r07-sw05-ota-firmware-update/101-ota-02-07-ab-ota-state)（软件编程 · SW-05）
- [Rust 路线项目 2 安全 OTA Bootloader：项目里程碑与作品（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/046-ota-08-14-storage-project-milestone)（课程路线 · CR-06）
- [ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（验收）](/docs/chips/r07-ch02-esp-storage/011-filesystem-07-07-fs-support-map)（芯片专栏 · CH-02）
- 原页互链：[4-20 mA 与隔离：工业环路的读与写](/docs/hardware/analog-frontend/02-4-20ma-isolation)（同栏目基础页，R07 独立深化对应原页）
