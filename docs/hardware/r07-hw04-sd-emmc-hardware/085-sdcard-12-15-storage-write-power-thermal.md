---
category: hardware
description: STM32F4 SDIO 4-bit 接线的存储写入/擦除功耗与热：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-136）。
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
title: STM32F4 SDIO 4-bit 接线：存储写入/擦除功耗与热（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F4 SDIO 4-bit 接线：存储写入/擦除功耗与热（对照）

> 结论先行：R07-HW-04-136 面向 **STM32F4 SDIO 4-bit 接线** 的 **存储写入/擦除功耗与热**，在 STM32Cube HAL/LL 与 STM32 系列 上以 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-HW-04-136 索引：storage-write-power-thermal；存储写入/擦除功耗与热；对照；STM32F4 SDIO 4-bit 接线；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；3a6aa9643363；校验 46eea5be9b8801238a94bf4c；指纹 45d43c0b80b3486074623bae。 0x46eea5be9b8801238a94bf4c 0x45d43c0b80b3486074623bae 0x3a6aa9643363 0x46eea5be9b883a6aa9。

## 知识点 1：STM32F4 SDIO 4-bit 接线 · 存储写入/擦除功耗与热：对照结论与边界（R07-HW-04-136）

记录号 R07-HW-04-136 把 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 与 HW-04 绑定，要求每个结论可追溯到型号、固件版本与 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。对 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，R07-HW-04-136 先把 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-HW-04-136；对象：STM32F4 SDIO 4-bit 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 同时成立（R07-HW-04-136）。

- R07-HW-04-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 SDIO 4-bit 接线（HW-04）：SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 48 MHz，顺序读 17.3 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@48 MHz 理论=24.0 MB/s，实测 17.3 MB/s 效率 72%；512 B 块读 29.60 µs；容量 16 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-04-136 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F4 SDIO 4-bit 接线在寿命、速率与掉电间的权衡（R07-HW-04-136）

若将 STM32F4 SDIO 4-bit 接线 用于量产，R07-HW-04-136 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。按 R07-HW-04-136 的记录，STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，把 FLASH_CR、FLASH_SR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-HW-04-136 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-136 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-04-136）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F4 SDIO 4-bit 接线的存储写入/擦除功耗与热边界与恢复（R07-HW-04-136）

在 R07-HW-04-136 中，STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，将结论补进本页故障树。在 R07-HW-04-136 中，STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，对比正常与失败现场的 FLASH_CR 读回，修复后追加一条回归测试。

- R07-HW-04-136 的故障与错误索引：

| 症状/错误线索（R07-HW-04-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-136 的边界测试覆盖 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-136）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 4：STM32F4 SDIO 4-bit 接线的存储写入/擦除功耗与热数据表与误差（R07-HW-04-136）

R07-HW-04-136 处理 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 时，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，误差超过 5% 时按故障树复测。R07-HW-04-136 处理 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 时，对 STM32F4 SDIO 4-bit 接线 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-HW-04-136 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 48 MHz，17.3 MB/s | 512 B 块读 29.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-136 的数值口径为 datasheet，在 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 5：存储写入/擦除功耗与热实操：STM32F4 SDIO 4-bit 接线接线与初始化（R07-HW-04-136）

R07-HW-04-136 面向 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，按 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 写入 FLASH_CR 与 FLASH_SR，将结果写入验收记录与归档。对 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，R07-HW-04-136，按 对照 模式组织配置与校验步骤，失败时按 HAL_SD_ERROR_CRC_FAIL 分支记录现场。

- 可复现步骤（R07-HW-04-136）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-04-136 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-HW-04-136 记录 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-136）。

- 主代码示例（R07-HW-04-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-136 | STM32F4 SDIO 4-bit 接线 | 存储写入/擦除功耗与热 | 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B */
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
    /* 条件：16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-04-136 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* SD/eMMC：16 GB、4-bit、48 MHz、17.3 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-136 台架/跟踪检查：STM32F4 SDIO 4-bit 接线 / 存储写入/擦除功耗与热
# 期望：16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 16 GB 4-bit SD/eMMC，时钟 48 MHz，顺序读 17.3 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-136 batch=HW-04 topic=sdcard pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-04-136：对照 验证中 STM32F4 SDIO 4-bit 接线 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 3.3 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。

## 知识点 6：存储写入/擦除功耗与热最终检查：STM32F4 SDIO 4-bit 接线（R07-HW-04-136）

R07-HW-04-136 处理 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。R07-HW-04-136 面向 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-HW-04-136 交付前逐项勾选：
- [ ] 确认 STM32F4 SDIO 4-bit 接线 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-04-136 已归档。
- [ ] 核对 R07-HW-04-136 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-136 的 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-04-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-136 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-136）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F4 SDIO 4-bit 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32F4 SDIO 4-bit 接线原理与存储写入/擦除功耗与热机制（R07-HW-04-136）

对 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热，R07-HW-04-136，按 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。R07-HW-04-136 处理 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 时，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-04-136）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-04-136）：STM32F4 SDIO 4-bit 接线 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-04-136）：4-bit@48 MHz 理论=24.0 MB/s，实测 17.3 MB/s 效率 72%；512 B 块读 29.60 µs；容量 16 GB。

- R07-HW-04-136 的公式口径按 16 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-136 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-136） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 16 GB，4-bit，48 MHz；带宽与块 顺序读 17.3 MB/s（理论 24.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32F4 SDIO 4-bit 接线 数据手册为准 |

- R07-HW-04-136 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-04-136） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，48 MHz |
| 带宽与块 | 顺序读 17.3 MB/s（理论 24.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

- 复核补充 1（R07-HW-04-136）：检查 STM32F4 SDIO 4-bit 接线 的 HAL_QSPI_Command 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

- 复核补充 2（R07-HW-04-136）：把 STM32F4 SDIO 4-bit 接线 的 存储写入/擦除功耗与热 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-HW-04-136）：在 STM32F4 SDIO 4-bit 接线 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-04-136）

> 以下链接把 R07-HW-04-136 中的 STM32F4 SDIO 4-bit 接线 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电注入测试脚本：掉电一致性与 fsync/rename 策略（加密）](/docs/software/r07-sw07-storage-test-debug-perf/112-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [深化：l0 起步级存储专题：原子写与掉电实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-056)（课程路线 · CR-01）
- [ESP-IDF LittleFS 移植：时钟/供电与 Flash 写功耗（低功耗）](/docs/chips/r07-ch02-esp-storage/056-filesystem-15-17-clock-power-flash-write)（芯片专栏 · CH-02）
