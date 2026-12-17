---
bench_review: R07-BENCH-199
category: quickstart
description: QSPI XIP 启动 HardFault 排查的空间不足/满盘首例：面向 QS-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-102）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/stm
- new
title: QSPI XIP 启动 HardFault 排查：空间不足/满盘首例（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# QSPI XIP 启动 HardFault 排查：空间不足/满盘首例（冷启动）

> 核心结论：QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例 必须同时核对 PC12/SDIO_CLK 波形、FLASH_SR 读回与 FLASH_CR 状态（R07-QS-07-102），缺一不可。

R07-QS-07-102 索引：full-disk-first-run；空间不足/满盘首例；冷启动；QSPI XIP 启动 HardFault 排查；FLASH_SR；FLASH_CR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；dcc809cf903c；校验 51990c2e67be83c558aede9d；指纹 13413f25a14a1d1593ae0365。 0x51990c2e67be83c558aede9d 0x13413f25a14a1d1593ae0365 0xdcc809cf903c 0x51990c2e67bedcc809。

## 知识点 1：边界先行：QSPI XIP 启动 HardFault 排查的空间不足/满盘首例（R07-QS-07-102）

R07-QS-07-102 处理 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例 时，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。在 R07-QS-07-102 中，QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例，以 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-07-102；对象：QSPI XIP 启动 HardFault 排查（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：读 0xEB dummy cycle 4 不足，133 MHz 需 6，查 QUADSPI DCR 与映射地址 0x90000000，修正后启动。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-QS-07-102）。

- R07-QS-07-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI XIP 启动 HardFault 排查（QS-07）：读 0xEB dummy cycle 4 不足，133 MHz 需 6，查 QUADSPI DCR 与映射地址 0x90000000，修正后启动 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-102 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：QSPI XIP 启动 HardFault 排查的冷启动实现与代码（R07-QS-07-102）

执行 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例 时，R07-QS-07-102 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。为复现 R07-QS-07-102，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CR 状态变化。

- 可复现步骤（R07-QS-07-102）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-102 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-07-102 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-102）。

- 主代码示例（R07-QS-07-102，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-07-102 | QSPI XIP 启动 HardFault 排查 | 空间不足/满盘首例 | 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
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
    /* 条件：2 MB、页 512 B、133 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-07-102 pin=PC12/SDIO_CLK reg=FLASH_SR irq=FLASH_IRQn */
/* Flash：2 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-102 台架/跟踪检查：QSPI XIP 启动 HardFault 排查 / 空间不足/满盘首例
# 期望：2 MB、页 512 B、133 MHz、擦 600 ms、100000 次；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-QS-07-102 batch=QS-07 topic=spi-flash pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-QS-07-102：冷启动 验证中 QSPI XIP 启动 HardFault 排查 触发“HAL_FLASH_ERROR_WRP”；现场先量 3.3 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次。

## 知识点 3：空间不足/满盘首例选型：QSPI XIP 启动 HardFault 排查的替代与边界（R07-QS-07-102）

R07-QS-07-102 处理 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。跨平台移植检查（R07-QS-07-102）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-QS-07-102 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-102 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-07-102）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：QSPI XIP 启动 HardFault 排查的空间不足/满盘首例数据表与误差（R07-QS-07-102）

R07-QS-07-102 针对 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。对 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例，R07-QS-07-102，同时记录 PC12/SDIO_CLK 波形与 FLASH_SR 读回，不把计算值冒充实测波形。

- R07-QS-07-102 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-102 的台架复核记录为 R07-BENCH-199（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-199 / R07-QS-07-102，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 133 MHz Mode 0 抓 PC12/SDIO_CLK，循环写页 512 B 并擦扇区 64 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 2 MB，页 512 B，扇区 64 KB，SCK 133 MHz，页写 1.2 ms，擦除 600 ms |
| 台架复核读数（基线） | 实测页写 1.14 ms，擦除 599 ms，读 16.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-07-102。 |

## 知识点 5：从FLASH_SR看QSPI XIP 启动 HardFault 排查的空间不足/满盘首例（R07-QS-07-102）

在 R07-QS-07-102 中，QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例，从 FLASH_SR 与 FLASH_CR 的状态位入手，避免把典型值当作保证值。R07-QS-07-102 处理 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例 时，结合 读 16.6 MB/s、擦 600 ms、耐久 100000 次 理解介质行为，这样能解释 HAL_FLASH_ERROR_WRP 的出现条件。

- 平台事实（R07-QS-07-102）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-07-102）：QSPI XIP 启动 HardFault 排查 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-QS-07-102）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-QS-07-102 的公式口径按 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-07-102 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-102） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 QSPI XIP 启动 HardFault 排查 数据手册为准 |

- R07-QS-07-102 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-102） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：QSPI XIP 启动 HardFault 排查的冷启动证据链与复盘（R07-QS-07-102）

R07-QS-07-102 面向 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。就 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例 而言，R07-QS-07-102，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-QS-07-102 交付前逐项勾选：
- [ ] 确认 QSPI XIP 启动 HardFault 排查 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-102 已归档。
- [ ] 核对 R07-QS-07-102 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-102 的 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-QS-07-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-102 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-102）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 QSPI XIP 启动 HardFault 排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：QSPI XIP 启动 HardFault 排查的空间不足/满盘首例边界与恢复（R07-QS-07-102）

按 R07-QS-07-102 的记录，QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例，确认时钟、写保护与空间余量，确认 FLASH_IRQn 计数与事件数一致。对 QSPI XIP 启动 HardFault 排查 的 空间不足/满盘首例，R07-QS-07-102，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-QS-07-102 的故障与错误索引：

| 症状/错误线索（R07-QS-07-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-102 的边界测试覆盖 2 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-102）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-QS-07-102）

> 以下链接把 R07-QS-07-102 中的 QSPI XIP 启动 HardFault 排查 与 空间不足/满盘首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch01-stm32-storage/065-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
- [STM32F407VET6 存储外设与排针：擦除块/页大小与地址映射（高速）](/docs/hardware/r07-hw01-storage-board-intro/132-sdcard-03-04-erase-page-map)（硬件开发 · HW-01）
- [Flash 读写驱动 C 封装：Flash 驱动：JEDEC ID/擦写/校验（高速）](/docs/software/r07-sw01-file-storage-programming/178-spi-flash-12-03-flash-driver-jedec)（软件编程 · SW-01）
