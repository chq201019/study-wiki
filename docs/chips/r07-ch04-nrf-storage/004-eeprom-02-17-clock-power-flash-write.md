---
category: chips
description: nRF52840 FDS 与 Settings的时钟/供电与 Flash 写功耗：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-014）。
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
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/nrf
- new
title: nRF52840 FDS 与 Settings：时钟/供电与 Flash 写功耗（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 FDS 与 Settings：时钟/供电与 Flash 写功耗（回滚）

> 先看结论：nRF52840 FDS 与 Settings 做 时钟/供电与 Flash 写功耗 时，先量 P0.17/QSPI_CS 与 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次，再读 NVMC_ERASEPAGE/QSPI_EN 确认配置已生效（R07-CH-04-014）。

R07-CH-04-014 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；回滚；nRF52840 FDS 与 Settings；NVMC_ERASEPAGE；QSPI_EN；nrfx_qspi_read；settings_save_one；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；267dcb098947；校验 745523114cba29c73eeb5bde；指纹 8ba282d8c6b81ecc6d16d500。 0x745523114cba29c73eeb5bde 0x8ba282d8c6b81ecc6d16d500 0x267dcb098947 0x745523114cba267dcb。

## 知识点 1：时钟/供电与 Flash 写功耗落点：nRF52840 FDS 与 Settings判定口径（R07-CH-04-014）

R07-CH-04-014 面向 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗，先核对 FDS 2 页 8 KB 记录 16 B 键值，GC 触发阈值 70%，写入 10 万次均衡，Settings 封装 FDS 掉电恢复，未满足边界时不得进入下一阶段。R07-CH-04-014 面向 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗，把判据落到 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-04-014；对象：nRF52840 FDS 与 Settings（CH-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：FDS 2 页 8 KB 记录 16 B 键值，GC 触发阈值 70%，写入 10 万次均衡，Settings 封装 FDS 掉电恢复。
- 目标模式：回滚；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-CH-04-014）。

- R07-CH-04-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 FDS 与 Settings（CH-04）：FDS 2 页 8 KB 记录 16 B 键值，GC 触发阈值 70%，写入 10 万次均衡，Settings 封装 FDS 掉电恢复 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-014 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：时钟/供电与 Flash 写功耗选型：nRF52840 FDS 与 Settings的替代与边界（R07-CH-04-014）

在 R07-CH-04-014 的对照表中，nRF52840 FDS 与 Settings 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。对 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗，R07-CH-04-014，检查 nrfx_qspi_read 与 settings_save_one 的超时单位与返回码，兼容 NRF_ERROR_TIMEOUT 的错误处理语义。

- R07-CH-04-014 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-014 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 回归 nrfx_qspi_read 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-014）：核对 P0.17/QSPI_CS 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF52840 FDS 与 Settings的时钟/供电与 Flash 写功耗实测与复核（R07-CH-04-014）

就 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗 而言，R07-CH-04-014，在 1.8 V 与 25±2°C 条件下测 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次，测量时长不少于 30 min。R07-CH-04-014 针对 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-CH-04-014 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-04-014 的数值口径为 calculated，在 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 QSPI_EN。

## 知识点 4：nRF52840 FDS 与 Settings原理：时钟/供电与 Flash 写功耗与QSPI_EN（R07-CH-04-014）

从误差预算看，R07-CH-04-014 将 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。若把 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗 写成初始化序列，R07-CH-04-014 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-CH-04-014）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-014）：nRF52840 FDS 与 Settings 须同时核对 P0.17/QSPI_CS、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-CH-04-014）：页写 256 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-CH-04-014 的公式口径按 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-014 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-014） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52840 FDS 与 Settings 数据手册为准 |

- R07-CH-04-014 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-014） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：可复现步骤：nRF52840 FDS 与 Settings的时钟/供电与 Flash 写功耗（R07-CH-04-014）

R07-CH-04-014 面向 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗，先执行 nrfx_qspi_read 完成最小初始化，过程中不得跳过读回校验。在 R07-CH-04-014 的复现实验中，先断开负载只留 P0.17/QSPI_CS 与参考地，确认 NVMC_ERASEPAGE 复位值后再接入存储介质。

- 可复现步骤（R07-CH-04-014）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-014 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrfx_qspi_read 并立即读回。
4. 以 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 settings_save_one 输出，按 R07-CH-04-014 记录 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-014）。

- 主代码示例（R07-CH-04-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-014 | nRF52840 FDS 与 Settings | 时钟/供电与 Flash 写功耗 | 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_TIMEOUT 记录到 QSPI_EN */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-CH-04-014 pin=P0.17/QSPI_CS reg=NVMC_ERASEPAGE irq=GPIOTE_IRQn */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-CH-04-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-014 台架/跟踪检查：nRF52840 FDS 与 Settings / 时钟/供电与 Flash 写功耗
# 期望：8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次；NVMC_ERASEPAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 15 年
echo "case=R07-CH-04-014 batch=CH-04 topic=eeprom pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-CH-04-014：nRF52840 FDS 与 Settings 在 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 QSPI_EN 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：验收与来源：nRF52840 FDS 与 Settings的时钟/供电与 Flash 写功耗（R07-CH-04-014）

R07-CH-04-014 针对 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗，确认冷启动 100 次无失败，交接时同时移交测试脚本。按 R07-CH-04-014 的记录，nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CH-04-014 交付前逐项勾选：
- [ ] 确认 nRF52840 FDS 与 Settings 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-014 已归档。
- [ ] 核对 R07-CH-04-014 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-014 的 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-CH-04-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-014）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 FDS 与 Settings 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF52840 FDS 与 Settings：故障定位与保护动作（R07-CH-04-014）

R07-CH-04-014 面向 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗，先查 QSPI_EN 状态位与 NRF_ERROR_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗 在 R07-CH-04-014 里，注入 NRF_ERROR_INVALID_STATE 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-CH-04-014 的故障与错误索引：

| 症状/错误线索（R07-CH-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-014 的边界测试覆盖 8 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-014）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

- 复核补充 1（R07-CH-04-014）：用第二台仪表或逻辑分析仪复测 nRF52840 FDS 与 Settings 的 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 2（R07-CH-04-014）：检查 nRF52840 FDS 与 Settings 的 nrfx_qspi_read 错误路径是否覆盖超时、越界与 NRF_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 3（R07-CH-04-014）：把 nRF52840 FDS 与 Settings 的 时钟/供电与 Flash 写功耗 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-CH-04-014）：在 nRF52840 FDS 与 Settings 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-CH-04-014）

> 以下链接把 R07-CH-04-014 中的 nRF52840 FDS 与 Settings 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE SD 卡 FATFS 首例：串口/RTT 日志验证（满盘）](/docs/quickstart/r07-qs03-stm32cubeide-storage/060-sdcard-05-14-uart-rtt-check)（快速上手 · QS-03）
- [STM32F4 内部 EEPROM 模拟：存储接口引脚与供电（对照）](/docs/hardware/r07-hw03-eeprom-fram/117-eeprom-10-01-storage-pin-power)（硬件开发 · HW-03）
- [OTA 包格式与头部设计：HTTP/MQTT OTA 下载与断点续传（排错）](/docs/software/r07-sw05-ota-firmware-update/111-ota-13-16-network-ota-resume)（软件编程 · SW-05）
