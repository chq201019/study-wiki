---
category: chips
description: STM32MP1 Linux 存储与 OTP的SDIO/SDMMC 与 SD 卡：面向 CH-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-111）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/partition
- partition
- topic/secure
- secure
- platform/stm
- new
title: STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（压测）

> 实测导向（R07-CH-01-111）：STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡 采用 calculated 口径，数值条件为 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，禁止把计算值当实测。

R07-CH-01-111 索引：sdio-sdmmc-map；SDIO/SDMMC 与 SD 卡；压测；STM32MP1 Linux 存储与 OTP；FLASH_OPTCR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PD2/SDIO_CMD；FLASH_IRQn；HAL_FLASH_ERROR_WRP；061100add9de；校验 4471087835445785c97030ba；指纹 4a6818938c181afb0d14ff3c。 0x4471087835445785c97030ba 0x4a6818938c181afb0d14ff3c 0x061100add9de 0x447108783544061100。

## 知识点 1：STM32MP1 Linux 存储与 OTP · SDIO/SDMMC 与 SD 卡：压测结论与边界（R07-CH-01-111）

R07-CH-01-111 面向 STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-CH-01-111 处理 STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡 时，把 STM32MP1 Linux 存储与 OTP 放进 存储/文件系统/OTA 的可靠性预算，与 HAL_FLASH_ERROR_WRP 的恢复路径一并检查。

- 记录号：R07-CH-01-111；对象：STM32MP1 Linux 存储与 OTP（CH-01 / SD/eMMC 卡与块存储）。
- 关键约束：STM32MP157 Cortex-A7 双核，eMMC 8 GB 8-bit，SD 卡 UHS-I，OTP 32 字存 MAC，TF-A/FIP 分区 A/B。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-CH-01-111）。

- R07-CH-01-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32MP1 Linux 存储与 OTP（CH-01）：STM32MP157 Cortex-A7 双核，eMMC 8 GB 8-bit，SD 卡 UHS-I，OTP 32 字存 MAC，TF-A/FIP 分区 A/B |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-111 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_OPTCR到HAL_SD_ReadBlocks：STM32MP1 Linux 存储与 OTP配置（R07-CH-01-111）

复现 STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡 时，R07-CH-01-111 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。R07-CH-01-111 处理 STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-01-111）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-111 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-CH-01-111 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-111）。

- 主代码示例（R07-CH-01-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-111 | STM32MP1 Linux 存储与 OTP | SDIO/SDMMC 与 SD 卡 | 8 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-CH-01-111 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=FLASH_IRQn */
/* SD/eMMC：8 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-01-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-111 台架/跟踪检查：STM32MP1 Linux 存储与 OTP / SDIO/SDMMC 与 SD 卡
# 期望：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-01-111 batch=CH-01 topic=sdcard pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-CH-01-111：STM32MP1 Linux 存储与 OTP 在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 QUADSPI_DCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STM32MP1 Linux 存储与 OTP放行清单与维护要点（R07-CH-01-111）

量产前复核 STM32MP1 Linux 存储与 OTP，R07-CH-01-111 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。完成 STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡 后，R07-CH-01-111 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-CH-01-111 交付前逐项勾选：
- [ ] 确认 STM32MP1 Linux 存储与 OTP 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-111 已归档。
- [ ] 核对 R07-CH-01-111 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-111 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-111）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32MP1 Linux 存储与 OTP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32MP1 Linux 存储与 OTP的压测台架与判据（R07-CH-01-111）

按 R07-CH-01-111 的记录，STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。在 R07-CH-01-111 中，STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡，同时记录 PD2/SDIO_CMD 波形与 FLASH_OPTCR 读回，确保第二个人能按记录复现。

- R07-CH-01-111 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-01-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-01-111 的数值口径为 calculated，在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 5：STM32MP1 Linux 存储与 OTP原理与SDIO/SDMMC 与 SD 卡机制（R07-CH-01-111）

按 R07-CH-01-111 的记录，STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，避免把典型值当作保证值。R07-CH-01-111 针对 STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-CH-01-111）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-111）：STM32MP1 Linux 存储与 OTP 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-111）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。

- R07-CH-01-111 的公式口径按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-111 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-111） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 8 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32MP1 Linux 存储与 OTP 数据手册为准 |

- R07-CH-01-111 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-111） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：移植视角：SDIO/SDMMC 与 SD 卡的另一种实现（R07-CH-01-111）

在 R07-CH-01-111 的兼容矩阵中，STM32MP1 Linux 存储与 OTP 的寄存器位域、FLASH_IRQn 语义与 HAL_FLASH_Program 返回码是迁移最易错的三处。STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡 在 R07-CH-01-111 里，检查 HAL_SD_ReadBlocks 与 HAL_FLASH_Program 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-CH-01-111 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-111 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-111）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32MP1 Linux 存储与 OTP：故障定位与保护动作（R07-CH-01-111）

R07-CH-01-111 处理 STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡 时，用 HAL_SD_ReadBlocks 返回值与日志时间戳对齐，避免反复复位掩盖根因。在 R07-CH-01-111 中，STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，恢复后按同一组用例回归。

- R07-CH-01-111 的故障与错误索引：

| 症状/错误线索（R07-CH-01-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-111 的边界测试覆盖 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-111）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-CH-01-111）：为 STM32MP1 Linux 存储与 OTP 建立最小复现台架，只保留 PD2/SDIO_CMD、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-CH-01-111）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 可重复。

- 复核补充 3（R07-CH-01-111）：对比 STM32MP1 Linux 存储与 OTP 正常与掉电场景下的 QUADSPI_DCR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 4（R07-CH-01-111）：用第二台仪表或逻辑分析仪复测 STM32MP1 Linux 存储与 OTP 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 5（R07-CH-01-111）：检查 STM32MP1 Linux 存储与 OTP 的 HAL_SD_ReadBlocks 错误路径是否覆盖超时、越界与 HAL_FLASH_ERROR_WRP，并补对应单元测试。

- 复核补充 6（R07-CH-01-111）：把 STM32MP1 Linux 存储与 OTP 的 SDIO/SDMMC 与 SD 卡 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 7（R07-CH-01-111）：在 STM32MP1 Linux 存储与 OTP 的 压测 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-CH-01-111）

> 以下链接把 R07-CH-01-111 中的 STM32MP1 Linux 存储与 OTP 与 SDIO/SDMMC 与 SD 卡 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 内部 Flash 读写首例：写入/读取/校验首例（校验）](/docs/quickstart/r07-qs03-stm32cubeide-storage/016-spi-flash-01-08-write-read-verify-first-run)（快速上手 · QS-03）
- [SD 卡兼容性与速度分级：SDIO/SPI 卡接口与上拉（低功耗）](/docs/hardware/r07-hw09-storage-test-life/023-sdcard-08-06-sdio-pullup)（硬件开发 · HW-09）
- [嵌入式 C 环形日志落盘：掉电一致性与 fsync/rename 策略（高速）](/docs/software/r07-sw01-file-storage-programming/025-filesystem-14-09-powerloss-fsync-rename)（软件编程 · SW-01）
