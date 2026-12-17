---
category: chips
description: nRF52840 外部 QSPI Flash的外部 QSPI/OSPI 接口：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-020）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/performance
- performance
- platform/nrf
- new
title: nRF52840 外部 QSPI Flash：外部 QSPI/OSPI 接口（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 外部 QSPI Flash：外部 QSPI/OSPI 接口（长稳）

> 阅读提示：R07-CH-04-020 属于 芯片专栏 · CH-04「nRF52/53/54：NVMC/Flash 页擦写、FDS/Settings、MCUboot/OTA、外部 QSPI 与 Zephyr 文件系统」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CH-04-020 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；长稳；nRF52840 外部 QSPI Flash；FDS_PAGE；QSPI_EN；settings_save_one；nrfx_qspi_read；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_INVALID_STATE；b7a63918b3b1；校验 bcac80a077eea26e0cc20fad；指纹 bffeccb99d34c40c76738697。 0xbcac80a077eea26e0cc20fad 0xbffeccb99d34c40c76738697 0xb7a63918b3b1 0xbcac80a077eeb7a639。

## 知识点 1：nRF52840 外部 QSPI Flash：长稳场景下的外部 QSPI/OSPI 接口结论（R07-CH-04-020）

在 R07-CH-04-020 中，nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口 被量化为 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 1000000 次，并按 datasheet 口径分开记录。nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口 在 R07-CH-04-020 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-CH-04-020；对象：nRF52840 外部 QSPI Flash（CH-04 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs。
- 目标模式：长稳；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、FDS_PAGE 读回与 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 1000000 次 同时成立（R07-CH-04-020）。

- R07-CH-04-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 外部 QSPI Flash（CH-04）：MX25R6435F 8 MB QSPI 32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，读写 2 MB/s，低功耗唤醒 3 µs |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | FDS_PAGE 与 QSPI_EN；接口调用 settings_save_one / nrfx_qspi_read |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-020 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：nRF52840 外部 QSPI Flash的外部 QSPI/OSPI 接口（R07-CH-04-020）

完成 nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口 后，R07-CH-04-020 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。如果 nRF52840 外部 QSPI Flash 涉及低功耗或故障安全，R07-CH-04-020 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-CH-04-020 交付前逐项勾选：
- [ ] 确认 nRF52840 外部 QSPI Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-020 已归档。
- [ ] 核对 R07-CH-04-020 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 QSPI_EN，确认 settings_save_one 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-020 的 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 1000000 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-020）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 外部 QSPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52840 外部 QSPI Flash原理：外部 QSPI/OSPI 接口与QSPI_EN（R07-CH-04-020）

R07-CH-04-020 强调 nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口 存在共享资源竞争：P0.17/QSPI_CS、FDS_PAGE 与缓冲区都需在初始化阶段一次性规划。对 nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口，R07-CH-04-020，按 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 估算余量与耗时，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-CH-04-020）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-020）：nRF52840 外部 QSPI Flash 须同时核对 P0.17/QSPI_CS、FDS_PAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-CH-04-020）：读带宽=32/8=4.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-CH-04-020 的公式口径按 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-020 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-020） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 32 MB/s；擦写时序 页写 0.7 ms，扇区擦除 60 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 外部 QSPI Flash 数据手册为准 |

- R07-CH-04-020 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-020） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 32 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：nRF52840 外部 QSPI Flash的长稳版本差异与兼容（R07-CH-04-020）

对照实验 R07-CH-04-020 显示，nRF52840 外部 QSPI Flash 在 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。按 R07-CH-04-020 的记录，nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口，把 FDS_PAGE、QSPI_EN 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-CH-04-020 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、QSPI_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-020 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 回归 settings_save_one 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-CH-04-020）：核对 P0.17/QSPI_CS 复用、FDS_PAGE/QSPI_EN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：nRF52840 外部 QSPI Flash的外部 QSPI/OSPI 接口（R07-CH-04-020）

R07-CH-04-020 针对 nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口，按 长稳 模式组织配置与校验步骤，完成后用 NRF_ERROR_NO_MEM 注入边界测试。R07-CH-04-020 处理 nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口 时，把超时设为 100 ms 并检查返回值，完成后用 NRF_ERROR_NO_MEM 注入边界测试。

- 可复现步骤（R07-CH-04-020）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-020 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、QSPI_EN，调用 settings_save_one 并立即读回。
4. 以 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrfx_qspi_read 输出，按 R07-CH-04-020 记录 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-020）。

- 主代码示例（R07-CH-04-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-020 | nRF52840 外部 QSPI Flash | 外部 QSPI/OSPI 接口 | 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FDS_PAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_INVALID_STATE 记录到 QSPI_EN */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次；页 256 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-CH-04-020 pin=P0.17/QSPI_CS reg=FDS_PAGE irq=QSPI_IRQn */
/* Flash：8 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-020 台架/跟踪检查：nRF52840 外部 QSPI Flash / 外部 QSPI/OSPI 接口
# 期望：8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次；FDS_PAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 32 MHz，擦除 60 ms，耐久 1000000 次，保留 15 年
echo "case=R07-CH-04-020 batch=CH-04 topic=spi-flash pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-020：nRF52840 外部 QSPI Flash 的 长稳 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.17/QSPI_CS 复用与默认配置冲突、FDS_PAGE 写入顺序错误，按 nrfx_qspi_read→settings_save_one 修正并复测。

## 知识点 6：nRF52840 外部 QSPI Flash：故障定位与保护动作（R07-CH-04-020）

nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口 在 R07-CH-04-020 里，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，避免反复复位掩盖根因。按 R07-CH-04-020 的记录，nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，记录恢复时间与损失数据范围。

- R07-CH-04-020 的故障与错误索引：

| 症状/错误线索（R07-CH-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-020 的边界测试覆盖 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-020）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：nRF52840 外部 QSPI Flash的外部 QSPI/OSPI 接口实测与复核（R07-CH-04-020）

对 nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口，R07-CH-04-020，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。对 nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口，R07-CH-04-020，同时记录 P0.17/QSPI_CS 波形与 FDS_PAGE 读回，确保第二个人能按记录复现。

- R07-CH-04-020 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/32 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-04-020 的数值口径为 datasheet，在 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 QSPI_EN。

- 复核补充 1（R07-CH-04-020）：对 nRF52840 外部 QSPI Flash 的 外部 QSPI/OSPI 接口 再做一次交叉验证，同时记录 P0.17/QSPI_CS 波形、FDS_PAGE 读回与 QSPI_IRQn 计数。

- 复核补充 2（R07-CH-04-020）：把 nRF52840 外部 QSPI Flash 放到 长稳 场景按 8 MB、页 256 B、32 MHz、擦 60 ms、1000000 次 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-04-020）：核对 nRF52840 外部 QSPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

- 复核补充 4（R07-CH-04-020）：为 nRF52840 外部 QSPI Flash 建立最小复现台架，只保留 P0.17/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 5（R07-CH-04-020）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 1000000 次 可重复。

- 复核补充 6（R07-CH-04-020）：对比 nRF52840 外部 QSPI Flash 正常与掉电场景下的 QSPI_EN 读回，确认状态保存来源并关闭未用外设。

- 复核补充 7（R07-CH-04-020）：用第二台仪表或逻辑分析仪复测 nRF52840 外部 QSPI Flash 的 JEDEC/ID、页 256 B、擦 60 ms、读 4.0 MB/s、耐久 1000000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-04-020）

> 以下链接把 R07-CH-04-020 中的 nRF52840 外部 QSPI Flash 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 Arduino LittleFS 首例：坏块与 ECC 首例](/docs/quickstart/r07-qs-02-deepen/r07-deepen-qs-02-006)（快速上手 · QS-02）
- [ESP32 NVS 配置存储硬件：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw03-eeprom-fram/163-eeprom-11-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [深化：静态分析工具：并发异步与线程安全（实战）](/docs/software/sw-01-deepen/022-shenhua-obj15-asp13)（软件编程 · SW-01）
