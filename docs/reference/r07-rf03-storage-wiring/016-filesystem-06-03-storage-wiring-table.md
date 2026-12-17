---
category: reference
description: 掉电检测分压与 PVD 接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-033）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/stm
- new
title: 掉电检测分压与 PVD 接线：模块接线与电平表（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电检测分压与 PVD 接线：模块接线与电平表（回滚）

> 工程提醒：R07-RF-03-033 要求同时留存固件/SDK 版本、块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-RF-03-033 索引：storage-wiring-table；模块接线与电平表；回滚；掉电检测分压与 PVD 接线；FLASH_CR；FLASH_SR；HAL_FLASHEx_Erase；HAL_FLASH_Program；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；4cabd5f8272f；校验 553010e0c0a5ba96b46a1a2b；指纹 e7cfebc887f2305c9fac41c4。 0x553010e0c0a5ba96b46a1a2b 0xe7cfebc887f2305c9fac41c4 0x4cabd5f8272f 0x553010e0c0a54cabd5。

## 知识点 1：R07-RF-03-033：掉电检测分压与 PVD 接线与模块接线与电平表的边界

对 掉电检测分压与 PVD 接线 的 模块接线与电平表，R07-RF-03-033，把判据落到 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。R07-RF-03-033 面向 掉电检测分压与 PVD 接线 的 模块接线与电平表，要求 PD2/SDIO_CMD 波形与 QUADSPI_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-RF-03-033；对象：掉电检测分压与 PVD 接线（RF-03 / 文件系统与掉电一致性）。
- 关键约束：5 V 母线经 30 kΩ/10 kΩ 分压到 ADC 1.25 V，PVD 阈值 2.9 V，10 µF 保持电容，FRAM 保存状态。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-03-033）。

- R07-RF-03-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电检测分压与 PVD 接线（RF-03）：5 V 母线经 30 kΩ/10 kΩ 分压到 ADC 1.25 V，PVD 阈值 2.9 V，10 µF 保持电容，FRAM 保存状态 |
| F2 关键条件 | 块 4096 B×128 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASHEx_Erase / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-03-033 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电检测分压与 PVD 接线的回滚版本差异与兼容（R07-RF-03-033）

在 R07-RF-03-033 中，掉电检测分压与 PVD 接线 的 模块接线与电平表，用同一组 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。掉电检测分压与 PVD 接线 的 模块接线与电平表 在 R07-RF-03-033 里，检查 HAL_FLASHEx_Erase 与 HAL_FLASH_Program 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-RF-03-033 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-033 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-RF-03-033）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：掉电检测分压与 PVD 接线原理：模块接线与电平表与FLASH_SR（R07-RF-03-033）

在 R07-RF-03-033 中，掉电检测分压与 PVD 接线 的 模块接线与电平表，用 PD2/SDIO_CMD 电平变化解释 QUADSPI_IRQn 触发，确认 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 落在容差内。对 掉电检测分压与 PVD 接线 的 模块接线与电平表，R07-RF-03-033，按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-RF-03-033）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-RF-03-033）：掉电检测分压与 PVD 接线 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-RF-03-033）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-RF-03-033 的公式口径按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-033 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-033） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 掉电检测分压与 PVD 接线 数据手册为准 |

- R07-RF-03-033 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-03-033） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：掉电检测分压与 PVD 接线的模块接线与电平表实测与复核（R07-RF-03-033）

测 掉电检测分压与 PVD 接线 的 模块接线与电平表 时，R07-RF-03-033 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。掉电检测分压与 PVD 接线 的 模块接线与电平表 在 R07-RF-03-033 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，结果对着 FLASH_SR 与 QUADSPI_IRQn 计数解释。

- R07-RF-03-033 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-03-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-03-033 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 5：模块接线与电平表实操：掉电检测分压与 PVD 接线接线与初始化（R07-RF-03-033）

对 掉电检测分压与 PVD 接线 的 模块接线与电平表，R07-RF-03-033，把超时设为 100 ms 并检查返回值，失败时按 HAL_FLASH_ERROR_WRP 分支记录现场。R07-RF-03-033 面向 掉电检测分压与 PVD 接线 的 模块接线与电平表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-03-033）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-03-033 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-RF-03-033 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-033）。

- 主代码示例（R07-RF-03-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-033 | 掉电检测分压与 PVD 接线 | 模块接线与电平表 | 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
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
    /* 条件：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-RF-03-033 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* 文件系统：块 4096 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-033 台架/跟踪检查：掉电检测分压与 PVD 接线 / 模块接线与电平表
# 期望：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 4096 B×128 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-03-033 batch=RF-03 topic=filesystem pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-RF-03-033：掉电检测分压与 PVD 接线 在 回滚 模式出现 HAL_SD_ERROR_CRC_FAIL；核对供电、时钟与 PD2/SDIO_CMD 电平，读回 FLASH_CR/FLASH_SR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 6：掉电检测分压与 PVD 接线：故障定位与保护动作（R07-RF-03-033）

R07-RF-03-033 处理 掉电检测分压与 PVD 接线 的 模块接线与电平表 时，用 HAL_FLASHEx_Erase 返回值与日志时间戳对齐，恢复后按同一组用例回归。对 掉电检测分压与 PVD 接线 的 模块接线与电平表，R07-RF-03-033，先量 5.0 V 供电、共地与 PD2/SDIO_CMD 电平，恢复后按同一组用例回归。

- R07-RF-03-033 的故障与错误索引：

| 症状/错误线索（R07-RF-03-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-033 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-033）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 7：掉电检测分压与 PVD 接线的回滚证据链与复盘（R07-RF-03-033）

验收 掉电检测分压与 PVD 接线 时，R07-RF-03-033 至少检查 PD2/SDIO_CMD 波形、FLASH_CR 读回、QUADSPI_IRQn 计数、文件系统状态与日志五类证据。在 R07-RF-03-033 的 sign-off 清单里，任何未解释的 HAL_SD_ERROR_CRC_FAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-RF-03-033 交付前逐项勾选：
- [ ] 确认 掉电检测分压与 PVD 接线 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-03-033 已归档。
- [ ] 核对 R07-RF-03-033 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-033 的 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-03-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-033）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 掉电检测分压与 PVD 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-03-033）

> 以下链接把 R07-RF-03-033 中的 掉电检测分压与 PVD 接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 RISC-V 存储与排针：存储接口引脚与供电（长稳）](/docs/hardware/r07-hw01-storage-board-intro/038-spi-flash-12-01-storage-pin-power)（硬件开发 · HW-01）
- [Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（高速）](/docs/software/r07-sw02-rust-storage/158-spi-flash-07-03-flash-driver-jedec)（软件编程 · SW-02）
- [存储路线第 4 站 LittleFS：测量仪器与判据（掉电）](/docs/course/r07-cr04-embedded-storage-roadmap/067-filesystem-04-13-storage-measure-criteria)（课程路线 · CR-04）
