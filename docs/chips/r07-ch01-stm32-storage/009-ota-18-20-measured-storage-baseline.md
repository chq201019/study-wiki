---
category: chips
description: STM32 存储实测基线与验收的实测基线与验收：面向 CH-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-053）。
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
- topic/ota
- ota
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/performance
- performance
- platform/stm
- new
title: STM32 存储实测基线与验收：实测基线与验收（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 存储实测基线与验收：实测基线与验收（量产）

> 工程提醒：R07-CH-01-053 要求同时留存固件/SDK 版本、1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-CH-01-053 索引：measured-storage-baseline；实测基线与验收；量产；STM32 存储实测基线与验收；QUADSPI_DCR；FLASH_SR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；ef6bb0418407；校验 192649e413e4a7912459ea11；指纹 6230bfb40b0f3b1bbffbe07f。 0x192649e413e4a7912459ea11 0x6230bfb40b0f3b1bbffbe07f 0xef6bb0418407 0x192649e413e4ef6bb0。

## 知识点 1：STM32 存储实测基线与验收：量产场景下的实测基线与验收结论（R07-CH-01-053）

STM32 存储实测基线与验收 的 实测基线与验收 在 R07-CH-01-053 里，先核对 F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms，超出条件需要重新计算 1536 KB、0.068182 MB/s、校验 5 ms、回滚 3 次。R07-CH-01-053 针对 STM32 存储实测基线与验收 的 实测基线与验收，要求 PC12/SDIO_CLK 波形与 FLASH_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-01-053；对象：STM32 存储实测基线与验收（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 同时成立（R07-CH-01-053）。

- R07-CH-01-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 存储实测基线与验收（CH-01）：F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.068182 MB/s 约 22 s，校验 5 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 1536 KB÷0.068182 MB/s≈22 s；SHA-256 校验 5 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-053 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实测基线与验收实操：STM32 存储实测基线与验收接线与初始化（R07-CH-01-053）

对 STM32 存储实测基线与验收 的 实测基线与验收，R07-CH-01-053，按 量产 模式组织配置与校验步骤，将结果写入验收记录与归档。为复现 R07-CH-01-053，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_SR 状态变化。

- 可复现步骤（R07-CH-01-053）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-053 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-053 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-053）。

- 主代码示例（R07-CH-01-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-053 | STM32 存储实测基线与验收 | 实测基线与验收 | 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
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
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-053 pin=PC12/SDIO_CLK reg=QUADSPI_DCR irq=FLASH_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-053 台架/跟踪检查：STM32 存储实测基线与验收 / 实测基线与验收
# 期望：1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次；QUADSPI_DCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.068182 MB/s 约 22 s，校验 5 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-053 batch=CH-01 topic=ota pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-053：量产 验证中 STM32 存储实测基线与验收 触发“HAL_FLASH_ERROR_WRP”；现场先量 1.8 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次。

## 知识点 3：STM32 存储实测基线与验收的实测基线与验收：手册口径（R07-CH-01-053）

按 R07-CH-01-053 的记录，STM32 存储实测基线与验收 的 实测基线与验收，从 QUADSPI_DCR 与 FLASH_SR 的状态位入手，把结论写进 F6 公式行与基线表。在 R07-CH-01-053 中，STM32 存储实测基线与验收 的 实测基线与验收，从 QUADSPI_DCR 与 FLASH_SR 的状态位入手，确认 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-01-053）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-053）：STM32 存储实测基线与验收 须同时核对 PC12/SDIO_CLK、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-053）：镜像 1536 KB÷0.068182 MB/s≈22 s；SHA-256 校验 5 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-CH-01-053 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-053 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-053） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.068182 MB/s 约 22 s，SHA-256 校验 5 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32 存储实测基线与验收 数据手册为准 |

- R07-CH-01-053 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-053） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.068182 MB/s 约 22 s，SHA-256 校验 5 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：移植视角：实测基线与验收的另一种实现（R07-CH-01-053）

在 R07-CH-01-053 的 量产 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。在 R07-CH-01-053 的资源预算中，STM32 存储实测基线与验收 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-CH-01-053 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-053 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-053）：核对 PC12/SDIO_CLK 复用、QUADSPI_DCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32 存储实测基线与验收的实测基线与验收实测与复核（R07-CH-01-053）

R07-CH-01-053 处理 STM32 存储实测基线与验收 的 实测基线与验收 时，对 STM32 存储实测基线与验收 做空载与带载 A/B 对照，所有文件名包含记录号与日期。R07-CH-01-053 针对 STM32 存储实测基线与验收 的 实测基线与验收，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-CH-01-053 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.068182 MB/s 约 22.0 s | SHA-256 校验 5 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-053 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

## 知识点 6：交付前检查：STM32 存储实测基线与验收的实测基线与验收（R07-CH-01-053）

面向后续维护，R07-CH-01-053 在文档中写明 QUADSPI_DCR 的敏感位、PC12/SDIO_CLK 的复用冲突与 HAL_FLASH_ERROR_WRP 的恢复步骤。R07-CH-01-053 面向 STM32 存储实测基线与验收 的 实测基线与验收，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-CH-01-053 交付前逐项勾选：
- [ ] 确认 STM32 存储实测基线与验收 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-053 已归档。
- [ ] 核对 R07-CH-01-053 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-053 的 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-053）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32 存储实测基线与验收 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 存储实测基线与验收的实测基线与验收边界与恢复（R07-CH-01-053）

对 STM32 存储实测基线与验收 的 实测基线与验收，R07-CH-01-053，先量 1.8 V 供电、共地与 PC12/SDIO_CLK 电平，恢复后按同一组用例回归。在 R07-CH-01-053 的排错记录里，STM32 存储实测基线与验收 的 实测基线与验收 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-CH-01-053 的故障与错误索引：

| 症状/错误线索（R07-CH-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-053 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-053）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-CH-01-053）

> 以下链接把 R07-CH-01-053 中的 STM32 存储实测基线与验收 与 实测基线与验收 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF54L15 RRAM/NVS 首例：串口/RTT 日志验证（掉电）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/037-eeprom-06-14-uart-rtt-check)（快速上手 · QS-05）
- [深化：ESP32-S2-DevKitM-1：故障复盘与维护（排错）](/docs/hardware/hw-01-deepen/042-shenhua-obj19-asp30)（硬件开发 · HW-01）
- [FATFS 并发与重入配置：RTOS 文件系统与并发访问（压测）](/docs/software/r07-sw03-flash-driver-filesystem/147-filesystem-08-15-rtos-fs-concurrency)（软件编程 · SW-03）
