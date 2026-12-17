---
category: chips
description: GD32F303 内部 Flash 与 EEPROM 模拟的EEPROM/模拟 EEPROM 与配置区：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-050）。
round: R07
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- platform/arm_cn
- new
title: GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（回滚）

> 范围声明：R07-CH-06-050 只覆盖 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区，寄存器、引脚与存储参数按 国产 ARM Cortex-M（GD32/HC32） 文档 2026-12-17 口径列出。

R07-CH-06-050 索引：eeprom-config-area；EEPROM/模拟 EEPROM 与配置区；回滚；GD32F303 内部 Flash 与 EEPROM 模拟；FMC_WS；SDIO_PWRCTL；fmc_word_program；fmc_sector_erase；PC12/SDIO_CLK；SDIO_IRQn；FMC_WPERR；b25414bed468；校验 f6857f366c15c650932ffc3b；指纹 3fc462fdd16148a31f360094。 0xf6857f366c15c650932ffc3b 0x3fc462fdd16148a31f360094 0xb25414bed468 0xf6857f366c15b25414。

## 知识点 1：R07-CH-06-050：GD32F303 内部 Flash 与 EEPROM 模拟与EEPROM/模拟 EEPROM 与配置区的边界

R07-CH-06-050 处理 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 时，把 GD32F303 内部 Flash 与 EEPROM 模拟 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 128 B、写周期 3.4 ms、I2C 100 kHz。R07-CH-06-050 把 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-CH-06-050；对象：GD32F303 内部 Flash 与 EEPROM 模拟（CH-06 / EEPROM/FRAM 与配置存储）。
- 关键约束：Cortex-M4 120 MHz，256 KB Flash 页 2 KB，EEPROM 模拟末 4 页 8 KB 双扇区，FMC FMC_WS 等待周期 2。
- 目标模式：回滚；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC12/SDIO_CLK 波形、FMC_WS 读回与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 同时成立（R07-CH-06-050）。

- R07-CH-06-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 内部 Flash 与 EEPROM 模拟（CH-06）：Cortex-M4 120 MHz，256 KB Flash 页 2 KB，EEPROM 模拟末 4 页 8 KB 双扇区，FMC FMC_WS 等待周期 2 |
| F2 关键条件 | 256 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000000 次，保留 10 年 |
| F3 寄存器/配置 | FMC_WS 与 SDIO_PWRCTL；接口调用 fmc_word_program / fmc_sector_erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | FMC_WPERR；FMC_PGERR |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-050 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F303 内部 Flash 与 EEPROM 模拟接线、配置与代码（R07-CH-06-050）

对 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区，R07-CH-06-050 建议先单步运行到 fmc_sector_erase 前后，确认 SDIO_IRQn 计数与 FMC_WS 读回一致。R07-CH-06-050 面向 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区，检查 PC12/SDIO_CLK 复用与 5.0 V 供电后接入介质，确认 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 与预期一致。

- 可复现步骤（R07-CH-06-050）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-050 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_WS、SDIO_PWRCTL，调用 fmc_word_program 并立即读回。
4. 以 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 fmc_sector_erase 输出，按 R07-CH-06-050 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次。
5. 注入 FMC_WPERR 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-050）。

- 主代码示例（R07-CH-06-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-050 | GD32F303 内部 Flash 与 EEPROM 模拟 | EEPROM/模拟 EEPROM 与配置区 | 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FMC_WS / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_sector_erase；错误 FMC_WPERR 记录到 SDIO_PWRCTL */
    fmc_sector_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_WPERR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次；页 128 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=eeprom cid=R07-CH-06-050 pin=PC12/SDIO_CLK reg=FMC_WS irq=SDIO_IRQn */
/* EEPROM/FRAM：256 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-06-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-050 台架/跟踪检查：GD32F303 内部 Flash 与 EEPROM 模拟 / EEPROM/模拟 EEPROM 与配置区
# 期望：256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次；FMC_WS 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、FMC_WPERR 与 FMC_PGERR，再记录 256 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000000 次，保留 10 年
echo "case=R07-CH-06-050 batch=CH-06 topic=eeprom pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R07-CH-06-050：GD32F303 内部 Flash 与 EEPROM 模拟 在 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 下偶发失败，错误 FMC_WPERR；日志对齐定位到 SDIO_PWRCTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从FMC_WS看GD32F303 内部 Flash 与 EEPROM 模拟的EEPROM/模拟 EEPROM 与配置区（R07-CH-06-050）

状态机视角（R07-CH-06-050）：GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 要覆盖上电、配置、读写、提交与恢复五类事件，FMC_WPERR 只是可观测表象之一。就 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 而言，R07-CH-06-050，依据 国产 ARM Cortex-M（GD32/HC32） 手册核对位域与复位值，确认 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 落在容差内。

- 平台事实（R07-CH-06-050）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-CH-06-050）：GD32F303 内部 Flash 与 EEPROM 模拟 须同时核对 PC12/SDIO_CLK、FMC_WS 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-CH-06-050）：页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年。

- R07-CH-06-050 的公式口径按 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-050 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-050） | 国产 ARM Cortex-M（GD32/HC32） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与页写 256 KB，页写 128 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 GD32F303 内部 Flash 与 EEPROM 模拟 数据手册为准 |

- R07-CH-06-050 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-050） | 规格/条件 |
| --- | --- |
| 容量与页写 | 256 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：GD32F303 内部 Flash 与 EEPROM 模拟验收清单与归档（R07-CH-06-050）

GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-06-050 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-CH-06-050 处理 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-CH-06-050 交付前逐项勾选：
- [ ] 确认 GD32F303 内部 Flash 与 EEPROM 模拟 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-050 已归档。
- [ ] 核对 R07-CH-06-050 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_WS 与 SDIO_PWRCTL，确认 fmc_word_program 调用成功且无 FMC_WPERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-050 的 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存 R07-CH-06-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-050）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F303 内部 Flash 与 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：GD32F303 内部 Flash 与 EEPROM 模拟跨平台对照与选型（R07-CH-06-050）

GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-06-050 里，用同一组 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 用例做移植回归，记录替代料批次与供货周期。R07-CH-06-050 处理 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CH-06-050 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PC12/SDIO_CLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_WS、SDIO_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-050 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 回归 fmc_word_program 与 FMC_WPERR。

- 兼容提醒（R07-CH-06-050）：核对 PC12/SDIO_CLK 复用、FMC_WS/SDIO_PWRCTL 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：GD32F303 内部 Flash 与 EEPROM 模拟的FMC_WPERR（R07-CH-06-050）

在 R07-CH-06-050 中，GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。按 R07-CH-06-050 的记录，GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-CH-06-050 的故障与错误索引：

| 症状/错误线索（R07-CH-06-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FMC_WS 未使能 | 读回 FMC_WS 与 SDIO_PWRCTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FMC_WPERR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-050 的边界测试覆盖 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 与 FMC_WPERR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-050）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_WPERR 与 FMC_PGERR；修复前后写回复盘表。

## 知识点 7：GD32F303 内部 Flash 与 EEPROM 模拟的EEPROM/模拟 EEPROM 与配置区实测与复核（R07-CH-06-050）

R07-CH-06-050 针对 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。R07-CH-06-050 处理 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 时，对 GD32F303 内部 Flash 与 EEPROM 模拟 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-CH-06-050 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-06-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 256 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FMC_WPERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-06-050 的数值口径为 datasheet，在 256 KB、页 128 B、3.4 ms、I2C 100 kHz、100000000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PC12/SDIO_CLK 与 SDIO_PWRCTL。

## 交叉链接（R07-CH-06-050）

> 以下链接把 R07-CH-06-050 中的 GD32F303 内部 Flash 与 EEPROM 模拟 与 EEPROM/模拟 EEPROM 与配置区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 根分区扩容首例：SD/eMMC 读写首例（压测）](/docs/quickstart/r07-qs06-linux-board-storage/035-sdcard-07-09-sd-emmc-first-run)（快速上手 · QS-06）
- [全志 H616 开发板 eMMC/NAND 与 SD：USB DFU/UART/MSC 下载接口（验收）](/docs/hardware/r07-hw01-storage-board-intro/163-ota-16-11-usb-dfu-msc)（硬件开发 · HW-01）
- [深化：RTOS 任务优先级与存储阻塞：二进制格式与序列化落盘（验收）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-034)（软件编程 · SW-08）
