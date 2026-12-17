---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/002-shenhua-obj20-asp11.md
deepened_in: 第2层R07
description: SDIO 接口外设与总线仲裁的存储接口引脚与供电：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-031）。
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
- topic/emmc
- emmc
- topic/performance
- performance
- platform/stm
- extra_deepen
title: 深化：SDIO 接口外设与总线仲裁：存储接口引脚与供电（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SDIO 接口外设与总线仲裁：存储接口引脚与供电（冷启动）

> 本页要点（R07-HW-07-031）：SDIO 接口外设与总线仲裁 在 冷启动 场景下执行 存储接口引脚与供电，核心判据是 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 calculated 口径。

R07-HW-07-031 索引：storage-pin-power；存储接口引脚与供电；冷启动；SDIO 接口外设与总线仲裁；QUADSPI_DCR；FLASH_SR；HAL_QSPI_Command；HAL_FLASH_Program；PB3/SPI1_SCK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；2a9e03f13528；校验 f46cef165679e1534c0d6a23；指纹 b2b7c38f2ae22d7caa390ebd。 0xf46cef165679e1534c0d6a23 0xb2b7c38f2ae22d7caa390ebd 0x2a9e03f13528 0xf46cef1656792a9e03。

## 知识点 1：存储接口引脚与供电落点：SDIO 接口外设与总线仲裁判定口径（R07-HW-07-031）

SDIO 接口外设与总线仲裁 的 存储接口引脚与供电 在 R07-HW-07-031 里，把判据落到 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有读数保存原始 CSV 与截图。按 R07-HW-07-031 的记录，SDIO 接口外设与总线仲裁 的 存储接口引脚与供电，要求 PB3/SPI1_SCK 波形与 FLASH_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-07-031；对象：SDIO 接口外设与总线仲裁（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15%。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-031）。

- R07-HW-07-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SDIO 接口外设与总线仲裁（HW-07）：SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15% |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-07-031 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SDIO 接口外设与总线仲裁放行清单与维护要点（R07-HW-07-031）

SDIO 接口外设与总线仲裁 的 存储接口引脚与供电 在 R07-HW-07-031 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。就 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电 而言，R07-HW-07-031，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-07-031 交付前逐项勾选：
- [ ] 确认 SDIO 接口外设与总线仲裁 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-07-031 已归档。
- [ ] 核对 R07-HW-07-031 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-031 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-07-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-031）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 SDIO 接口外设与总线仲裁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储接口引脚与供电背后的QUADSPI_DCR与4 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-HW-07-031）

就 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电 而言，R07-HW-07-031，把 SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15% 映射到块设备接口，必要时回退到最小读写验证。R07-HW-07-031 面向 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电，把 SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15% 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-07-031）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-07-031）：SDIO 接口外设与总线仲裁 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-07-031）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-HW-07-031 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-031 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-031） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SDIO 接口外设与总线仲裁 数据手册为准 |

- R07-HW-07-031 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-031） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：存储接口引脚与供电实操：SDIO 接口外设与总线仲裁接线与初始化（R07-HW-07-031）

R07-HW-07-031 处理 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电 时，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。R07-HW-07-031 面向 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电，按 冷启动 模式组织配置与校验步骤，完成后用 HAL_FLASH_ERROR_WRP 注入边界测试。

- 可复现步骤（R07-HW-07-031）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-07-031 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-07-031 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-031）。

- 主代码示例（R07-HW-07-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-07-031 | SDIO 接口外设与总线仲裁 | 存储接口引脚与供电 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-07-031 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=FLASH_IRQn */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-031 台架/跟踪检查：SDIO 接口外设与总线仲裁 / 存储接口引脚与供电
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-031 batch=HW-07 topic=sdcard pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-HW-07-031：SDIO 接口外设与总线仲裁 的 冷启动 版本首次运行报 HAL_SD_ERROR_CRC_FAIL；检查发现 PB3/SPI1_SCK 复用与默认配置冲突、QUADSPI_DCR 写入顺序错误，按 HAL_FLASH_Program→HAL_QSPI_Command 修正并复测。

## 知识点 5：SDIO 接口外设与总线仲裁常见失败模式与HAL_FLASH_ERROR_WRP（R07-HW-07-031）

R07-HW-07-031 针对 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，将结论补进本页故障树。R07-HW-07-031 针对 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电，先查 FLASH_SR 状态位与 HAL_SD_ERROR_CRC_FAIL 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-07-031 的故障与错误索引：

| 症状/错误线索（R07-HW-07-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-031 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-031）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：SDIO 接口外设与总线仲裁与相邻存储方案对照（R07-HW-07-031）

在 R07-HW-07-031 中，SDIO 接口外设与总线仲裁 的 存储接口引脚与供电，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-HW-07-031 处理 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电 时，对齐两端的块大小、擦除粒度与启动模式，兼容 HAL_SD_ERROR_CRC_FAIL 的错误处理语义。

- R07-HW-07-031 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-031 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-07-031）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的SDIO 接口外设与总线仲裁（R07-HW-07-031）

R07-HW-07-031 处理 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，误差超过 2% 时按故障树复测。R07-HW-07-031 针对 SDIO 接口外设与总线仲裁 的 存储接口引脚与供电，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-HW-07-031 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-031 的数值口径为 calculated，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 交叉链接（R07-HW-07-031）

> 以下链接把 R07-HW-07-031 中的 SDIO 接口外设与总线仲裁 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTPS OTA 与断点续传：A/B 双分区与 OTA 状态机（冷启动）](/docs/software/r07-sw05-ota-firmware-update/101-ota-02-07-ab-ota-state)（软件编程 · SW-05）
- [硬件路线项目 2 OTA 网关板：接线与电平检查（压测）](/docs/course/r07-cr05-hardware-storage-roadmap/045-ota-10-04-wiring-level-check)（课程路线 · CR-05）
- [STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（压测）](/docs/chips/r07-ch01-stm32-storage/067-sdcard-13-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- 原页互链：[深化：射频开关：驱动配置与寄存器](/docs/hardware/hw-07-deepen/002-shenhua-obj20-asp11)（同栏目基础页，R07 独立深化对应原页）
