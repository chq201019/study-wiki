# 第 26 轮 校验线 V 报告

- 轮次：第 26 轮（V 线）
- 分支 / 工作区：`kettu/session-c92b70-verify-18` / `D:\项目\study_wiki-worktrees\kettu-session-c92b70-ver-0184cdd9`
- 范围：`round-026.json` 中 4 个 V 任务（第 25 轮新建/扩写、首次过 V 的页）
- 方法：逐页抽可核查断言 → 对照 ESP-IDF v6.1.1 官方文档与固定 tag 源码、Bluetooth SIG Mesh Protocol v1.1.1 公开 HTML、Zephyr 官方文档/源码、BlueZ manpage；只改有证据的错误；每条给结论。
- 结论口径：**正确** = 与权威资料一致；**已改正** = 正文已按证据修改（含降级表述）；**降级** = 属"已改正"的子集，指无法核实后把绝对表述改软。

## 汇总

| 页面 | 行数（frontmatter 后非空） | 断言 | 正确 | 已改正 | 其中降级 | 参考资料 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `docs/course/l2-programming-model/component-cmake.mdx` | 339（原 339） | 40 | 33 | 7 | 1 | 6 |
| `docs/course/l2-programming-model/logging-backtrace.mdx` | 300（原 294） | 46 | 39 | 7 | 1 | 7 |
| `docs/course/l2-programming-model/partition-ota.mdx` | 302（原 301） | 48 | 37 | 11 | 2 | 6 |
| `docs/software/ble-mesh/01-provisioning.mdx` | 408（原 402） | 46 | 40 | 6 | 0 | 8 |
| **合计** | — | **180** | **149** | **31** | **4** | **27** |

未碰 `sidebars.ts`、未新增/删除页面、未改 E1/E2/Q 页、未改 `wiki_state.json`。

## 最有价值的 12 处发现

1. **`SRC_DIRS` 不递归**：ESP-IDF `tools/cmake/component.cmake` 用的是 `file(GLOB "${abs_dir}/*.c" ...)`，只扫给定目录下一层。原文写"递归收集"会让读者把子目录源码漏编。
2. **`COMPONENT_LIB` 不是注册时才有的变量**：它由 `idf_build_component` 设置；注册时创建的是库**目标**。原文把"变量存在"和"目标存在"混为一谈。
3. **`SOC_xxx_SUPPORTED` 的头文件是 `soc/soc_caps.h`**，不是 `soc/xxx_caps.h`（v6.1.1 实际路径 `components/soc/<target>/include/soc/soc_caps.h`）。
4. **`dependencies.lock` 不是无条件提交**：官方明确"有 Kconfig/本地 path 依赖时不要提交"（lock 会存本机路径）。原文的"提交到 git"会把本机路径带进仓库。
5. **Task WDT 默认不复位**：官方 Watchdogs 文档原文是 "default behaviour is to simply print a warning and a backtrace before continuing running the app"，要复位得开 `CONFIG_ESP_TASK_WDT_PANIC`。原文三处（表、正文、代码注释）都写成"复位"。
6. **Task WDT 不打印"所有任务栈"**：它打印未喂狗任务清单、各 CPU 当前任务和一条 backtrace。原文夸大了现场信息量。
7. **RTC WDT 管的是启动阶段**（ROM bootloader → `app_main`），不是"深度睡眠期间"。
8. **默认分区表不带 coredump 分区**：`partitions_singleapp.csv` / `partitions_two_ota.csv` 都没有；官方另有 `partitions_two_ota_coredump.csv` 模板。
9. **`idf.py openocd gdb` 不是合法命令**：官方 JTAG 文档给的是两个终端分别跑 `openocd -f board/esp32s3-builtin.cfg` 与 GDB `target remote :3333`。
10. **`idf.py -D PARTITION_TABLE_FILENAME=...` 不是有效覆盖**：分区表 CSV 由 Kconfig `CONFIG_PARTITION_TABLE_CUSTOM_FILENAME` / `PARTITION_CSV_PATH` 决定；`PARTITION_TABLE_FILENAME` 在 IDF 里不存在。
11. **`espressif/esp_https_ota` 不是组件管理器组件**（注册表 404，`idf.py add-dependency` 会失败）；`esp_https_ota` 是 IDF 自带组件（v6.1.1 `components/esp_https_ota/CMakeLists.txt` 可访问）。
12. **BLE Mesh 的 Provisioning Failed 是设备侧发**（D → P），不是双向：规范明确配网器遇错直接断开承载，由 Provisionee 发 Failed；原文写"双向"会误导排错方向。顺带把错误码表号从 Table 5.38 改为 v1.1.1 的 Table 5.41。

## V1 `component-cmake.mdx`（40 条）

证据标签：

- B1 = [ESP-IDF Build System](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/build-system.html)（Components / Multiple Components with the Same Name / Component Requirements / idf_component_register / Embedding Binary Data）
- B2 = [Component Configuration Guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/kconfig/component-configuration-guide.html)
- B3 = [idf_component.yml Manifest](https://docs.espressif.com/projects/idf-component-manager/en/latest/reference/manifest_file.html)
- B4 = [Component Manager Versioning](https://docs.espressif.com/projects/idf-component-manager/en/latest/reference/versioning.html)
- B5 = [Dependencies.lock](https://docs.espressif.com/projects/idf-component-manager/en/latest/reference/dependencies_lock.html)
- B6 = [idf.py 命令](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/tools/idf-py.html)
- B7 = `tools/cmake/component.cmake`（ESP-IDF v6.1.1）
- B8 = `tools/cmake/project_description.json.in`（ESP-IDF v6.1.1）
- B9 = `components/soc/esp32s3/include/soc/soc_caps.h`（ESP-IDF v6.1.1）

| # | 断言 | 结论 | 证据 |
| ---: | --- | --- | --- |
| 1 | 组件四类来源：工程、EXTRA_COMPONENT_DIRS、managed_components、IDF | 正确 | B1 §Multiple Components |
| 2 | 同名覆盖按"工程 > EXTRA > managed > IDF"，覆盖后要 reconfigure | 正确 | B1 同节 + Note |
| 3 | 目录里必须有 `CMakeLists.txt` 才算组件 | 正确 | B1 §A component is any directory... |
| 4 | 组件名就是目录名 | 正确 | B1 §idf_build_component / COMPONENT_NAME |
| 5 | `include/` 与 `src/` 分离是约定不是强制 | 正确 | B1 §Minimal Component CMakeLists |
| 6 | `idf_component_register` 的 14 个常用参数（SRCS/SRC_DIRS/EXCLUDE_SRCS/INCLUDE_DIRS/PRIV_INCLUDE_DIRS/REQUIRES/PRIV_REQUIRES/REQUIRED_IDF_TARGETS/EMBED_FILES/EMBED_TXTFILES/LDFRAGMENTS/WHOLE_ARCHIVE/KCONFIG/KCONFIG_PROJBUILD） | 正确 | B1 §idf_component_register 参数列表 |
| 7 | `SRC_DIRS` 递归收集目录下所有源文件 | **已改正**：只收集该目录下一层（`file(GLOB ...)`，不递归子目录） | B7 L292 |
| 8 | 纯配置组件"不产生库" | **已改正**：不产生静态库，构建系统建接口库 | B1 §idf_component_register: "config-only component and an interface library is created" |
| 9 | register 直接写在 CMakeLists 里、不能包函数/宏 | 正确 | B1 §idf_component_register "should be called ... directly" |
| 10 | register 尽量放在其它命令之前 | 正确 | B1 "recommended to be called before any other command" |
| 11 | `target_compile_options` 必须在 register 之后，因为 `COMPONENT_LIB` 注册时才存在 | **已改正**：变量由 `idf_build_component` 早就设好，注册时创建的是库目标 | B1 §Idf-component-properties（COMPONENT_LIB set by idf_build_component） |
| 12 | `main` 自动依赖构建里的所有组件 | 正确 | B1 §Main Component Requirements |
| 13 | REQUIRES/PRIV_REQUIRES 判断表（公开头文件/仅 .c/仅链接/没用） | 正确 | B1 §When Writing a Component |
| 14 | car→engine→spark_plug 的三轮车例子 | 正确 | B1 §Example of Component Requirements |
| 15 | common 组件清单（cxx/esp_libc/freertos/…/xtensa-riscv） | 正确 | B1 §Common Component Requirements |
| 16 | REQUIRES/PRIV_REQUIRES 不能依赖 `CONFIG_xxx` | 正确 | B1 "requirements are expanded before the configuration is loaded" |
| 17 | 循环依赖可编、环大可能 undefined reference；`LINK_INTERFACE_MULTIPLICITY 3` 是官方绕过 | 正确 | B1 §Circular Dependencies |
| 18 | `PRIV_INCLUDE_DIRS` 必须是相对组件目录的路径 | 正确 | B1 参数说明 "must be relative" |
| 19 | `INCLUDE_DIRS` 通常写相对路径（也可绝对） | 正确 | B1 §Minimal Component CMakeLists |
| 20 | `if(CONFIG_IDF_TARGET_xxx)` 在 CMake 配置期选源码 | 正确 | B1 §Optional Project Variables（CONFIG_IDF_TARGET） |
| 21 | `#if CONFIG_IDF_TARGET_xxx` 在预处理期裁剪 | 正确 | B1 同节 |
| 22 | `SOC_xxx_SUPPORTED` 宏来自 `soc/xxx_caps.h` | **已改正**：来自 `soc/soc_caps.h`（按芯片在 `components/soc/<target>/include/soc/`） | B9 路径 |
| 23 | `REQUIRED_IDF_TARGETS` 目标不符时构建报错 | 正确 | B1 §idf_component_register |
| 24 | Kconfig 菜单 + `CONFIG_` 宏生成 `sdkconfig.h` | 正确 | B2 §Kconfig 与 menuconfig |
| 25 | `Kconfig` 收在 Component configuration，`Kconfig.projbuild` 在顶层 | 正确 | B2 §Difference between Kconfig and Kconfig.projbuild |
| 26 | `sdkconfig.rename` 每行旧名新名，`!` 表示布尔取反 | 正确 | B2 §sdkconfig.rename |
| 27 | 没有 rename 时旧值被静默忽略 | 正确 | B2 "would be silently ignored" |
| 28 | `idf.py add-dependency` 引入组件、写进 `idf_component.yml` | 正确 | B3 §Dependencies + B6 |
| 29 | 版本范围 `1.2.3` / `^` / `~` / `~=` / `>=` / `*` 的等价区间 | 正确 | B4 §Range Specifications |
| 30 | `require: public/private/no` 的语义 | **已改正**：`no` = 只下载、不加进依赖（不参与编译链接） | B3 §require |
| 31 | `rules` 全部条件为真，`matches` 任一为真 | 正确 | B3 §matches / §rules |
| 32 | 条件里可用 `idf_version`、`target`、`$CONFIG{...}` | 正确 | B3 §if / §Kconfig options |
| 33 | `dependencies.lock` 应提交到 git | **已改正**：只依赖注册表/Git 时提交；有本地 `path` 依赖时不要提交 | B5 "If your project includes ... Kconfig Options, the dependencies.lock file should not be checked into version control" |
| 34 | 没有 `idf_component.yml` 时不会生成 lock | **降级**：改为"通常不会生成"（官方未给绝对结论） | B5 全文无该断言 |
| 35 | `managed_components/` 是下载缓存、不要提交 | 正确 | B1 §managed_components "usually not versioned in Git" |
| 36 | 报错对照表 8 行（头文件找不到/undefined reference/multiple definition/组件解析失败…） | 正确 | B1 §Component Requirements / B6 |
| 37 | 编译错误 vs 链接错误，解法通常都是补 REQUIRES | 正确 | B1 "REQUIRES & PRIV_REQUIRES are approximate wrappers around target_link_libraries PUBLIC/PRIVATE" |
| 38 | `build/project_description.json` 的 `build_components` 可验证组件被收进构建 | 正确 | B8 L28 |
| 39 | `compile_commands.json` 看头文件路径、`idf.py size-components` 看体积 | 正确 | B1 §compile_commands.json；B6 §size-components |
| 40 | 常见坑 8 行（.c 放 include/、头文件定义变量、REQUIRES 写芯片名…） | 正确 | B1 / B2 |

## V2 `logging-backtrace.mdx`（46 条）

证据标签：

- L1 = [ESP-IDF Logging](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/log.html)
- L2 = `components/log/include/esp_log_level.h`（v6.1.1）
- L3 = `components/log/Kconfig` + `Kconfig.level`（v6.1.1）
- L4 = [ESP-IDF Watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/wdts.html)
- L5 = [ESP-IDF Fatal Errors（ESP32）](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/fatal-errors.html)
- L6 = [ESP-IDF Fatal Errors（ESP32-C3）](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-guides/fatal-errors.html)
- L7 = [ESP-IDF Core Dump](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/core_dump.html)
- L8 = [ESP-IDF IDF Monitor](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/tools/idf-monitor.html)
- L9 = [ESP-IDF JTAG 调试（ESP32-S3）](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/jtag-debugging/index.html)
- L10 = [GNU addr2line](https://sourceware.org/binutils/docs/binutils/addr2line.html)
- L11 = `components/esp_system/include/esp_task_wdt.h`（v6.1.1）
- L12 = `components/partition_table/partitions_singleapp.csv`、`partitions_two_ota.csv`、`partitions_two_ota_coredump.csv`（v6.1.1）

| # | 断言 | 结论 | 证据 |
| ---: | --- | --- | --- |
| 1 | 六级 Verbose>Debug>Info>Warning>Error>None，枚举 5..0 | 正确 | L2 ESP_LOG_NONE=0 … ESP_LOG_VERBOSE=5 |
| 2 | `CONFIG_LOG_DEFAULT_LEVEL`（运行期）与 `CONFIG_LOG_MAXIMUM_LEVEL`（编译期）两个独立设置 | 正确 | L1 §Log Level Settings |
| 3 | 两者默认都是 Info | 正确 | L3 `default LOG_DEFAULT_LEVEL_INFO` / `default LOG_MAXIMUM_EQUALS_DEFAULT` |
| 4 | 超过最大级别的日志被编译期删除 | 正确 | L1 "discarded at compile time and excluded from the final image" |
| 5 | 只改运行期级别无法打开已被删掉的 Debug | 正确 | L1 同节 |
| 6 | `LOG_LOCAL_LEVEL` 必须定义在 `#include "esp_log.h"` 之前 | 正确 | L1 §Change the maximum log level for a source file |
| 7 | 组件级用 `target_compile_definitions(${COMPONENT_LIB} PUBLIC "-DLOG_LOCAL_LEVEL=...")` | 正确 | L1 原文同写法 |
| 8 | 运行期 `esp_log_level_set` 依赖 `CONFIG_LOG_DYNAMIC_LEVEL_CONTROL`（默认开） | 正确 | L1 §Dynamic Log Level Control |
| 9 | 运行期控制只对应用有效，bootloader 不支持 | 正确 | L1 "the bootloader does not support it"（maximum level）/ bootloader 用 `CONFIG_BOOTLOADER_LOG_LEVEL` |
| 10 | tag 三条规范（稳定全大写、短、不用变量拼） | 正确 | 工程规范；L1 tag 说明 |
| 11 | 打日志的任务栈至少 2 KB | 正确 | L1 §Performance "at least 2 KB" |
| 12 | 日志先写内存缓冲再送 UART，多任务不撕行 | 正确 | L1 L493 "Logs are first written to a memory buffer ... thread-safe" |
| 13 | 缓冲满时写 UART 会阻塞 | **降级**：改为"可能阻塞（取决于驱动与缓冲配置）" | L1 未给绝对结论 |
| 14 | 中断里不用普通 `ESP_LOGx`（可能拿锁/访问 Flash） | 正确 | L1 §Constrained environments |
| 15 | `ESP_EARLY_LOGx` / `ESP_DRAM_LOGx` 走 ROM printf、不支持按 tag 调级别 | 正确 | L1 "use the ROM printf ... do not support per-module log verbosity" |
| 16 | ESP32 `ESP_LOGI` 27 µs、C3 12 µs、`ESP_EARLY_LOGI` 15 µs（Log V1） | 正确 | L1 §Performance 表（ESP_LOGI V1 / ESP_EARLY_LOGI V1） |
| 17 | 1 kHz 每圈一条 Info ≈ 2.7% CPU | 正确 | 算术：27 µs / 1 ms |
| 18 | 三类看门狗：IWDT、TWDT、RTC WDT | 正确 | L4 §Introduction |
| 19 | IWDT 监控关中断时间，超时进 panic（默认复位） | 正确 | L4 §Interrupt Watchdog |
| 20 | TWDT"打印全部任务栈后复位" | **已改正**：打印未喂狗任务与 backtrace；默认只警告，开 panic 才复位 | L4 §Task Watchdog |
| 21 | RTC WDT 管"bootloader/深度睡眠期间" | **已改正**：管 ROM bootloader 到 `app_main` 之前的启动阶段 | L5 §RTC watchdog |
| 22 | TWDT 默认只警告、不复位 | 正确 | L4 "default behaviour is to simply print a warning and a backtrace" |
| 23 | `esp_task_wdt_config_t` 的 `timeout_ms/idle_core_mask/trigger_panic` 字段 | 正确 | L11 L22-25 |
| 24 | panic 默认 Print registers and reboot，另有 halt/silent/GDB Stub | 正确 | L5 §Panic Handler |
| 25 | panic 原因表（LoadProhibited/StoreProhibited/IllegalInstruction/IntegerDivideByZero/Stack overflow/Interrupt WDT） | 正确 | L5 §Guru Meditation Errors |
| 26 | Xtensa `PC/EXCVADDR/A0-A15/PS/SAR`；RISC-V `MEPC/MTVAL/RA/SP/A0-A7/S0-S11` | 正确 | L5 寄存器示例；L6 C3 寄存器 dump |
| 27 | EXCVADDR=0 → NULL 解引用；接近 0 → 空结构体成员；野值 → 未初始化/被踩坏 | 正确 | L5 原文 |
| 28 | Backtrace 第一行是出错位置，后续是调用栈 | 正确 | L5 "Fatal error location is the top line" |
| 29 | `CONFIG_ESP_SYSTEM_USE_EH_FRAME` 体积 +20%~100% | 正确 | L6 §Backtrace |
| 30 | `CONFIG_ESP_SYSTEM_USE_FRAME_POINTER` 体积 +5%~6%、性能约 -1% | 正确 | L6 同节 |
| 31 | Xtensa 默认打印 PC:SP，由 monitor 在主机侧解码 | 正确 | L5 §Register Dump and Backtrace；L8 |
| 32 | `xtensa-esp32s3-elf-addr2line -pfiaC -e build/xxx.elf ...` | 正确 | L8 原文命令 |
| 33 | 工具链前缀 xtensa-esp32s3-elf- / riscv32-esp-elf- | 正确 | L8 + ESP-IDF 工具链命名 |
| 34 | core dump 三种去向（Flash/UART/关闭），由 `CONFIG_ESP_COREDUMP_TO_FLASH_OR_UART` 选 | 正确 | L7 §Overview |
| 35 | Flash 模式分区类型 `data`、子类型 `coredump`（0x03） | 正确 | L7 §Flash；partition-tables 子类型表 |
| 36 | "默认分区表已经带 coredump" | **已改正**：默认 singleapp/two_ota 都不带，要自己加或用 `partitions_two_ota_coredump.csv` | L12 三个 CSV 文件内容 |
| 37 | 大小公式 `20 + 最大任务数 × (12 + TCB + 最大任务栈)` | 正确 | L7 原文 |
| 38 | 转储是 ELF、带 SHA256 | 正确 | L7 "generated in ELF format" + "include a SHA256 checksum" |
| 39 | `idf.py coredump-info` / `coredump-debug` | 正确 | L7 §Core Dump Commands |
| 40 | Flash 加密时不能直接读加密分区，需设备解密后串口送出，`-c` 读文件 | 正确 | L7 §Flash Encryption |
| 41 | 最小构建要显式依赖 `espcoredump` 组件 | 正确 | L7 "available only if the espcoredump component is included" |
| 42 | 115200 下 100 字节约 8.7 ms | 正确 | 算术：100×10/115200 |
| 43 | `idf.py openocd gdb` 一条命令启动调试 | **已改正**：两个终端 `openocd -f board/esp32s3-builtin.cfg` + GDB `target remote :3333` | L9 §Configuring ESP32-S3 Target / Launching Debugger |
| 44 | ESP32-S3 原生 USB 口可当 JTAG | 正确 | L9 "No need for an external JTAG adapter" |
| 45 | "Task WDT 咬人时打印所有任务的调用栈" | **已改正**：打印未喂狗任务清单、各 CPU 当前任务、一条 backtrace | L4 §Task Watchdog 示例输出 |
| 46 | "Task WDT 咬人 → 全板复位"（代码注释） | **已改正**：默认只警告，开 `CONFIG_ESP_TASK_WDT_PANIC`/`trigger_panic` 才复位 | L4 同节 |

## V3 `partition-ota.mdx`（48 条）

证据标签：

- P1 = [ESP-IDF Partition Tables](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/partition-tables.html)
- P2 = [ESP-IDF OTA](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html)
- P3 = [ESP-IDF ESP HTTPS OTA](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/esp_https_ota.html)
- P4 = [ESP-IDF Core Dump](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/core_dump.html)
- P5 = `components/partition_table/gen_esp32part.py`（v6.1.1）
- P6 = `components/partition_table/Kconfig.projbuild`（v6.1.1）
- P7 = `components/bootloader/Kconfig.app_rollback`（v6.1.1）
- P8 = `components/app_update/otatool.py`（v6.1.1）
- P9 = [Build System §Embedding Binary Data](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/build-system.html)
- P10 = [esp_delta_ota README](https://github.com/espressif/idf-extra-components/tree/master/esp_delta_ota)

| # | 断言 | 结论 | 证据 |
| ---: | --- | --- | --- |
| 1 | 分区类型 app/data；app 运行期只读执行 | 正确 | P1 §Partition Types |
| 2 | data 子类型 8 行（ota/phy/nvs/coredump/nvs_keys/fat/spiffs/littlefs），`fat` 不是 SD 卡 | **已改正**：`fat` 说明改为 Flash 上的 FATFS 分区（不是 SD 卡） | P1 §SubType |
| 3 | app 子类型 factory 0x00 / ota_0-15 0x10-0x1F / test 0x20 | 正确 | P1 §SubType |
| 4 | 分区表偏移 0x8000，由 `CONFIG_PARTITION_TABLE_OFFSET` 控制 | 正确 | P1 §Introduction |
| 5 | 表长 0xC00、最多 95 条、表尾 MD5、占 0x1000 | 正确 | P1 原文 |
| 6 | "0x0~0x8000 留给 bootloader（含安全启动摘要）" | **已改正**：0x0 一扇区放安全摘要，0x1000 起二级 bootloader，0x8000 分区表 | P1 §SubType bootloader primary + "secure digest at 0x0" |
| 7 | 改 `CONFIG_PARTITION_TABLE_OFFSET` 时要改写死 offset | 正确 | P1 §Offset & Size Note |
| 8 | 分区表六列 Name/Type/SubType/Offset/Size/Flags | 正确 | P1 §CSV 格式 |
| 9 | 所有 offset 必须 4 KB 对齐 | 正确 | P1 "offset must be a multiple of 4 KB" |
| 10 | app offset 必须 64 KB 对齐，留空自动对齐 | 正确 | P1 原文 |
| 11 | app size 必须 4 KB 对齐 | 正确 | P1 原文 |
| 12 | 分区不能重叠 | 正确 | P1 原文 |
| 13 | otadata "应为 0x2000" | **已改正**：必须正好 0x2000，`gen_esp32part.py` 强制 | P5 L340 `otadata partition must have size = 0x2000` |
| 14 | NVS 至少 0x3000，默认 0x6000（单 app）/0x4000（双 OTA） | 正确 | P1 §nvs + P5 模板 CSV |
| 15 | Size 读法 0x4000=16 KB、0x140000=1.25 MB、1M=1 MiB | 正确 | 算术 |
| 16 | 单 factory 模板 nvs 0x6000 / phy 0x1000 / factory 1M | 正确 | `partitions_singleapp.csv` |
| 17 | 无 OTA 不需要 otadata，factory 不会被 OTA 更新 | 正确 | P2 §OTA Data Partition |
| 18 | 4 MB 双 OTA 示例的 offset/size 数学自洽（app0 0x10000+0x1D0000=0x1E0000…） | 正确 | 算术；P1 约束 |
| 19 | 两个 app 槽各约 1.81 MB | 正确 | 0x1D0000 = 1900544 B ≈ 1.8125 MiB |
| 20 | 双槽 OTA 属于 Safe update mode | 正确 | P2 §OTA Process Overview |
| 21 | 升级写空闲槽、校验后改 otadata、重启进新固件 | 正确 | P2 同节 |
| 22 | otadata 全 0xFF：有 factory 启 factory，无 factory 启第一个 OTA 槽 | 正确 | P2 §OTA Data Partition |
| 23 | `idf.py partition-table` 打印分区表摘要 | 正确 | P1 "it will print a summary" |
| 24 | `gen_esp32part.py` CSV↔bin 互转，省略输出走 stdout | 正确 | P5 argparse `output` nargs='?' default='-' |
| 25 | 换分区表"必须 fullclean" | **降级**：改为"建议 fullclean 并 erase_flash"（官方未强制 fullclean） | P1/P2 无 fullclean 要求 |
| 26 | menuconfig 选 Custom partition table CSV 并填文件名 | 正确 | P1 §Custom partition table CSV |
| 27 | `idf.py -D PARTITION_TABLE_FILENAME=partitions.csv` 可覆盖 | **已改正**：该变量不存在；改用 `CONFIG_PARTITION_TABLE_CUSTOM_FILENAME` / `sdkconfig.defaults` | P6 L129；P5 用 `PARTITION_CSV_PATH` |
| 28 | otadata "只有一个 ota_seq 计数器" | **已改正**：两条 32 字节启动记录（ota_seq + CRC） | P8 L94-95（seq@0..4、crc@28..32） |
| 29 | otadata 两扇区、独立擦写、计数器判新旧 | 正确 | P2 §OTA Data Partition |
| 30 | otadata 全 0xFF = 出厂状态 | 正确 | P2 原文 |
| 31 | 回滚 5 状态与写入者（NEW/PENDING/VERIFY/VALID/INVALID/ABORTED） | 正确 | P2 §Rollback Process |
| 32 | 新固件只有一次启动机会 | 正确 | P2 "only one attempt to boot successfully" |
| 33 | `idf.py add-dependency "espressif/esp_https_ota"` | **已改正**：注册表无此组件；`esp_https_ota` 是 IDF 自带组件 | 注册表 API 404；`components/esp_https_ota/CMakeLists.txt` 200 |
| 34 | `esp_https_ota_config_t` 六个字段（partial/max_request/resumption/bytes_written/decrypt_cb/http_config） | 正确 | P3 API Reference |
| 35 | 分片下载省约 12 KB RAM | 正确 | P3 "memory saving of around 12 KB" |
| 36 | chunked 编码无法分片 | 正确 | P3 原文 |
| 37 | 断点续传用 HTTP Range + NVS 存已写字节 | 正确 | P3 §OTA Resumption |
| 38 | 校验用服务器根证书，不用中间证书 | 正确 | P3 "root certificate ... instead of any intermediate" |
| 39 | 可用 `crt_bundle_attach` 证书 bundle | 正确 | P3 原文 |
| 40 | `target_add_binary_data(${COMPONENT_LIB} "certs/server.pem" PEM)` | **已改正**：第三参是 TEXT/BINARY；组件内改用 `EMBED_TXTFILES` + `PRIV_REQUIRES esp_https_ota` + `_binary_certs_server_pem_start` | P9 §Embedding Binary Data |
| 41 | "HTTP 升级 = 任何同一网络里的人都能给你刷固件" | **已改正**：同一网络里的攻击者可劫持 DNS/冒充服务器 | 安全常识；P3 证书章节 |
| 42 | 回滚菜单路径 "Partition Table → App update rollback" | **已改正**：Bootloader config → Application Rollback | P7 `menu "Application Rollback"` 在 bootloader Kconfig.projbuild 内 |
| 43 | 回滚 API（get_running/get_state/mark_valid/mark_invalid） | 正确 | P2 §Rollback Process |
| 44 | anti-rollback 用 eFuse `secure_version`，factory/test 不参与 | 正确 | P2 §Anti-rollback "Factory and Test partitions are not supported" |
| 45 | 失败恢复表 8 行（含"OTA 时写 NVS → 死机"） | **降级**：改为"卡住/看门狗，擦写被拉长"，建议错开写入 | P2 未给该因果；降级表述 |
| 46 | `otatool.py erase_otadata` 可清启动状态 | 正确 | P8 L82 |
| 47 | `esp_delta_ota` 用 detools ≥0.49.0、无需额外分区/改 bootloader | 正确 | P10 README |
| 48 | 差分/整包/压缩的取舍 | 正确 | P10 README + 工程判断 |

## V4 `ble-mesh/01-provisioning.mdx`（46 条）

证据标签：

- M1 = [Mesh Protocol v1.1.1（SIG 公开 HTML）](https://www.bluetooth.com/specifications/specs/html/?src=mshprt_v1-1-1_1761227399/MshPRT_v1.1.1/out/en/index-en.html)：§3.4.2 地址、§3.4.4 TTL、§5.4.2 配网、Table 5.14 PDU 类型、Table 5.41 错误码、Table 5.47 配网数据
- M2 = [Zephyr Bluetooth Mesh Provisioning](https://docs.zephyrproject.org/latest/services/connectivity/bluetooth/api/mesh/provisioning.html)
- M3 = [Zephyr `access.h`](https://github.com/zephyrproject-rtos/zephyr/blob/main/include/zephyr/bluetooth/mesh/access.h)
- M4 = Zephyr `subsys/bluetooth/mesh/prov.h` / `prov.c`（PDU 类型与错误码常量）
- M5 = [ESP-IDF ESP-BLE-MESH FAQ](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/esp-ble-mesh/ble-mesh-faq.html)
- M6 = [ESP-IDF ESP-BLE-MESH Terminology](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/esp-ble-mesh/ble-mesh-terminology.html)
- M7 = [ESP-IDF ESP-BLE-MESH](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/esp-ble-mesh/ble-mesh-index.html)
- M8 = `components/bt/esp_ble_mesh/api/esp_ble_mesh_defs.h`（v6.1.1）
- M9 = `components/bt/esp_ble_mesh/api/core/include/esp_ble_mesh_provisioning_api.h`（v6.1.1）
- M10 = `components/bt/esp_ble_mesh/api/models/include/esp_ble_mesh_config_model_api.h`（v6.1.1）
- M11 = `components/bt/esp_ble_mesh/Kconfig.in`（v6.1.1）
- M12 = `examples/bluetooth/esp_ble_mesh/onoff_models/onoff_server`（main.c + sdkconfig.defaults，v6.1.1）
- M13 = [BlueZ meshctl(1)](https://manpages.debian.org/trixie/bluez-meshd/meshctl.1.en.html)

| # | 断言 | 结论 | 证据 |
| ---: | --- | --- | --- |
| 1 | provisioning 与 configuration 两阶段，各交什么 | 正确 | M5 §1.1 |
| 2 | 五步：Beaconing/Invitation/Public Key/Authentication/Data | 正确 | M1 §5.4.2；M2 §The Provisioning process |
| 3 | Unprovisioned Beacon 含 UUID(16B)/OOB Info(2B)/可选 URI Hash | 正确 | M2 §Beaconing；M1 §5.4.2 |
| 4 | PB-ADV：AD 类型 0x29、Mesh Provisioning Service 0x1827 | 正确 | M1 §8.5；M3 `BT_UUID_MESH_PROV_VAL 0x1827` |
| 5 | PB-GATT 用同一个 0x1827 服务 | 正确 | M3 L590；M5 §2.10 |
| 6 | Invite 带 1 字节 Attention Duration | 正确 | M1 §5.4.2.2 |
| 7 | Capabilities 报元素数、算法、OOB 公钥、Static/Output/Input OOB 能力 | 正确 | M1 §5.4.2.3 |
| 8 | P-256 未压缩公钥 64 字节（X32+Y32） | 正确 | M1 §5.4.2.4；M4 `PDU_LEN_PUB_KEY 64` |
| 9 | 四种 OOB（Output/Input/Static/No）与安全性 | 正确 | M2 §Authentication |
| 10 | ANSSI 2021 披露低熵 OOB；Erratum 16350 将其列为不安全 | 正确 | M2 原文（May 24th 2021 / erratum 16350） |
| 11 | Input OOB 60 秒无输入则中止 | 正确 | M2 "within 60 seconds" |
| 12 | 配网数据 25 字节：NetKey16+KeyIndex2+Flags1+IV4+Addr2 | 正确 | M1 Table 5.47 |
| 13 | Device Key 由 ECDH 共享秘密派生、不在 25 字节内 | 正确 | M1 §5.4.2.5；M2 |
| 14 | PDU 类型 0x00 Invite … 0x09 Failed | 正确 | M1 Table 5.14；M4 L43-52 |
| 15 | Provisioning Failed 方向"双向" | **已改正**：D → P（设备侧发；配网器遇错直接断链路） | M1 §5.4.1.10 "The Provisionee sends..." + §5.4.2 错误处理（provisioner 遇错断开承载） |
| 16 | PB-ADV Link Open/Close + 事务 ACK | 正确 | M1 §5.3/§8.7 |
| 17 | 手机配网基本走 PB-GATT（不支持广播承载） | 正确 | M5 §2.10 |
| 18 | 0x1827 配网服务只在未配网设备；0x1828 Proxy 只在已配网节点 | 正确 | M3 L590/L599；M6 §Proxy Node |
| 19 | 三层密钥 NetKey/AppKey/DeviceKey，各 16 字节 | 正确 | M6 §NetKey/AppKey/DeviceKey |
| 20 | NetKey 可多子网；Relay 只转本子网 | 正确 | M6 §Relay Feature |
| 21 | AppKey 必须绑定单个 NetKey；客户端/服务端同一把 | 正确 | M6 §Application key |
| 22 | DeviceKey 只保护配置通道 | 正确 | M6 §Device Key；M1 §5.4.2.5 |
| 23 | Key Refresh 三阶段 0/1/2，Phase 2 后旧钥进黑名单 | 正确 | M1 §3.10.4；Zephyr `subnet.c` `BT_MESH_KR_PHASE_1/2` |
| 24 | 移除节点：黑名单 → Key Refresh → node reset | 正确 | M5 §1.20 |
| 25 | IV Index 32 位、全网共享、从 0 开始、两次更新至少 96 小时 | 正确 | M6 §IV Update Procedure |
| 26 | 地址区间表（0x0000/0x0001-7FFF/8000-BFFF/C000-FEFF/FF00-FFFE/FFFF）；0xFF00-0xFFF8 为保留 | **已改正**：补出 0xFF00-0xFFF8 Reserved 行，0xFFF9-0xFFFE 才是可用固定组；Python 分类器同步 | M1 §3.4.2.4 + Table 3.7；M3 `BT_MESH_ADDR_IS_RFU` |
| 27 | 单播地址按元素连续分配（0x0002/0x0003/0x0004） | 正确 | M5 §1.13 |
| 28 | 虚拟地址 bit15=1/bit14=0/低 14 位哈希，共 16384 个 | 正确 | M6 §Virtual Address |
| 29 | 序列号 24 位，共 16,777,216 条 | 正确 | M1 §3.4.4.3；Zephyr `net.h` seq 24 bits |
| 30 | 194 天/19.4 天/1.94 天/2.66 年 的时间表 | 正确 | 算术：16,777,216 / 频率 |
| 31 | RPL 记录源地址+序列号+IV Index | 正确 | M1 §3.4.4.5 |
| 32 | TTL 7 位，0/1/2-126/127 | 正确 | M1 §3.4.4.4 |
| 33 | TTL=127 只是"最大值" | **已改正**：127 = 还没有被中继过、但可以被中继 | M1 §3.4.4.4 |
| 34 | Relay 三条件（本子网/非自己单播/TTL>1） | 正确 | M5 §2.12 |
| 35 | 分段消息逐段转发、不等收齐 | 正确 | M5 §2.13；M6 §Relay Feature |
| 36 | 四角色 Relay/Proxy/Friend/LPN 的职责与代价 | 正确 | M6 §Relay/Proxy/Friend/Low Power |
| 37 | Friend 替 LPN 缓存消息与安全更新，LPN 周期 Poll | 正确 | M6 §Friend Node |
| 38 | onoff_server 的 config_server 默认值（TRANSMIT(2,20)/Relay 关/Proxy 开/Friend 开/TTL 7） | 正确 | M12 main.c L34-50；M8 TRANSMIT 注释（count=2 → 3 次，间隔 20 ms） |
| 39 | Kconfig 最小集（NODE/PB_GATT/TX/RX_SEG/GENERIC_SERVER） | 正确 | M12 sdkconfig.defaults；M11 L333/L494/L888/L900/L1622 |
| 40 | `esp_ble_mesh_init()` 之后节点开始发 Unprovisioned Beacon | **已改正**：`esp_ble_mesh_node_prov_enable()` 之后才开始发 Beacon | M2 §Beaconing "call bt_mesh_prov_enable()"；M9 API 注释 |
| 41 | 配网器 `esp_ble_mesh_prov_t` 字段与 API 名 | 正确 | M8 L904-955；M9 L174/L236/L312 |
| 42 | 配置客户端 app_key_add/model_app_bind/model_sub_add 字段与 company_id=0xFFFF | 正确 | M10 L176-207；M8 `ESP_BLE_MESH_CID_NVAL 0xFFFF` |
| 43 | 日志事件名 `PROV_LINK_OPEN_EVT` 等（缩写） | **已改正**：写全 `ESP_BLE_MESH_NODE_PROV_*` / `ESP_BLE_MESH_PROVISIONER_PROV_*` | M8 L1106/L1131 等 |
| 44 | meshctl 支持交互、`--config` JSON、`--monitor` | 正确 | M13 OPTIONS |
| 45 | Provisioning Failed 0x05 资源不足、0x08 地址池用完 | 正确 | M1 Table 5.41；M4 L18/L21 |
| 46 | 参考资料写"错误码 Table 5.38" | **已改正**：v1.1.1 为 Table 5.41 | M1 §5.4.1.10（Table 5.41） |

## 本机实测

- `node _ops/pipeline.mjs gate --round <V-only round> --strict` → `4 页，错误 0，告警 0`，exit 0（改动前后各跑一次）。
- `node _ops/pipeline.mjs sources --round <V-only round>` → 4 页 26 个 URL，失败 0 / 26。
- 六项固定检查：
  - `node scripts/check_sidebar.js` → `sidebars.ts OK`（借主工作区 `node_modules` junction，跑完已用 `cmd /c rmdir` 删除，主工作区依赖未受损）。
  - `python scripts/check_docid.py` → 745 文件 id 一致。
  - `python scripts/check_jsx_safe.py <4 页>` → 4 文件 0 处。
  - `python scripts/check_links.py` → 全部有效。
  - `python scripts/check_mdx_all.py` → 745 文件 0 问题。
  - `python scripts/check_frontmatter.py` → 745 文件 0 问题。
- `git diff --check` → 通过。
- 行数（frontmatter 后非空）：339 / 300 / 302 / 408，均未低于改动前（339 / 294 / 301 / 402）。
- 本步未跑 `npm run build`（按流程留给复核步统一跑）；未改 `sidebars.ts`、未新增/删除页面、未改 E1/E2/Q 页。

## 保留与未核实项

1. `CONFIG_LOG_MAXIMUM_LEVEL` 的默认值用 Kconfig `LOG_MAXIMUM_EQUALS_DEFAULT` 证实；"bootloader 不支持运行期动态级别"按 bootloader 使用独立 `CONFIG_BOOTLOADER_LOG_LEVEL` 判断，未找到单独一句话，保留表述。
2. Task WDT 的"未喂狗任务清单 + backtrace"按 Watchdogs 文档示例输出与原文描述；不同 IDF 版本的打印细节可能略有差异。
3. `dependencies.lock` 的"没有 manifest 时不生成"官方未给绝对结论，已降级为"通常不会"。
4. 分区表"换表必须 fullclean"官方未强制，已降级为"建议"。
5. "OTA 时写 NVS → 死机"未找到官方因果，已降级为"被拖慢/看门狗"。
6. 日志"缓冲满阻塞"官方只说明线程安全，已降级为"可能阻塞（取决于配置）"。
7. 组件页"组件名带大写/空格"属工程经验，保留原文（不是数字断言）。

## 改动文件

- `docs/course/l2-programming-model/component-cmake.mdx`
- `docs/course/l2-programming-model/logging-backtrace.mdx`
- `docs/course/l2-programming-model/partition-ota.mdx`
- `docs/software/ble-mesh/01-provisioning.mdx`
- `_ops/rounds/round-026.json`（末尾追加 `verify` 块）
- 本文件
