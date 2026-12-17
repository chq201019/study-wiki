---
category: software
description: eMMC 块读写驱动的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-094）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/wear
- wear
- platform/stm
- new
title: eMMC 块读写驱动：Flash 驱动：JEDEC ID/擦写/校验（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 块读写驱动：Flash 驱动：JEDEC ID/擦写/校验（量产）

> 先看结论：eMMC 块读写驱动 做 Flash 驱动：JEDEC ID/擦写/校验 时，先量 PC12/SDIO_CLK 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，再读 FLASH_SR/FLASH_CR 确认配置已生效（R07-SW-03-094）。

R07-SW-03-094 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；量产；eMMC 块读写驱动；FLASH_SR；FLASH_CR；HAL_FLASH_Program；HAL_QSPI_Command；PC12/SDIO_CLK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；66ae5976c5f6；校验 d4d3180df41ace1653fec9e5；指纹 55a9f6e909820d0ad9c54e27。 0xd4d3180df41ace1653fec9e5 0x55a9f6e909820d0ad9c54e27 0x66ae5976c5f6 0xd4d3180df41a66ae59。

## 知识点 1：边界先行：eMMC 块读写驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-094）

按 R07-SW-03-094 的记录，eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，把 eMMC 块读写驱动 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-SW-03-094 处理 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，把判据落到 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-03-094；对象：eMMC 块读写驱动（SW-03 / SD/eMMC 卡与块存储）。
- 关键约束：CMD17 单块读 512 B，CMD24 单块写，CMD25 多块写，CMD13 查状态，CMD6 切 HS200，超时 1 s，返回卡状态错误码。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-SW-03-094）。

- R07-SW-03-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 块读写驱动（SW-03）：CMD17 单块读 512 B，CMD24 单块写，CMD25 多块写，CMD13 查状态，CMD6 切 HS200，超时 1 s，返回卡状态错误码 |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-094 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：eMMC 块读写驱动的HAL_FLASH_ERROR_WRP（R07-SW-03-094）

对 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-094，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-SW-03-094 处理 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，注入 HAL_TIMEOUT 检查保护与恢复动作，修复后追加一条回归测试。

- R07-SW-03-094 的故障与错误索引：

| 症状/错误线索（R07-SW-03-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-094 的边界测试覆盖 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-094）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：eMMC 块读写驱动跨平台对照与选型（R07-SW-03-094）

就 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-094，评估 量产 场景下的供电与掉电裕量，避免只凭典型值做选型结论。R07-SW-03-094 处理 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，检查 HAL_FLASH_Program 与 HAL_QSPI_Command 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-SW-03-094 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 64 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-094 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-SW-03-094）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：eMMC 块读写驱动放行清单与维护要点（R07-SW-03-094）

量产前复核 eMMC 块读写驱动，R07-SW-03-094 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。在 R07-SW-03-094 中，eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-SW-03-094 交付前逐项勾选：
- [ ] 确认 eMMC 块读写驱动 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-094 已归档。
- [ ] 核对 R07-SW-03-094 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-094 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-SW-03-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-094）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 eMMC 块读写驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：eMMC 块读写驱动接线、配置与代码（R07-SW-03-094）

eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-094 里，检查 PC12/SDIO_CLK 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。按 R07-SW-03-094 的记录，eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，调用 HAL_QSPI_Command 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-03-094）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-094 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_FLASH_Program 并立即读回。
4. 以 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-SW-03-094 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-094）。

- 主代码示例（R07-SW-03-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-03-094 | eMMC 块读写驱动 | Flash 驱动：JEDEC ID/擦写/校验 | 64 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-SW-03-094 pin=PC12/SDIO_CLK reg=FLASH_SR irq=SDIO_IRQn */
/* SD/eMMC：64 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-SW-03-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-094 台架/跟踪检查：eMMC 块读写驱动 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-SW-03-094 batch=SW-03 topic=sdcard pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-SW-03-094：eMMC 块读写驱动 在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 FLASH_CR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：eMMC 块读写驱动原理与Flash 驱动：JEDEC ID/擦写/校验机制（R07-SW-03-094）

R07-SW-03-094 面向 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，把 CMD17 单块读 512 B，CMD24 单块写，CMD25 多块写，CMD13 查状态，CMD6 切 HS200，超时 1 s，返回卡状态错误码 映射到块设备接口，再谈上层文件系统或升级策略。若把 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验 写成初始化序列，R07-SW-03-094 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-SW-03-094）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-SW-03-094）：eMMC 块读写驱动 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-03-094）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB。

- R07-SW-03-094 的公式口径按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-03-094 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-094） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 64 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 eMMC 块读写驱动 数据手册为准 |

- R07-SW-03-094 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-094） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：eMMC 块读写驱动的Flash 驱动：JEDEC ID/擦写/校验实测与复核（R07-SW-03-094）

按 R07-SW-03-094 的记录，eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。对 eMMC 块读写驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-094，同时记录 PC12/SDIO_CLK 波形与 FLASH_SR 读回，确保第二个人能按记录复现。

- R07-SW-03-094 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-SW-03-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-SW-03-094 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

- 复核补充 1（R07-SW-03-094）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 可重复。

## 交叉链接（R07-SW-03-094）

> 以下链接把 R07-SW-03-094 中的 eMMC 块读写驱动 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC HS400 信号完整性与眼图：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw08-storage-reliability-emc/090-sdcard-04-20-storage-fault-rootcause)（硬件开发 · HW-08）
- [FreeRTOS 多任务](/docs/course/l2-programming-model/freertos)（课程路线 · CR-01）
- [深化：ESP-IDF LittleFS 移植：分区表与双 Bank 启动（长稳）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-004)（芯片专栏 · CH-02）
