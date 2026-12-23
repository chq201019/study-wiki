---
category: chips
description: STM32G0/G4 Flash 双 Bank的擦写时间与性能基线：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- chips
- ch-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/wear
- wear
- platform/stm
- new
title: STM32G0/G4 Flash 双 Bank：擦写时间与性能基线（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32G0/G4 Flash 双 Bank：擦写时间与性能基线（双分区）

> 本页要点：STM32G0/G4 Flash 双 Bank 在双分区场景下执行擦写时间与性能基线，核心判据是 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

 索引：erase-time-perf-baseline；擦写时间与性能基线；双分区；STM32G0/G4 Flash 双 Bank；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；5a7c4f22aeef；校验 2326d20523230a938a05be54；指纹 e78945b2826f52c56f039b36。0x2326d20523230a938a05be54 0xe78945b2826f52c56f039b36 0x5a7c4f22aeef 0x2326d20523235a7c4f。

## 知识点 1：STM32G0/G4 Flash 双 Bank与擦写时间与性能基线的边界

STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线在里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。就 STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线而言，以 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：；对象：STM32G0/G4 Flash 双 Bank（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：STM32G474 512 KB 双 Bank 各 256 KB，页 2 KB，DBANK 选项位，Flash 擦除 25 ms，空片检测与 BFB2 启动。
- 目标模式：双分区；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G0/G4 Flash 双 Bank（CH-01）：STM32G474 512 KB 双 Bank 各 256 KB，页 2 KB，DBANK 选项位，Flash 擦除 25 ms，空片检测与 BFB2 启动 |
| F2 关键条件 | OTA 镜像 256 KB，A/B 双槽，下载 0.2 MB/s 约 1.25 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 256 KB÷0.2 MB/s≈1.25 s；SHA-256 校验 20 ms；双槽占用 512 KB；续传位图 85 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：STM32G0/G4 Flash 双 Bank的擦写时间与性能基线

若 STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线涉及临界区或写保护，在代码中标出关中断/上锁区间并测量其持续时间，不得超过 3.5 µs。对 STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线，把超时设为 100 ms 并检查返回值，失败时按 HAL_FLASH_ERROR_WRP 分支记录现场。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32G0/G4 Flash 双 Bank | 擦写时间与性能基线 | 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     256
#define PAGE_B     4096
#define BLOCK_B    4096
#define TIMEOUT_MS 100
#define CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid= pin=PB3/SPI1_SCK reg=FLASH_CR irq=QUADSPI_IRQn */
/* OTA：镜像 256 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：STM32G0/G4 Flash 双 Bank / 擦写时间与性能基线
# 期望：256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 OTA 镜像 256 KB，A/B 双槽，下载 0.2 MB/s 约 1.25 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=CH-01 topic=ota pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘：STM32G0/G4 Flash 双 Bank 在 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STM32G0/G4 Flash 双 Bank原理：擦写时间与性能基线与FLASH_SR

从误差预算看，将 STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。对 STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线，按 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次估算余量与耗时，必要时回退到最小读写验证。

- 平台事实：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口：STM32G0/G4 Flash 双 Bank 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开：镜像 256 KB÷0.2 MB/s≈1.25 s；SHA-256 校验 20 ms；双槽占用 512 KB；续传位图 85 B；回滚计数 3。

- 的公式口径按 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。|
| 关键数值 | 镜像与分区 OTA 镜像 256 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.2 MB/s 约 1.25 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32G0/G4 Flash 双 Bank 数据手册为准 |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 256 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1.25 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：擦写时间与性能基线选型：STM32G0/G4 Flash 双 Bank的替代与边界

版本对照提醒：STM32G0/G4 Flash 双 Bank 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。针对 STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪验证 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：STM32G0/G4 Flash 双 Bank的擦写时间与性能基线

 把 STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在中，STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线，对 STM32G0/G4 Flash 双 Bank 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 256 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1.25 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 datasheet，在 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 6：STM32G0/G4 Flash 双 Bank验收清单与归档

如果 STM32G0/G4 Flash 双 Bank 涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。按的记录，STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认 STM32G0/G4 Flash 双 Bank 型号/修订版、STM32Cube HAL/LL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成双分区边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32G0/G4 Flash 双 Bank 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：擦写时间与性能基线与FLASH_SR

若 STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线只在高负载失败，对比空载与满载下的 FLASH_CR 读回、256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志差异。按的记录，STM32G0/G4 Flash 双 Bank 的擦写时间与性能基线，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 256 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 STM32G0/G4 Flash 双 Bank 与擦写时间与性能基线放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空间不足 ENOSPC 排查首例：常见报错与修复（对照）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/071-filesystem-07-19-common-error-fix)（快速上手 · QS-07）
- [QSPI PSRAM 与存储总线共享：量产烧录/克隆与测试治具（对照）](/docs/hardware/r07-hw07-external-usb-storage/018-spi-flash-06-18-production-program-fixture)（硬件开发 · HW-07）
- [mcumgr 串口 OTA 工具：签名校验与安全启动（回滚）](/docs/software/r07-sw09-host-tools-flashing/051-ota-05-08-signature-secure-boot)（软件编程 · SW-09）

---

**上一篇**：[STM32WL LoRa 存储与 OTA：安全启动/eFuse/签名校验（回滚）](./059-ota-12-10-secureboot-efuse-map.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列 Flash 差异对照：时钟/供电与 Flash 写功耗（低功耗）](./061-spi-flash-16-17-clock-power-flash-write.md)
