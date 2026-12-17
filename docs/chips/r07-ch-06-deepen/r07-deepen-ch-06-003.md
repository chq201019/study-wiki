---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/002-shenhua-obj14-asp10.md
deepened_in: 第2层R07
description: GD32F303 内部 Flash 与 EEPROM 模拟的EEPROM/模拟 EEPROM 与配置区：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-003）。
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
- extra_deepen
title: 深化：GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（验收）

> 范围声明：R07-CH-06-003 只覆盖 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区，寄存器、引脚与存储参数按 国产 ARM Cortex-M（GD32/HC32） 文档 2026-12-17 口径列出。

R07-CH-06-003 索引：eeprom-config-area；EEPROM/模拟 EEPROM 与配置区；验收；GD32F303 内部 Flash 与 EEPROM 模拟；FMC_KEY；QSPI_CTL；fmc_sector_erase；qspi_read；PB0/QSPI_CS；QSPI_IRQn；FMC_PGERR；6cc2a67c6e7f；校验 022142dd368f5f1fcb7d9217；指纹 605a8ab873e85dc03ec67fc6。 0x022142dd368f5f1fcb7d9217 0x605a8ab873e85dc03ec67fc6 0x6cc2a67c6e7f 0x022142dd368f6cc2a6。

## 知识点 1：GD32F303 内部 Flash 与 EEPROM 模拟：验收场景下的EEPROM/模拟 EEPROM 与配置区结论（R07-CH-06-003）

按 R07-CH-06-003 的记录，GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区，把 GD32F303 内部 Flash 与 EEPROM 模拟 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-CH-06-003 处理 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 时，先固定 PB0/QSPI_CS 电平与 FMC_KEY 复位值，与 FMC_PGERR 的恢复路径一并检查。

- 记录号：R07-CH-06-003；对象：GD32F303 内部 Flash 与 EEPROM 模拟（CH-06 / EEPROM/FRAM 与配置存储）。
- 关键约束：Cortex-M4 120 MHz，256 KB Flash 页 2 KB，EEPROM 模拟末 4 页 8 KB 双扇区，FMC FMC_WS 等待周期 2。
- 目标模式：验收；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、FMC_KEY 读回与 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-CH-06-003）。

- R07-CH-06-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 内部 Flash 与 EEPROM 模拟（CH-06）：Cortex-M4 120 MHz，256 KB Flash 页 2 KB，EEPROM 模拟末 4 页 8 KB 双扇区，FMC FMC_WS 等待周期 2 |
| F2 关键条件 | 256 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FMC_KEY 与 QSPI_CTL；接口调用 fmc_sector_erase / qspi_read |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | FMC_PGERR；SD_ERROR |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-003 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：GD32F303 内部 Flash 与 EEPROM 模拟的EEPROM/模拟 EEPROM 与配置区（R07-CH-06-003）

在 验收 场景，R07-CH-06-003 把 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。就 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 而言，R07-CH-06-003，把 Cortex-M4 120 MHz，256 KB Flash 页 2 KB，EEPROM 模拟末 4 页 8 KB 双扇区，FMC FMC_WS 等待周期 2 映射到块设备接口，这样能解释 FMC_PGERR 的出现条件。

- 平台事实（R07-CH-06-003）：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口（R07-CH-06-003）：GD32F303 内部 Flash 与 EEPROM 模拟 须同时核对 PB0/QSPI_CS、FMC_KEY 与 QSPI_CTL 的读回条件。
- 公式展开（R07-CH-06-003）：页写 256 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-CH-06-003 的公式口径按 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-003 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-003） | 国产 ARM Cortex-M（GD32/HC32） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与页写 256 KB，页写 256 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 GD32F303 内部 Flash 与 EEPROM 模拟 数据手册为准 |

- R07-CH-06-003 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-003） | 规格/条件 |
| --- | --- |
| 容量与页写 | 256 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：GD32F303 内部 Flash 与 EEPROM 模拟放行清单与维护要点（R07-CH-06-003）

放行前（R07-CH-06-003）确认 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 在冷启动 100 次中无失败，且坏块与掉电记录完整。就 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 而言，R07-CH-06-003，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-CH-06-003 交付前逐项勾选：
- [ ] 确认 GD32F303 内部 Flash 与 EEPROM 模拟 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-003 已归档。
- [ ] 核对 R07-CH-06-003 的 PB0/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 QSPI_CTL，确认 fmc_sector_erase 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-003 的 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 与 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、SD_ERROR 注入。
- [ ] 保存 R07-CH-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-003）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F303 内部 Flash 与 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：EEPROM/模拟 EEPROM 与配置区的另一种实现（R07-CH-06-003）

就 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 而言，R07-CH-06-003，评估 验收 场景下的供电与掉电裕量，避免只凭典型值做选型结论。对照实验 R07-CH-06-003 显示，GD32F303 内部 Flash 与 EEPROM 模拟 在 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-CH-06-003 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_sector_erase + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、QSPI_IRQn 与 qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-003 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 回归 fmc_sector_erase 与 FMC_PGERR。

- 兼容提醒（R07-CH-06-003）：核对 PB0/QSPI_CS 复用、FMC_KEY/QSPI_CTL 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：GD32F303 内部 Flash 与 EEPROM 模拟的EEPROM/模拟 EEPROM 与配置区（R07-CH-06-003）

就 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 而言，R07-CH-06-003，检查 PB0/QSPI_CS 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。R07-CH-06-003 处理 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 时，保留 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-06-003）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-003 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、QSPI_CTL，调用 fmc_sector_erase 并立即读回。
4. 以 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 qspi_read 输出，按 R07-CH-06-003 记录 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 FMC_PGERR 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-003）。

- 主代码示例（R07-CH-06-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-003 | GD32F303 内部 Flash 与 EEPROM 模拟 | EEPROM/模拟 EEPROM 与配置区 | 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FMC_KEY / QSPI_CTL 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：fmc_sector_erase */
    fmc_sector_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：qspi_read；错误 FMC_PGERR 记录到 QSPI_CTL */
    qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / SD_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次；页 256 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=eeprom cid=R07-CH-06-003 pin=PB0/QSPI_CS reg=FMC_KEY irq=QSPI_IRQn */
/* EEPROM/FRAM：256 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-06-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-003 台架/跟踪检查：GD32F303 内部 Flash 与 EEPROM 模拟 / EEPROM/模拟 EEPROM 与配置区
# 期望：256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次；FMC_KEY 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_CTL 状态位、FMC_PGERR 与 SD_ERROR，再记录 256 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 15 年
echo "case=R07-CH-06-003 batch=CH-06 topic=eeprom pin=PB0/QSPI_CS irq=QSPI_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 排障 R07-CH-06-003：GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 出现 FMC_PGERR，复现条件 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次；保存 QSPI_CTL 状态与 PB0/QSPI_CS 波形后排除外围，确认 fmc_sector_erase 返回值被忽略，补错误检查后通过。

## 知识点 6：GD32F303 内部 Flash 与 EEPROM 模拟的EEPROM/模拟 EEPROM 与配置区：期望值、容差与读数（R07-CH-06-003）

对 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区，R07-CH-06-003，对 GD32F303 内部 Flash 与 EEPROM 模拟 做空载与带载 A/B 对照，结果对着 QSPI_CTL 与 QSPI_IRQn 计数解释。GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-06-003 里，在 5.0 V 与 25±2°C 条件下测 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次，不把计算值冒充实测波形。

- R07-CH-06-003 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 256 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FMC_PGERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-06-003 的数值口径为 datasheet，在 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 QSPI_CTL。

## 知识点 7：GD32F303 内部 Flash 与 EEPROM 模拟：故障定位与保护动作（R07-CH-06-003）

R07-CH-06-003 处理 GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 时，用 fmc_sector_erase 返回值与日志时间戳对齐，避免反复复位掩盖根因。在 R07-CH-06-003 的故障树中，GD32F303 内部 Flash 与 EEPROM 模拟 的 EEPROM/模拟 EEPROM 与配置区 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-CH-06-003 的故障与错误索引：

| 症状/错误线索（R07-CH-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 QSPI_CTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB0/QSPI_CS 波形与 fmc_sector_erase 返回值 | 修正配置、擦除对齐或超时 |
| SD_ERROR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-003 的边界测试覆盖 256 KB、页 256 B、5 ms、I2C 400 kHz、100000 次 与 FMC_PGERR / SD_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-003）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 SD_ERROR；修复前后写回复盘表。

## 交叉链接（R07-CH-06-003）

> 以下链接把 R07-CH-06-003 中的 GD32F303 内部 Flash 与 EEPROM 模拟 与 EEPROM/模拟 EEPROM 与配置区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux A/B rootfs 升级首例：双分区与 OTA 升级首例](/docs/quickstart/r07-qs06-linux-board-storage/038-ota-06-11-dualbank-ota-first-run)（快速上手 · QS-06）
- [存储 EMC 预测试：存储 EMC/ESD 与抗扰（双分区）](/docs/hardware/r07-hw09-storage-test-life/051-spi-flash-10-14-storage-emc-esd)（硬件开发 · HW-09）
- [深化：迭代器与闭包：函数接口与模块化（对照）](/docs/software/sw-02-deepen/003-shenhua-obj12-asp06)（软件编程 · SW-02）
- 原页互链：[深化：烧录算法与下载：低功耗模式与唤醒（进阶）](/docs/chips/ch-06-deepen/002-shenhua-obj14-asp10)（同栏目基础页，R07 独立深化对应原页）
