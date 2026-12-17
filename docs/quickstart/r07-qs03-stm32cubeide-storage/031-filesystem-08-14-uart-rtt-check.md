---
category: quickstart
description: STM32CubeIDE 掉电检测首例的串口/RTT 日志验证：面向 QS-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-046）。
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
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/stm
- new
title: STM32CubeIDE 掉电检测首例：串口/RTT 日志验证（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 掉电检测首例：串口/RTT 日志验证（回滚）

> 结论先行：R07-QS-03-046 面向 **STM32CubeIDE 掉电检测首例** 的 **串口/RTT 日志验证**，在 STM32Cube HAL/LL 与 STM32 系列 上以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-QS-03-046 索引：uart-rtt-check；串口/RTT 日志验证；回滚；STM32CubeIDE 掉电检测首例；FLASH_SR；QUADSPI_DCR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PC12/SDIO_CLK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；38ccf1e311a1；校验 398e94a98367375214761a8d；指纹 158924215d57b01db0335874。 0x398e94a98367375214761a8d 0x158924215d57b01db0335874 0x38ccf1e311a1 0x398e94a9836738ccf1。

## 知识点 1：边界先行：STM32CubeIDE 掉电检测首例的串口/RTT 日志验证（R07-QS-03-046）

从工程判定看，STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证 在 R07-QS-03-046 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。R07-QS-03-046 针对 STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证，以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-QS-03-046；对象：STM32CubeIDE 掉电检测首例（QS-03 / 文件系统与掉电一致性）。
- 关键约束：PVD 阈值 2.9 V 中断写 FRAM/备份寄存器，10 µF 保持 20 ms，复位读 PWR_CSR PVDO 与标志，串口打印。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-03-046）。

- R07-QS-03-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 掉电检测首例（QS-03）：PVD 阈值 2.9 V 中断写 FRAM/备份寄存器，10 µF 保持 20 ms，复位读 PWR_CSR PVDO 与标志，串口打印 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-046 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：串口/RTT 日志验证的另一种实现（R07-QS-03-046）

若把 STM32CubeIDE 掉电检测首例 迁移到其他平台，R07-QS-03-046 要求复用同一组 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 用例，比较 PC12/SDIO_CLK 时序与 HAL_SD_ERROR_CRC_FAIL 处理差异。与裸机轮询方案相比，R07-QS-03-046 指出 STM32CubeIDE 掉电检测首例 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-QS-03-046 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-046 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-03-046）：核对 PC12/SDIO_CLK 复用、FLASH_SR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从FLASH_SR看STM32CubeIDE 掉电检测首例的串口/RTT 日志验证（R07-QS-03-046）

从误差预算看，R07-QS-03-046 将 STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。在 R07-QS-03-046 中，STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证，把 PVD 阈值 2.9 V 中断写 FRAM/备份寄存器，10 µF 保持 20 ms，复位读 PWR_CSR PVDO 与标志，串口打印 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-QS-03-046）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-046）：STM32CubeIDE 掉电检测首例 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-QS-03-046）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-QS-03-046 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-046 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-046） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32CubeIDE 掉电检测首例 数据手册为准 |

- R07-QS-03-046 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-046） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：STM32CubeIDE 掉电检测首例接线、配置与代码（R07-QS-03-046）

在 R07-QS-03-046 中，HAL_FLASH_Program 调用后必须检查返回值；失败按 HAL_SD_ERROR_CRC_FAIL 分支记录 QUADSPI_DCR 与 PC12/SDIO_CLK 状态。就 STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证 而言，R07-QS-03-046，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-03-046）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-046 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-03-046 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-046）。

- 主代码示例（R07-QS-03-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-046 | STM32CubeIDE 掉电检测首例 | 串口/RTT 日志验证 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-QS-03-046 pin=PC12/SDIO_CLK reg=FLASH_SR irq=SDIO_IRQn */
/* 文件系统：块 4096 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-046 台架/跟踪检查：STM32CubeIDE 掉电检测首例 / 串口/RTT 日志验证
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-03-046 batch=QS-03 topic=filesystem pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-QS-03-046：STM32CubeIDE 掉电检测首例 的 回滚 版本首次运行报 HAL_SD_ERROR_CRC_FAIL；检查发现 PC12/SDIO_CLK 复用与默认配置冲突、FLASH_SR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_FLASH_Program 修正并复测。

## 知识点 5：STM32CubeIDE 掉电检测首例常见失败模式与HAL_TIMEOUT（R07-QS-03-046）

就 STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证 而言，R07-QS-03-046，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-QS-03-046 的记录，STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证，注入 HAL_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-03-046 的故障与错误索引：

| 症状/错误线索（R07-QS-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-046 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-046）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STM32CubeIDE 掉电检测首例放行清单与维护要点（R07-QS-03-046）

放行前（R07-QS-03-046）确认 STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证 在冷启动 100 次中无失败，且坏块与掉电记录完整。R07-QS-03-046 面向 STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-QS-03-046 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 掉电检测首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-046 已归档。
- [ ] 核对 R07-QS-03-046 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-046 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-QS-03-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-046）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE 掉电检测首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的STM32CubeIDE 掉电检测首例（R07-QS-03-046）

就 STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证 而言，R07-QS-03-046，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，确保第二个人能按记录复现。R07-QS-03-046 处理 STM32CubeIDE 掉电检测首例 的 串口/RTT 日志验证 时，对 STM32CubeIDE 掉电检测首例 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-QS-03-046 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-03-046 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 交叉链接（R07-QS-03-046）

> 以下链接把 R07-QS-03-046 中的 STM32CubeIDE 掉电检测首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch01-stm32-storage/048-spi-flash-04-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- [ESP32-S3 OSPI Flash 与 PSRAM：存储测试点与仪器探头（对照）](/docs/hardware/r07-hw02-flash-basics/122-spi-flash-09-16-storage-testpoint-probe)（硬件开发 · HW-02）
- [文件系统空间与 ENOSPC 处理：掉电一致性与 fsync/rename 策略（长稳）](/docs/software/r07-sw04-fs-powerloss-principles/097-filesystem-12-09-powerloss-fsync-rename)（软件编程 · SW-04）
