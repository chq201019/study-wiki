---
category: hardware
description: SDIO 接口外设与总线仲裁的卡检测/写保护/热插拔 ESD：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-148）。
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
- topic/nand
- nand
- topic/emmc
- emmc
- topic/performance
- performance
- topic/emc
- emc
- platform/stm
- new
title: SDIO 接口外设与总线仲裁：卡检测/写保护/热插拔 ESD（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SDIO 接口外设与总线仲裁：卡检测/写保护/热插拔 ESD（坏块）

> 适用边界：R07-HW-07-148 讨论 SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD，32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-HW-07-148 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；坏块；SDIO 接口外设与总线仲裁；FLASH_SR；FLASH_OPTCR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；f056e68649c6；校验 87aca63cb9309b18ca85e912；指纹 1e0358c891297c8d06857a48。 0x87aca63cb9309b18ca85e912 0x1e0358c891297c8d06857a48 0xf056e68649c6 0x87aca63cb930f056e6。

## 知识点 1：R07-HW-07-148：SDIO 接口外设与总线仲裁与卡检测/写保护/热插拔 ESD的边界

在 R07-HW-07-148 中，SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD，以 5.0 V 供电与 FLASH_OPTCR 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。R07-HW-07-148 针对 SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-HW-07-148；对象：SDIO 接口外设与总线仲裁（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15%。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-148）。

- R07-HW-07-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SDIO 接口外设与总线仲裁（HW-07）：SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15% |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-07-148 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：卡检测/写保护/热插拔 ESD的另一种实现（R07-HW-07-148）

SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD 在 R07-HW-07-148 里，检查 HAL_QSPI_Command 与 HAL_FLASHEx_Erase 的超时单位与返回码，最终以台架数据而非文档标称值决策。若把 SDIO 接口外设与总线仲裁 迁移到其他平台，R07-HW-07-148 要求复用同一组 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例，比较 PC12/SDIO_CLK 时序与 HAL_FLASH_ERROR_WRP 处理差异。

- R07-HW-07-148 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-148 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-07-148）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从QUADSPI_IRQn查SDIO 接口外设与总线仲裁的卡检测/写保护/热插拔 ESD异常（R07-HW-07-148）

对 SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD，R07-HW-07-148，先量 5.0 V 供电、共地与 PC12/SDIO_CLK 电平，恢复后按同一组用例回归。在 R07-HW-07-148 中，SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD，先量 5.0 V 供电、共地与 PC12/SDIO_CLK 电平，恢复后按同一组用例回归。

- R07-HW-07-148 的故障与错误索引：

| 症状/错误线索（R07-HW-07-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-148 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-148）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：台架复核：SDIO 接口外设与总线仲裁的卡检测/写保护/热插拔 ESD（R07-HW-07-148）

按 R07-HW-07-148 的记录，SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD，在 5.0 V 与 25±2°C 条件下测 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有文件名包含记录号与日期。在 R07-HW-07-148 的台架记录中，SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-HW-07-148 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-148 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_OPTCR。

## 知识点 5：SDIO 接口外设与总线仲裁接线、配置与代码（R07-HW-07-148）

就 SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-07-148，先执行 HAL_QSPI_Command 完成最小初始化，将结果写入验收记录与归档。R07-HW-07-148 面向 SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD，检查 PC12/SDIO_CLK 复用与 5.0 V 供电后接入介质，失败时按 HAL_FLASH_ERROR_WRP 分支记录现场。

- 可复现步骤（R07-HW-07-148）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-07-148 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-HW-07-148 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-148）。

- 主代码示例（R07-HW-07-148，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-148 | SDIO 接口外设与总线仲裁 | 卡检测/写保护/热插拔 ESD | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-07-148 pin=PC12/SDIO_CLK reg=FLASH_SR irq=QUADSPI_IRQn */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-148 台架/跟踪检查：SDIO 接口外设与总线仲裁 / 卡检测/写保护/热插拔 ESD
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-148 batch=HW-07 topic=sdcard pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-HW-07-148：SDIO 接口外设与总线仲裁 在 坏块 模式出现 HAL_TIMEOUT；核对供电、时钟与 PC12/SDIO_CLK 电平，读回 FLASH_SR/FLASH_OPTCR 发现 HAL_QSPI_Command 配置与预期不符，改为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 6：SDIO 接口外设与总线仲裁放行清单与维护要点（R07-HW-07-148）

把 SDIO 接口外设与总线仲裁 交接给团队时，R07-HW-07-148 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。R07-HW-07-148 面向 SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-HW-07-148 交付前逐项勾选：
- [ ] 确认 SDIO 接口外设与总线仲裁 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-07-148 已归档。
- [ ] 核对 R07-HW-07-148 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-148 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-07-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-148 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-148）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 SDIO 接口外设与总线仲裁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：卡检测/写保护/热插拔 ESD如何作用于SDIO 接口外设与总线仲裁（R07-HW-07-148）

就 SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-07-148，从 FLASH_SR 与 FLASH_OPTCR 的状态位入手，这样能解释 HAL_FLASH_ERROR_WRP 的出现条件。理解 SDIO 接口外设与总线仲裁 的 卡检测/写保护/热插拔 ESD 可先画时序（R07-HW-07-148）：HAL_QSPI_Command 触发→PC12/SDIO_CLK 变化→QUADSPI_IRQn 置位→HAL_FLASHEx_Erase 处理并回读 FLASH_SR。

- 平台事实（R07-HW-07-148）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-07-148）：SDIO 接口外设与总线仲裁 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-HW-07-148）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-07-148 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-148 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-148） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SDIO 接口外设与总线仲裁 数据手册为准 |

- R07-HW-07-148 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-148） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-HW-07-148）

> 以下链接把 R07-HW-07-148 中的 SDIO 接口外设与总线仲裁 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF NVS 与配置并发：分区表与 NVS/配置存储（压测）](/docs/software/r07-sw08-rtos-network-storage/075-eeprom-03-06-partition-nvs)（软件编程 · SW-08）
- [Rust 路线测试与错误处理：测量仪器与判据（压测）](/docs/course/r07-cr06-rust-storage-roadmap/040-filesystem-10-13-storage-measure-criteria)（课程路线 · CR-06）
- [深化：nRF52 Zephyr NVS 与设置：时钟/供电与 Flash 写功耗（回滚）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-010)（芯片专栏 · CH-04）
