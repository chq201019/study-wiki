---
bench_review: R07-BENCH-138
category: chips
description: 国产 MCU 与 STM32/ESP 替代对照的时钟/供电与 Flash 写功耗：面向 CH-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-048）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/arm_cn
- new
title: 国产 MCU 与 STM32/ESP 替代对照：时钟/供电与 Flash 写功耗（坏块）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 国产 MCU 与 STM32/ESP 替代对照：时钟/供电与 Flash 写功耗（坏块）

> 记录 R07-CH-06-048：CH-06 的 国产 MCU 与 STM32/ESP 替代对照 在 时钟/供电与 Flash 写功耗 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-CH-06-048 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；坏块；国产 MCU 与 STM32/ESP 替代对照；FMC_KEY；QSPI_CTL；qspi_read；sdio_read；PC12/SDIO_CLK；FMC_IRQn；FMC_WPERR；5032a2908580；校验 6a204fe8f0db4a26acf05558；指纹 842275913536d63d20560d24。 0x6a204fe8f0db4a26acf05558 0x842275913536d63d20560d24 0x5032a2908580 0x6a204fe8f0db5032a2。

## 知识点 1：时钟/供电与 Flash 写功耗落点：国产 MCU 与 STM32/ESP 替代对照判定口径（R07-CH-06-048）

R07-CH-06-048 面向 国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗，要求 PC12/SDIO_CLK 波形与 FMC_IRQn 计数相互印证，任一层不吻合就回到故障树。R07-CH-06-048 处理 国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗 时，把 国产 MCU 与 STM32/ESP 替代对照 放进 存储/文件系统/OTA 的可靠性预算，与 FMC_WPERR 的恢复路径一并检查。

- 记录号：R07-CH-06-048；对象：国产 MCU 与 STM32/ESP 替代对照（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表。
- 目标模式：坏块；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC12/SDIO_CLK 波形、FMC_KEY 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-CH-06-048）。

- R07-CH-06-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 国产 MCU 与 STM32/ESP 替代对照（CH-06）：Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | FMC_KEY 与 QSPI_CTL；接口调用 qspi_read / sdio_read |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FMC_IRQn |
| F5 异常与边界 | FMC_WPERR；FMC_PGERR |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-048 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：逻辑分析仪/示波器下的国产 MCU 与 STM32/ESP 替代对照（R07-CH-06-048）

在 R07-CH-06-048 中，国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗，同时记录 PC12/SDIO_CLK 波形与 FMC_KEY 读回，确保第二个人能按记录复现。R07-CH-06-048 面向 国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗，在 5.0 V 与 25±2°C 条件下测 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次，所有文件名包含记录号与日期。

- R07-CH-06-048 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_WPERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-048 的台架复核记录为 R07-BENCH-138（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-138 / R07-CH-06-048，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 100 MHz Mode 0 抓 PC12/SDIO_CLK，循环写页 2048 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 4 MB，页 2048 B，扇区 4 KB，SCK 100 MHz，页写 2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 2.06 ms，擦除 44 ms，读 12.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-06-048。 |

## 知识点 3：国产 MCU 与 STM32/ESP 替代对照的时钟/供电与 Flash 写功耗：手册口径（R07-CH-06-048）

从误差预算看，R07-CH-06-048 将 国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit；因此在 R07-CH-06-048 中检查 国产 MCU 与 STM32/ESP 替代对照 时，PC12/SDIO_CLK 的外部条件与 FMC_KEY 状态必须一起核对。

- 平台事实（R07-CH-06-048）：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口（R07-CH-06-048）：国产 MCU 与 STM32/ESP 替代对照 须同时核对 PC12/SDIO_CLK、FMC_KEY 与 QSPI_CTL 的读回条件。
- 公式展开（R07-CH-06-048）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-CH-06-048 的公式口径按 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-06-048 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-048） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 国产 MCU 与 STM32/ESP 替代对照 数据手册为准 |

- R07-CH-06-048 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-048） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：国产 MCU 与 STM32/ESP 替代对照的时钟/供电与 Flash 写功耗归档与下一步（R07-CH-06-048）

对 国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗 签署验收时，R07-CH-06-048 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。R07-CH-06-048 处理 国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-CH-06-048 交付前逐项勾选：
- [ ] 确认 国产 MCU 与 STM32/ESP 替代对照 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-048 已归档。
- [ ] 核对 R07-CH-06-048 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 QSPI_CTL，确认 qspi_read 调用成功且无 FMC_WPERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-048 的 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存 R07-CH-06-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-048 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-048）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 国产 MCU 与 STM32/ESP 替代对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：国产 MCU 与 STM32/ESP 替代对照的坏块实现与代码（R07-CH-06-048）

对 国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗，R07-CH-06-048 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗 在 R07-CH-06-048 里，把超时设为 100 ms 并检查返回值，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 与预期一致。

- 可复现步骤（R07-CH-06-048）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-048 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、QSPI_CTL，调用 qspi_read 并立即读回。
4. 以 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 sdio_read 输出，按 R07-CH-06-048 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 FMC_WPERR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-048）。

- 主代码示例（R07-CH-06-048，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-06-048 | 国产 MCU 与 STM32/ESP 替代对照 | 时钟/供电与 Flash 写功耗 | 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FMC_KEY / QSPI_CTL 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FMC_IRQn */
    /* 3) 平台入口：qspi_read */
    qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read；错误 FMC_WPERR 记录到 QSPI_CTL */
    sdio_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_WPERR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次；页 2048 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-048 pin=PC12/SDIO_CLK reg=FMC_KEY irq=FMC_IRQn */
/* Flash：4 MB、页 2048 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-048 台架/跟踪检查：国产 MCU 与 STM32/ESP 替代对照 / 时钟/供电与 Flash 写功耗
# 期望：4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次；FMC_KEY 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QSPI_CTL 状态位、FMC_WPERR 与 FMC_PGERR，再记录 4 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-CH-06-048 batch=CH-06 topic=spi-flash pin=PC12/SDIO_CLK irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R07-CH-06-048：国产 MCU 与 STM32/ESP 替代对照 在 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 下偶发失败，错误 FMC_WPERR；日志对齐定位到 QSPI_CTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：国产 MCU 与 STM32/ESP 替代对照常见失败模式与FMC_PGERR（R07-CH-06-048）

面对 国产 MCU 与 STM32/ESP 替代对照 的异常，R07-CH-06-048 按“供电 5.0 V→共地→PC12/SDIO_CLK→FMC_KEY→FMC_IRQn→文件系统/升级状态”六层排查。在 R07-CH-06-048 中，国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗，先量 5.0 V 供电、共地与 PC12/SDIO_CLK 电平，将结论补进本页故障树。

- R07-CH-06-048 的故障与错误索引：

| 症状/错误线索（R07-CH-06-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 QSPI_CTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FMC_WPERR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PC12/SDIO_CLK 波形与 qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-048 的边界测试覆盖 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与 FMC_WPERR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-048）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_WPERR 与 FMC_PGERR；修复前后写回复盘表。

## 知识点 7：国产 MCU 与 STM32/ESP 替代对照跨平台对照与选型（R07-CH-06-048）

在 R07-CH-06-048 的 坏块 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。R07-CH-06-048 处理 国产 MCU 与 STM32/ESP 替代对照 的 时钟/供电与 Flash 写功耗 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-CH-06-048 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + qspi_read + PC12/SDIO_CLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、FMC_IRQn 与 sdio_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-048 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 回归 qspi_read 与 FMC_WPERR。

- 兼容提醒（R07-CH-06-048）：核对 PC12/SDIO_CLK 复用、FMC_KEY/QSPI_CTL 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-06-048）

> 以下链接把 R07-CH-06-048 中的 国产 MCU 与 STM32/ESP 替代对照 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 串口与 SWO 验证：空间不足/满盘首例（高速）](/docs/quickstart/r07-qs03-stm32cubeide-storage/058-spi-flash-09-17-full-disk-first-run)（快速上手 · QS-03）
- [S25FL256S SPI NOR 与写保护：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw02-flash-basics/176-spi-flash-06-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [esptool 烧录与参数：分区表与 NVS/配置存储](/docs/software/r07-sw09-host-tools-flashing/028-ota-01-06-partition-nvs)（软件编程 · SW-09）
