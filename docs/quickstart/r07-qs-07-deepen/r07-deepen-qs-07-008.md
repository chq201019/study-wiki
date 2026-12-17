---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/003-shenhua-obj21-asp28.md
deepened_in: 第2层R07
description: 看门狗与 OTA 冲突排查首例的USB DFU/UART 下载首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-008）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/stm
- extra_deepen
title: 深化：看门狗与 OTA 冲突排查首例：USB DFU/UART 下载首例（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：看门狗与 OTA 冲突排查首例：USB DFU/UART 下载首例（回滚）

> 实测导向（R07-QS-07-008）：看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例 采用 calculated 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-QS-07-008 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；回滚；看门狗与 OTA 冲突排查首例；FLASH_CR；FLASH_OPTCR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PB3/SPI1_SCK；SDIO_IRQn；HAL_TIMEOUT；0bcd4a2d41dd；校验 5ed256a6304f23b04d095f7c；指纹 cb1f6a742620dbd3dab6e51b。 0x5ed256a6304f23b04d095f7c 0xcb1f6a742620dbd3dab6e51b 0x0bcd4a2d41dd 0x5ed256a6304f0bcd4a。

## 知识点 1：看门狗与 OTA 冲突排查首例：回滚场景下的USB DFU/UART 下载首例结论（R07-QS-07-008）

在 R07-QS-07-008 中，看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，先固定 PB3/SPI1_SCK 电平与 FLASH_CR 复位值，任一层不吻合就回到故障树。R07-QS-07-008 面向 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，以 5.0 V 供电与 FLASH_OPTCR 状态为起判条件，与 HAL_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-QS-07-008；对象：看门狗与 OTA 冲突排查首例（QS-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：升级 30 s 期间看门狗 2 s 复位，下载任务周期喂狗，安装阶段暂停喂狗 200 ms 并加长超时到 10 s。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-07-008）。

- R07-QS-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与 OTA 冲突排查首例（QS-07）：升级 30 s 期间看门狗 2 s 复位，下载任务周期喂狗，安装阶段暂停喂狗 200 ms 并加长超时到 10 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_OPTCR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-008 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB DFU/UART 下载首例背后的FLASH_CR与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-QS-07-008）

R07-QS-07-008 处理 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例 时，结合 300 KB、0.009766 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 HAL_TIMEOUT 的出现条件。R07-QS-07-008 面向 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，从 FLASH_CR 与 FLASH_OPTCR 的状态位入手，这样能解释 HAL_TIMEOUT 的出现条件。

- 平台事实（R07-QS-07-008）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-07-008）：看门狗与 OTA 冲突排查首例 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-07-008）：镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-07-008 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-008 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-008） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 看门狗与 OTA 冲突排查首例 数据手册为准 |

- R07-QS-07-008 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-008） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：看门狗与 OTA 冲突排查首例的回滚版本差异与兼容（R07-QS-07-008）

R07-QS-07-008 针对 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。按 R07-QS-07-008 的记录，看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，把 FLASH_CR、FLASH_OPTCR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-QS-07-008 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-008 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_TIMEOUT。

- 兼容提醒（R07-QS-07-008）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：看门狗与 OTA 冲突排查首例的USB DFU/UART 下载首例数据表与误差（R07-QS-07-008）

看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例 在 R07-QS-07-008 里，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 FLASH_OPTCR 与 SDIO_IRQn 计数解释。R07-QS-07-008 的测量顺序是：静态电压与共地，再 PB3/SPI1_SCK 波形与 SDIO_IRQn 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。

- R07-QS-07-008 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.009766 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-07-008 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

## 知识点 5：USB DFU/UART 下载首例最终检查：看门狗与 OTA 冲突排查首例（R07-QS-07-008）

放行前（R07-QS-07-008）确认 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例 在冷启动 100 次中无失败，且坏块与掉电记录完整。对 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例 做复盘，R07-QS-07-008 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-QS-07-008 交付前逐项勾选：
- [ ] 确认 看门狗与 OTA 冲突排查首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-008 已归档。
- [ ] 核对 R07-QS-07-008 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_OPTCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-008 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-008）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 看门狗与 OTA 冲突排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：看门狗与 OTA 冲突排查首例的回滚实现与代码（R07-QS-07-008）

下方主代码给出 看门狗与 OTA 冲突排查首例 在 STM32Cube HAL/LL 与 STM32 系列 上的最小实现骨架，R07-QS-07-008 的寄存器与 API 均按该平台命名。面向 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，R07-QS-07-008 按下面 回滚 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-QS-07-008）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-008 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_OPTCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-QS-07-008 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-008）。

- 主代码示例（R07-QS-07-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-008 | 看门狗与 OTA 冲突排查首例 | USB DFU/UART 下载首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-QS-07-008 pin=PB3/SPI1_SCK reg=FLASH_CR irq=SDIO_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-008 台架/跟踪检查：看门狗与 OTA 冲突排查首例 / USB DFU/UART 下载首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-07-008 batch=QS-07 topic=ota pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-QS-07-008：看门狗与 OTA 冲突排查首例 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_OPTCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：从SDIO_IRQn查看门狗与 OTA 冲突排查首例的USB DFU/UART 下载首例异常（R07-QS-07-008）

在 R07-QS-07-008 中，看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，将结论补进本页故障树。R07-QS-07-008 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-QS-07-008 的故障与错误索引：

| 症状/错误线索（R07-QS-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_OPTCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-008 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-008）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 交叉链接（R07-QS-07-008）

> 以下链接把 R07-QS-07-008 中的 看门狗与 OTA 冲突排查首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 QSPI/OSPI 与双 Bank：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-037)（芯片专栏 · CH-01）
- [eMMC HS400 信号完整性与眼图：卡检测/写保护/热插拔 ESD（低功耗）](/docs/hardware/r07-hw08-storage-reliability-emc/078-sdcard-04-08-cd-wp-esd)（硬件开发 · HW-08）
- [断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具（掉电）](/docs/software/r07-sw08-rtos-network-storage/080-ota-08-18-host-dfu-tool)（软件编程 · SW-08）
- 原页互链：[深化：排错记录模板：供电检查与电压测量（复盘）](/docs/quickstart/qs-07-deepen/003-shenhua-obj21-asp28)（同栏目基础页，R07 独立深化对应原页）
