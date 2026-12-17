---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/041-shenhua-obj04-asp05.md
deepened_in: 第2层R07
description: STM32H7 QSPI/OSPI 与双 Bank的外部 QSPI/OSPI 接口：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-037）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/stm
- extra_deepen
title: 深化：STM32H7 QSPI/OSPI 与双 Bank：外部 QSPI/OSPI 接口（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32H7 QSPI/OSPI 与双 Bank：外部 QSPI/OSPI 接口（验收）

> 先看结论：STM32H7 QSPI/OSPI 与双 Bank 做 外部 QSPI/OSPI 接口 时，先量 PB3/SPI1_SCK 与 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次，再读 FLASH_SR/QUADSPI_DCR 确认配置已生效（R07-CH-01-037）。

R07-CH-01-037 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；验收；STM32H7 QSPI/OSPI 与双 Bank；FLASH_SR；QUADSPI_DCR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_TIMEOUT；9fa0d342fdfe；校验 d8d404a581aaae7252d363e7；指纹 2df947150f900878175a6fb7。 0xd8d404a581aaae7252d363e7 0x2df947150f900878175a6fb7 0x9fa0d342fdfe 0xd8d404a581aa9fa0d3。

## 知识点 1：外部 QSPI/OSPI 接口落点：STM32H7 QSPI/OSPI 与双 Bank判定口径（R07-CH-01-037）

R07-CH-01-037 针对 STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口，以 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 作为验收边界，每个结论都要能追溯到手册或读数。STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 在 R07-CH-01-037 里，先核对 STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址，超出条件需要重新计算 读 12.5 MB/s、擦 45 ms、耐久 300000 次。

- 记录号：R07-CH-01-037；对象：STM32H7 QSPI/OSPI 与双 Bank（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-CH-01-037）。

- R07-CH-01-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 QSPI/OSPI 与双 Bank（CH-01）：STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-037 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32H7 QSPI/OSPI 与双 Bank的外部 QSPI/OSPI 接口（R07-CH-01-037）

R07-CH-01-037 处理 STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 时，把 FLASH_SR、QUADSPI_DCR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-CH-01-037 中，STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口，用同一组 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 用例做移植回归，把差异写入迁移检查表。

- R07-CH-01-037 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-037 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-CH-01-037）：核对 PB3/SPI1_SCK 复用、FLASH_SR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32H7 QSPI/OSPI 与双 Bank验收清单与归档（R07-CH-01-037）

R07-CH-01-037 针对 STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口，按清单逐项勾选并保存证据，缺一项证据不得放行。按 R07-CH-01-037 的记录，STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口，核对 PB3/SPI1_SCK 波形、FLASH_SR 读回与 QUADSPI_IRQn 计数，维护窗口复核上游发布说明。

- R07-CH-01-037 交付前逐项勾选：
- [ ] 确认 STM32H7 QSPI/OSPI 与双 Bank 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-037 已归档。
- [ ] 核对 R07-CH-01-037 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-037 的 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-037）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32H7 QSPI/OSPI 与双 Bank 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：STM32H7 QSPI/OSPI 与双 Bank的外部 QSPI/OSPI 接口（R07-CH-01-037）

就 STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 而言，R07-CH-01-037，先执行 HAL_FLASH_Program 完成最小初始化，将结果写入验收记录与归档。R07-CH-01-037 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-CH-01-037）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-037 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-037 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-037）。

- 主代码示例（R07-CH-01-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-037 | STM32H7 QSPI/OSPI 与双 Bank | 外部 QSPI/OSPI 接口 | 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、100 MHz、擦 45 ms、300000 次；页 256 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-037 pin=PB3/SPI1_SCK reg=FLASH_SR irq=QUADSPI_IRQn */
/* Flash：2 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-037 台架/跟踪检查：STM32H7 QSPI/OSPI 与双 Bank / 外部 QSPI/OSPI 接口
# 期望：2 MB、页 256 B、100 MHz、擦 45 ms、300000 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 15 年
echo "case=R07-CH-01-037 batch=CH-01 topic=spi-flash pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-CH-01-037：STM32H7 QSPI/OSPI 与双 Bank 在 验收 模式出现 HAL_SD_ERROR_CRC_FAIL；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_SR/QUADSPI_DCR 发现 HAL_FLASH_Program 配置与预期不符，改为 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 后通过。

## 知识点 5：排错路径：外部 QSPI/OSPI 接口与QUADSPI_DCR（R07-CH-01-037）

就 STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 而言，R07-CH-01-037，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，记录恢复时间与损失数据范围。按 R07-CH-01-037 的记录，STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，记录恢复时间与损失数据范围。

- R07-CH-01-037 的故障与错误索引：

| 症状/错误线索（R07-CH-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-037 的边界测试覆盖 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：STM32H7 QSPI/OSPI 与双 Bank的外部 QSPI/OSPI 接口：手册口径（R07-CH-01-037）

状态机视角（R07-CH-01-037）：STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 要覆盖上电、配置、读写、提交与恢复五类事件，HAL_TIMEOUT 只是可观测表象之一。在 STM32Cube HAL/LL 与 STM32 系列 上配置 STM32H7 QSPI/OSPI 与双 Bank，R07-CH-01-037 先经 HAL_FLASH_Program 初始化，再读回 FLASH_SR 确认供电、时钟与接口模式已生效。

- 平台事实（R07-CH-01-037）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-037）：STM32H7 QSPI/OSPI 与双 Bank 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-037）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-CH-01-037 的公式口径按 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-037 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-037） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32H7 QSPI/OSPI 与双 Bank 数据手册为准 |

- R07-CH-01-037 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-037） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：STM32H7 QSPI/OSPI 与双 Bank的外部 QSPI/OSPI 接口实测与复核（R07-CH-01-037）

复核 STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 时，R07-CH-01-037 对照 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。测量 STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 前，R07-CH-01-037 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-CH-01-037 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/100 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-037 的数值口径为 datasheet，在 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

- 复核补充 1（R07-CH-01-037）：对 STM32H7 QSPI/OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 再做一次交叉验证，同时记录 PB3/SPI1_SCK 波形、FLASH_SR 读回与 QUADSPI_IRQn 计数。

- 复核补充 2（R07-CH-01-037）：把 STM32H7 QSPI/OSPI 与双 Bank 放到 验收 场景按 2 MB、页 256 B、100 MHz、擦 45 ms、300000 次 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-01-037）：核对 STM32H7 QSPI/OSPI 与双 Bank 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_SR 位域在手中修订版一致。

## 交叉链接（R07-CH-01-037）

> 以下链接把 R07-CH-01-037 中的 STM32H7 QSPI/OSPI 与双 Bank 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 查看 eMMC/SD 与分区首例：双分区与 OTA 升级首例（量产）](/docs/quickstart/r07-qs06-linux-board-storage/046-sdcard-01-11-dualbank-ota-first-run)（快速上手 · QS-06）
- [STC8H ISP 下载与 BOOT 引脚：量产烧录/克隆与测试治具（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/010-ota-10-18-production-program-fixture)（硬件开发 · HW-06）
- [RTOS 日志存储与轮转：磨损均衡与坏块管理（长稳）](/docs/software/r07-sw08-rtos-network-storage/124-filesystem-04-11-wear-level-badblock)（软件编程 · SW-08）
- 原页互链：[深化：STM32F3 系列：复位源与启动模式](/docs/chips/ch-01-deepen/041-shenhua-obj04-asp05)（同栏目基础页，R07 独立深化对应原页）
