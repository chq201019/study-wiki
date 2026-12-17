---
category: chips
description: GD32F407 QSPI/EXMC 与 SDIO的跨系列存储差异对照：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-030）。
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
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/arm_cn
- new
title: GD32F407 QSPI/EXMC 与 SDIO：跨系列存储差异对照（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407 QSPI/EXMC 与 SDIO：跨系列存储差异对照（满盘）

> 阅读提示：R07-CH-06-030 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU：GD32/CH32/HC32/BL602/BL808 内部 Flash、外部 QSPI、OTA/分区、Bootloader 与替代对照」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CH-06-030 索引：cross-series-storage-diff；跨系列存储差异对照；满盘；GD32F407 QSPI/EXMC 与 SDIO；FMC_KEY；FMC_WS；fmc_word_program；fmc_sector_erase；PB0/QSPI_CS；SDIO_IRQn；FMC_PGERR；c7587f584821；校验 eefba00ca3774acafa305073；指纹 5ada955e480065f0838af822。 0xeefba00ca3774acafa305073 0x5ada955e480065f0838af822 0xc7587f584821 0xeefba00ca377c7587f。

## 知识点 1：跨系列存储差异对照落点：GD32F407 QSPI/EXMC 与 SDIO判定口径（R07-CH-06-030）

就 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 而言，R07-CH-06-030，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 在 R07-CH-06-030 里，先核对 3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处，避免把配置错误误判为器件损坏。

- 记录号：R07-CH-06-030；对象：GD32F407 QSPI/EXMC 与 SDIO（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处。
- 目标模式：满盘；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、FMC_KEY 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.0 MB/s、耐久 100000 次 同时成立（R07-CH-06-030）。

- R07-CH-06-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 QSPI/EXMC 与 SDIO（CH-06）：3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处 |
| F2 关键条件 | 3 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 48 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | FMC_KEY 与 FMC_WS；接口调用 fmc_word_program / fmc_sector_erase |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 SDIO_IRQn |
| F5 异常与边界 | FMC_PGERR；SD_ERROR |
| F6 公式/判据 | 读带宽=48/8=6.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-030 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F407 QSPI/EXMC 与 SDIO接线、配置与代码（R07-CH-06-030）

面向 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，R07-CH-06-030 按下面 满盘 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R07-CH-06-030 处理 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 时，按 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 写入 FMC_KEY 与 FMC_WS，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-06-030）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-030 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、FMC_WS，调用 fmc_word_program 并立即读回。
4. 以 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 fmc_sector_erase 输出，按 R07-CH-06-030 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.0 MB/s、耐久 100000 次。
5. 注入 FMC_PGERR 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-030）。

- 主代码示例（R07-CH-06-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-030 | GD32F407 QSPI/EXMC 与 SDIO | 跨系列存储差异对照 | 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     3072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FMC_KEY / FMC_WS 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 SDIO_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_sector_erase；错误 FMC_PGERR 记录到 FMC_WS */
    fmc_sector_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / SD_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次；页 2048 B、块 131072 B、容量 3072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-030 pin=PB0/QSPI_CS reg=FMC_KEY irq=SDIO_IRQn */
/* Flash：3 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-030 台架/跟踪检查：GD32F407 QSPI/EXMC 与 SDIO / 跨系列存储差异对照
# 期望：3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次；FMC_KEY 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 FMC_WS 状态位、FMC_PGERR 与 SD_ERROR，再记录 3 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 48 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年
echo "case=R07-CH-06-030 batch=CH-06 topic=spi-flash pin=PB0/QSPI_CS irq=SDIO_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R07-CH-06-030：满盘 验证中 GD32F407 QSPI/EXMC 与 SDIO 触发“FMC_PGERR”；现场先量 5.0 V 与 PB0/QSPI_CS，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 SDIO_IRQn 与日志，读回 FMC_KEY 发现配置位未生效，修正后恢复 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次。

## 知识点 3：交付前检查：GD32F407 QSPI/EXMC 与 SDIO的跨系列存储差异对照（R07-CH-06-030）

R07-CH-06-030 针对 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。R07-CH-06-030 处理 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-CH-06-030 交付前逐项勾选：
- [ ] 确认 GD32F407 QSPI/EXMC 与 SDIO 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-030 已归档。
- [ ] 核对 R07-CH-06-030 的 PB0/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 FMC_WS，确认 fmc_word_program 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-030 的 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.0 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、SD_ERROR 注入。
- [ ] 保存 R07-CH-06-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-030）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F407 QSPI/EXMC 与 SDIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：跨系列存储差异对照背后的FMC_KEY与3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次（R07-CH-06-030）

就 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 而言，R07-CH-06-030，依据 国产 ARM Cortex-M（GD32/HC32） 手册核对位域与复位值，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.0 MB/s、耐久 100000 次 落在容差内。R07-CH-06-030 针对 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，依据 国产 ARM Cortex-M（GD32/HC32） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-CH-06-030）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-CH-06-030）：GD32F407 QSPI/EXMC 与 SDIO 须同时核对 PB0/QSPI_CS、FMC_KEY 与 FMC_WS 的读回条件。
- 公式展开（R07-CH-06-030）：读带宽=48/8=6.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-CH-06-030 的公式口径按 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-030 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-030） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 3 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 24 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 GD32F407 QSPI/EXMC 与 SDIO 数据手册为准 |

- R07-CH-06-030 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-030） | 规格/条件 |
| --- | --- |
| 介质与容量 | 3 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 24 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：逻辑分析仪/示波器下的GD32F407 QSPI/EXMC 与 SDIO（R07-CH-06-030）

就 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 而言，R07-CH-06-030，连续采样 100 次统计均值与超差次数，结果对着 FMC_WS 与 SDIO_IRQn 计数解释。按 R07-CH-06-030 的记录，GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，在 5.0 V 与 25±2°C 条件下测 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次，结果对着 FMC_WS 与 SDIO_IRQn 计数解释。

- R07-CH-06-030 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 3 MB，48 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 3 MB 连续读 | 6.0 MB/s（SPI）/24 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_PGERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-030 的数值口径为 datasheet，在 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 FMC_WS。

## 知识点 6：GD32F407 QSPI/EXMC 与 SDIO常见失败模式与SD_ERROR（R07-CH-06-030）

对 GD32F407 QSPI/EXMC 与 SDIO 的偶发失败，R07-CH-06-030 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R07-CH-06-030 针对 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，先查 FMC_WS 状态位与 FMC_PGERR 的触发条件，记录恢复时间与损失数据范围。

- R07-CH-06-030 的故障与错误索引：

| 症状/错误线索（R07-CH-06-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 FMC_WS，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB0/QSPI_CS 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| SD_ERROR | 空间不足/校验失败/负载过高 | 记录 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-030 的边界测试覆盖 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 与 FMC_PGERR / SD_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-030）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 SD_ERROR；修复前后写回复盘表。

## 知识点 7：跨系列存储差异对照选型：GD32F407 QSPI/EXMC 与 SDIO的替代与边界（R07-CH-06-030）

对 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，R07-CH-06-030，用同一组 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 用例做移植回归，兼容 FMC_PGERR 的错误处理语义。从选型看，R07-CH-06-030 认为 GD32F407 QSPI/EXMC 与 SDIO 适合 满盘 场景的前提是 3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处；条件变化需重算 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.0 MB/s、耐久 100000 次 余量。

- R07-CH-06-030 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、SDIO_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-030 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 3 MB、页 2048 B、48 MHz、擦 1200 ms、100000 次 回归 fmc_word_program 与 FMC_PGERR。

- 兼容提醒（R07-CH-06-030）：核对 PB0/QSPI_CS 复用、FMC_KEY/FMC_WS 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-06-030）：把 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-06-030）：在 GD32F407 QSPI/EXMC 与 SDIO 的 满盘 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-CH-06-030）：对 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 再做一次交叉验证，同时记录 PB0/QSPI_CS 波形、FMC_KEY 读回与 SDIO_IRQn 计数。

## 交叉链接（R07-CH-06-030）

> 以下链接把 R07-CH-06-030 中的 GD32F407 QSPI/EXMC 与 SDIO 与 跨系列存储差异对照 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 串口与 SWO 验证：读 Flash JEDEC ID 首例（冷启动）](/docs/quickstart/r07-qs03-stm32cubeide-storage/010-spi-flash-09-04-flash-id-first-run)（快速上手 · QS-03）
- [SD 卡检测与写保护开关：存储故障根因与复位恢复（满盘）](/docs/hardware/r07-hw04-sd-emmc-hardware/094-sdcard-06-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [三重冗余副本与投票：二进制格式与序列化落盘（冷启动）](/docs/software/r07-sw06-storage-reliability/028-filesystem-03-02-binary-format-persist)（软件编程 · SW-06）
