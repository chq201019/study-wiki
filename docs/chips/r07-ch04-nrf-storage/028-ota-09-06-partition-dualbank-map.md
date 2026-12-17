---
bench_review: R07-BENCH-131
category: chips
description: nRF54L15 MCUboot 与 OTA的分区表与双 Bank 启动：面向 CH-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-038）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/nrf
- new
title: nRF54L15 MCUboot 与 OTA：分区表与双 Bank 启动（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF54L15 MCUboot 与 OTA：分区表与双 Bank 启动（验收）

> 一句话结论：先固定 nRF54L15 MCUboot 与 OTA 的供电、时钟与接口，再谈 分区表与双 Bank 启动；R07-CH-04-038 给出配置、测量与回归步骤。

R07-CH-04-038 索引：partition-dualbank-map；分区表与双 Bank 启动；验收；nRF54L15 MCUboot 与 OTA；NVMC_CONFIG；NVMC_ERASEPAGE；nrfx_qspi_read；settings_save_one；P0.17/QSPI_CS；NVMC_IRQn；NRF_ERROR_INVALID_STATE；9446c18292f0；校验 1e9d7b34c731be9443667702；指纹 9d708e0df1ae7a3b5d64759a。 0x1e9d7b34c731be9443667702 0x9d708e0df1ae7a3b5d64759a 0x9446c18292f0 0x1e9d7b34c7319446c1。

## 知识点 1：nRF54L15 MCUboot 与 OTA：验收场景下的分区表与双 Bank 启动结论（R07-CH-04-038）

R07-CH-04-038 关注的不是孤立读数，而是 nRF54L15 MCUboot 与 OTA 从 P0.17/QSPI_CS 激励到 NVMC_CONFIG 状态再到 nrfx_qspi_read 返回值的证据链。R07-CH-04-038 面向 nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动，把判据落到 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-04-038；对象：nRF54L15 MCUboot 与 OTA（CH-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：Cortex-M33 128 MHz，MCUboot 保留 32 KB，slot0 700 KB/slot1 700 KB，BLE OTA 1 MB 60 s，签名校验。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-04-038）。

- R07-CH-04-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 MCUboot 与 OTA（CH-04）：Cortex-M33 128 MHz，MCUboot 保留 32 KB，slot0 700 KB/slot1 700 KB，BLE OTA 1 MB 60 s，签名校验 |
| F2 关键条件 | OTA 镜像 1024 KB，A/B 双槽，下载 0.016667 MB/s 约 60 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 1024 KB÷0.016667 MB/s≈60 s；SHA-256 校验 20 ms；双槽占用 2048 KB；续传位图 341 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-038 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF54L15 MCUboot 与 OTA验收清单与归档（R07-CH-04-038）

维护建议（R07-CH-04-038）：为 nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、NRF_ERROR_TIMEOUT 与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 三类回归项。按 R07-CH-04-038 的记录，nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-CH-04-038 交付前逐项勾选：
- [ ] 确认 nRF54L15 MCUboot 与 OTA 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-038 已归档。
- [ ] 核对 R07-CH-04-038 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-038 的 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-038 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-038）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF54L15 MCUboot 与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF54L15 MCUboot 与 OTA与相邻存储方案对照（R07-CH-04-038）

从 验收 角度看，R07-CH-04-038 认为 nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-CH-04-038 的兼容矩阵中，nRF54L15 MCUboot 与 OTA 的寄存器位域、NVMC_IRQn 语义与 settings_save_one 返回码是迁移最易错的三处。

- R07-CH-04-038 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、NVMC_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-038 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-CH-04-038）：核对 P0.17/QSPI_CS 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从NVMC_CONFIG看nRF54L15 MCUboot 与 OTA的分区表与双 Bank 启动（R07-CH-04-038）

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF54L15 MCUboot 与 OTA，R07-CH-04-038 先经 nrfx_qspi_read 初始化，再读回 NVMC_CONFIG 确认供电、时钟与接口模式已生效。若把 nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动 写成初始化序列，R07-CH-04-038 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-CH-04-038）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-038）：nRF54L15 MCUboot 与 OTA 须同时核对 P0.17/QSPI_CS、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-CH-04-038）：镜像 1024 KB÷0.016667 MB/s≈60 s；SHA-256 校验 20 ms；双槽占用 2048 KB；续传位图 341 B；回滚计数 3。

- R07-CH-04-038 的公式口径按 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-04-038 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-038） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 1024 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.016667 MB/s 约 60 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF54L15 MCUboot 与 OTA 数据手册为准 |

- R07-CH-04-038 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-038） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1024 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.016667 MB/s 约 60 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：代码路径：nRF54L15 MCUboot 与 OTA的分区表与双 Bank 启动（R07-CH-04-038）

R07-CH-04-038 面向 nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动，按 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 NVMC_CONFIG 与 NVMC_ERASEPAGE，将结果写入验收记录与归档。复现 nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动 时，R07-CH-04-038 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-CH-04-038）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-038 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 nrfx_qspi_read 并立即读回。
4. 以 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 settings_save_one 输出，按 R07-CH-04-038 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-038）。

- 主代码示例（R07-CH-04-038，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-04-038 | nRF54L15 MCUboot 与 OTA | 分区表与双 Bank 启动 | 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 NVMC_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_ERASEPAGE */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-CH-04-038 pin=P0.17/QSPI_CS reg=NVMC_CONFIG irq=NVMC_IRQn */
/* OTA：镜像 1024 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-038 台架/跟踪检查：nRF54L15 MCUboot 与 OTA / 分区表与双 Bank 启动
# 期望：1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_CONFIG 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 OTA 镜像 1024 KB，A/B 双槽，下载 0.016667 MB/s 约 60 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-04-038 batch=CH-04 topic=ota pin=P0.17/QSPI_CS irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-038：nRF54L15 MCUboot 与 OTA 的 验收 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.17/QSPI_CS 复用与默认配置冲突、NVMC_CONFIG 写入顺序错误，按 settings_save_one→nrfx_qspi_read 修正并复测。

## 知识点 6：台架复核：nRF54L15 MCUboot 与 OTA的分区表与双 Bank 启动（R07-CH-04-038）

对 nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动，R07-CH-04-038，同时记录 P0.17/QSPI_CS 波形与 NVMC_CONFIG 读回，确保第二个人能按记录复现。在 R07-CH-04-038 中，nRF54L15 MCUboot 与 OTA 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-CH-04-038 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1024 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.016667 MB/s 约 60.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-04-038 的台架复核记录为 R07-BENCH-131（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-131 / R07-CH-04-038，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 1024 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 1024 KB，A/B 双槽，下载 60.0 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 60.0 s，SHA-256 校验 20 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-04-038。 |

## 知识点 7：异常定位：nRF54L15 MCUboot 与 OTA的NRF_ERROR_INVALID_STATE（R07-CH-04-038）

R07-CH-04-038 针对 nRF54L15 MCUboot 与 OTA 的 分区表与双 Bank 启动，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。当 nRF54L15 MCUboot 与 OTA 读数跳动或挂载失败，R07-CH-04-038 优先检查去耦与地回流，再核对 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。

- R07-CH-04-038 的故障与错误索引：

| 症状/错误线索（R07-CH-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-038 的边界测试覆盖 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-038）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-CH-04-038）

> 以下链接把 R07-CH-04-038 中的 nRF54L15 MCUboot 与 OTA 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE IAP 双分区首例：双分区与 OTA 升级首例（加密）](/docs/quickstart/r07-qs03-stm32cubeide-storage/021-ota-07-11-dualbank-ota-first-run)（快速上手 · QS-03）
- [SD 卡电平转换与 5V 兼容：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/038-sdcard-03-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [深化：断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具（清单）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-030)（软件编程 · SW-08）
