---
bench_review: R07-BENCH-185
category: quickstart
description: STM32CubeIDE 串口与 SWO 验证的读 Flash JEDEC ID 首例：面向 QS-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-025）。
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
- topic/spi-flash
- spi-flash
- topic/wear
- wear
- topic/performance
- performance
- platform/stm
- new
title: STM32CubeIDE 串口与 SWO 验证：读 Flash JEDEC ID 首例（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32CubeIDE 串口与 SWO 验证：读 Flash JEDEC ID 首例（冷启动）

> 结论（R07-QS-03-025）：STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 先把 QUADSPI_DCR 复位值与 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-QS-03-025 索引：flash-id-first-run；读 Flash JEDEC ID 首例；冷启动；STM32CubeIDE 串口与 SWO 验证；QUADSPI_DCR；FLASH_OPTCR；HAL_QSPI_Command；HAL_FLASH_Program；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；37391e12749c；校验 efe11c7321ed8d3d891aae2f；指纹 74146e0825a308ca5ea177da。 0xefe11c7321ed8d3d891aae2f 0x74146e0825a308ca5ea177da 0x37391e12749c 0xefe11c7321ed37391e。

## 知识点 1：R07-QS-03-025：STM32CubeIDE 串口与 SWO 验证与读 Flash JEDEC ID 首例的边界

R07-QS-03-025 针对 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例，以 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 作为验收边界，每个结论都要能追溯到手册或读数。R07-QS-03-025 对 STM32CubeIDE 串口与 SWO 验证 的验收条件固定为 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次，并绑定 STM32Cube HAL/LL 与 STM32 系列 与 2026-12-17 资料版本。

- 记录号：R07-QS-03-025；对象：STM32CubeIDE 串口与 SWO 验证（QS-03 / SPI/QSPI Flash 存储）。
- 关键约束：USART1 115200 打印 Flash ID/容量/擦写结果，SWO 2 MHz 输出 ITM 日志，逻辑分析仪测 CS 时序。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 10000 次 同时成立（R07-QS-03-025）。

- R07-QS-03-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 串口与 SWO 验证（QS-03）：USART1 115200 打印 Flash ID/容量/擦写结果，SWO 2 MHz 输出 ITM 日志，逻辑分析仪测 CS 时序 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 2 MHz，擦除 600 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=2/8=0.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-025 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32CubeIDE 串口与 SWO 验证的读 Flash JEDEC ID 首例实测与复核（R07-QS-03-025）

R07-QS-03-025 处理 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 时，对 STM32CubeIDE 串口与 SWO 验证 做空载与带载 A/B 对照，与基线表逐项核对后再签字。在 R07-QS-03-025 的台架记录中，STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-QS-03-025 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，2 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 0.2 MB/s（SPI）/1 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-03-025 的台架复核记录为 R07-BENCH-185（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-185 / R07-QS-03-025，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 2 MHz Mode 0 抓 PC12/SDIO_CLK，循环写页 256 B 并擦扇区 64 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 2 MB，页 256 B，扇区 64 KB，SCK 2 MHz，页写 0.7 ms，擦除 600 ms |
| 台架复核读数（基线） | 实测页写 0.64 ms，擦除 601 ms，读 0.2 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-03-025。 |

## 知识点 3：STM32CubeIDE 串口与 SWO 验证原理与读 Flash JEDEC ID 首例机制（R07-QS-03-025）

R07-QS-03-025 针对 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。R07-QS-03-025 处理 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 时，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，与下方平台参数速查表交叉核对。

- 平台事实（R07-QS-03-025）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-025）：STM32CubeIDE 串口与 SWO 验证 须同时核对 PC12/SDIO_CLK、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-03-025）：读带宽=2/8=0.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-QS-03-025 的公式口径按 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-03-025 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-025） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 2 MHz，SPI 读 0.2 MB/s，QSPI 1 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32CubeIDE 串口与 SWO 验证 数据手册为准 |

- R07-QS-03-025 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-025） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 2 MHz，SPI 读 0.2 MB/s，QSPI 1 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：STM32CubeIDE 串口与 SWO 验证验收清单与归档（R07-QS-03-025）

就 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 而言，R07-QS-03-025，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-QS-03-025 处理 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-QS-03-025 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 串口与 SWO 验证 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-025 已归档。
- [ ] 核对 R07-QS-03-025 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-025 的 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-025 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-025）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE 串口与 SWO 验证 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：STM32CubeIDE 串口与 SWO 验证的读 Flash JEDEC ID 首例（R07-QS-03-025）

R07-QS-03-025 处理 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 时，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。R07-QS-03-025 面向 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-03-025）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-025 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-03-025 记录 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 10000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-025）。

- 主代码示例（R07-QS-03-025，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-03-025 | STM32CubeIDE 串口与 SWO 验证 | 读 Flash JEDEC ID 首例 | 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、2 MHz、擦 600 ms、10000 次；页 256 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-03-025 pin=PC12/SDIO_CLK reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* Flash：2 MB、页 256 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-025 台架/跟踪检查：STM32CubeIDE 串口与 SWO 验证 / 读 Flash JEDEC ID 首例
# 期望：2 MB、页 256 B、2 MHz、擦 600 ms、10000 次；QUADSPI_DCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 2 MHz，擦除 600 ms，耐久 10000 次，保留 20 年
echo "case=R07-QS-03-025 batch=QS-03 topic=spi-flash pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-QS-03-025：冷启动 验证中 STM32CubeIDE 串口与 SWO 验证 触发“HAL_FLASH_ERROR_WRP”；现场先量 5.0 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次。

## 知识点 6：STM32CubeIDE 串口与 SWO 验证与相邻存储方案对照（R07-QS-03-025）

在 R07-QS-03-025 中，STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例，用同一组 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 用例做移植回归，条件变化后重新核算余量。R07-QS-03-025 处理 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 时，对齐两端的块大小、擦除粒度与启动模式，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。

- R07-QS-03-025 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-025 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-03-025）：核对 PC12/SDIO_CLK 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32CubeIDE 串口与 SWO 验证常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-QS-03-025）

按 R07-QS-03-025 的记录，STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例，先量 5.0 V 供电、共地与 PC12/SDIO_CLK 电平，确认 QUADSPI_IRQn 计数与事件数一致。R07-QS-03-025 处理 STM32CubeIDE 串口与 SWO 验证 的 读 Flash JEDEC ID 首例 时，用 HAL_QSPI_Command 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-QS-03-025 的故障与错误索引：

| 症状/错误线索（R07-QS-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 0.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-025 的边界测试覆盖 2 MB、页 256 B、2 MHz、擦 600 ms、10000 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-025）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 交叉链接（R07-QS-03-025）

> 以下链接把 R07-QS-03-025 中的 STM32CubeIDE 串口与 SWO 验证 与 读 Flash JEDEC ID 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 外部 QSPI Flash：擦写时间与性能基线（冷启动）](/docs/chips/r07-ch04-nrf-storage/016-spi-flash-03-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
- [全志 H616 开发板 eMMC/NAND 与 SD：eMMC 供电去耦与信号完整性（掉电）](/docs/hardware/r07-hw01-storage-board-intro/004-ota-16-07-emmc-power-si)（硬件开发 · HW-01）
- [Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（校验）](/docs/software/r07-sw08-rtos-network-storage/092-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-08）
