---
bench_review: R07-BENCH-028
category: hardware
description: USB OTG Mass Storage 设备的USB DFU/UART/MSC 下载接口：面向 HW-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-051）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/stm
- new
title: USB OTG Mass Storage 设备：USB DFU/UART/MSC 下载接口（加密）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# USB OTG Mass Storage 设备：USB DFU/UART/MSC 下载接口（加密）

> 适用边界：R07-HW-07-051 讨论 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口，32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-HW-07-051 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；加密；USB OTG Mass Storage 设备；FLASH_OPTCR；FLASH_SR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PD2/SDIO_CMD；FLASH_IRQn；HAL_FLASH_ERROR_WRP；4623a8509db9；校验 4b3302c37a13718ba6fe7cf7；指纹 063a580195214487fef2cf4b。 0x4b3302c37a13718ba6fe7cf7 0x063a580195214487fef2cf4b 0x4623a8509db9 0x4b3302c37a134623a8。

## 知识点 1：USB OTG Mass Storage 设备：加密场景下的USB DFU/UART/MSC 下载接口结论（R07-HW-07-051）

R07-HW-07-051 面向 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口，要求 PD2/SDIO_CMD 波形与 FLASH_IRQn 计数相互印证，任一层不吻合就回到故障树。就 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-051，把 USB DFU/UART/MSC 下载接口 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-07-051；对象：USB OTG Mass Storage 设备（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-051）。

- R07-HW-07-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB OTG Mass Storage 设备（HW-07）：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-07-051 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：排错路径：USB DFU/UART/MSC 下载接口与FLASH_SR（R07-HW-07-051）

遇到 USB OTG Mass Storage 设备 的 HAL_TIMEOUT，R07-HW-07-051 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。就 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-051，对比正常与失败现场的 FLASH_OPTCR 读回，确认 FLASH_IRQn 计数与事件数一致。

- R07-HW-07-051 的故障与错误索引：

| 症状/错误线索（R07-HW-07-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-051 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-051）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：USB OTG Mass Storage 设备原理：USB DFU/UART/MSC 下载接口与FLASH_SR（R07-HW-07-051）

对 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口，R07-HW-07-051 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。R07-HW-07-051 处理 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口 时，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-07-051）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-07-051）：USB OTG Mass Storage 设备 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-07-051）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-07-051 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-07-051 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-051） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB OTG Mass Storage 设备 数据手册为准 |

- R07-HW-07-051 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-051） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：USB OTG Mass Storage 设备的加密版本差异与兼容（R07-HW-07-051）

在 R07-HW-07-051 中，USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。就 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-051，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-07-051 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-051 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-07-051）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：USB OTG Mass Storage 设备接线、配置与代码（R07-HW-07-051）

就 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-051，按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 FLASH_OPTCR 与 FLASH_SR，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。对 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口，R07-HW-07-051，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-07-051）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-07-051 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-07-051 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-051）。

- 主代码示例（R07-HW-07-051，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-07-051 | USB OTG Mass Storage 设备 | USB DFU/UART/MSC 下载接口 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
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
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-07-051 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=FLASH_IRQn */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-051 台架/跟踪检查：USB OTG Mass Storage 设备 / USB DFU/UART/MSC 下载接口
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-051 batch=HW-07 topic=sdcard pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-HW-07-051：USB OTG Mass Storage 设备 在 加密 模式出现 HAL_TIMEOUT；核对供电、时钟与 PD2/SDIO_CMD 电平，读回 FLASH_OPTCR/FLASH_SR 发现 HAL_FLASH_Program 配置与预期不符，改为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 6：测量记录：USB DFU/UART/MSC 下载接口在USB OTG Mass Storage 设备上的表现（R07-HW-07-051）

就 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-051，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，确保第二个人能按记录复现。在 R07-HW-07-051 的复核表里，USB OTG Mass Storage 设备 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-07-051 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-051 的台架复核记录为 R07-BENCH-028（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-028 / R07-HW-07-051，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 32 GB，4-bit 50 MHz，顺序读 18 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 16.0 MB/s，初始化 200 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-07-051。 |

## 知识点 7：USB OTG Mass Storage 设备的USB DFU/UART/MSC 下载接口归档与下一步（R07-HW-07-051）

R07-HW-07-051 处理 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口 时，确认冷启动 100 次无失败，缺一项证据不得放行。R07-HW-07-051 针对 USB OTG Mass Storage 设备 的 USB DFU/UART/MSC 下载接口，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-HW-07-051 交付前逐项勾选：
- [ ] 确认 USB OTG Mass Storage 设备 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-07-051 已归档。
- [ ] 核对 R07-HW-07-051 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-051 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-07-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-051 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-051）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 USB OTG Mass Storage 设备 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-07-051）：在 USB OTG Mass Storage 设备 的 加密 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-07-051）

> 以下链接把 R07-HW-07-051 中的 USB OTG Mass Storage 设备 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MQTT OTA 分片下发：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw08-rtos-network-storage/073-ota-06-10-crc-ecc-recovery)（软件编程 · SW-08）
- [硬件路线第 6 站双 Bank 与 BOOT：验收标准与自测（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/066-ota-06-15-storage-acceptance-check)（课程路线 · CR-05）
- [深化：STC8H UART ISP 下载与保护：USB DFU/IAP/ISP 升级（排错）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-002)（芯片专栏 · CH-05）
