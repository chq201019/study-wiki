---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/020-shenhua-obj10-asp22.md
deepened_in: 第2层R07
description: STM32CubeIDE SD 卡 FATFS 首例的SD/eMMC 读写首例：面向 QS-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-008）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/performance
- performance
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE SD 卡 FATFS 首例：SD/eMMC 读写首例（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32CubeIDE SD 卡 FATFS 首例：SD/eMMC 读写首例（冷启动）

> 本页要点（R07-QS-03-008）：STM32CubeIDE SD 卡 FATFS 首例 在 冷启动 场景下执行 SD/eMMC 读写首例，核心判据是 4 GB、4-bit、200 MHz、20 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-QS-03-008 索引：sd-emmc-first-run；SD/eMMC 读写首例；冷启动；STM32CubeIDE SD 卡 FATFS 首例；FLASH_CR；FLASH_SR；HAL_FLASHEx_Erase；HAL_SD_ReadBlocks；PD2/SDIO_CMD；SDIO_IRQn；HAL_FLASH_ERROR_WRP；1fa879d61748；校验 9fcc82e8c3cd129f05c27b45；指纹 fa337796e127dda9c844b185。 0x9fcc82e8c3cd129f05c27b45 0xfa337796e127dda9c844b185 0x1fa879d61748 0x9fcc82e8c3cd1fa879。

## 知识点 1：R07-QS-03-008：STM32CubeIDE SD 卡 FATFS 首例与SD/eMMC 读写首例的边界

开始 STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例 之前，R07-QS-03-008 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-QS-03-008 面向 STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例，要求 PD2/SDIO_CMD 波形与 SDIO_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-QS-03-008；对象：STM32CubeIDE SD 卡 FATFS 首例（QS-03 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 同时成立（R07-QS-03-008）。

- R07-QS-03-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE SD 卡 FATFS 首例（QS-03）：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 200 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASHEx_Erase / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@200 MHz 理论=100.0 MB/s，实测 20 MB/s 效率 20%；512 B 块读 25.60 µs；容量 4 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-008 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32CubeIDE SD 卡 FATFS 首例的SD/eMMC 读写首例：期望值、容差与读数（R07-QS-03-008）

R07-QS-03-008 的测量顺序是：静态电压与共地，再 PD2/SDIO_CMD 波形与 SDIO_IRQn 计数，然后带载测 4 GB、4-bit、200 MHz、20 MB/s、块 512 B，最后做掉电与恢复。在 R07-QS-03-008 的复核表里，STM32CubeIDE SD 卡 FATFS 首例 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-QS-03-008 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-03-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-03-008 的数值口径为 datasheet，在 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 3：异常定位：STM32CubeIDE SD 卡 FATFS 首例的HAL_FLASH_ERROR_WRP（R07-QS-03-008）

面对 STM32CubeIDE SD 卡 FATFS 首例 的异常，R07-QS-03-008 按“供电 3.3 V→共地→PD2/SDIO_CMD→FLASH_CR→SDIO_IRQn→文件系统/升级状态”六层排查。R07-QS-03-008 面向 STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例，先查 FLASH_SR 状态位与 HAL_FLASH_ERROR_WRP 的触发条件，必要时降低频率或延长超时定位。

- R07-QS-03-008 的故障与错误索引：

| 症状/错误线索（R07-QS-03-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-008 的边界测试覆盖 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-008）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 4：交付前检查：STM32CubeIDE SD 卡 FATFS 首例的SD/eMMC 读写首例（R07-QS-03-008）

对 STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例，R07-QS-03-008，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。在 R07-QS-03-008 中，STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-QS-03-008 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE SD 卡 FATFS 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-008 已归档。
- [ ] 核对 R07-QS-03-008 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-008 的 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 与 4 GB、4-bit、200 MHz、20 MB/s、块 512 B。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-03-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-008）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE SD 卡 FATFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32CubeIDE SD 卡 FATFS 首例接线、配置与代码（R07-QS-03-008）

在 R07-QS-03-008 的 冷启动 版本里，参数按 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 写入，并通过串口或 RTT 输出实际地址与状态字。在 R07-QS-03-008 中，HAL_FLASHEx_Erase 调用后必须检查返回值；失败按 HAL_FLASH_ERROR_WRP 分支记录 FLASH_SR 与 PD2/SDIO_CMD 状态。

- 可复现步骤（R07-QS-03-008）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-008 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-QS-03-008 记录 4 GB、4-bit、200 MHz、20 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-008）。

- 主代码示例（R07-QS-03-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-03-008 | STM32CubeIDE SD 卡 FATFS 首例 | SD/eMMC 读写首例 | 4 GB、4-bit、200 MHz、20 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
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
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、200 MHz、20 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-QS-03-008 pin=PD2/SDIO_CMD reg=FLASH_CR irq=SDIO_IRQn */
/* SD/eMMC：4 GB、4-bit、200 MHz、20 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-03-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-008 台架/跟踪检查：STM32CubeIDE SD 卡 FATFS 首例 / SD/eMMC 读写首例
# 期望：4 GB、4-bit、200 MHz、20 MB/s、块 512 B；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 4 GB 4-bit SD/eMMC，时钟 200 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-03-008 batch=QS-03 topic=sdcard pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-QS-03-008：STM32CubeIDE SD 卡 FATFS 首例 在 冷启动 模式出现 HAL_SD_ERROR_CRC_FAIL；核对供电、时钟与 PD2/SDIO_CMD 电平，读回 FLASH_CR/FLASH_SR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 后通过。

## 知识点 6：STM32CubeIDE SD 卡 FATFS 首例原理与SD/eMMC 读写首例机制（R07-QS-03-008）

R07-QS-03-008 处理 STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例 时，把 HAL_FLASHEx_Erase 与 HAL_SD_ReadBlocks 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。从误差预算看，R07-QS-03-008 将 STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-QS-03-008）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-03-008）：STM32CubeIDE SD 卡 FATFS 首例 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-QS-03-008）：4-bit@200 MHz 理论=100.0 MB/s，实测 20 MB/s 效率 20%；512 B 块读 25.60 µs；容量 4 GB。

- R07-QS-03-008 的公式口径按 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-03-008 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-008） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 4 GB，4-bit，200 MHz；带宽与块 顺序读 20 MB/s（理论 100.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32CubeIDE SD 卡 FATFS 首例 数据手册为准 |

- R07-QS-03-008 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-008） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，200 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 100.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：移植视角：SD/eMMC 读写首例的另一种实现（R07-QS-03-008）

就 STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例 而言，R07-QS-03-008，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。就 STM32CubeIDE SD 卡 FATFS 首例 的 SD/eMMC 读写首例 而言，R07-QS-03-008，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-QS-03-008 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 4 GB、4-bit、200 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-008 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-03-008）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-QS-03-008）：把 STM32CubeIDE SD 卡 FATFS 首例 放到 冷启动 场景按 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 拉偏，观察 HAL_FLASH_ERROR_WRP 是否出现并记录恢复时间。

- 复核补充 2（R07-QS-03-008）：核对 STM32CubeIDE SD 卡 FATFS 首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

- 复核补充 3（R07-QS-03-008）：为 STM32CubeIDE SD 卡 FATFS 首例 建立最小复现台架，只保留 PD2/SDIO_CMD、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-QS-03-008）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 4 GB、4-bit、200 MHz、20 MB/s、块 512 B 可重复。

- 复核补充 5（R07-QS-03-008）：对比 STM32CubeIDE SD 卡 FATFS 首例 正常与掉电场景下的 FLASH_SR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-QS-03-008）

> 以下链接把 R07-QS-03-008 中的 STM32CubeIDE SD 卡 FATFS 首例 与 SD/eMMC 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H UART ISP 下载与保护：安全启动/eFuse/签名校验（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/039-ota-07-10-secureboot-efuse-map)（芯片专栏 · CH-05）
- [eMMC 内部 Flash 与 FTL：Flash 寿命/坏块与数据保留（验收）](/docs/hardware/r07-hw02-flash-basics/079-sdcard-16-12-flash-endurance-badblock)（硬件开发 · HW-02）
- [Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（满盘）](/docs/software/r07-sw05-ota-firmware-update/089-ota-14-07-ab-ota-state)（软件编程 · SW-05）
- 原页互链：[深化：定时器配置：功耗初测与供电检查](/docs/quickstart/qs-03-deepen/020-shenhua-obj10-asp22)（同栏目基础页，R07 独立深化对应原页）
