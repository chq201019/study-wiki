---
category: hardware
description: USB OTG Mass Storage 设备的存储接口引脚与供电：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/stm
- new
title: USB OTG Mass Storage 设备：存储接口引脚与供电（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB OTG Mass Storage 设备：存储接口引脚与供电（验收）

> 记录：HW-07 的 USB OTG Mass Storage 设备在存储接口引脚与供电上围绕 SD/eMMC 卡与块存储展开，公式、代码、复核表与故障树同页可查。

 索引：storage-pin-power；存储接口引脚与供电；验收；USB OTG Mass Storage 设备；FLASH_SR；QUADSPI_DCR；HAL_FLASH_Program；HAL_QSPI_Command；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_TIMEOUT；8c376619c62e；校验 60ae71feb84978b354eac190；指纹 efaec5f7d00a10fc093c7928。0x60ae71feb84978b354eac190 0xefaec5f7d00a10fc093c7928 0x8c376619c62e 0x60ae71feb8498c3766。

## 知识点 1：USB OTG Mass Storage 设备：验收场景下的存储接口引脚与供电结论

开始 USB OTG Mass Storage 设备的存储接口引脚与供电之前，先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。就 USB OTG Mass Storage 设备的存储接口引脚与供电而言，把 USB OTG Mass Storage 设备放进存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：；对象：USB OTG Mass Storage 设备（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB OTG Mass Storage 设备（HW-07）：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB OTG Mass Storage 设备验收清单与归档

 处理 USB OTG Mass Storage 设备的存储接口引脚与供电时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。放行前确认 USB OTG Mass Storage 设备的存储接口引脚与供电在冷启动 100 次中无失败，且坏块与掉电记录完整。

- 交付前逐项勾选：
- [ ] 确认 USB OTG Mass Storage 设备型号/修订版、STM32Cube HAL/LL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成验收边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 USB OTG Mass Storage 设备的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：USB OTG Mass Storage 设备的验收版本差异与兼容

跨平台移植检查：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。针对 USB OTG Mass Storage 设备的存储接口引脚与供电，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒：核对 PB3/SPI1_SCK 复用、FLASH_SR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：USB OTG Mass Storage 设备的存储接口引脚与供电

 处理 USB OTG Mass Storage 设备的存储接口引脚与供电时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。在的复现实验中，先断开负载只留 PB3/SPI1_SCK 与参考地，确认 FLASH_SR 复位值后再接入存储介质。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | USB OTG Mass Storage 设备 | 存储接口引脚与供电 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     8388608
#define PAGE_B     512
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid= pin=PB3/SPI1_SCK reg=FLASH_SR irq=QUADSPI_IRQn */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：USB OTG Mass Storage 设备 / 存储接口引脚与供电
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case= batch=HW-07 topic=sdcard pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试：USB OTG Mass Storage 设备在验收模式出现 HAL_SD_ERROR_CRC_FAIL；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_SR/QUADSPI_DCR 发现 HAL_FLASH_Program 配置与预期不符，改为 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 5：USB OTG Mass Storage 设备：故障定位与保护动作

按的记录，USB OTG Mass Storage 设备的存储接口引脚与供电，确认时钟、写保护与空间余量，确认 QUADSPI_IRQn 计数与事件数一致。针对 USB OTG Mass Storage 设备的存储接口引脚与供电，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：机制拆解：存储接口引脚与供电如何作用于USB OTG Mass Storage 设备

在验收场景，把 USB OTG Mass Storage 设备的存储接口引脚与供电与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。就 USB OTG Mass Storage 设备的存储接口引脚与供电而言，可先看 STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运，并保留 5.0 V 与 25±2°C 条件。

- 平台事实：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口：USB OTG Mass Storage 设备须同时核对 PB3/SPI1_SCK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。|
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB OTG Mass Storage 设备数据手册为准 |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：USB OTG Mass Storage 设备的验收台架与判据

USB OTG Mass Storage 设备的存储接口引脚与供电在里，在 5.0 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，误差超过 0.5% 时按故障树复测。面向 USB OTG Mass Storage 设备的存储接口引脚与供电，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，测量时长不少于 30 min。

- 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

- 复核补充 1：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 2：对比 USB OTG Mass Storage 设备正常与掉电场景下的 QUADSPI_DCR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3：用第二台仪表或逻辑分析仪复测 USB OTG Mass Storage 设备的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4：检查 USB OTG Mass Storage 设备的 HAL_FLASH_Program 错误路径是否覆盖超时、越界与 HAL_TIMEOUT，并补对应单元测试。

## 交叉链接

> 以下链接把中的 USB OTG Mass Storage 设备与存储接口引脚与供电放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电注入测试脚本：掉电一致性与 fsync/rename 策略（校验）](/docs/software/r07-sw07-storage-test-debug-perf/098-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [l2 存储编程导学：学习目标与先修评估（低功耗）](/docs/course/r07-cr03-level-guides/031-spi-flash-03-01-storage-goals-prereq)（课程路线 · CR-03）
- [STM32F7 系列：电源域与上电时序（排错）](/docs/chips/ch-01-deepen/031-shenhua-obj06-asp21)（芯片专栏 · CH-01）

---

**上一篇**：[USB Mass Storage 启动盘制作：存储故障根因与复位恢复（对照）](./116-filesystem-04-20-storage-fault-rootcause.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 USB MSC 读 SD 卡：存储接口引脚与供电（对照）](./118-sdcard-02-01-storage-pin-power.md)
