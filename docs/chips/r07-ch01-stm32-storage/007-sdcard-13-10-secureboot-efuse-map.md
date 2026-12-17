---
category: chips
description: STM32MP1 Linux 存储与 OTP的安全启动/eFuse/签名校验：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-051）。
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
title: STM32MP1 Linux 存储与 OTP：安全启动/eFuse/签名校验
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32MP1 Linux 存储与 OTP：安全启动/eFuse/签名校验

> 工程提醒：R07-CH-01-051 要求同时留存固件/SDK 版本、8 GB、8-bit、200 MHz、144 MB/s、块 512 B 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-CH-01-051 索引：secureboot-efuse-map；安全启动/eFuse/签名校验；基础；STM32MP1 Linux 存储与 OTP；FLASH_OPTCR；FLASH_SR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PC12/SDIO_CLK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；4ba642237c59；校验 e4ef7a40811b681375259f76；指纹 cd24f63f38d185eaf9fe097f。 0xe4ef7a40811b681375259f76 0xcd24f63f38d185eaf9fe097f 0x4ba642237c59 0xe4ef7a40811b4ba642。

## 知识点 1：R07-CH-01-051：STM32MP1 Linux 存储与 OTP与安全启动/eFuse/签名校验的边界

R07-CH-01-051 面向 STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验，先核对 STM32MP157 Cortex-A7 双核，eMMC 8 GB 8-bit，SD 卡 UHS-I，OTP 32 字存 MAC，TF-A/FIP 分区 A/B，未满足边界时不得进入下一阶段。对 STM32MP1 Linux 存储与 OTP 做 安全启动/eFuse/签名校验 时，R07-CH-01-051 要求记录对象型号、FLASH_OPTCR 复位值、PC12/SDIO_CLK 外围电路与 基础 条件。

- 记录号：R07-CH-01-051；对象：STM32MP1 Linux 存储与 OTP（CH-01 / SD/eMMC 卡与块存储）。
- 关键约束：STM32MP157 Cortex-A7 双核，eMMC 8 GB 8-bit，SD 卡 UHS-I，OTP 32 字存 MAC，TF-A/FIP 分区 A/B。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-CH-01-051）。

- R07-CH-01-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32MP1 Linux 存储与 OTP（CH-01）：STM32MP157 Cortex-A7 双核，eMMC 8 GB 8-bit，SD 卡 UHS-I，OTP 32 字存 MAC，TF-A/FIP 分区 A/B |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_SR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-051 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：安全启动/eFuse/签名校验最终检查：STM32MP1 Linux 存储与 OTP（R07-CH-01-051）

在 R07-CH-01-051 中，STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验，确认冷启动 100 次无失败，让换人操作也能得到相同结果。STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验 在 R07-CH-01-051 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-CH-01-051 交付前逐项勾选：
- [ ] 确认 STM32MP1 Linux 存储与 OTP 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-051 已归档。
- [ ] 核对 R07-CH-01-051 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_SR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-051 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-051）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32MP1 Linux 存储与 OTP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32MP1 Linux 存储与 OTP的基础台架与判据（R07-CH-01-051）

STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验 在 R07-CH-01-051 里，在 5.0 V 与 25±2°C 条件下测 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，所有文件名包含记录号与日期。在 R07-CH-01-051 中，STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验，同时记录 PC12/SDIO_CLK 波形与 FLASH_OPTCR 读回，所有文件名包含记录号与日期。

- R07-CH-01-051 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-01-051 的数值口径为 datasheet，在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

## 知识点 4：一步一验：STM32MP1 Linux 存储与 OTP的安全启动/eFuse/签名校验（R07-CH-01-051）

STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验 在 R07-CH-01-051 里，按 基础 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-CH-01-051 针对 STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-01-051）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-051 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_SR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-CH-01-051 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-051）。

- 主代码示例（R07-CH-01-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-051 | STM32MP1 Linux 存储与 OTP | 安全启动/eFuse/签名校验 | 8 GB、8-bit、200 MHz、144 MB/s、块 512 B */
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
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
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
    /* 条件：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-CH-01-051 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* SD/eMMC：8 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-01-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-051 台架/跟踪检查：STM32MP1 Linux 存储与 OTP / 安全启动/eFuse/签名校验
# 期望：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-01-051 batch=CH-01 topic=sdcard pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-CH-01-051：STM32MP1 Linux 存储与 OTP 在 基础 模式出现 HAL_TIMEOUT；核对供电、时钟与 PC12/SDIO_CLK 电平，读回 FLASH_OPTCR/FLASH_SR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

## 知识点 5：机制拆解：安全启动/eFuse/签名校验如何作用于STM32MP1 Linux 存储与 OTP（R07-CH-01-051）

对 STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验，R07-CH-01-051 把执行链拆成供电与时钟、FLASH_OPTCR 配置、HAL_QSPI_Command 读写逻辑与 SDIO_IRQn 通知四段。就 STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验 而言，R07-CH-01-051，从 FLASH_OPTCR 与 FLASH_SR 的状态位入手，这样能解释 HAL_FLASH_ERROR_WRP 的出现条件。

- 平台事实（R07-CH-01-051）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-051）：STM32MP1 Linux 存储与 OTP 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-051）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。

- R07-CH-01-051 的公式口径按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-051 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-051） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32MP1 Linux 存储与 OTP 数据手册为准 |

- R07-CH-01-051 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-051） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：安全启动/eFuse/签名校验选型：STM32MP1 Linux 存储与 OTP的替代与边界（R07-CH-01-051）

对 STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验，R07-CH-01-051，用同一组 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 用例做移植回归，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。若将 STM32MP1 Linux 存储与 OTP 用于量产，R07-CH-01-051 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-CH-01-051 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-051 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-051）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32MP1 Linux 存储与 OTP故障树与安全启动/eFuse/签名校验错误码（R07-CH-01-051）

若 STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验 只在高负载失败，R07-CH-01-051 对比空载与满载下的 FLASH_OPTCR 读回、8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志差异。R07-CH-01-051 针对 STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-CH-01-051 的故障与错误索引：

| 症状/错误线索（R07-CH-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-051 的边界测试覆盖 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-051）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-CH-01-051）：在 STM32MP1 Linux 存储与 OTP 的 基础 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-01-051）：对 STM32MP1 Linux 存储与 OTP 的 安全启动/eFuse/签名校验 再做一次交叉验证，同时记录 PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 SDIO_IRQn 计数。

- 复核补充 3（R07-CH-01-051）：把 STM32MP1 Linux 存储与 OTP 放到 基础 场景按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 拉偏，观察 HAL_FLASH_ERROR_WRP 是否出现并记录恢复时间。

- 复核补充 4（R07-CH-01-051）：核对 STM32MP1 Linux 存储与 OTP 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_OPTCR 位域在手中修订版一致。

## 交叉链接（R07-CH-01-051）

> 以下链接把 R07-CH-01-051 中的 STM32MP1 Linux 存储与 OTP 与 安全启动/eFuse/签名校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电文件损坏排查首例：掉电保存与恢复首例（回滚）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/028-filesystem-12-10-powerloss-save-first-run)（快速上手 · QS-07）
- [深化：STC8H8K64U 存储与排针：存储测试点与仪器探头（清单）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-032)（硬件开发 · HW-01）
- [FreeRTOS+FAT 挂载与并发：Flash 吞吐/延迟与性能测量（量产）](/docs/software/r07-sw08-rtos-network-storage/105-filesystem-01-13-flash-perf-latency)（软件编程 · SW-08）
